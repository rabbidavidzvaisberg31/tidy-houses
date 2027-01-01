"""Furniture and things for an old town house in Havana, lived in today: dark wood and woven cane, marble tops, an iron bed, lamps and a screen of colored glass, a domino table, hand drums and a small guitar with three pairs of strings. Our own designs; nothing is copied from a maker."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit146.py')).read();_a=_v.index('_v=open(');_b=_v.index('K146=len(KIT12)');_c=_v.index('_cy0=cy');_d=_v.index('# ---- printed cotton');_q=_v;exec(_q[_a:_b]);K149=len(KIT12);exec(_q[_c:_d])
WA=(.24,.105,.055);WD=(.14,.06,.035);WL=(.34,.16,.085);WJ=(.28,.125,.065);MA=(.88,.86,.82);BLU,GRE,RED,AMB,CRM=(.05,.13,.62),(.05,.38,.14),(.62,.03,.03),(.95,.48,.05),(.90,.86,.70);CL=(.50,.20,.09);SG=(.72,.55,.27)
LG=(1,.90,.72)
def oval(m,mat,rx,ry,r,c,C,n=32,t=0):   # an upright oval hoop, leaning back by t
    T(m,mat,[(c[0]+rx*cos(a),c[1]+ry*sin(a)*cos(t),c[2]-ry*sin(a)*sin(t)) for a in np.linspace(0,2*pi,n+1)],r,9,C)
def ocane(m,rx,ry,c,t=0,p=.028):   # woven cane inside an oval
    o=M()
    for i in range(-round(rx/p),round(rx/p)+1):
        u=i*p
        if abs(u)<rx*.97:h=ry*sqrt(1-(u/rx)**2);b_(o,'rattan',.0042,2*h,.0026,u,0,0,CA,0)
    for i in range(-round(ry/p),round(ry/p)+1):
        v=i*p
        if abs(v)<ry*.97:w=rx*sqrt(1-(v/ry)**2);b_(o,'rattan',2*w,.0042,.0026,0,v,.0018,CA,0)
    for s in(-1,1):
        for i in range(-18,19):
            d=i*p*1.45;A=1/rx**2+1/ry**2;B=2*s*d/ry**2;K=d*d/ry**2-1;q=B*B-4*A*K   # the line v = s u + d cut by the oval
            if q<=0:continue
            u0,u1=(-B-sqrt(q))/(2*A),(-B+sqrt(q))/(2*A)
            if u1-u0>.02:e=M();b_(e,'rattan',(u1-u0)*sqrt(2),.0042,.0026,0,0,0,CA,0);o.merge(e,((u0+u1)/2,s*(u0+u1)/2+d,.0034*s),0,1,0,s*pi/4)
    m.merge(o,c,0,1,-t)
def curl(m,x,y,z,s=1,k=1,C=WL):   # a small carved scroll pair
    for q in(-1,1):T(m,'oak',[(x+q*k*(.012+.030*a/5)*cos(a*1.0)*s,y+k*(.030*sin(a)+.006*a),z) for a in np.linspace(0,5,12)],.006*k,7,C)
# ---- seats
def cha(arm=0,W=.47):   # a chair with an oval cane back and a round-fronted cane seat
    m=M();D=.45;H=.45;t=.20;zb=-D/2-.045
    for s in(-1,1):
        T(m,'oak',[(s*(W/2-.02),0,D/2-.02),(s*(W/2+.002),.16,D/2+.005),(s*(W/2-.008),.33,D/2-.005),(s*(W/2-.02),H-.02,D/2-.03)],.019,10,WA);S(m,'oak',.021,(s*(W/2-.02),.018,D/2-.018),WA,.8,10)
        T(m,'oak',[(s*(W/2-.045),0,-D/2-.07),(s*(W/2-.045),.22,-D/2-.01),(s*(W/2-.05),H,-D/2+.01),(s*(W/2-.085),.56,-D/2-.012)],.016,10,WA)
    for s in(-1,1):T(m,'oak',[(s*(W/2-.045),H-.012,-D/2+.01),(s*(W/2-.015),H-.012,0),(s*(W/2-.03),H-.012,D/2-.04),(0,H-.012,D/2+.012)],.021,10,WA)
    b_(m,'oak',W-.10,.034,.030,0,H-.012,-D/2+.01,WA,.008);cane(m,W-.11,D-.10,0,H+.004,-.015,0);b_(m,'oak',W-.13,.008,D-.12,0,H-.022,-.015,WD,0) if 0 else None
    oval(m,'oak',.190,.235,.017,(0,.785,zb-.018),WA,36,t);ocane(m,.182,.226,(0,.785,zb-.018),t);S(m,'oak',.030,(0,.785+.232,zb-.070),WL,.7,12,1.5);curl(m,0,1.018,zb-.060,1,.9)
    T(m,'oak',[(-W/2+.085,.56,-D/2-.012),(-.06,.555,-D/2-.010),(.06,.555,-D/2-.010),(W/2-.085,.56,-D/2-.012)],.014,9,WA)
    if arm:
        for s in(-1,1):T(m,'oak',[(s*.175,.745,zb-.010),(s*(W/2+.01),.700,-.10),(s*(W/2+.03),.675,.06),(s*(W/2+.02),.645,.13),(s*(W/2-.005),.60,.11),(s*(W/2-.01),.52,.07),(s*(W/2-.018),H,.06)],.016,10,WA)
    return m
def sett():   # a settee: three oval cane backs in a row, a carved rail, a long cane seat
    m=M();W,D,H=1.62,.56,.44;t=.20;zb=-D/2-.03;cw=(W-.10)/3
    for s in(-1,1):
        T(m,'oak',[(s*(W/2-.03),0,D/2-.02),(s*(W/2),.16,D/2+.005),(s*(W/2-.01),.33,D/2-.005),(s*(W/2-.03),H-.02,D/2-.03)],.022,10,WA)
        T(m,'oak',[(s*(W/2-.04),0,-D/2-.07),(s*(W/2-.04),.22,-D/2-.01),(s*(W/2-.04),H,-D/2+.01),(s*(W/2-.05),.62,-D/2-.022)],.018,10,WA)
        T(m,'oak',[(s*(W/2-.10),.77,zb-.015),(s*(W/2+.005),.70,-.14),(s*(W/2+.02),.67,.10),(s*(W/2+.01),.64,.17),(s*(W/2-.01),.59,.15),(s*(W/2-.02),.51,.10),(s*(W/2-.02),H,.09)],.018,10,WA)
    for x in(-cw/2,cw/2):T(m,'oak',[(x,0,D/2-.02),(x,.18,D/2),(x,H-.02,D/2-.02)],.018,9,WA);T(m,'oak',[(x,0,-D/2-.05),(x,.22,-D/2-.01),(x,H,-D/2+.01)],.016,9,WA)
    for z,h in((D/2-.02,.055),(-D/2+.01,.045)):b_(m,'oak',W-.05,h,.032,0,H-.015,z,WA,.010)
    for s in(-1,1):b_(m,'oak',.034,.045,D-.06,s*(W/2-.03),H-.015,0,WA,.010)
    cane(m,W-.09,D-.06,0,H+.008,0,0);[S(m,'oak',.018,(x,H-.022,D/2-.004),WL,.7,10,1.5) for x in(-cw,0,cw)]
    for k in(-1,0,1):
        x=k*cw;r=(.245 if k==0 else .232);h=(.265 if k==0 else .235);y=.785+(.02 if k==0 else 0);oval(m,'oak',r,h,.018,(x,y,zb-.02),WA,36,t);ocane(m,r-.008,h-.009,(x,y,zb-.02),t);S(m,'oak',.032,(x,y+h-.002,zb-.02-h*sin(t)),WL,.7,12,1.5);curl(m,x,y+h,zb-.02-h*sin(t)+.012,1,1)
    for s in(-1,1):T(m,'oak',[(s*(W/2-.05),.62,-D/2-.022),(s*cw*.9,.575,-D/2-.012),(s*cw*.5,.60,-D/2-.018),(s*cw*.25,.565,-D/2-.012),(0,.558,-D/2-.010)],.014,9,WA)
    return m
def rok():   # a wide rocking chair: tall cane back, flat arms, turned posts on long rockers
    m=M();W=.60;H=.42;D=.48
    for s in(-1,1):
        x=s*(W/2-.02);P=[(x,.045+.13*((z-.02)/.52)**2,z) for z in np.linspace(-.50,.44,13)];T(m,'oak',P,.019,9,WA)
        turn(m,x,D/2-.03,.065,.665,.021,WA);T(m,'oak',[(x,.085,-.26),(x,.25,-.245),(x,H,-.24),(x,.70,-.30),(x*.97,1.08,-.415),(x*.95,1.13,-.435)],.019,10,WA);S(m,'oak',.026,(x*.95,1.15,-.44),WL,1.2,12)
        b_(m,'oak',.075,.024,D+.10,s*(W/2-.005),.677,-.045,WA,.011);rod(m,'oak',(x,.19,-.25),(x,.19,D/2-.03),.011,WA,8);rod(m,'oak',(x,H,-.24),(x,H,D/2-.03),.017,WA,9)
    for z in(D/2-.03,-.24):rod(m,'oak',(-W/2+.02,H,z),(W/2-.02,H,z),.019,WA,10);rod(m,'oak',(-W/2+.02,.24,z),(W/2-.02,.24,z),.011,WA,8)
    cane(m,W-.06,D-.05,0,H+.010,-.015,0)
    for y,r in((.55,.014),(1.10,.022)):rod(m,'oak',(-W/2+.03,y,-.24-(y-H)*.285),(W/2-.03,y,-.24-(y-H)*.285),r,WA,9)
    o=M()
    for s in(-1,1):b_(o,'oak',.030,.55,.020,s*.13,0,0,WA,.005)
    cane(o,.23,.55,0,0,0,1);[(b_(o,'oak',.018,.55,.014,s*.195,0,0,WA,.004)) for s in(-1,1)];m.merge(o,(0,.825,-.357),0,1,-.278)
    for i in range(9):x=-.20+.05*i;b_(m,'oak',.051,.030+.055*(1-(x/.235)**2),.022,x,1.125+.027*(1-(x/.235)**2),-.438,WL,.004)
    return m
# ---- tables
def slab(m,rx,rz,y,t,C=MA,n=48,mat='limest'):   # an oval slab with a soft edge
    V=[];I=[(.94,0),(1,.25),(1,.75),(.975,1)];n_=n
    for k,h in I:V+=[(rx*k*cos(2*pi*i/n),y+t*h,rz*k*sin(2*pi*i/n)) for i in range(n)]
    V+=[(0,y+t,0),(0,y,0)];F=[]
    for j in range(3):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    F+=[(4*n,3*n+(i+1)%n,3*n+i) for i in range(n)]+[(4*n+1,i,(i+1)%n) for i in range(n)];V=np.array(V);m.add(mat,V,np.array(F),V[:,[0,2]]*1.2,np.tile(C,(len(V),1)))
def cen(R=.45,h=.74):   # a round center table: a marble top, a carved apron, a vase-shaped column on three scrolled feet
    m=M();slab(m,R,R,h-.026,.026);L(m,'oak',[(0,h-.085),(R*.86,h-.085),(R*.90,h-.075),(R*.90,h-.035),(R*.94,h-.026),(0,h-.026)],(0,0,0),WA,48);ring(m,'oak',R*.885,.007,(0,h-.082,0),WL,48,0,6)
    L(m,'oak',[(0,.12),(.062,.12),(.070,.16),(.040,.19),(.050,.23),(.082,.33),(.078,.42),(.042,.50),(.050,.53),(.036,.56),(.062,.62),(.12,h-.085),(0,h-.085)],(0,0,0),WA,28)
    for k in range(3):
        a=pi/2+2*pi*k/3;c,s=cos(a),sin(a);T(m,'oak',[(r*c,y,r*s) for r,y in((.03,.22),(.13,.235),(.21,.17),(.27,.075),(.335,.032),(.375,.05),(.365,.085),(.34,.075))],.022,10,WA);S(m,'oak',.022,(.335*c,.022,.335*s),WD,.9,10)
    return m
def con():   # a console against the wall: marble on two scrolled legs, a low shelf, a tall mirror with a carved top
    m=M();W,D,h=1.10,.38,.84;b_(m,'limest',W,.026,D,0,h-.013,0,MA,.007);b_(m,'oak',W-.05,.095,D-.05,0,h-.074,-.012,WA,.005);f_(m,'oak',W-.26,.045,.010,0,h-.074,D/2-.036,WL);b_(m,'oak',W-.02,.060,D-.02,0,.030,-.005,WA,.008);b_(m,'oak',W-.06,.020,D-.06,0,.070,-.005,WD,.004)
    for s in(-1,1):x=s*(W/2-.10);T(m,'oak',[(x,h-.12,D/2-.07),(x,.62,D/2-.035),(x,.48,D/2-.06),(x,.34,.02),(x,.20,.03),(x,.08,D/2-.07)],.027,12,WA);S(m,'oak',.034,(x,h-.14,D/2-.062),WL,1,12);S(m,'oak',.034,(x,.10,D/2-.06),WL,1,12);b_(m,'oak',.05,h-.20,.022,x,.10+(h-.20)/2,-D/2+.03,WA,.004)
    y0,y1=h+.005,2.18;w=.86;z=-D/2+.022;b_(m,'mirror',w-.13,y1-y0-.16,.004,0,(y0+y1)/2+.005,z+.006,(1,1,1),0);b_(m,'oak',w-.06,y1-y0-.06,.016,0,(y0+y1)/2,z-.010,WD,0)
    for s in(-1,1):b_(m,'oak',.075,y1-y0,.040,s*(w/2-.0375),(y0+y1)/2,z,WA,.008);rod(m,'oak',(s*(w/2-.080),y0+.06,z+.016),(s*(w/2-.080),y1-.06,z+.016),.007,BZ,6)
    for y in(y0+.035,y1-.035):b_(m,'oak',w-.14,.070,.036,0,y,z,WA,.006)
    n=12
    for i in range(n):x=-w/2+.02+(w-.04)*(i+.5)/n;q=.17*cos(x/w*pi)**1.5;b_(m,'oak',(w-.04)/n+.001,q+.02,.030,x,y1+q/2+.008,z,WA,0)
    T(m,'oak',[(x,y1+.17*max(cos(x/w*pi),0)**1.5+.022,z) for x in np.linspace(-w/2+.02,w/2-.02,15)],.015,9,WL);S(m,'oak',.045,(0,y1+.105,z+.016),WL,1.1,14,.9);[curl(m,s*.14,y1+.05,z+.020,1,1.3) for s in(-1,1)];return m
def nst(o=0):   # a bedside cupboard with a marble top
    m=M();W,D,h=.44,.38,.70;b_(m,'limest',W,.024,D,0,h-.012,0,MA,.006)
    for s in(-1,1):b_(m,'oak',.022,h-.14,D-.05,s*(W/2-.030),(h-.024+.10)/2,-.004,WA,.002);[turn(m,s*(W/2-.035),t*(D/2-.040),0,.115,.020,WA) for t in(-1,1)];turn(m,s*(W/2-.030),D/2-.026,.11,h-.028,.014,WL)
    b_(m,'oak',W-.06,.018,D-.05,0,.112,-.004,WA,.002);b_(m,'oak',W-.07,h-.14,.010,0,(h+.08)/2,-D/2+.028,WD,0);b_(m,'oak',W-.07,.012,D-.06,0,h-.170,-.004,WA,0)
    drw(m,W-.095,.120,0,h-.096,D/2-.042,.16 if o else 0,WA,.24,n=1);dor(m,W-.095,h-.305,-(W-.095)/2,.126,D/2-.042,-1,o,WA)
    if o:fo=[b_(m,'paper',.18,.028,.13,.02*(-1)**i,.136+.029*i,-.03,[RED,BLU,GRE][i],.002) for i in range(3)]
    return m
def dom():   # a square domino table: a felt-green field, a rail with a hollow for each player's cup, the tiles laid out mid-game
    m=M();W,h=.94,.75;b_(m,'oak',W,.030,W,0,h-.020,0,WA,.010);f_(m,'velvet',W-.20,.003,W-.20,0,h-.004,0,(.05,.20,.13))
    for s in(-1,1):
        b_(m,'oak',W,.014,.10,0,h-.002,s*(W/2-.05),WA,.006);b_(m,'oak',.10,.014,W-.20,s*(W/2-.05),h-.002,0,WA,.006)
        for t in(-1,1):x,z=s*(W/2-.05),t*(W/2-.05);cy(m,'brass',.040,.004,(x,h+.004,z),BZ,28);cy(m,'black',.034,.002,(x,h+.0075,z),(.10,.07,.03),24);turn(m,s*(W/2-.07),t*(W/2-.07),0,h-.035,.030,WA,.11)
        b_(m,'oak',W-.18,.075,.020,0,h-.073,s*(W/2-.07),WA,.003);b_(m,'oak',.020,.075,W-.18,s*(W/2-.07),h-.073,0,WA,.003)
    y=h-.002
    def pips(o,n,u):
        G={0:[],1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8],7:[0,2,3,4,5,6,8],8:[0,1,2,3,5,6,7,8],9:list(range(9))}[n]
        for g in G:x_,z_,e_=u+(g//3-1)*.0060,(g%3-1)*.0060,.0019;V=np.array([(x_-e_,.0088,z_),(x_,.0088,z_+e_),(x_+e_,.0088,z_),(x_,.0088,z_-e_)]);o.add('matte',V,np.array([(0,1,2),(0,2,3)]),V[:,[0,2]],np.tile((.02,.02,.02),(4,1)))
    def tile(x,z,a,p,q,up=0):
        o=M();b_(o,'ceramic',.050,.0085,.025,0,.0043,0,(.90,.87,.78),.002);b_(o,'matte',.0008,.0004,.021,0,.0087,0,(.05,.05,.05),0);pips(o,p,-.0125);pips(o,q,.0125)
        if up:r=M();r.merge(o,(0,0,0),0,1,pi/2);m.merge(r,(x,y+.0125,z),a,1)
        else:m.merge(o,(x,y,z),a,1)
    u=-.20;ch=[(3,7),(7,7),(7,1),(1,9),(9,9),(9,4),(4,0)]
    for p,q in ch:
        if p==q:tile(u+.0135,0,pi/2,p,q);u+=.027
        else:tile(u+.026,0,0,p,q);u+=.052
    tile(u-.013,.039,-pi/2,0,8);tile(u-.013,.091,-pi/2,8,8) if 0 else tile(u-.013,.091,-pi/2,8,5)
    for k in range(4):
        a=k*pi/2;r=np.random.RandomState(k+3)
        for i in range(5):d=(i-2)*.056;X,Z=d*cos(a)+.31*sin(a),-d*sin(a)+.31*cos(a);tile(X,Z,a,int(r.randint(10)),int(r.randint(10)),1)
    for i in range(9):r=np.random.RandomState(40+i);a=r.rand()*3;o=M();b_(o,'ceramic',.050,.0085,.025,0,.0043,0,(.90,.87,.78),.002);m.merge(o,(.17+.055*(i%3)+.01*r.rand(),y,-.17-.05*(i//3)+.01*r.rand()),a*.25,1)
    return m
# ---- beds and cupboards
def bed(W=1.60,L_=2.02):   # a bed of painted iron: a fan of bars and a brass knob on every post
    m=M();I=(1,1,1);zs=(-L_/2-.03,L_/2+.03);P='gloss'
    for s in(-1,1):b_(m,P,.035,.060,L_,s*(W/2+.005),.30,0,I,.006)
    for z,h,b in((zs[0],1.12,.26),(zs[1],.78,.10)):
        for s in(-1,1):x=s*(W/2+.02);cy(m,P,.020,h,(x,0,z),I,16);S(m,'brass',.034,(x,h+.026,z),BZ,1,16);[ring(m,P,.023,.007,(x,y,z),I,18,0,6) for y in(.30,h*.72,h-.02)];cy(m,'black',.026,.03,(x,0,z),SN,14)
        rod(m,P,(-W/2-.02,.34,z),(W/2+.02,.34,z),.013,I,10);y1=h*.74;rod(m,P,(-W/2-.02,y1,z),(W/2+.02,y1,z),.012,I,10);f=lambda x:y1+b*cos(x/(W+.04)*pi)**.8 if abs(x)<W/2+.019 else y1;T(m,P,[(x,f(x),z) for x in np.linspace(-W/2-.019,W/2+.019,25)],.014,10,I)
        n=11 if W>1.2 else 7
        for i in range(n):
            x=-W/2+W*(i+.5)/n;rod(m,P,(x,.34,z),(x,y1,z),.0065,I,7);S(m,'brass',.013,(x,(y1+.34)/2,z),BZ,1,8)
            if f(x)-y1>.05:rod(m,P,(x*.35,y1,z),(x*.96,f(x)-.004,z),.0055,I,7)
        oval(m,P,.10,min(.10,b*.36),.008,(0,y1+b*.52,z+.004),I,22);S(m,'brass',.022,(0,y1+b*.52,z),BZ,1,12)
    BW(m,'linen',W,.20,L_-.03,(0,.43,0),(.94,.93,.89),r=.05,seg=1.1,puff=.008);BW(m,'linen',W+.05,.040,L_*.70,(0,.537,L_*.15-.01),(.93,.92,.88),r=.018,seg=1.2,puff=.004)
    for s in(-1,1):b_(m,'linen',.006,.24,L_*.70,s*(W/2+.027),.42,L_*.15-.01,(.93,.92,.88),0)
    nx,nz=(11,10) if W>1.2 else(7,10)   # a crocheted cover: a net of small stars
    for i in range(nx):
        for j in range(nz):x=-W/2+.03+(W-.06)*(i+.5)/nx;z=-L_*.19+L_*.67*(j+.5)/nz;[b_(m,'knit',.10,.005,.018,x,.5605+.0008*k,z,(1,1,1),0) if k==0 else None for k in(0,)];o=M();b_(o,'knit',.10,.005,.018,0,0,0,(1,1,1),0);m.merge(o,(x,.5610,z),pi/2);o=M();b_(o,'knit',.085,.005,.016,0,0,0,(1,1,1),0);m.merge(o,(x,.5614,z),pi/4);o=M();b_(o,'knit',.085,.005,.016,0,0,0,(1,1,1),0);m.merge(o,(x,.5618,z),-pi/4)
    for s in((-1,1) if W>1.2 else(0,)):o=M();BW(o,'linen',min(W/2-.08,.70) if s else .66,.13,.42,(0,0,0),(.95,.94,.90),r=.055,puff=.03);m.merge(o,(s*W/4,.61,-L_/2+.27),0,1,-.18)
    return m
def war(o=0,W=1.24,h=2.16,D=.58):   # a wardrobe with louvered doors that let the air through
    m=M();b_(m,'oak',W,.10,D,0,.10,0,WA,.008);b_(m,'oak',W+.08,.050,D+.05,0,h-.10,.01,WA,.014);b_(m,'oak',W+.03,.035,D+.02,0,h-.142,.004,WD,.006);H=h-.31;y0=.15
    for s in(-1,1):b_(m,'oak',.026,H,D-.02,s*(W/2-.015),y0+H/2,0,WA,.003);[L(m,'oak',[(0,0),(.030,0),(.042,.03),(.030,.055),(0,.055)],(s*(W/2-.06),0,t*(D/2-.06)),WA,18) for t in(-1,1)]
    b_(m,'oak',W-.04,H,.010,0,y0+H/2,-D/2+.012,WD,0);b_(m,'oak',W-.04,.018,D-.03,0,y0+.008,0,WA,0);b_(m,'oak',W-.04,.018,D-.03,0,y0+H-.006,0,WA,0);w=(W-.064)/2;zf=D/2-.020;hh=H-.030
    for s in(-1,1):
        d=M();c=-s*w/2;e=.058
        for q in(-1,1):b_(d,'oak',e,hh,.024,c+q*(w/2-e/2),hh/2,0,WA,.004);b_(d,'oak',w-2*e+.002,e,.024,c,hh/2+q*(hh/2-e/2),0,WA,.004)
        b_(d,'oak',w-2*e+.002,.07,.024,c,hh*.42,0,WA,.004)
        for a,b in((e,hh*.42-.035),(hh*.42+.035,hh-e)):
            n=int((b-a)/.030)
            for i in range(n):o_=M();b_(o_,'oak',w-2*e+.004,.0055,.032,0,0,0,WL,0);d.merge(o_,(c,a+(b-a)*(i+.5)/n,0),0,1,.72)
            b_(d,'oak',.010,b-a,.006,c,(a+b)/2,.017,WA,0)
        k=-s*(w-.028);S(d,'brass',.012,(k,hh*.50,.028),BZ,1,10);b_(d,'brass',.020,.07,.003,k,hh*.50,.0135,BZ,0);m.merge(d,(s*(W/2-.028-.002),y0+.018,zf),s*1.8 if o else 0)
    n=13
    for i in range(n):x=-W/2+.06+(W-.12)*(i+.5)/n;q=.10*cos(x/W*pi);b_(m,'oak',(W-.12)/n+.001,q+.01,.024,x,h-.075+q/2,D/2-.03,WA,0)
    T(m,'oak',[(x,h-.07+.10*max(0,cos(x/W*pi))+.008,D/2-.03) for x in np.linspace(-W/2+.06,W/2-.06,13)],.013,8,WL);S(m,'oak',.032,(0,h-.03,D/2-.014),WL,1,12,1.3)
    b_(m,'oak',.016,H-.03,D-.06,-.10,y0+H/2,-.01,WA,0)
    if o:
        rod(m,'brass',(-.10,y0+H-.20,-.02),(W/2-.03,y0+H-.20,-.02),.010,BZ,10);b_(m,'oak',W-.06,.016,D-.08,0,y0+H-.13,-.02,IN,0)
        for y in(.52,.88,1.24,1.58):b_(m,'oak',W/2-.13,.014,D-.08,-W/4-.045,y,-.02,IN,0)
        Q=[(.90,.89,.84),(.55,.68,.74),(.86,.72,.45),(.42,.55,.42),(.80,.50,.42)]
        for i,y in enumerate((y0+.017,.527,.887,1.247,1.587)):[BW(m,'linen',.36,.050,.32,(-W/4-.045,y+.026+.052*j,-.01),Q[(i*2+j)%5],r=.018,seg=.8,puff=.004) for j in range(3)]
        for i in range(6):
            x=.00+.095*i;T(m,'brass',[(x,y0+H-.185,-.02),(x,y0+H-.235,-.02)],.003,5,BZ);hj=1.02 if i%2 else 1.20;e=M();BW(e,'linen',.42,hj,.05,(0,-hj/2,0),Q[i%5],r=.022,seg=.8,puff=.005);m.merge(e,(x,y0+H-.24,-.02),pi/2-.15)
    return m
# ---- the kitchen: a masonry bench faced with glazed tiles, wooden doors under it
def tl(m,w,h,x,y,z,ax=0,c=.10,k=0):   # a field of small square tiles; ax 0 lies flat, 1 faces +z
    nx,ny=max(1,round(w/c)),max(1,round(h/c));cw,ch=w/nx,h/ny
    for i in range(nx):
        for j in range(ny):
            u,v=x-w/2+cw*(i+.5),-h/2+ch*(j+.5);q=(i+j)%2;C=(.80,.83,.80) if q else (.10,.24,.42)
            (b_(m,'ceramic',cw-.003,.006,ch-.003,u,y,z+v,C,0),b_(m,'ceramic',cw*.42,.0075,ch*.42,u,y+.0004,z+v,(.10,.24,.42) if q else (.86,.60,.20),0)) if ax==0 else (b_(m,'ceramic',cw-.003,ch-.003,.006,u,y+v,z,C,0),b_(m,'ceramic',cw*.42,ch*.42,.0075,u,y+v,z+.0004,(.10,.24,.42) if q else (.86,.60,.20),0))
def kitu(k,o=0):
    m=M();W,H,D=.90,.90,.60;PW=(.86,.83,.75);zf=D/2-.030
    for s in(-1,1):b_(m,'plast',.055,H-.045,D-.02,s*(W/2-.0275),(H-.045)/2,-.01,PW,.003)
    b_(m,'plast',W-.10,.10,D-.06,0,.05,-.02,PW,0);b_(m,'plast',W-.10,H-.05,.012,0,(H-.05)/2,-D/2+.008,PW,0);w=(W-.118)/2;b_(m,'plast',W-.10,.10,.040,0,H-.095,zf,PW,.002)
    if k==0:b_(m,'plast',W,.040,D,0,H-.027,0,(.55,.53,.49),.002);tl(m,W-.008,D-.008,0,H-.005,0,0)
    else:
        a,b=.26,.18;zb=.04;_sb(m,'limest',a,b,zb,H,.22,(.80,.79,.75))
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2),(a,W/2,-D/2,D/2),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2)):b_(m,'plast',x1-x0,.040,z1-z0,(x0+x1)/2,H-.027,(z0+z1)/2,(.55,.53,.49),0);tl(m,x1-x0-.004,z1-z0-.004,(x0+x1)/2,H-.005,(z0+z1)/2,0,.09)
        z=-D/2+.065
        for s in(-1,1):cy(m,'brass',.019,.045,(s*.085,H-.002,z),BZ,n=16);[rod(m,'brass',(s*.085-.030*cos(q),H+.050,z-.030*sin(q)),(s*.085+.030*cos(q),H+.050,z+.030*sin(q)),.006,BZ,7) for q in(0,pi/2)]
        cy(m,'brass',.024,.03,(0,H-.002,z),BZ,n=18);T(m,'brass',[(0,H+.02,z),(0,H+.20,z),(0,H+.265,z+.05),(0,H+.255,z+.15),(0,H+.205,z+.170)],.0105,9,BZ)
    tl(m,W-.008,.032,0,H-.027,D/2+.002,1,.10)
    for s in(-1,1):dor(m,w,H-.268,s*(W/2-.057),.108,zf+.006,s,o,(1,1,1),mat='gloss',D=(.94,.94,.94))
    if o:
        if k==0:b_(m,'oak',W-.12,.016,D-.10,0,.42,-.02,IN,0);L(m,'black',[(0,0),(.10,0),(.14,.06),(.14,.15),(.135,.15),(.095,.008),(0,.008)],(.20,.108,-.03),SN,28);[cy(m,'enamel',.12-.012*i,.055,(-.20,.108+.056*i,-.03),(.84,.85,.83),26) for i in range(3)];[L(m,'ceramic',[(0,0),(.05,0),(.10,.06),(.096,.061),(.048,.008),(0,.008)],(-.18,.430+.02*i,-.03),(.90,.88,.82),24) for i in range(4)];[L(m,'clear',[(0,0),(.05,0),(.05,.13),(.036,.15),(.036,.165),(0,.165)],(.08+.13*i,.430,-.03),(.84,.92,.90),18) for i in range(3)];[cy(m,'matte',.045,.10,(.08+.13*i,.432,-.03),[(.03,.025,.02),(.82,.78,.66),(.30,.13,.06)][i],18) for i in range(3)]
        else:T(m,'plas',[(0,.66,.04),(0,.48,.04),(.03,.40,-.02),(0,.38,-.14),(0,.38,-.27)],.020,8,(.86,.86,.84));cy(m,'enamel',.12,.24,(-.24,.108,-.05),(.84,.85,.83),n=26);b_(m,'plas',.16,.20,.15,.24,.210,0,(.20,.42,.50),.02)
    return m
def wsh():   # a double wash trough of cast stone on two walls, one half with a ribbed rubbing slope, two taps on a pipe
    m=M();W,D,h=1.30,.62,.86;C=(.70,.68,.62)
    for s in(-1,1):b_(m,'limest',.11,h-.30,D-.08,s*(W/2-.10),(h-.30)/2,-.01,C,.006)
    b_(m,'limest',W,.045,D,0,h-.3225,0,C,.004)
    for s in(-1,1):b_(m,'limest',W,.30,.05,0,h-.15,s*(D/2-.025),C,.010);b_(m,'limest',.05,.30,D-.09,s*(W/2-.025),h-.15,0,C,.010)
    b_(m,'limest',.05,.27,D-.09,0,h-.165,0,C,.008);o=M();b_(o,'limest',W/2-.08,.025,.50,0,0,0,C,0);[rod(o,'limest',(-W/4+.05,.014,z),(W/4-.05,.014,z),.008,C,6) for z in np.linspace(-.22,.22,13)];m.merge(o,(W/4,h-.14,.02),0,1,.42)
    rod(m,'brass',(-W/2+.15,h+.16,-D/2+.03),(W/2-.15,h+.16,-D/2+.03),.011,BZ,9);rod(m,'brass',(W/2-.15,h+.16,-D/2+.03),(W/2-.15,.0,-D/2+.03),.011,BZ,9) if 0 else rod(m,'brass',(W/2-.15,h-.02,-D/2+.03),(W/2-.15,h+.16,-D/2+.03),.011,BZ,9);rod(m,'brass',(-W/2+.15,h-.02,-D/2+.03),(-W/2+.15,h+.16,-D/2+.03),.011,BZ,9)
    for s in(-1,1):x=s*W/4;T(m,'brass',[(x,h+.16,-D/2+.03),(x,h+.165,-D/2+.12),(x,h+.13,-D/2+.155)],.012,9,BZ);cy(m,'brass',.010,.035,(x,h+.17,-D/2+.08),BZ,10);rod(m,'brass',(x-.030,h+.207,-D/2+.08),(x+.030,h+.207,-D/2+.08),.006,BZ,7)
    b_(m,'matte',.085,.030,.050,-W/2+.06,h+.016,D/2-.10,(.86,.78,.52),.008);return m
# ---- lamps
def chd():   # a small chandelier of glass: curved arms, strings of drops, six bulbs
    m=M();cy(m,'brass',.060,.022,(0,-.022,0),BZ,26);rod(m,'brass',(0,-.02,0),(0,-.26,0),.006,BZ,7);G='clear';C=(.92,.97,1);L(m,G,[(0,-.60),(.014,-.595),(.030,-.57),(.075,-.545),(.085,-.515),(.030,-.49),(.022,-.45),(.050,-.40),(.046,-.35),(.018,-.30),(.030,-.27),(0,-.255)],(0,0,0),C,22)
    def drop(x,y,z,l=.045):o=M();L(o,G,[(0,-l),(.008,-l*.72),(.0095,-l*.5),(.003,-.004),(0,0)],(0,0,0),(1,1,1),6);m.merge(o,(x,y,z))
    R=.27
    for k in range(6):
        a=k*pi/3;c,s=cos(a),sin(a);T(m,G,[(r*c,y,r*s) for r,y in((.05,-.50),(.12,-.555),(.20,-.545),(.255,-.49),(R,-.44))],.0085,8,C);L(m,G,[(0,0),(.018,0),(.045,.016),(.043,.019),(.015,.006),(0,.006)],(R*c,-.445,R*s),C,16);cy(m,'white',.010,.050,(R*c,-.438,R*s),(.95,.93,.86),10);S(m,'glow',.013,(R*c,-.367,R*s),LG,1.7,10)
        for j in range(5):b=a+j*.0;t=2*pi*j/5;drop(R*c+.042*cos(t),-.428,R*s+.042*sin(t),.042)
        b=a+pi/3;p,q=np.array((R*c,-.43,R*s)),np.array((R*cos(b),-.43,R*sin(b)))
        for j in range(1,10):t=j/10;v=p+(q-p)*t;S(m,G,.0068,(v[0],v[1]-.075*4*t*(1-t),v[2]),C,1,6)
        for j in range(1,11):t=j/11;S(m,G,.0068,(R*t*c,-.275-.155*t**.7-.045*sin(pi*t),R*t*s),C,1,6)
        drop((R*.5)*(c+cos(b)),-.505,(R*.5)*(s+sin(b)),.050)
    S(m,G,.022,(0,-.625,0),C,1,12);drop(0,-.645,0,.05);return m
def _fan(m,r,z,C,n=7,mat='stain'):pass
def lan():   # a hanging lantern with colored panes: blue, green, red and amber between iron bars
    m=M();cy(m,'black',.050,.016,(0,-.016,0),IR,22);rod(m,'black',(0,-.016,0),(0,-.22,0),.005,IR,6);N=6;y0,y1,y2=-.56,-.34,-.30;r0,r1=.085,.125
    P=lambda k,r,y:(r*cos(k*2*pi/N),y,r*sin(k*2*pi/N))
    for k in range(N):
        a,b,c,d=P(k,r0,y0),P(k+1,r0,y0),P(k+1,r1,y1),P(k,r1,y1);e=tuple((np.array(a)+b)/2*.45+(np.array(c)+d)/2*.55);f=tuple((np.array(a)+d)/2);g=tuple((np.array(b)+c)/2)
        for Q,C in(((a,b,g,f),[BLU,GRE,RED][k%3]),((f,g,c,d),[AMB,CRM][k%2])):V=np.array(Q);F=np.array([(0,1,2),(0,2,3),(0,2,1),(0,3,2)]);m.add('clear',V,F,V[:,:2]*3,np.tile(np.clip(np.array(C)*1.2,0,1),(4,1)))
        for p,q in((a,d),(a,b),(d,c),(f,g)):rod(m,'black',p,q,.005,IR,6)
        t=P(k,.030,-.235);rod(m,'black',d,t,.005,IR,6);T(m,'black',[d,P(k,.150,-.325),P(k,.145,-.300),P(k,.128,-.310)],.004,5,IR)
    L(m,'black',[(.030,-.235),(.118,-.332),(.124,-.342),(0,-.342)][::-1],(0,0,0),IR,6);cy(m,'black',.090,.010,(0,y0-.010,0),IR,6) if 0 else L(m,'black',[(0,y0-.03),(.02,y0-.03),(.088,y0-.004),(.088,y0+.004),(0,y0+.004)],(0,0,0),IR,6);S(m,'black',.014,(0,y0-.04,0),IR,1,8);S(m,'glow',.030,(0,-.45,0),LG,1.4,14);return m
def cei():   # close to the ceiling: a half round of milky glass with a ring of colored beads
    m=M();cy(m,'brass',.150,.018,(0,-.018,0),BZ,40);L(m,'glow',[(0,-.125),(.06,-.117),(.105,-.090),(.132,-.050),(.136,-.018),(0,-.018)],(0,0,0),LG,40);[S(m,'gloss',.010,(.147*cos(a),-.024,.147*sin(a)),[BLU,RED,GRE,AMB][i%4],1,8) for i,a in enumerate(np.arange(24)*pi/12)];S(m,'brass',.012,(0,-.128,0),BZ,1,10);return m
def sco():   # a wall lamp: a fan of colored glass behind a small bulb. origin: wall, middle
    m=M();R=.15;n=7;b_(m,'oak',2*R+.05,.030,.050,0,-.075,.025,WA,.006);C=[BLU,GRE,RED,AMB,RED,GRE,BLU]
    for i in range(n):
        a,b=pi*i/n,pi*(i+1)/n;q=(a+b)/2;V=np.array([(.045*cos(a),.045*sin(a)-.06,.016),(.045*cos(b),.045*sin(b)-.06,.016),(R*cos(b),R*sin(b)-.06,.016),(R*1.10*cos(q),R*1.10*sin(q)-.06,.016),(R*cos(a),R*sin(a)-.06,.016)]);m.add('gloss',V,np.array([(0,1,2),(0,2,3),(0,3,4),(0,2,1),(0,3,2),(0,4,3)]),V[:,:2]*3,np.tile(C[i],(5,1)))
        for p in((a,) if i else(0,)):rod(m,'oak',(.045*cos(a),.045*sin(a)-.06,.018),(R*cos(a),R*sin(a)-.06,.018),.0055,WA,6)
        rod(m,'oak',tuple(V[2]),tuple(V[3]),.006,WA,6);rod(m,'oak',tuple(V[3]),tuple(V[4]),.006,WA,6)
    rod(m,'oak',(-.045,-.06,.018),(-R,-.06,.018),.0055,WA,6);f_(m,'brass',.09,.05,.010,0,-.045,.020,BZ);T(m,'brass',[(0,-.07,.045),(0,-.075,.085),(0,-.05,.10)],.006,8,BZ);cy(m,'brass',.016,.022,(0,-.052,.10),BZ,14);S(m,'glow',.022,(0,-.005,.10),LG,1.35,14);return m
def lmp():   # a table lamp: a blue glass column, a shade with a beaded edge
    m=M();L(m,'brass',[(0,0),(.075,0),(.078,.012),(.040,.026),(0,.026)],(0,0,0),BZ,28);L(m,'gloss',[(0,.024),(.030,.026),(.050,.06),(.048,.11),(.026,.18),(.020,.25),(0,.25)],(0,0,0),(1,1,1),28);cy(m,'brass',.022,.020,(0,.248,0),BZ,20);S(m,'glow',.026,(0,.330,0),LG,1.2,12);cy(m,'brass',.006,.05,(0,.266,0),BZ,8);C=(.92,.88,.78)
    L(m,'linen',[(.155,.270),(.158,.270),(.095,.430),(.092,.430),(.155,.270)],(0,0,0),C,40);[S(m,'gloss',.0065,(.157*cos(a),.262,.157*sin(a)),[BLU,AMB,RED,GRE][i%4],1,6) for i,a in enumerate(np.arange(36)*pi/18)];return m
# ---- colored glass
def scr():   # a folding screen: three wooden frames, a half round of colored glass over louvers and a cane field
    m=M();w,h=.56,1.80
    for k,(x,z,a) in enumerate(((-.505,0,.40),(0,0,-.40),(.505,0,.40))):
        o=M();e=.045
        for s in(-1,1):b_(o,'oak',e,h,.028,s*(w/2-e/2),h/2+.03,0,WA,.005);cy(o,'oak',.020,.035,(s*(w/2-e/2),0,0),WA,12)
        for y in(.06,.66,1.34,h-.01):b_(o,'oak',w-2*e+.002,.050,.026,0,y+.02,0,WA,.005)
        for i in range(18):u=M();b_(u,'oak',w-2*e+.002,.0055,.034,0,0,0,WL,0);o.merge(u,(0,.13+.030*i,0),0,1,.7)
        cane(o,w-2*e,.62,0,1.02,0,1);R=(w-2*e)/2-.004;c=1.398;n=6
        for i in range(n):
            a0,a1=pi*i/n,pi*(i+1)/n;q=(a0+a1)/2;P=lambda r,t:(r*cos(t),c+r*sin(t),0);ry=.34/R
            G=lambda r,t:(r*cos(t),c+r*sin(t)*ry,0)
            for Q,C in(((G(.0,a0),G(.07,a0),G(.07,a1)),AMB),((G(.07,a0),G(R*.70,a0),G(R*.80,q),G(R*.70,a1),G(.07,a1)),[BLU,GRE,RED,BLU,GRE,RED][(i+k)%6]),((G(R*.70,a0),G(R,a0),G(R,q),G(R*.80,q)),CRM),((G(R*.80,q),G(R,q),G(R,a1),G(R*.70,a1)),CRM)):V=np.array(Q);l=len(V);F=[(0,j,j+1) for j in range(1,l-1)];o.add('clear',V,np.array(F+[(x_,z_,y_) for x_,y_,z_ in F]),V[:,:2]*3,np.tile(np.clip(np.array(C)*1.25,0,1),(l,1)))
            if i:rod(o,'oak',G(.06,a0),G(R,a0),.0065,WA,6)
            for p_,q_ in((G(.07,a0),G(.07,a1)),(G(R*.70,a0),G(R*.80,q)),(G(R*.80,q),G(R*.70,a1)),(G(R,a0),G(R,q)),(G(R,q),G(R,a1))):rod(o,'oak',p_,q_,.0065,WA,6)
        m.merge(o,(x,0,z),a)
    return m
# ---- music
def tre():   # a tres: a small guitar with three pairs of strings, on a stand
    m=M();o=M();W=(.62,.34,.13);SB=(.26,.10,.045);n=40
    def R(v):   # half width along the body, 0 foot .. .44 shoulder
        return .150*sqrt(max(0,1-((v-.135)/.135)**2)) if v<.135 else (.150-.040*sin((v-.135)/.125*pi/2)**2 if v<.26 else .110+.012*sin((v-.26)/.09*pi/2) if v<.35 else .122*sqrt(max(0,1-((v-.35)/.09)**2)))
    Q=[(-R(v),v) for v in np.linspace(0,.44,n)]+[(R(v),v) for v in np.linspace(.44,0,n)][1:-1];k=len(Q);V=np.array([(x,y,z) for z in(-.042,.042) for x,y in Q]);F=[]
    for i in range(k):j=(i+1)%k;F+=[(i,k+i,j),(j,k+i,k+j)]
    a=V[np.array(F)];nn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);ct=a.mean(1)-np.array((0,.2,0));F=np.array([f if (q*c)[:2].sum()>0 else f[::-1] for f,q,c in zip(F,nn,ct)]);o.add('gloss',V,F,V[:,:2]*3,np.tile(SB,(len(V),1)))
    for z,C,s in((.0425,W,1),(-.0425,SB,-1)):
        cN=[(0,.20,z)]+[(x,y,z) for x,y in Q];F=np.array([(0,1+i,1+(i+1)%k) for i in range(k)]);P=np.array(cN);a=P[F[0]];F=F if (np.cross(a[1]-a[0],a[2]-a[0])[2]*s>0) else F[:,::-1];o.add('gloss',P,F,P[:,:2]*3,np.tile(C,(len(P),1)))
    T(o,'gloss',[(x,y,.043) for x,y in Q]+[(*Q[0],.043)],.0035,5,(.85,.78,.60));e=M();cy(e,'matte',.042,.002,(0,0,0),(.03,.02,.015),30);o.merge(e,(0,.285,.0425),0,1,pi/2);[ring(o,'gloss',r,.0016,(0,.285,.0445),C,34,1,5) if 0 else T(o,'gloss',[(r*cos(a),.285+r*sin(a),.0440) for a in np.linspace(0,2*pi,33)],.0016,5,C) for r,C in((.046,WD),(.052,(.80,.62,.25)))]
    b_(o,'oak',.044,.47,.020,0,.44+.20,.040,SB,.006);b_(o,'oak',.046,.53,.006,0,.35+.245,.0535,(.05,.03,.02),.001);[b_(o,'steel',.044,.0016,.0024,0,.878-.58*(1-2**(-i/12)),.0570,(.8,.8,.8),0) for i in range(1,15)]
    e=M();b_(e,'oak',.066,.135,.016,0,.0675,0,SB,.006);o.merge(e,(0,.868,.040),0,1,-.16);b_(o,'oak',.100,.014,.010,0,.095,.048,(.05,.03,.02),.002);b_(o,'paint',.046,.006,.007,0,.875,.057,(.9,.88,.8),.001)
    for s in(-1,1):
        for i in range(3):S(o,'paint',.008,(s*.042,.905+.030*i,.034),(.90,.87,.78),1,8);rod(o,'steel',(s*.030,.905+.030*i,.034),(s*.040,.905+.030*i,.034),.0024,(.8,.8,.8),5)
    for p in(-1,0,1):
        for d in(-.0022,.0022):rod(o,'steel',(p*.0155+d,.098,.0545),(p*.0155+d,.876,.0605),.0006,(.82,.76,.60),4)
    m.merge(o,(0,.13,-.02),0,1,-.20)
    for s in(-1,1):T(m,'black',[(s*.03,.30,-.12),(s*.10,.12,-.02),(s*.14,.012,.10)],.008,7,IR);T(m,'black',[(s*.10,.12,-.02),(s*.10,.122,.05),(s*.10,.15,.065)],.007,7,IR)
    T(m,'black',[(0,.32,-.13),(0,.16,-.19),(0,.012,-.24)],.008,7,IR);rod(m,'black',(-.10,.12,-.02),(.10,.12,-.02),.007,IR,7);rod(m,'black',(-.05,.32,-.125),(.05,.32,-.125),.008,IR,7);return m
def drum(m,x,z,R,h,C,y0=0,bell=.80,foot=.72,lug=6):   # a barrel drum of staves with a skin, a steel hoop and tuning rods
    k=[(foot*R,0),(R*.90,h*.25),(R*1.10,h*.60),(R*1.02,h*.90),(R,h)];n=16;L(m,'gloss',[(0,.004)]+[(r,y) for r,y in k]+[(0,h)],(x,y0,z),C,32)
    for i in range(n):a=2*pi*i/n;T(m,'gloss',[(x+r*1.001*cos(a),y0+y,z+r*1.001*sin(a)) for r,y in k],.0012,4,tuple(np.array(C)*.45),k=3)
    for (r,y) in((R*.92,h*.30),(R*1.085,h*.72)):ring(m,'steel',r+.002,.005,(x,y0+y,z),(.75,.76,.78),40,0,6)
    L(m,'paper',[(R*1.02,h-.012),(R*1.015,h+.004),(R*.9,h+.009),(0,h+.010)],(x,y0,z),(.86,.78,.60),36);ring(m,'steel',R*1.045,.006,(x,y0+h-.008,z),(.80,.81,.83),44,0,7)
    for i in range(lug):a=2*pi*(i+.5)/lug;c,s=cos(a),sin(a);rod(m,'steel',(x+R*1.06*c,y0+h-.006,z+R*1.06*s),(x+R*1.14*c,y0+h*.70,z+R*1.14*s),.0042,(.8,.81,.83),6);S(m,'steel',.010,(x+R*1.13*c,y0+h*.70,z+R*1.13*s),(.75,.76,.78),1,7)
def cng():   # two tall barrel drums of different width, side by side on a low stand
    m=M();drum(m,-.19,0,.142,.76,(.42,.045,.035));drum(m,.19,.03,.158,.76,(.42,.045,.035));return m
def bon():   # a pair of small drums joined by a block, lying ready on a cloth ring
    m=M();drum(m,-.105,0,.090,.165,(.50,.24,.08),.012,lug=4);drum(m,.120,0,.112,.165,(.50,.24,.08),.012,lug=4);b_(m,'oak',.075,.045,.075,0,.105,0,WD,.008);[ring(m,'wool',r,.013,(x,.012,0),(.35,.08,.07),30,0,7) for x,r in((-.105,.070),(.120,.086))];return m
def prc():   # two gourd rattles, a pair of hard wooden sticks and a ribbed gourd with its scraper, on a tray
    m=M();b_(m,'oak',.46,.012,.30,0,.006,0,WL,.004);[b_(m,'oak',.46,.026,.010,0,.020,s*.145,WA,.003) for s in(-1,1)];[b_(m,'oak',.010,.026,.28,s*.225,.020,0,WA,.003) for s in(-1,1)]
    for i,(x,z,a) in enumerate(((-.155,-.04,.18),(-.060,-.05,-.12))):
        o=M();S(o,'gloss',.042,(0,0,0),[(.60,.09,.05),(.10,.30,.16)][i],1.22,22);ring(o,'gloss',.0425,.0022,(0,0,0),(.90,.70,.20),30,0,5);ring(o,'gloss',.0395,.0022,(0,.018,0),(.88,.84,.72),30,0,5);rod(o,'oak',(0,-.048,0),(0,-.170,0),.0095,WL,10);S(o,'oak',.013,(0,-.172,0),WA,1,10);e=M();e.merge(o,(0,0,0),0,1,-pi/2+.06);m.merge(e,(x,.056,z),a+pi if 0 else a)
    for x,z,a in((.045,.085,.1),(.040,.118,-.06)):o=M();rod(o,'oak',(-.10,0,0),(.10,0,0),.0125,(.30,.10,.05),12);[S(o,'oak',.0125,(s*.10,0,0),(.30,.10,.05),1,10) for s in(-1,1)];m.merge(o,(x,.0255,z),a)
    o=M();L(o,'matte',[(0,-.15),(.014,-.148),(.026,-.12),(.036,-.05),(.040,.02),(.033,.08),(.016,.115),(.012,.145),(0,.150)],(0,0,0),(.66,.42,.16),24);[ring(o,'matte',.0385+.002*sin(y*20),.0022,(0,y,0),(.38,.20,.07),24,0,4) for y in np.arange(-.075,.062,.0092)];e=M();e.merge(o,(0,0,0),0,1,0,pi/2-.02);m.merge(e,(.10,.054,-.055),.12);rod(m,'steel',(.01,.018,.022),(.20,.018,.032),.003,(.8,.8,.8),6);return m
# ---- food and small things
def caf():   # a stovetop coffee pot, four small cups on saucers and a sugar bowl, on a round tray
    m=M();L(m,'alu',[(0,0),(.155,0),(.175,.012),(.171,.014),(.152,.005),(0,.005)],(0,0,0),(.80,.81,.82),48);o=M();A=(.82,.83,.84)
    L(o,'alu',[(0,0),(.048,0),(.050,.006),(.044,.060),(.040,.066),(.046,.070),(.046,.078),(.036,.084),(.052,.160),(.053,.166),(0,.166)],(0,0,0),A,8);L(o,'alu',[(.053,.166),(.045,.178),(0,.186)],(0,0,0),A,8);S(o,'black',.010,(0,.194,0),SN,1,10);T(o,'black',[(-.045,.155,0),(-.085,.158,0),(-.090,.130,0),(-.082,.085,0)],.0075,8,SN);T(o,'alu',[(.040,.135,0),(.060,.155,0),(.070,.168,0)],.010,8,A);m.merge(o,(-.04,.005,-.05),.5)
    for i,(x,z) in enumerate(((.075,-.065),(.100,.020),(.035,.085),(-.055,.090))):L(m,'ceramic',[(0,0),(.022,0),(.040,.007),(.039,.009),(.020,.003),(0,.003)],(x,.005,z),(.92,.91,.87),28);L(m,'ceramic',[(0,0),(.013,0),(.022,.014),(.025,.036),(.0235,.036),(.020,.014),(.012,.003),(0,.003)],(x,.009,z),(.92,.91,.87),24);L(m,'gloss',[(.0228,.031),(.016,.0315),(0,.0315)],(x,.009,z),(.10,.035,.012),20);ring(m,'ceramic',.0385,.0012,(x,.0135,z),(.08,.20,.45),28,0,4);o=M();T(o,'ceramic',[(.022,.028,0),(.035,.030,0),(.036,.018,0),(.022,.012,0)],.0025,6,(.92,.91,.87));m.merge(o,(x,.009,z),i*1.1)
    L(m,'ceramic',[(0,0),(.022,0),(.036,.022),(.034,.046),(.032,.046),(.033,.022),(.020,.004),(0,.004)],(-.115,.005,.030),(.92,.91,.87),26);L(m,'white',[(.032,.038),(.018,.044),(0,.046)],(-.115,.005,.030),(.82,.68,.45),20);return m
def foo():   # black beans with rice, fried ripe plantain, a wedge of lime
    m=M();r=np.random.RandomState(5);L(m,'ceramic',[(0,0),(.08,0),(.135,.016),(.133,.019),(.078,.005),(0,.005)],(0,0,0),(.91,.89,.83),44);ring(m,'ceramic',.1335,.0018,(0,.018,0),(.08,.20,.45),44,0,5)
    for i in range(330):a=r.rand()*2*pi;q=.050*sqrt(r.rand());y=.010+.038*(1-(q/.052)**2);o=M();b_(o,'matte',.0085,.0032,.0032,0,0,0,(.90,.87,.78),0);m.merge(o,(-.040+q*cos(a),y,-.020+q*sin(a)),r.rand()*3,1,r.rand()*.6)
    L(m,'white',[(.050,.008),(.036,.030),(.018,.043),(0,.047)],(-.040,0,-.020),(.88,.84,.74),26);L(m,'ceramic',[(0,0),(.028,0),(.046,.030),(.044,.031),(.026,.005),(0,.005)],(.052,.008,-.045),(.55,.22,.10),30);L(m,'gloss',[(.042,.026),(.02,.029),(0,.030)],(.052,.008,-.045),(.045,.022,.020),24);[S(m,'gloss',.0055,(.052+.036*sqrt(a)*cos(i*2.4),.0385,-.045+.036*sqrt(a)*sin(i*2.4)),(.035,.016,.018),.72,7,1.4) for i,a in enumerate(np.arange(34)/34)]
    for i in range(7):o=M();S(o,'gloss',.021,(0,0,0),(.66,.33,.05),.34,14,1.6);S(o,'gloss',.019,(0,.0016,0),(.80,.48,.09),.34,14,1.55);m.merge(o,(-.025+.030*(i%4)+.012*(i//4),.016+.010*(i//4)+.003*(i%2),.060-.016*(i//4)),.9+.25*(i%3),1,.18)
    o=M();S(o,'gloss',.016,(0,0,0),(.25,.50,.07),1,14);m.merge(o,(.092,.022,.018));return m
def jug():   # a glass pitcher of mango juice with ice and two glasses
    m=M();C=(.90,.95,.95);L(m,'clear',[(0,0),(.052,0),(.066,.04),(.068,.11),(.050,.17),(.054,.215),(.051,.215),(.047,.17),(.065,.11),(.063,.04),(.050,.006),(0,.006)],(0,0,0),C,34);L(m,'gloss',[(0,.008),(.050,.008),(.062,.04),(.064,.11),(.054,.148),(0,.150)],(0,0,0),(.92,.46,.04),30);T(m,'clear',[(-.050,.195,0),(-.105,.190,0),(-.112,.120,0),(-.066,.075,0)],.0075,8,C)
    for i in range(4):o=M();b_(o,'clear',.022,.022,.022,0,0,0,(.95,.98,1),.003);m.merge(o,(.026*cos(i*1.7),.152,.026*sin(i*1.7)),i*.8,1,.3)
    for x,z in((.12,.05),(.10,-.07)):L(m,'clear',[(0,0),(.028,0),(.034,.11),(.032,.11),(.026,.006),(0,.006)],(x,0,z),C,24);L(m,'gloss',[(0,.008),(.0265,.008),(.031,.085),(0,.085)],(x,0,z),(.92,.46,.04),22);rod(m,'paint',(x-.01,.02,z),(x+.032,.155,z+.01),.0028,RED,6)
    return m
def jar():   # a big-bellied clay jar that once kept rain water
    m=M();n=52;L(m,'matte',[(0,0),(.13,0),(.15,.015),(.27,.16),(.335,.33),(.345,.44),(.300,.58),(.215,.67),(.190,.70),(.205,.72),(.235,.74),(.235,.765),(.200,.768),(.185,.735),(.170,.70),(.19,.66),(.27,.56),(0,.54)],(0,0,0),CL,n);[ring(m,'matte',r,.008,(0,y,0),tuple(np.array(CL)*.85),n,0,6) for r,y in((.343,.47),(.322,.53))];return m
def hat():   # a straw hat with a wide brim and a dark ribbon
    m=M();L(m,'rattan',[(.086,.012),(.125,.006),(.165,.010),(.187,.018),(.187,.021),(.165,.014),(.125,.010),(.094,.016),(.087,.050),(.080,.095),(.066,.116),(.035,.122),(0,.118)],(0,0,0),SG,48);[ring(m,'rattan',r,.0016,(0,y,0),tuple(np.array(SG)*.82),44,0,4) for r,y in((.135,.0125),(.150,.0135),(.165,.0155),(.178,.0185),(.0835,.085),(.066,.117),(.045,.121),(.025,.121))];L(m,'linen',[(.0925,.014),(.0935,.016),(.0885,.044),(.0875,.044)],(0,0,0),(.05,.04,.045),44);b_(m,'linen',.012,.026,.030,.093,.028,0,(.05,.04,.045),.003);return m
def bas():   # a leather glove, a ball and a wooden bat
    m=M();LE=(.40,.17,.065);o=M();BW(o,'leather',.16,.035,.15,(0,.022,0),LE,r=.016,puff=.012)
    for i in range(4):T(o,'leather',[(-.060+.040*i,.026,-.060),(-.072+.046*i,.034,-.120),(-.078+.050*i,.052,-.170),(-.074+.048*i,.072,-.200)],.021,10,LE)
    T(o,'leather',[(.070,.026,.040),(.115,.034,-.010),(.130,.052,-.070),(.120,.074,-.115)],.023,10,LE);b_(o,'leather',.055,.006,.11,.100,.058,-.125,tuple(np.array(LE)*.8),.002);[T(o,'leather',[(-.070+.045*i,.050,-.120),(-.045+.045*i,.054,-.125)],.0035,5,(.65,.45,.25)) for i in range(4)];m.merge(o,(-.06,0,.02),.2)
    c=(-.045,.078,-.030);S(m,'matte',.0365,c,(.90,.88,.82),1,22)
    for s in(-1,1):T(m,'matte',[(c[0]+.0368*cos(a)*.93*1,c[1]+.0368*(sin(a)*.72+s*.0),c[2]+s*.0368*(.38+.32*abs(cos(a))) if 0 else c[2]+.0368*sin(a)*.62*s) for a in np.linspace(0,pi,10)],.0011,4,(.62,.05,.04))
    o=M();L(o,'oak',[(0,0),(.016,.002),(.018,.010),(.012,.022),(.0125,.20),(.022,.42),(.032,.62),(.033,.76),(.026,.800),(0,.806)],(0,0,0),(.62,.42,.22),22);e=M();e.merge(o,(0,0,0),0,1,0,-pi/2);m.merge(e,(-.36,.034,.155),.06);return m
def til():   # nine flowered floor tiles set in a frame, hung like a picture. origin: wall, middle
    m=M();c=.20;n=3;W=c*n;r=np.random.RandomState(1);b_(m,'plast',W+.01,W+.01,.016,0,0,.010,(.55,.53,.49),0)
    for s in(-1,1):b_(m,'oak',.034,W+.07,.030,s*(W/2+.018),0,.015,WA,.005);b_(m,'oak',W+.004,.034,.030,0,s*(W/2+.018),.015,WA,.005)
    def flat(P,z,C):V=np.array([(x,y,z) for x,y in P]);l=len(V);q=V.mean(0);V=np.vstack([V,q]);F=np.array([(l,i,(i+1)%l) for i in range(l)]);a=V[F[0]];F=F if np.cross(a[1]-a[0],a[2]-a[0])[2]>0 else F[:,::-1];m.add('matte',V,F,V[:,:2]*4,np.tile(C,(l+1,1)))
    A,B,Cc,D=(.78,.72,.58),(.36,.09,.06),(.16,.28,.26),(.74,.47,.16)
    for i in range(n):
        for j in range(n):
            x,y=(i-1)*c,(j-1)*c;h=c/2-.0015;flat([(x-h,y-h),(x+h,y-h),(x+h,y+h),(x-h,y+h)],.0195,A)
            for k in range(4):
                a=k*pi/2+pi/4;q=[(x+h*sqrt(2)*cos(a)*1.0+.052*cos(t),y+h*sqrt(2)*sin(a)+.052*sin(t)) for t in np.linspace(a+pi*.75,a+pi*1.25,7)];flat([(x+h*sqrt(2)*cos(a),y+h*sqrt(2)*sin(a))]+q,.0202,B);b=k*pi/2
                flat([(x+r_*cos(b+d),y+r_*sin(b+d)) for r_,d in((.018,0),(.045,-.34),(.066,-.20),(.082,0),(.066,.20),(.045,.34))],.0204,Cc);flat([(x+r_*cos(a+d),y+r_*sin(a+d)) for r_,d in((.014,0),(.034,-.30),(.056,0),(.034,.30))],.0207,D)
            flat([(x+.017*cos(t),y+.017*sin(t)) for t in np.arange(10)*pi/5],.0210,B)
    return m
S_='Old Havana';_h='havana cuba cuban caribbean colonial patio house 1860';_w=['#ffffff','#d8b890','#a87a52','#6f4c34','#5a4a42'];_p=['#2f5f63','#efe6d0','#7fa3b5','#5e7a4c','#a8402c','#ffffff'];_i=['#f4f0e6','#2b2b2b','#5f8d8a','#8fae9a'];_1=['#ffffff']
add12(S_,'Seating',[('cu_cha','Chair with an oval cane back','dining desk side woven '+_h,cha,_w),('cu_arm','Armchair with an oval cane back','reading desk woven '+_h,lambda:cha(1,.54),_w),('cu_set','Cane settee with three oval backs','couch sofa bench salon woven '+_h,sett,_w),('cu_rok','Wide cane rocking chair','rocker porch patio woven '+_h,rok,_w)])
add12(S_,'Tables',[('cu_cen','Round center table with a marble top','parlor salon coffee tea '+_h,cen,_w),('cu_con','Marble console with a tall mirror','hall entry salon '+_h,con,_w),('cu_nst','Bedside cupboard with a marble top','nightstand drawer door '+_h,nst,_w),('cu_dom','Domino table with a game laid out','card games tiles double nine '+_h,dom,_w)])
add12(S_,'Beds',[('cu_bed','Painted iron bed with brass knobs','double metal bedroom crochet '+_h,bed,_i),('cu_sgl','Single painted iron bed','twin child guest metal '+_h,lambda:bed(.96),_i)])
add12(S_,'Storage',[('cu_war','Wardrobe with louvered doors','closet armoire clothes '+_h,war,_w),('cu_scr','Folding screen with colored glass','room divider stained glass louvers cane '+_h,scr,_w)])
add12(S_,'Kitchen',[('cu_kit','Tiled kitchen bench with two doors','counter cabinet base tiles '+_h,lambda:kitu(0),_p),('cu_snk','Tiled sink bench with brass taps','kitchen sink cabinet '+_h,lambda:kitu(1),_p),('cu_wsh','Double stone wash trough','laundry sink scrub '+_h,wsh,['#ffffff','#d8cdb8'])])
add12(S_,'Lamps',[('cu_chd','Small glass chandelier with drops','crystal salon dining '+_h,chd,_1),('cu_lan','Hanging lantern with colored panes','stained glass gallery patio hall '+_h,lan,_1),('cu_cei','Milky ceiling lamp with colored beads','flush bathroom hall '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('cu_sco','Wall lamp with a fan of colored glass','sconce stained glass '+_h,sco,_1)],'w')
add12(S_,'Lamps',[('cu_lmp','Glass table lamp with a beaded shade','bedside desk '+_h,lmp,['#2f63a8','#a83228','#2f8a5a','#d3973c'])])
add12(S_,'Music',[('cu_tre','Tres, a small guitar with three pairs of strings','son cubano music string '+_h,tre,_1),('cu_cng','Pair of congas','hand drums percussion barrel '+_h,cng,_1),('cu_bon','Bongos','hand drums percussion '+_h,bon,_1),('cu_prc','Maracas, claves and a guiro','rattle sticks gourd scraper percussion '+_h,prc,_1)])
add12(S_,'Food',[('cu_caf','Stovetop coffee pot with four small cups','espresso tray sugar '+_h,caf,_1),('cu_foo','Black beans, rice and fried plantain','dinner plate lime '+_h,foo,_1),('cu_jug','Pitcher of mango juice','cold drink glasses ice '+_h,jug,_1)])
add12(S_,'Little things',[('cu_jar','Big-bellied clay jar','rain water pot patio garden '+_h,jar,_1),('cu_hat','Straw hat with a dark ribbon','sun summer '+_h,hat,_1),('cu_bas','Baseball glove, ball and bat','sport '+_h,bas,_1)])
add12(S_,'Wall art',[('cu_til','Framed panel of flowered floor tiles','cement tile pattern '+_h,til,_1)],'w')
LAMP.update(cu_chd=(-.42,1.5),cu_lan=(-.45,1.0),cu_cei=(-.10,1.2),cu_sco=(.5,.7),cu_lmp=(.6,.7))
KIT2+=KIT12[K149:]
import opener
for _i,_f in dict(cu_nst=nst,cu_war=war,cu_kit=lambda o:kitu(0,o),cu_snk=lambda o:kitu(1,o)).items():opener.OWN[_i]=lambda _f=_f:_f(1)
