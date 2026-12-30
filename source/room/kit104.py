"""For the apartment tower of 1928: a stepped marble hearth, a chandelier like an upside-down tower, the lobby's desk and wall of brass mailboxes, a telescope for the terrace, shade for the roof. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,sqrt
K104=len(KIT12);_k='1920s 1928 penthouse apartment tower city '
BR=(.86,.66,.34);BZ=(.52,.38,.22);BK=(.08,.08,.09);IV=(.95,.92,.84);WA=(.44,.26,.15);EB=(.12,.09,.08);GM=(.30,.42,.36);W1=(1,1,1);MB=(.94,.93,.90);NO=(.62,.62,.64)
_T0=T;_S0=S
def S(m,mat,r,c,C=W1,n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=W1,n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=W1,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)
def fan(m,mat,r0,r1,n,x,y,z,C,w=.010,t=.008,a0=0,a1=pi):   # blades spread like a hand fan, standing up
    for i in range(n):a=a0+(a1-a0)*(i+.5)/n;l=r1-r0;u=M();pbx(u,mat,w,l,t,(0,r0+l/2,0),C);m.merge(u,(x,y,z),rz=a-pi/2)
def phfir():   # the hearth: three steps of pale marble round a black opening, a bronze fan over it, a brass screen, logs that burn
    m=M();D=.42;H=1.30
    for w,h,d in((1.86,H-.18,.30),(1.62,H-.09,.36),(1.38,H,.42)):
        for s in(-1,1):ob(m,(w-.86)/2,.80,d,s*(.86+w)/4,.06,-D/2+d/2,MB,'marbt',.006)
        ob(m,w,h-.86,d,0,.86,-D/2+d/2,MB,'marbt',.006)
    ob(m,1.98,.05,.36,0,H-.18,-D/2+.18,MB,'marbt',.008);ob(m,1.48,.045,.46,0,H,-D/2+.23,MB,'marbt',.010);ob(m,2.0,.06,.78,0,0,.18,NO,'nero',.008)
    X(m,'black',.86,.80,.02,(0,.46,-D/2+.03),(.10,.09,.09));[X(m,'black',.02,.80,.36,(s*.42,.46,-.02),(.10,.09,.09)) for s in(-1,1)];X(m,'black',.86,.02,.36,(0,.85,-.02),(.10,.09,.09))
    for s in(-1,1):X(m,'brass',.022,.82,.016,(s*.425,.47,D/2+.004),BR,r=.003)
    X(m,'brass',.872,.022,.016,(0,.87,D/2+.004),BR,r=.003);fan(m,'brass',.05,.30,11,0,.915,D/2+.006,BZ,.016,.012);T(m,'brass',[(.31*cos(a),.915+.31*sin(a),D/2+.008) for a in np.linspace(0,pi,19)],.007,BR);S(m,'brass',.045,(0,.925,D/2+.002),BR,12)
    for x in(-.24,.24):ob(m,.028,.03,.30,x,.13,-.04,BK,'black');L(m,'brass',[(0,0),(.032,0),(.032,.02),(.014,.03),(.014,.17),(.028,.19),(.028,.24),(0,.27)],(x,.06,.13),BR,n=12)
    for i,(y,z,r,l,e) in enumerate(((.205,.03,.050,.56,.04),(.205,-.10,.050,.52,-.03),(.292,-.03,.044,.46,-.06))):o=M();cy(o,'bark',r,l,(0,-l/2,0),(.50,.38,.28),n=11);[cy(o,'paper',r*.86,.004,(0,s*l/2-.002,0),(.84,.66,.44),n=11) for s in(-1,1)];m.merge(o,(e*.5,y,z),rz=pi/2+e)
    g=rnd(4);[S(m,'glow',g.uniform(.02,.034),(g.uniform(-.22,.22),g.uniform(.17,.29),g.uniform(-.14,.08)),(1.0,.42,.12),7) for _ in range(18)]
    return m
def phcha(R=.42):   # rings of glass rods, each smaller and lower than the last, in bronze hoops: a tower hanging from the ceiling
    m=M();H=1.15;L(m,'brass',[(0,H),(.11,H),(.11,H-.02),(.075,H-.045),(.04,H-.06),(0,H-.06)][::-1],(0,0,0),BZ,n=24);T(m,'brass',[(0,.52,0),(0,H-.05,0)],.011,BZ,8)
    y=.58
    for k,(r,h) in enumerate(((R,.17),(R*.74,.17),(R*.48,.18),(R*.24,.20))):
        n=max(10,round(2*pi*r/.034))
        for yy in(y,y-h):T(m,'brass',[(r*cos(a),yy,r*sin(a)) for a in np.linspace(0,2*pi,37)],.008,BR,5)
        for i in range(n):a=2*pi*i/n;cy(m,'shade',.0125,h+.018,(r*cos(a),y-h-.009,r*sin(a)),(1.0,.93,.80),n=6)
        if k<3:
            for i in range(4):a=pi/4+pi/2*i;T(m,'brass',[(.02*cos(a),y,.02*sin(a)),(r*cos(a),y,r*sin(a))],.006,BZ,5)
        cy(m,'glow',max(r*.55,.05),.012,(0,y-h*.5,0),(1.0,.86,.62),n=20);y-=h*.78
    S(m,'brass',.030,(0,y+.005,0),BR,12);return m
def phbox():   # sixty small brass doors with numbers, a slot for letters going out, a stepped crown of marble
    m=M();W,H,D=1.56,1.26,.14;y0=0;ob(m,W+.20,H+.10,D-.02,0,-.05,-.01,NO,'nero',.006);ob(m,W+.06,H,D,0,0,0,BZ,'brass',.004)
    for w,y,h in((W+.28,H+.05,.07),(W-.10,H+.12,.07),(W-.60,H+.19,.06)):ob(m,w,h,D+.02,0,y,.01,MB,'marbt',.006)
    nx,ny=10,6;w=W/nx;h=(H-.18)/ny
    for i in range(nx):
        for j in range(ny):
            x=-W/2+w*(i+.5);y=.05+h*(j+.5);X(m,'brass',w-.012,h-.012,.012,(x,y,D/2+.006),(.90,.70,.38),r=.003);pbx(m,'clear',w*.52,h*.24,.004,(x,y+h*.20,D/2+.014),(.35,.33,.30));cy(m,'brass',.010,.012,(x,y-h*.20,D/2+.010),BR,n=8);pbx(m,'black',w*.24,.012,.003,(x,y-h*.02,D/2+.013),BK)
    X(m,'brass',W-.02,.09,.012,(0,H-.065,D/2+.006),(.90,.70,.38),r=.003);X(m,'black',.34,.018,.010,(0,H-.060,D/2+.011),BK);fan(m,'brass',.03,.10,7,0,H+.05,D/2+.03,BR,.010,.010)
    m.shift(0,0,0) if 0 else None;return m
def phdes():   # the front desk of a lobby: curved ends in dark wood, bands of brass, a marble top, a ledge for the visitor
    m=M();W,D=2.05,.72;P=[]
    r=.34;P=[(-W/2,-D/2)]+[(-W/2+r-r*cos(a),D/2-r+r*sin(a)) for a in np.linspace(0,pi/2,9)]+[(W/2-r+r*sin(a),D/2-r+r*cos(a)) for a in np.linspace(0,pi/2,9)]+[(W/2,-D/2)]
    def out(y,h,o,mat,C,rr=.003):slab(m,mat,np.array([(x*(1+2*o/W),z+(o if z>0 else 0)) for x,z in P])[::-1],y,h,C,rr)
    out(0,.12,-.03,'black',EB);out(.12,.90,0,'burl',W1)
    for y in(.20,.52,.84):out(y,.022,.006,'brass',BR)
    out(1.02,.035,.03,'nero',NO,.006);ob(m,W-.16,.10,.20,0,1.055,.24,WA,'burl',.006);ob(m,W-.08,.03,.28,0,1.155,.24,NO,'nero',.006)
    fan(m,'brass',.05,.24,9,0,.545,D/2+.010,BR,.014,.012);S(m,'brass',.03,(0,.55,D/2+.006),BR,10)
    ob(m,W-.30,.03,.40,0,.72,-D/2+.22,WA,'oak',.004)
    # on it: a bell, a visitors' book, a lamp with a green shade
    L(m,'brass',[(0,0),(.045,0),(.045,.010),(.040,.014),(.034,.034),(.016,.046),(0,.048)],(.52,1.057,-.10),BR,n=18);S(m,'brass',.007,(.52,1.110,-.10),BR,8)
    for s in(-1,1):o=M();pbx(o,'paper',.20,.012,.27,(s*.10,.006,0),(.95,.93,.86));m.merge(o,(-.02,1.057,-.12))
    ob(m,.42,.008,.285,-.02,1.055,-.12,(.42,.12,.12),'leather',.002);T(m,'black',[(.02,1.072,-.05),(.13,1.080,-.16)],.004,BK)
    L(m,'brass',[(0,0),(.075,0),(.075,.014),(.022,.026),(.012,.06),(.012,.30),(0,.30)],(-.62,1.057,-.08),BR,n=18);o=M();Q=[(.062*cos(a),.062*sin(a)) for a in np.linspace(0,pi,13)];upr(o,'glow',np.array(Q),-.13,.26,(.20,.62,.36),.004);m.merge(o,(-.62,1.335,-.06))
    return m
def phtel():   # a brass telescope on three wooden legs
    m=M();h=1.22
    for i in range(3):
        a=pi/2+2*pi*i/3+pi;x,z=.46*cos(a),.46*sin(a);T(m,'oak',[(.05*cos(a),h-.05,.05*sin(a)),(x*.62,h*.40,z*.62)],.017,WA,8);T(m,'oak',[(x*.55,h*.48,z*.55),(x,.02,z)],.012,(.60,.38,.22),8);S(m,'brass',.016,(x,.016,z),BR,8);o=M();cy(o,'brass',.024,.05,(0,-.025,0),BR,n=10);m.merge(o,(x*.60,h*.42,z*.60),rz=-.0)
        T(m,'brass',[(0,h*.55,0),(x*.42,h*.57,z*.42)],.006,BR)
    cy(m,'brass',.055,.07,(0,h-.07,0),BR,n=18);cy(m,'brass',.022,.10,(0,h,0),BR,n=14);o=M()
    L(o,'brass',[(0,-.62),(.022,-.62),(.026,-.60),(.026,-.57),(.017,-.565),(.017,-.47),(.030,-.465),(.030,-.40),(.027,-.395),(.027,-.12),(.040,-.115),(.040,-.08),(.037,-.075),(.037,.52),(.046,.525),(.046,.60),(.050,.605),(.050,.64),(.043,.64),(.043,.625),(0,.625)],(0,0,0),BR,n=22);cy(o,'black',.0385,.30,(0,.05,0),(.16,.10,.08),n=22);T(o,'brass',[(0,-.38,.075),(0,-.10,.075)],.010,BR,8);[X(o,'brass',.010,.012,.05,(0,y,.052),BR) for y in(-.33,-.14)]
    m.merge(o,(0,h+.14,0),rx=pi/2-.42);T(m,'brass',[(0,h+.06,0),(0,h+.14,0)],.020,BR,8);S(m,'brass',.034,(0,h+.10,0),BR,12);return m
def phper(w=3.0,d=2.0):   # a pergola with square posts and stepped rafter ends, a grapevine along the top
    m=M();h=2.30;C=(.93,.92,.88)
    for s in(-1,1):
        for q in(-1,1):x,z=s*(w/2-.16),q*(d/2-.16);ob(m,.12,h,.12,x,0,z,C,'white',.006);ob(m,.20,.12,.20,x,0,z,C,'white',.006);ob(m,.18,.05,.18,x,h-.05,z,C,'white',.005)
        ob(m,w,.15,.07,0,h,s*(d/2-.16),C,'white',.006)
    n=9
    for i in range(n):
        x=-w/2+.12+(w-.24)*i/(n-1);ob(m,.045,.12,d-.10,x,h+.15,0,C,'white',.005);[ob(m,.045,.07,.09,x,h+.20,s*(d/2-.01),C,'white',.004) for s in(-1,1)]
    for z in np.linspace(-d/2+.3,d/2-.3,5):ob(m,w-.10,.025,.035,0,h+.27,z,C,'white',.003)
    g=rnd(11)
    for s in(-1,1):   # the vine climbs two posts and spreads over the top
        x,z=s*(w/2-.16),-d/2+.16;p=[(x+.085*cos(t*5+s),.05+t*2.3,z+.085*sin(t*5+s)) for t in np.linspace(0,1,24)]+[(x-s*.35*k,h+.30+.02*(k%2),z+.22*k) for k in range(1,5)];T(m,'bark',p,.013,(.46,.36,.26),6)
        for c in p[4:]:
            for _ in range(4):_vine(m,g,c,.10)
    for _ in range(230):_vine(m,g,(g.uniform(-w/2+.10,w/2-.10),h+.31,g.uniform(-d/2+.10,d/2-.10)),.06)
    return m
def _vine(m,g,c,o):
    a=g.uniform(0,2*pi);r=g.uniform(.075,.12);x,y,z=c[0]+g.uniform(-o,o),c[1]+g.uniform(-.02,.05),c[2]+g.uniform(-o,o);k=g.uniform(.75,1.1);t=g.uniform(-.5,.5);P=[]
    for i in range(6):b=a+2*pi*i/6;q=r*(1.0 if i%2==0 else .70);P.append((x+q*cos(b),y+q*sin(b)*t*.6+q*.12*(i%2),z+q*sin(b)))
    P=np.array(P);F=np.array([(0,j+1,j) for j in range(1,5)]);n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n)+1e-9;n=n if n[1]>0 else -n;U=(P-P[0])[:,[0,2]]*4+.5;C=(.13*k,.25*k,.06*k);m.add('leafm',P,F,U,C,np.tile(n,(6,1)));m.add('leafm',P,F[:,::-1],U,tuple(v*.8 for v in C),np.tile(-n,(6,1)))
def phban(R=1.35):   # a curved bench for a corner of the lobby: channels in velvet, a brass kick plate
    m=M();a0,a1=-.62,.62;n=17;z0=-R+.0
    def arc(mat,r0,r1,y0,y1,C,k=n):
        A=np.linspace(a0,a1,k+1);P=[(r1*sin(a),z0+r1*cos(a)) for a in A]+[(r0*sin(a),z0+r0*cos(a)) for a in A[::-1]];slab(m,mat,np.array(P)[::-1],y0,y1-y0,C,.012 if mat=='velvet' else .003)
    arc('black',R-.62,R-.08,0,.10,EB);arc('brass',R-.625,R-.60,.0,.10,BR);arc('velvet',R-.66,R-.02,.10,.44,W1)
    for i in range(n):
        a=a0+(a1-a0)*(i+.5)/n;w=(R-.09)*(a1-a0)/n;o=M();BW(o,'velvet',w*1.05,.52,.13,(0,.66,0),W1,r=.05,seg=.05,puff=.012,rx=0);m.merge(o,((R-.09)*sin(a),0,z0+(R-.09)*cos(a)),ry=a)
    m2=M();m2.merge(m,(0,0,0),ry=pi);m3=M();m3.merge(m2,(0,0,-R+.36+.585));return m3
_n='1920s apartment tower';VT=['#ffffff','#3f6a5a','#8a3440','#c79a4a','#3a4a70']
add12(_n,'Heating and cooling',[('ph_fir','Stepped marble hearth with a bronze fan','fireplace fire mantel art deco '+_k,phfir)])
add12(_n,'Lamps',[('ph_cha','Tower chandelier of glass rods','light ceiling bronze tiers art deco '+_k,phcha)],'c')
add12(_n,'Storage',[('ph_des','Front desk of an apartment lobby','reception doorman counter bell book lamp art deco '+_k,phdes)])
add12(_n,'Wall art',[('ph_box','Wall of brass mailboxes','letters post lobby mail art deco '+_k,phbox)],'w')
add12(_n,'Little things',[('ph_tel','Brass telescope on a tripod','stars moon astronomy window terrace '+_k,phtel)])
add12(_n,'Outdoors',[('ph_per','Roof pergola with a grapevine','shade arbor terrace garden plant '+_k,phper)])
add12(_n,'Seating',[('ph_ban','Curved velvet lobby bench','banquette sofa couch channel art deco '+_k,phban,VT)])
LAMP.update(ph_cha=(2,2.2),ph_des=(0,.6))
KIT2+=KIT12[K104:]
