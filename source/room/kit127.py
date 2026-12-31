"""For the balancing house: things that seem to float, lean or fall and stand all the same. Our own designs."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K127=len(KIT12);_k='gravity defying floating balance leaning '
O=(1.0,.90,.74);WL=(.52,.35,.22);W=(.94,.94,.92);DK=(.11,.115,.12);SS=(.88,.89,.90);BR=(.95,.80,.52);TC=(.80,.42,.28);YL=(.95,.72,.24);TL=(.20,.46,.48);PK=(.92,.62,.60);GN=(.34,.52,.30)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def at_(m,o,c,rz=0.,rx=0.,ry=0.):m.merge(o,c,ry,1.,rx,rz)
def tens(w,d,h,top):   # two frames that never touch: three cables hold the upper one down, one in the middle holds it up
    m=M();x,z=w*.36,d*.34;r=.013
    for y,s in((.02,1),(h-.05,-1)):
        P=[(-x,y,-z),(x,y,-z),(x,y,z),(-x,y,z)]
        for i in range(4):rod(m,'black',P[i],P[(i+1)%4],r,DK,10);S(m,'black',r*1.02,P[i],DK,n=10)
    a,b=h*.40,h*.62   # the hook from below reaches up past the hook from above
    T(m,'black',[(-x,.02,0),(-x*.75,.10,0),(-x*.30,b*.72,0),(-.012,b,0),(.0,b+.012,0)],r,12,DK);T(m,'black',[(x,h-.05,0),(x*.75,h-.13,0),(x*.30,h-b*.72-.03,0),(.012,a-.03,0),(0,a-.042,0)],r,12,DK)
    rod(m,'steel',(0,a-.03,0),(0,b+.01,0),.0035,SS,8);[S(m,'brass',.013,(0,y,0),BR,n=12) for y in(a-.035,b+.012)]
    for px,pz in((-x,-z),(x,-z),(x,z),(-x,z)):rod(m,'steel',(px,.02,pz),(px,h-.05,pz),.0025,SS,6);[S(m,'brass',.010,(px,y,pz),BR,n=10) for y in(.045,h-.075)]
    if top=='o':cy(m,'oak',w/2,.032,(0,h-.02,0),O,56)
    else:b_(m,'oak',w,.034,d,0,h-.019,0,O,.012)
    return m
def levi():   # a plant that hovers and slowly drifts over a wooden block
    m=M();b_(m,'oak',.24,.045,.24,0,.0225,0,WL,.012);cy(m,'glow',.055,.003,(0,.0465,0),(.75,.88,1),28)
    L(m,'ceramic',[(.0,.0),(.035,.0),(.060,.018),(.066,.045),(.058,.075),(.050,.080),(.046,.074),(.0,.070)],(0,.095,0),W,28);cy(m,'soil',.045,.004,(0,.165,0),(1,1,1),20)
    g=np.random.default_rng(3)
    for i in range(26):
        a=i*2.4;t=.35+.65*(i/26);l=.07+.06*(1-t);P=[(0,.167,0),(cos(a)*l*.5*(1.2-t),.167+l*.75,sin(a)*l*.5*(1.2-t)),(cos(a)*l*(1.35-t),.167+l*(1.0+.5*t),sin(a)*l*(1.35-t))];T(m,'leafc',P,.0055*(1.25-t),6,(GN[0]*(.8+.4*t),GN[1]*(.8+.4*t),GN[2]))
    return m
def moon():   # a lamp like a small moon, free in the air inside a ring
    m=M();cy(m,'oak',.13,.03,(0,.015,0),WL,40);cy(m,'glow',.02,.003,(0,.0315,0),(1,.92,.75),16)
    T(m,'black',[(.17*sin(a),.215-.17*cos(a),0) for a in np.linspace(.32,2*pi-.32,40)],.008,60,DK)
    [rod(m,'black',(s*.0535,.0535,0),(s*.075,.028,0),.008,DK) for s in(-1,1)];S(m,'glow',.095,(0,.215,0),(1,.95,.84),n=26);return m
def mobl():   # hangs from the ceiling: every arm is level only because of the one below it
    m=M();y=-.0;cy(m,'black',.05,.02,(0,-.01,0),DK,24);C=[TC,YL,TL,W,PK,DK,YL,TC];rod(m,'black',(0,-.02,0),(0,-.38,0),.003,DK,6)
    def leaf(x,y,z,r,C_,a,s):   # a thin shape like a pebble
        o=M();n=26;th=np.linspace(0,2*pi,n,False);R_=r*(1+.22*np.cos(th+s)+.10*np.cos(2*th));P=[(float(R_[i]*cos(th[i])),float(.78*R_[i]*sin(th[i]))) for i in range(n)]
        V=np.array([(0,0,.004),*[(p,q,.004) for p,q in P]]);V2=V*[1,1,-1];F=np.array([(0,i+1,(i+1)%n+1) for i in range(n)]);N=np.tile([0,0,1.],(n+1,1));o.add('gloss',V,F,np.zeros((n+1,2)),np.tile(C_,(n+1,1)),N);o.add('gloss',V2,F[:,::-1],np.zeros((n+1,2)),np.tile(C_,(n+1,1)),-N)
        m.merge(o,(x,y,z),a);rod(m,'black',(x,y+r*.6,z),(x,y+r*.6+.07,z),.0025,DK,5)
    x,z,yy,a=0.,0.,-.38,.3
    for i in range(6):
        l=.50-.055*i;s=l*(.36+.02*i);dx,dz=cos(a),sin(a);p=(x+dx*l,yy-.02,z+dz*l);q=(x-dx*s,yy-.02,z-dz*s)
        T(m,'black',[p,(x+dx*l*.5,yy+.012,z+dz*l*.5),(x,yy,z),(x-dx*s*.5,yy+.006,z-dz*s*.5),q],.0042,24,DK);leaf(p[0],p[1]-.07-.085*(1-.08*i)*.6-.0,p[2],.115-.010*i,C[i],-a+pi/2*(i%2)*.7,i*1.3)
        x,z=q[0],q[2];rod(m,'black',(x,yy-.02,z),(x,yy-.17,z),.0025,DK,5);yy-=.17;a+=1.15
    leaf(x,yy-.05,z,.075,C[7],.4,2.);return m
def fbed():   # the platform reaches out past its foot on all sides; light under the edge makes it float
    m=M();w,d=1.62,2.10;b_(m,'black',w-.66,.17,d-.70,0,.085,0,DK,.004);[b_(m,'glow',*s,*c,(1,.90,.72),.002) for s,c in(((w-.60,.014,.014),(0,.165,d/2-.33)),((w-.60,.014,.014),(0,.165,-d/2+.33)),((.014,.014,d-.66),(w/2-.31,.165,0)),((.014,.014,d-.66),(-w/2+.31,.165,0)))]
    b_(m,'oak',w+.30,.075,d+.12,0,.2125,0,O,.010);cush(m,w-.02,.21,d-.08,(0,.355,.02),'linen',.02,C=(.97,.96,.93));b_(m,'oak',w+1.10,.62,.045,0,.50,-d/2-.05,O,.006)
    cush(m,w+.06,.09,d*.66,(0,.47,.34),'linen',.025);b_(m,'linen',w+.08,.10,.30,0,.49,-.22,(.96,.95,.92),.04)
    for s in(-1,1):cush(m,.66,.15,.42,(s*.39,.535,-d/2+.27),'linen',.05,C=(.97,.96,.94));b_(m,'oak',.36,.045,.34,s*(w/2+.36),.40,-d/2+.13,O,.006)
    return m
def arcl():   # a tall bow over the sofa: the stone at its foot weighs more than all the rest
    m=M();b_(m,'gloss',.34,.20,.26,-.95,.10,0,(.90,.89,.86),.02);P=[(-.95+0*t,.20+1.1*t,0) for t in np.linspace(0,.9,4)]+[(-.95+1.08*(1-cos(a)),1.25+.92*sin(a),0) for a in np.linspace(.12,1.95,14)]
    T(m,'steel',P,.013,70,SS);x,y,_=P[-1];rod(m,'black',(x,y,0),(x,y-.12,0),.004,DK);L(m,'gloss',[(.0,.0),(.03,.0),(.10,-.03),(.165,-.095),(.18,-.15),(.172,-.15),(.155,-.092),(.095,-.036),(.0,-.012)],(x,y-.11,0),DK,40);S(m,'glow',.055,(x,y-.20,0),(1,.92,.76),n=18);return m
def lean():   # six book boxes, each pushed further out than the one below, and every one of them full
    m=M();X=(-.02,.08,-.10,.12,-.04,.17);TT=(0,-.05,.06,-.07,.05,-.04);y=0.;g=np.random.default_rng(12);PAL=[(.55,.18,.14),(.16,.30,.36),(.86,.80,.68),(.30,.40,.26),(.78,.56,.22),(.20,.20,.24),(.60,.42,.46),(.70,.70,.68)]
    for i,(x,t) in enumerate(zip(X,TT)):
        o=M();w,h,d=.74-.03*(i%3),.33,.28;c=(O,W,O,TL,O,W)[i];mt='oak' if c==O else 'gloss'
        for s in(-1,1):b_(o,mt,.018,h,d,s*(w/2-.009),h/2,0,c,.002);b_(o,mt,w-.036,.018,d,0,h/2+s*(h/2-.009),0,c,.002)
        b_(o,mt,w-.036,h-.036,.008,0,h/2,-d/2+.006,c,.001);u=-w/2+.03
        while u<w/2-.09:
            t_=float(g.uniform(.018,.042));hh=float(g.uniform(.20,.275))
            if g.uniform()<.12:u+=.05;continue
            b_(o,'matte',t_-.002,hh,.19,u+t_/2,.018+hh/2,.015,PAL[int(g.integers(8))],.003);u+=t_
        m.merge(o,(x,y,0),t);y+=h
    return m
def swng():   # a round seat on two ropes from the ceiling
    m=M();H=2.28   # everything hangs from its top
    for s in(-1,1):b_(m,'black',.09,.012,.09,s*.42,-.006,0,DK,.003);rod(m,'cotton',(s*.42,-.012,0),(s*.36,-H+.02,0),.013,(.90,.85,.74),10);S(m,'cotton',.028,(s*.36,-H-.02,0),(.90,.85,.74),n=12)
    b_(m,'oak',.86,.045,.36,0,-H+.02,0,O,.018);cush(m,.66,.05,.33,(0,-H+.062,0),'linen',.02);return m
def crad():   # five steel balls
    m=M();b_(m,'oak',.20,.018,.16,0,.009,0,WL,.004)
    for z in(-.06,.06):T(m,'steel',[(-.085,.018,z),(-.085,.17,z),(-.08,.18,z),(.08,.18,z),(.085,.17,z),(.085,.018,z)],.004,40,SS)
    for i in range(5):
        x=(i-2)*.027;a=0.;c=(x+.125*sin(a),.18-.125*cos(a),0);S(m,'steel',.0133,c,SS,n=18);[rod(m,'cord',(x,.18,z),c,.0006,(.8,.8,.8),4) for z in(-.06,.06)]
    return m
def gyro():   # a gyroscope standing slantwise on the tip of a little tower
    m=M();L(m,'black',[(.055,0),(.055,.012),(.02,.02),(.010,.06),(.012,.105),(.0,.108)],(0,0,0),DK,28);o=M()
    cy(o,'brass',.050,.010,(0,.075,0),BR,40);cy(o,'brass',.036,.014,(0,.075,0),(.80,.62,.36),32);rod(o,'steel',(0,.0,0),(0,.15,0),.0035,SS)
    for rx in(0,pi/2):r_=M();T(r_,'steel',[(.066*cos(a),.066*sin(a),0) for a in np.linspace(0,2*pi,41)],.0028,64,SS);o.merge(r_,(0,.075,0),rx)
    r_=M();T(r_,'steel',[(.066*cos(a),0,.066*sin(a)) for a in np.linspace(0,2*pi,41)],.0028,64,SS);o.merge(r_,(0,.075,0));S(o,'steel',.007,(0,0,0),SS);m.merge(o,(0,.110,0),.5,1.,0,-.48);return m
def dres():   # a chest of drawers caught in the middle of a wobble
    m=M();y=.10;X=(0,.055,-.045,.05,-.02);TT=(0,.05,-.045,.06,-.03);C=(O,(1,.95,.86),O,(1,.95,.86),O);[b_(m,'black',.05,.10,.05,sx*.34,.05,sz*.16,DK,.004) for sx in(-1,1) for sz in(-1,1)]
    for i in range(5):
        h=.20;o=M();b_(o,'oak',.86,h-.012,.44,0,h/2,0,C[i],.008);b_(o,'black',.80,.005,.004,0,h-.02,.2205,DK,.001);b_(o,'black',.24,.018,.022,0,h*.55,.231,DK,.004);m.merge(o,(X[i],y,0),TT[i]);y+=h
    return m
def fshl():   # boards that step across the wall with no bracket to be seen
    m=M();b=[(-.62,-.42,.70),(-.18,-.14,.62),(.36,.14,.78),(-.30,.40,.56)]
    for x,y,w in b:b_(m,'oak',w,.045,.24,x,y,.12,O,.004)
    PAL=[(.55,.18,.14),(.16,.30,.36),(.86,.80,.68),(.30,.40,.26),(.78,.56,.22)];g=np.random.default_rng(4)
    for x,y,n in((-.88,-.42,8),(.10,.14,9)):
        u=x
        for i in range(n):t_=float(g.uniform(.020,.036));hh=float(g.uniform(.17,.215));b_(m,'matte',t_-.002,hh,.16,u+t_/2,y+.0235+hh/2,.12,PAL[int(g.integers(5))],.003);u+=t_
    L(m,'ceramic',[(0,0),(.035,0),(.055,.05),(.03,.11),(.02,.15),(.024,.16),(.0,.155)],(-.08,-.1175,.12),TL,28);L(m,'ceramic',[(0,0),(.05,0),(.07,.04),(.066,.07),(.0,.05)],(-.30,.4225,.12),W,28);return m
def tabl():   # a long table top held at one end only
    m=M();b_(m,'oak',2.20,.07,.94,0,.715,0,O,.012);b_(m,'gloss',.34,.68,.80,-.80,.34,0,W,.012);b_(m,'steel',.62,.012,.94,-.72,.006,0,SS,.003);b_(m,'black',1.5,.012,.10,.05,.674,0,DK,.002);return m
def rock():   # stones piled on their points
    m=M();y=0.
    for r,sy,C,x in((.21,.55,(.42,.42,.41),0),(.13,.72,(.62,.60,.56),.02),(.16,.48,(.50,.49,.48),-.03),(.085,.95,(.70,.67,.62),.015),(.11,.55,(.38,.39,.40),0),(.05,1.0,(.76,.73,.68),.01)):
        S(m,'stonef',r,(x,y+r*sy,0),C,sy=sy,n=22);y+=2*r*sy-.006
    return m
def dome_():   # a stool shaped like an hourglass that will not tip, for all its thin waist
    m=M();L(m,'oak',[(0,0),(.17,0),(.175,.02),(.11,.13),(.05,.215),(.05,.235),(.11,.32),(.175,.43),(.17,.45),(0,.45)],(0,0,0),O,44);cy(m,'brass',.054,.012,(0,.225,0),BR,30);return m
def bird():   # a bird that rests on the tip of its beak
    m=M();L(m,'oak',[(.05,0),(.05,.012),(.012,.03),(.008,.15),(.0,.165)],(0,0,0),WL,24)
    S(m,'oak',.022,(0,.182,-.035),O,sy=.75,n=16);S(m,'oak',.017,(0,.185,-.008),O,n=14);rod(m,'black',(0,.183,.004),(0,.166,0),.003,DK,6)
    for s in(-1,1):
        P=[(0,.186,-.05),(s*.06,.190,-.03),(s*.12,.180,.005),(s*.165,.168,.045)];w=(.040,.036,.026,.006);V=[];[V.extend([(p[0],p[1],p[2]-q),(p[0],p[1],p[2]+q)]) for p,q in zip(P,w)];V=np.array(V,float);F=[];[F.extend([(2*i,2*i+1,2*i+3),(2*i,2*i+3,2*i+2)]) for i in range(3)];F=np.array(F)
        for q in(1,-1):
            n=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]]);f=F if n[1]*q>0 else F[:,::-1];m.add('oak',V+[0,.002*q,0],f,np.zeros((8,2)),np.tile(O,(8,1)),np.tile([0,q,0.],(8,1)))
    b_(m,'oak',.036,.005,.07,0,.182,-.095,O,.002);return m
_n='Gravity-defying';_1=['#ffffff'];_O=['#ffffff','#e6cfae','#b98f62','#7d5b3e'];CT=['#ffffff','#e9dcc6','#8fb0b4','#d98f6a','#5c6a72','#d9a441']
add12(_n,'Tables',[('gv_ten','Coffee table that hangs from itself','tensegrity cable '+_k,lambda:tens(1.05,.62,.42,'q'),_O),('gv_tes','Side table that hangs from itself','tensegrity cable round '+_k,lambda:tens(.50,.50,.52,'o'),_O),('gv_tab','Long table held at one end','dining cantilever '+_k,tabl,_O)])
add12(_n,'Little things',[('gv_lev','Hovering plant','magnet levitating pot '+_k,levi,_1),('gv_crd','Five swinging balls','cradle pendulum desk toy '+_k,crad,_1),('gv_gyr','Gyroscope on its tower','spinning top toy '+_k,gyro,_1),('gv_brd','Bird resting on its beak','toy wood '+_k,bird,_O)])
add12(_n,'Lamps',[('gv_mon','Hovering moon lamp','magnet levitating table light '+_k,moon,_1),('gv_arc','Bow lamp with a stone foot','arc floor lamp counterweight '+_k,arcl,CT)])
add12(_n,'Little things',[('gv_mob','Mobile of painted leaves','hanging sculpture '+_k,mobl,_1)],'c')
add12(_n,'Seating',[('gv_swg','Swing seat for the ceiling','rope indoor '+_k,swng,CT)],'c')
add12(_n,'Seating',[('gv_hou','Hourglass stool','wood '+_k,dome_,_O)])
add12(_n,'Beds',[('gv_bed','Floating bed with a glow','platform queen double led '+_k,fbed,CT)])
add12(_n,'Storage',[('gv_lea','Leaning tower of book boxes','bookcase shelves '+_k,lean,_1),('gv_drs','Wobbling chest of drawers','dresser bureau '+_k,dres,_O)])
add12(_n,'Storage',[('gv_shl','Boards that step across the wall','floating shelves '+_k,fshl,_1)],'w')
add12(_n,'Garden',[('gv_stn','Pile of balanced stones','rock sculpture '+_k,rock,_1)])
LAMP.update(gv_mon=(1,.6),gv_arc=(1,1.0),gv_bed=(1,.35))
KIT2+=KIT12[K127:]
