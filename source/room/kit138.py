"""Furniture and things for an earthen town house on the Niger: everyday pieces only, old and new, our own designs."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K138=len(KIT12);_rw=['#ffffff','#b5714a','#7a4530','#4a2a1c'];_cl=['#4a6a8c','#b5533a','#c98a3a','#5f7a5a','#e9dcc0','#7a4a5c'];_cd=['#e0a52e','#2f7a8c','#c8402f','#3f8a56','#f0ead8','#3a3f48']
RW=(.40,.22,.11);WP=(.86,.83,.78);CLY=(.47,.20,.095);CLD=(.30,.13,.065);CAL=(.70,.42,.15);CAD=(.40,.20,.06);IN=(.035,.065,.20);CO=(.82,.77,.64);IR=(.05,.05,.055);PK=(.50,.34,.16)
def strips(m,W,D,y,x0=0,z0=0,drop=(0,0),seed=3,w=.12):   # cotton cloth sewn from narrow strips, white with indigo lines
    n=round(W/w);w=W/n;g=np.random.RandomState(seed);L=[.16,.17,.19,.45,.60,.615,.63,.86]
    bx(m,'linen',W,.012,D,x0,y,z0,CO,.004)
    for i in range(n):
        x=x0-W/2+w*(i+.5);bx(m,'linen',.0035,.0135,D-.002,x-w/2,y,z0,(.55,.50,.40),0)
        for k,f in enumerate(L):
            z=z0-D/2+D*((f+(.03 if i%2 else 0)));t=.012 if k%3 else .034;bx(m,'linen',w-.006,.0138,t,x,y,z,IN,0)
def sof(W):   # a long low seat: a frame of planks, a thick cushion, three loose ones that lean on the wall
    m=M();D=.78;bx(m,'oak',W,.05,D,0,.13,0,RW,.008)
    for s in(-1,1):
        bx(m,'oak',.09,.13,D-.06,s*(W/2-.10),0,0,RW,.008)
        for q in(-1,1):cY(m,'black',.011,.006,s*(W/2-.10),.155,q*(D/2-.006),IR)
    BW(m,'linen',W-.04,.16,D-.05,(0,.255,.01),WP,r=.05,seg=1.2,puff=.016);k=max(2,round(W/.66))
    for i in range(k):
        o=M();w=(W-.06)/k;BW(o,'linen',w-.02,.36,.14,(0,0,0),WP,r=.05,seg=1.2,puff=.022)
        for s in(-1,1):b_(o,'linen',.012,.34,.145,s*(w/2-.075),0,0,IN,.004);b_(o,'linen',.006,.34,.146,s*(w/2-.10),0,0,IN,.002)
        m.merge(o,(-W/2+.03+w*(i+.5),.50,-D/2+.16),0,1,-.20)
    return m
def cord():   # a round chair: two iron hoops, cord wound between them
    m=M();R=.30;ys=.40;n=34;S0=[(R*cos(t),ys,.02+R*sin(t)) for t in np.linspace(0,2*pi,41)];T(m,'black',S0,.0095,6,IR)
    a0,a1=pi+pi*.5-2.15,pi+pi*.5+2.15
    U=lambda t:(.385*cos(t),.60+.20*(1+cos(t-1.5*pi))/2,-.02+.375*sin(t))
    T(m,'black',[U(t) for t in np.linspace(a0,a1,31)],.0105,6,IR)
    for t in(a0,a1):rod(m,'black',U(t),(.30*cos(t),ys,.02+.30*sin(t)),.0095,IR,6)
    for i in range(n):t=a0+(a1-a0)*(i+.5)/n;p=U(t);rod(m,'plast',p,(.302*cos(t),ys,.02+.302*sin(t)),.0042,WP,5)
    for i in range(27):x=-.285+.57*i/26;h=sqrt(max(R*R-x*x,0));T(m,'plast',[(x,ys+.006,.02-h),(x*.98,ys-.022,.02),(x,ys+.006,.02+h)],.0045,5,WP)
    for k in range(4):
        t=pi/4+k*pi/2;rod(m,'black',(.27*cos(t),ys,.02+.27*sin(t)),(.325*cos(t),0,.02+.325*sin(t)),.0105,IR,6)
    T(m,'black',[(.302*cos(t),.16,.02+.302*sin(t)) for t in np.linspace(0,2*pi,33)],.006,5,IR);return m
def stl():   # cut from one block: a dished seat on three legs
    m=M();L(m,'oak',[(0,.255),(.12,.262),(.175,.29),(.185,.315),(.172,.318),(.12,.292),(0,.283)],(0,0,0),RW,32)
    for k in range(3):t=pi/2+k*2*pi/3;rod(m,'oak',(.10*cos(t),.27,.10*sin(t)),(.145*cos(t),0,.145*sin(t)),.026,RW,10)
    return m
def low():
    m=M();disc(m,'oak',.44,.035,0,.325,0,RW,40);L(m,'oak',[(.41,.30),(.43,.325),(.40,.325),(.38,.30)],(0,0,0),RW,40)
    for k in range(4):t=pi/4+k*pi/2;rod(m,'oak',(.27*cos(t),.33,.27*sin(t)),(.32*cos(t),0,.32*sin(t)),.030,RW,10)
    T(m,'oak',[(.295*cos(t),.12,.295*sin(t)) for t in np.linspace(0,2*pi,5)+pi/4],.014,6,RW);return m
def tab():
    m=M();W,D=1.62,.82
    for i in range(5):bx(m,'oak',W,.038,D/5-.004,0,.712,-D/2+D*(i+.5)/5,RW,.004)
    for s in(-1,1):
        for q in(-1,1):bx(m,'oak',.075,.71,.075,s*(W/2-.12),0,q*(D/2-.09),RW,.008)
        bx(m,'oak',.05,.09,D-.20,s*(W/2-.12),.62,0,RW);bx(m,'oak',.05,.05,D-.20,s*(W/2-.12),.15,0,RW)
    for q in(-1,1):bx(m,'oak',W-.26,.09,.04,0,.62,q*(D/2-.09),RW)
    bx(m,'oak',W-.24,.05,.05,0,.15,0,RW);return m
def pbed(W,sd):   # a bed of palm ribs tied side by side, a mattress, a strip-woven cloth over the foot
    m=M();D=2.04;H=.34
    for s in(-1,1):
        for z in(-D/2+.07,0,D/2-.07):rod(m,'bamboo',(s*(W/2-.07),0,z),(s*(W/2-.07),H-.03,z),.034,PK,10)
        rod(m,'bamboo',(s*(W/2-.07),H-.045,-D/2),(s*(W/2-.07),H-.045,D/2),.030,PK,10)
    n=round(D/.055)
    for i in range(n):rod(m,'bamboo',(-W/2,H,-D/2+.02+(D-.04)*i/(n-1)),(W/2,H,-D/2+.02+(D-.04)*i/(n-1)),.021,(.52,.36,.17) if i%3 else (.44,.29,.13),6)
    BW(m,'linen',W-.06,.16,D-.06,(0,H+.095,0),(.86,.83,.75),r=.05,seg=1.2,puff=.012);y=H+.168
    for s in((-1,1) if W>1.3 else (0,)):BW(m,'linen',.60 if W>1.3 else .66,.11,.36,(s*W*.245,y+.055,-D/2+.26),(.84,.80,.70),r=.045,seg=1.2,puff=.025)
    strips(m,W-.01,1.02,y+.003,0,D/2-.56,seed=sd)
    for s in(-1,1):bx(m,'linen',.012,.19,1.02,s*(W/2-.004),y-.175,D/2-.56,CO,.004);[bx(m,'linen',.0135,.19,.030,s*(W/2-.004),y-.175,D/2-.56+d,IN,0) for d in(-.33,-.06,.28)]
    bx(m,'linen',W-.01,.19,.012,0,y-.175,D/2-.046,CO,.004);return m
def jarp_(m,x,z,k,y=0,C=CLY,mat='terra'):L(m,mat,[(0,y),(.10*k,y),(.235*k,y+.13*k),(.285*k,y+.30*k),(.235*k,y+.47*k),(.135*k,y+.56*k),(.120*k,y+.60*k),(.150*k,y+.635*k),(.138*k,y+.640*k),(.105*k,y+.60*k),(.11*k,y+.55*k),(0,y+.50*k)],(x,0,z),C,32)
def can():   # a water jar on its stand, a lid, a ladle made of a gourd
    m=M()
    for k in range(3):t=pi/2+k*2*pi/3;rod(m,'oak',(.23*cos(t),.30,.23*sin(t)),(.27*cos(t),0,.27*sin(t)),.024,(.30,.18,.10),8)
    for y,r in((.28,.235),(.10,.255)):ring(m,'oak',r,.018,(0,y,0),(.30,.18,.10),30)
    jarp_(m,0,0,.92,.20);[T(m,'terra',[(.262*cos(t),.20+q,.262*sin(t)) for t in np.linspace(0,2*pi,33)],.005,5,CLD) for q in(.25,.30)]
    y=.20+.64*.92;disc(m,'oak',.165,.022,0,y-.004,0,(.34,.21,.11),30);cY(m,'oak',.018,.04,0,y+.016,0,(.34,.21,.11));o=M();S(o,'oak',.055,(0,0,0),CAL,.8,16);rod(o,'oak',(.045,.0,0),(.25,.035,0),.008,CAL,6);m.merge(o,(.01,y+.055,.085),.5);return m
def jar():
    m=M();jarp_(m,0,0,1.18);[T(m,'terra',[(.337*cos(t),.35+q,.337*sin(t)) for t in np.linspace(0,2*pi,37)],.0055,5,CLD) for q in(.0,.03)]
    for i in range(18):t=i*pi/9;S(m,'terra',.012,(.325*cos(t),.44,.325*sin(t)),CLD,1,8)
    return m
def mor():   # a mortar for millet, two long pestles
    m=M();C=(.42,.25,.12);L(m,'oak',[(0,0),(.19,0),(.20,.03),(.15,.13),(.145,.17),(.215,.33),(.235,.50),(.232,.56),(.20,.56),(.19,.50),(.12,.30),(0,.26)],(0,0,0),C,32);T(m,'oak',[(.236*cos(t),.50,.236*sin(t)) for t in np.linspace(0,2*pi,33)],.006,5,(.28,.15,.07))
    for x,z,a,b in((.04,.02,.34,.10),(-.05,-.03,-.30,.16)):
        p,q=np.array((x,.31,z)),np.array((x+a*.9,1.38,z+b*.6));e=lambda t:tuple(p+(q-p)*t);rod(m,'oak',e(0),e(.30),.042,(.50,.32,.17),12);rod(m,'oak',e(.30),e(.66),.026,(.50,.32,.17),12);rod(m,'oak',e(.66),e(1),.040,(.50,.32,.17),12)
    return m
def gourd(m,r,x,y,z,C=CAL,n=28,t=.006):L(m,'oak',[(0,y),(r*.45,y+r*.05),(r*.82,y+r*.30),(r,y+r*.78),(r-t,y+r*.78),(r*.80-t,y+r*.32),(r*.44,y+r*.09),(0,y+r*.055)],(x,0,z),C,n)
def cal():
    m=M();y=0
    for i,r in enumerate((.19,.168,.148)):gourd(m,r,0,y,0,tuple(np.array(CAL)*(1-.10*i)));T(m,'oak',[((r+.002)*cos(t),y+r*.70,(r+.002)*sin(t)) for t in np.linspace(0,2*pi,33)],.0028,4,CAD);y+=.030
    gourd(m,.12,.27,0,.05,(.62,.34,.11),24);o=M();S(o,'oak',.05,(0,0,0),CAL,.85,16);rod(o,'oak',(.04,0,0),(.22,.03,0),.007,CAL,6);m.merge(o,(-.02,.155,.01),-.6);return m
def tea():   # tea over charcoal: a wire brazier, a small pot of blue enamel, little glasses on a tray
    m=M();x=-.16
    L(m,'black',[(.055,.035),(.105,.12),(.108,.125),(.100,.125),(.050,.045),(0,.045)],(x,0,0),IR,20)
    for k in range(3):t=pi/2+k*2*pi/3;rod(m,'black',(x+.06*cos(t),.05,.06*sin(t)),(x+.10*cos(t),0,.10*sin(t)),.006,IR,6)
    g=np.random.RandomState(2)
    for i in range(16):
        t=i*2.4;r=.085*sqrt((i+.5)/16);S(m,'matte' if i%3 else 'glow',.016+.006*g.rand(),(x+r*cos(t),.112,r*sin(t)),(.05,.045,.04) if i%3 else (.95,.28,.05),.8,8)
    B_=(.05,.16,.42);L(m,'gloss',[(0,.128),(.048,.128),(.055,.140),(.050,.175),(.036,.200),(.030,.206),(0,.216)],(x,0,0),B_,22);S(m,'gloss',.007,(x,.221,0),B_,1,10);T(m,'gloss',[(x+.046,.150,0),(x+.075,.172,0),(x+.092,.202,0)],.007,8,B_);T(m,'gloss',[(x-.045,.188,0),(x-.085,.190,0),(x-.082,.150,0),(x-.050,.146,0)],.005,6,B_)
    L(m,'steel',[(0,.004),(.150,.004),(.165,.018),(.160,.018),(.148,.008),(0,.008)],(.18,0,.01),(.60,.62,.64),36)
    for a,b in((.12,-.04),(.20,-.07),(.25,.02),(.13,.06),(.21,.07)):
        L(m,'clear',[(.016,.009),(.020,.011),(.023,.062),(.0215,.062),(.0185,.013),(0,.013)],(a,0,b),(.92,.95,.95),14);disc(m,'gloss',.0185,.026,a,.0135,b,(.36,.13,.02),14);disc(m,'matte',.0195,.006,a,.0395,b,(.85,.74,.52),14)
    return m
def sto():   # a round stove of sheet metal with a clay lining, a cast pot on top
    m=M();C=(.10,.10,.11);L(m,'black',[(0,.03),(.13,.03),(.14,.05),(.10,.17),(.10,.20),(.175,.31),(.175,.325),(.150,.325),(.090,.21),(0,.20)],(0,0,0),C,28);L(m,'terra',[(.148,.322),(.158,.330),(.135,.330),(.085,.225),(0,.215)],(0,0,0),CLY,24);bx(m,'glow',.08,.05,.01,0,.085,.118,(.95,.30,.05))
    for k in range(3):t=pi/2+k*2*pi/3;rod(m,'black',(.11*cos(t),.04,.11*sin(t)),(.15*cos(t),0,.15*sin(t)),.008,IR,6);bx(m,'black',.02,.03,.05,.145*cos(t),.325,.145*sin(t),IR)
    for s in(-1,1):T(m,'black',[(s*.165,.28,.03),(s*.215,.30,.03),(s*.215,.30,-.03),(s*.165,.28,-.03)],.005,5,IR)
    A=(.50,.50,.51);L(m,'steel',[(0,.352),(.10,.355),(.165,.395),(.185,.46),(.165,.525),(.160,.545),(.172,.555),(.15,.555),(.12,.575),(.05,.598),(0,.602)],(0,0,0),A,32);cY(m,'steel',.014,.03,0,.60,0,A)
    for s in(-1,1):T(m,'steel',[(s*.178,.50,.035),(s*.225,.505,.03),(s*.225,.505,-.03),(s*.178,.50,-.035)],.008,6,A)
    return m
def holes(m,r,y,sy,rows):   # little round openings that glow
    for k,(el,n) in enumerate(rows):
        for i in range(n):
            t=2*pi*(i+.5*(k%2))/n;p=np.array((cos(el)*cos(t),sin(el),cos(el)*sin(t)));o=M();cZ(o,'glow',.0085,.003,0,0,0,(1,.72,.34),None,10);o2=M();o2.merge(o,(0,0,0),0,1,-el);m.merge(o2,(p[0]*r,y+p[1]*r*sy,p[2]*r),pi/2-t)
def pnd():   # a hanging lamp from a whole gourd, cut open below and pricked with holes
    m=M();cY(m,'black',.045,.02,0,.36,0,IR);rod(m,'black',(0,.36,0),(0,.26,0),.004,IR,6);r=.17;y=.14
    L(m,'oak',[(r*cos(e),y+r*.9*sin(e)) for e in np.linspace(-.72,1.45,15)]+[(.012,y+r*.9+.0)],(0,0,0),CAL,32);L(m,'glow',[(r*.97*cos(e),y+r*.87*sin(e)) for e in np.linspace(1.4,-.70,13)],(0,0,0),(1,.80,.48),28);holes(m,r+.001,y,.9,((-.35,20),(-.08,24),(.20,22),(.50,18),(.82,12)));S(m,'glow',.035,(0,.10,0),(1,.86,.60),1,12);return m
def lmp():
    m=M();L(m,'oak',[(0,0),(.085,0),(.09,.015),(.05,.03),(.03,.045),(0,.045)],(0,0,0),(.26,.14,.07),24);r=.115;y=.15;L(m,'oak',[(.03,.045),*[(r*cos(e),y+r*sin(e)) for e in np.linspace(-1.2,1.0,14)],(.055,y+.115),(.040,y+.150),(.036,y+.175),(.030,y+.175),(0,y+.16)],(0,0,0),CAL,30);holes(m,r+.001,y,1,((-.55,14),(-.25,18),(.05,20),(.35,17),(.65,12)));return m
def cst(o=0):   # a chest of thick planks with rows of iron nails
    m=M();W,H,D=1.10,.46,.48;C=(.34,.19,.10);bx(m,'oak',W,.04,D,0,.07,0,C)
    for s in(-1,1):bx(m,'oak',W,H-.09,.03,0,.07,s*(D/2-.015),C);bx(m,'oak',.03,H-.09,D-.06,s*(W/2-.015),.07,0,C);[bx(m,'oak',.10,.08,.10,s*(W/2-.06),0,q*(D/2-.06),C) for q in(-1,1)]
    for y in(.13,.38):
        for i in range(13):x=-W/2+.05+(W-.1)*i/12;S(m,'black',.012,(x,y,D/2),IR,1,8)
    for x in(-.28,.28):bx(m,'black',.035,.25,.006,x,.12,D/2,IR)
    l=M();bx(l,'oak',W+.03,.04,D+.02,0,0,D/2,C,.006);[bx(l,'black',.035,.006,D,x,.040,D/2,IR) for x in(-.28,.28)];bx(l,'black',.07,.07,.008,0,-.03,D+.012,IR)
    m.merge(l,(0,H-.09+.07+.001,-D/2),0,1,-1.25 if o else 0);return m
def wdr(o=0):   # a cupboard of sawn planks: two doors with crosses of thinner wood
    m=M();W,H,D=1.16,1.94,.52;C=(.42,.24,.13);C2=(.30,.16,.085)
    for s in(-1,1):bx(m,'oak',.035,H-.06,D,s*(W/2-.018),.03,0,C);bx(m,'oak',.035,H-.06,D,s*(W/2-.018),.0,0,C)
    for y in(.10,.55,.95,1.40):bx(m,'oak',W-.07,.022,D-.04,0,y,-.01,C)
    bx(m,'oak',W-.06,H-.12,.014,0,.06,-D/2+.01,C2);bx(m,'oak',W+.06,.05,D+.05,0,H-.05,0,C);bx(m,'oak',W-.04,.08,.03,0,.02,D/2-.03,C)
    for s in(-1,1):
        d=M();w=W/2-.022;h=H-.16
        for i in range(4):bx(d,'oak',w/4-.003,h,.022,-s*(w*(i+.5)/4),0,0,C,.003)
        for y in(.12,h/2-.04,h-.20):bx(d,'oak',w-.02,.08,.014,-s*w/2,y,.016,C2)
        for y in(.16,h/2,h-.16):[S(d,'black',.009,(-s*(.05+(w-.1)*i/3),y,.032),IR,1,8) for i in range(4)]
        T(d,'black',[(-s*(w-.05),h/2-.14,.018),(-s*(w-.05),h/2-.13,.05),(-s*(w-.05),h/2-.05,.05),(-s*(w-.05),h/2-.04,.018)],.006,6,IR)
        m.merge(d,(s*(W/2-.018),.10,D/2+.002),s*(1.75 if o else 0))
    if o:
        for y,cols in((.572,((.75,.68,.52),IN,(.55,.20,.12))),(.972,(IN,(.80,.74,.60),(.22,.35,.28))),(1.422,((.60,.38,.16),(.80,.74,.60),IN))):
            for i,cc in enumerate(cols):[BW(m,'linen',.30,.045,.34,(-.35+.35*i,y+.025+.047*k,-.02),tuple(np.array(cc)*(1-.12*k)),r=.018) for k in range(3)]
        gourd(m,.14,-.3,.122,.0);gourd(m,.12,.25,.122,.02)
    return m
def shl():
    m=M();W,H,D=.96,1.66,.32;C=(.40,.24,.13)
    for s in(-1,1):
        for q in(-1,1):rod(m,'bamboo',(s*(W/2-.03),0,q*(D/2-.03)),(s*(W/2-.03),H,q*(D/2-.03)),.021,PK,8)
    for y in(.12,.62,1.12,1.60):bx(m,'oak',W,.026,D,0,y,0,C,.004);[rod(m,'bamboo',(-W/2,y-.014,q*(D/2-.03)),(W/2,y-.014,q*(D/2-.03)),.014,PK,6) for q in(-1,1)]
    for s in(-1,1):rod(m,'bamboo',(s*(W/2-.03),.14,-D/2+.03),(s*(W/2-.03),.60,D/2-.03),.010,PK,6)
    return m
def mat_(W,D,A=(.70,.55,.30),B=(.46,.10,.06),C=(.06,.22,.20)):   # a plaited mat: bands of natural and dyed leaf
    m=M();bx(m,'jute',W,.010,D,0,0,0,A,.003);n=14
    for s in(-1,1):
        for z,w,cc in((.06,.05,B),(.13,.016,C),(.17,.016,C)):bx(m,'jute',W-.002,.0125,w,0,0,s*(D/2-z),cc,0)
    for z in(-.26,0,.26):
        z*=D/1.3
        for i in range(n):
            x=-W/2+W*(i+.5)/n;P=np.array([(x-W/n/2,.0128,z),(x,.0128,z+.055),(x+W/n/2,.0128,z),(x,.0128,z-.055)]);m.add('jute',P,np.array([[0,1,2],[0,2,3]]),np.zeros((4,2)),np.tile(B if z else C,(4,1)))
    return m
def cot():   # a strip-woven cloth on a rod
    m=M();W,H=1.24,1.56;rod(m,'bamboo',(-W/2-.06,H+.02,.025),(W/2+.06,H+.02,.025),.014,PK,8);o=M();strips(o,W,H,0,seed=7,w=.113);m.merge(o,(0,H/2+.015,.012),0,1,pi/2);return m
def bsk():
    m=M()
    for x,z,r,h,c in((-.16,0,.17,.40,(.58,.42,.20)),(.19,.05,.135,.27,(.50,.33,.15))):
        k=round(h/.024)
        for i in range(k):y=h*(i+.5)/k;rr=r*(.80+.25*sin(pi*(.15+.75*i/k)));T(m,'jute',[(x+rr*cos(t),y,z+rr*sin(t)) for t in np.linspace(0,2*pi,25)],.014,5,IN if i in(k//3,k//3+2) else (.42,.09,.05) if i==k//3+1 else c)
        L(m,'jute',[(r*.96,h),(r*.98,h+.02),(r*.60,h+.075),(r*.12,h+.115),(0,h+.12)],(x,0,z),c,24);S(m,'jute',.022,(x,h+.13,z),c,1,10);disc(m,'jute',r*.85,.01,x,0,z,c,20)
    return m
def kor():   # a bridge harp: half a large gourd under a skin, a long neck, two rows of strings
    m=M();o=M();R=.235;C=(.62,.35,.11);L(o,'oak',[(0,-R*.92),(R*.5,-R*.80),(R*.86,-R*.50),(R,0),(R*.97,.004)],(0,0,0),C,36);L(o,'paper',[(R*1.005,-.045),(R*1.008,.003),(R*.96,.012),(0,.014)],(0,0,0),(.80,.70,.52),36)
    for i in range(26):t=2*pi*i/26;S(o,'brass',.007,(R*1.006*cos(t),-.022,R*1.006*sin(t)),(.70,.50,.20),1,8)
    NK=(.28,.13,.06);rod(o,'oak',(0,-.03,.30),(0,-.02,-.98),.019,NK,12)
    for s in(-1,1):rod(o,'oak',(s*.085,.032,.10),(s*.085,.030,-.34),.010,NK,8)
    bx(o,'oak',.030,.17,.014,0,.012,.02,NK);n=[11,10]
    for s,k in zip((-1,1),n):
        for i in range(k):y=.045+.125*i/(k-1);zz=-.36-.55*i/(k-1);T(o,'plast',[(0,.0,.285),(s*.013,y,.022),(0,-.004,zz)],.0011,3,(.86,.83,.74))
    for i in range(21):zz=-.35-.57*i/20;ring(o,'cork',.021,.0052,(0,-.022,zz),(.34,.20,.11),12,pi/2)
    S(o,'black',.03,(.13,.0142,.12),(.03,.02,.02),.05,16)
    m.merge(o,(0,.34,.06),0,1,pi/2-.20)
    for s in(-1,1):rod(m,'oak',(s*.17,0,.21),(s*.15,.30,-.02),.014,NK,8);rod(m,'oak',(s*.17,0,.21),(s*.15,.0,-.20),.014,NK,8);rod(m,'oak',(s*.15,.0,-.20),(s*.15,.34,-.17),.014,NK,8)
    rod(m,'oak',(-.17,.08,.155),(.17,.08,.155),.014,NK,8);rod(m,'oak',(-.15,.33,-.17),(.15,.33,-.17),.014,NK,8);return m
def mil():   # millet in the yard: tall stalks with full heads
    m=M();g=np.random.RandomState(6);mound(m,0,0,.80,.10,3) if 0 else bed(m,1.7,.9,.16,(.44,.28,.15),.03)
    for i in range(15):
        x=-.68+.34*(i%5)+.05*g.randn();z=-.28+.28*(i//5)+.03*g.randn();h=1.25+.35*g.rand();a=g.rand()*6;q=(x+.06*cos(a),h,z+.06*sin(a));rod(m,'leafm',(x,.15,z),q,.010,(.30,.42,.12),6)
        for k in range(5):leaf(m,x+(q[0]-x)*k/6,.25+h*.14*k,z+(q[2]-z)*k/6,a+k*2.5,.42,.035,(.16,.32,.06),.5)
        P=[(q[0]+.02*t*cos(a),h+.26*t,q[2]+.02*t*sin(a)) for t in np.linspace(0,1,5)];T(m,'leafm',P,.021,8,(.52,.38,.14))
    return m
def sew():   # strips of cloth on the cutting table: folded lengths, a tape, shears
    m=M();cols=(IN,(.80,.74,.60),(.55,.12,.07),(.07,.28,.24),(.72,.42,.08))
    for i,cc in enumerate(cols):BW(m,'linen',.34,.032,.24,(0,.017+.033*i,0),cc,r=.012);bx(m,'linen',.341,.006,.241,0,.014+.033*i,0,tuple(np.minimum(1,np.array(cc)*1.5+.05)),0)
    for i in range(3):bx(m,'paint',.0155,.0015,.20,.24+.02*i,0,.02*i,(.90,.72,.10),0)
    for s in(-1,1):rod(m,'steel',(.33,.006,.02),(.33+s*.018,.006,-.13),.004,(.6,.6,.62),5);T(m,'black',[(.33-s*(.006+.026*sin(t)),.006,.06-.040*cos(t)) for t in np.linspace(0,2*pi,13)],.004,5,IR)
    return m
_h='mali west africa african niger river town '
S_='Niger river towns'
add12(S_,'Seating',[('dj_sof','Long low seat with striped cushions','sofa couch lounge mattress living room '+_h,lambda:sof(1.98),_cl),('dj_so1','Low seat with striped cushions','armchair lounge living room '+_h,lambda:sof(.98),_cl),('dj_cha','Round chair of iron and bright cord','chair string cord terrace '+_h,cord,_cd),('dj_stl','Stool cut from one block','stool three legs low carved '+_h,stl,_rw)])
add12(S_,'Tables',[('dj_low','Low round table on four legs','coffee tea table '+_h,low,_rw),('dj_din','Plank table with a footrail','dining desk work table '+_h,tab,_rw)])
add12(S_,'Beds',[('dj_bed','Bed of palm ribs with a striped cloth','double bed blanket strip weaving '+_h,lambda:pbed(1.56,3),_1),('dj_be1','Single bed of palm ribs with a striped cloth','single bed child blanket strip weaving '+_h,lambda:pbed(.98,5),_1)])
add12(S_,'Storage',[('dj_cst','Plank chest with iron nails','chest trunk box '+_h,cst,_rw),('dj_wdr','Cupboard of sawn planks','wardrobe closet clothes '+_h,wdr,_rw),('dj_shl','Shelves on palm poles','bookcase shelf rack '+_h,shl,_1),('dj_bsk','Two baskets with pointed lids','basket storage '+_h,bsk,_1)])
add12(S_,'Lamps',[('dj_lmp','Gourd lamp pricked with holes','table lamp calabash light '+_h,lmp,_1)])
add12(S_,'Lamps',[('dj_pnd','Hanging gourd lamp','ceiling lamp calabash pendant light '+_h,pnd,_1)],'c')
add12(S_,'Kitchen',[('dj_can','Water jar on a stand, with a ladle','canari water jar clay cool drinking '+_h,can,_1),('dj_mor','Tall mortar with two pestles','millet pounding grain '+_h,mor,_1),('dj_sto','Round charcoal stove with a pot','cooking stove cooker charcoal '+_h,sto,_1)])
add12(S_,'Dishes',[('dj_cal','Gourd bowls and a dipper','calabash bowl ladle '+_h,cal,_1)])
add12(S_,'Food',[('dj_tea','Tea over charcoal with small glasses','tea pot brazier mint green tea three rounds '+_h,tea,_1)])
add12(S_,'Little things',[('dj_jar','Big clay storage jar','jar pot grain '+_h,jar,_1),('dj_mat','Plaited mat with colored bands','floor mat rug '+_h,lambda:mat_(2.0,1.3),_1),('dj_sew','Folded cloth, tape and shears','tailor sewing fabric '+_h,sew,_1)])
add12(S_,'Wall art',[('dj_cot','Striped cloth sewn from narrow strips','textile hanging blanket indigo weaving '+_h,cot,_1)],'w')
add12(S_,'Music',[('dj_kor','Kora, a harp with twenty-one strings','kora harp strings gourd concert music '+_h,kor,_1)])
add12(S_,'Plants',[('dj_mil','Bed of millet','grain field garden '+_h,mil,_1)])
LAMP.update(dj_lmp=(-.05,1.0),dj_pnd=(.9,1.6))
KIT2+=KIT12[K138:]
import opener;opener.OWN['dj_wdr']=lambda:wdr(1);opener.OWN['dj_cst']=lambda:cst(1)
