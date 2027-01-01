"""The Bohemian castle's own things: a cabinet of curiosities, two great globes, a clock that follows the sky, a tall tile stove."""
K88=len(KIT12);_k='bohemian castle'
_WD=(.36,.20,.12);_BR=(.84,.66,.32);_TG=(.16,.40,.30);_NV=(.10,.15,.32);_GO=(.88,.70,.30)
def cur8():   # doors of glass above, a grid of little drawers below; shells, stones, a coral, a small globe, a clock inside
    m=M();W,D=1.36,.46;w=_WD
    for x in(-W/2+.06,W/2-.06):
        for z in(-D/2+.06,D/2-.06):S(m,'oak',.055,(x,.055,z),w,n=16)
    b8(m,'oak',W,.09,D,0,.155,0,w,r=.008);b8(m,'oak',W-.04,.62,D-.03,0,.51,-.005,w,r=.006);b8(m,'oak',W+.03,.05,D+.03,0,.845,0,w,r=.010)
    for i in range(6):
        for j in range(4):
            x=(i-2.5)*.212;y=.275+.150*j;b8(m,'oak',.198,.136,.018,x,y,D/2-.012,(.50,.30,.17),r=.004);b8(m,'oak',.150,.090,.008,x,y,D/2+.000,(.42,.24,.14),r=.003);S(m,'brass',.010,(x,y,D/2+.012),_BR,n=10)
    y0,y1=.87,1.98
    K.B(m,'oak',W-.04,y1-y0,.02,(0,(y0+y1)/2,-D/2+.025),(.46,.27,.16),seg=.12);[K.B(m,'oak',.03,y1-y0,D-.04,(s*(W/2-.035),(y0+y1)/2,0),w,seg=.10) for s in(-1,1)];b8(m,'oak',W-.03,.03,D-.03,0,y0+.012,0,w);b8(m,'oak',W-.02,.05,D-.02,0,y1,0,w,r=.006)
    for y in(1.24,1.60):b8(m,'oak',W-.09,.020,D-.09,0,y,-.01,w,r=.003)
    for s in(-1,1):   # glass doors in thin frames
        c=s*(W/4-.018)
        for x in(c-.305,c+.305):b8(m,'oak',.045,y1-y0-.05,.024,x,(y0+y1)/2,D/2-.022,w,r=.004)
        for y in(y0+.055,1.60,y1-.05):b8(m,'oak',.60,.040 if y!=1.60 else .020,.022,c,y,D/2-.022,w,r=.004)
        b8(m,'clear',.57,y1-y0-.10,.004,c,(y0+y1)/2,D/2-.024,WHT,r=.0005);S(m,'brass',.012,(s*.050,1.36,D/2-.002),_BR,n=10)
    b8(m,'oak',W+.05,.06,D+.05,0,y1+.05,0,w,r=.014);n=11   # a curved top with a small shell
    for i in range(n):x=(i-(n-1)/2)*(W-.10)/n;h=.05+.15*np.cos(x/(W-.1)*pi)**2;b8(m,'oak',(W-.10)/n+.004,h,.06,x,y1+.075+h/2,D/2-.05,w,r=.004)
    for i in range(7):a=(i-3)*.38;T(m,'brass',[(0,y1+.10,D/2-.012),(.055*np.sin(a),y1+.10+.055*np.cos(a),D/2-.008),(.095*np.sin(a),y1+.10+.095*np.cos(a),D/2-.012)],.012,8,_BR,k=4)
    # what is kept inside
    def shell(x,y,z,r,C,ry=0):
        o=M();P=[]
        for i in range(34):u=i/33;a=u*5.2*pi;k=r*np.exp(-2.6*(1-u));S(o,'ceramic',k*.52,(k*np.cos(a)*.75,k*.5+.55*r*(1-u),k*np.sin(a)*.75),C,n=8)
        m.merge(o,(x,y,z),ry=ry)
    def gem(x,y,z,s,C,n=7):
        o=M();b8(o,'stone',s*1.5,s*.35,s*1.1,0,s*.17,0,(.42,.40,.38),r=.006)
        for i in range(n):a=i*2.4;q=s*(.35+.5*((i*37)%10)/10);L(o,'gloss',[(0,0),(s*.13,0),(s*.13,q*1.1),(0,q*1.5)],(s*.42*np.cos(a)*(i/n),s*.28,s*.36*np.sin(a)*(i/n)),C,n=6)
        m.merge(o,(x,y,z))
    a_,b_,c_=.886,1.25,1.61;zz=-.02
    shell(-.50,a_,zz,.10,(.94,.84,.72));shell(-.25,a_,zz+.04,.07,(.90,.66,.52),1.);gem(.12,a_,zz,.12,(.52,.34,.70));gem(.46,a_,zz,.13,(.30,.62,.50),9)
    S(m,'gloss',.085,(-.46,b_+.155,zz),(.24,.44,.58),n=22);ring(m,'brass',.092,.005,(-.46,b_+.155,zz),_BR,n=30,q=6,rx=pi/2);L(m,'brass',[(0,0),(.055,0),(.05,.015),(.014,.03),(.012,.065),(0,.07)],(-.46,b_,zz),_BR,n=16)
    r8=np.random.default_rng(4)   # a branch of coral on a foot
    L(m,'black',[(0,0),(.06,0),(.055,.02),(0,.03)],(-.10,b_,zz),DK4,n=16)
    for i in range(9):a=i*.7;h=.13+.10*r8.random();T(m,'ceramic',[(-.10,b_+.02,zz),(-.10+.03*np.cos(a),b_+.4*h+.02,zz+.02*np.sin(a)),(-.10+.085*np.cos(a),b_+h+.02,zz+.05*np.sin(a))],.008,8,(.84,.30,.22),k=5)
    L(m,'brass',[(0,0),(.045,0),(.04,.012),(.010,.03),(.010,.10),(.030,.12),(.060,.17),(.062,.22),(.052,.225),(.05,.17),(0,.13)],(.20,b_,zz),_GO,n=22);gem(.48,b_,zz,.11,(.86,.62,.22),8)
    b8(m,'oak',.15,.22,.10,-.44,c_+.11,zz,(.52,.30,.16),r=.008);cX(m,'enamel',.0,.0,0,0,0,WHT,n=8) if 0 else None;b8(m,'enamel',.10,.10,.006,-.44,c_+.135,zz+.052,(.95,.93,.86),r=.045);b8(m,'black',.005,.038,.004,-.44,c_+.150,zz+.057,DK4);b8(m,'black',.026,.005,.004,-.430,c_+.134,zz+.057,DK4)
    for i in range(3):b8(m,'leather',.040,.20-.02*i,.14,-.16+.048*i,c_+.10-.01*i,zz,[(.45,.16,.12),(.16,.28,.24),(.52,.38,.18)][i],r=.006)
    shell(.18,c_,zz,.085,(.72,.74,.82),2.);L(m,'ceramic',[(0,0),(.05,0),(.055,.03),(.085,.10),(.075,.17),(.035,.21),(.035,.24),(.05,.26),(0,.26)],(.46,c_,zz),(.22,.36,.62),n=24)
    return m
def _globe(R,C,mat,deco):   # a great globe in a four-legged stand with a flat ring round its middle
    m=M();w=_WD;yc=.80;S(m,mat,R,(0,yc,0),C,n=44);ring(m,'oak',R+.060,.030,(0,yc,0),w,n=60,q=8);b8(m,'oak',.0,.0,.0,0,0,0,w) if 0 else None
    P,F,U=K.lathe([(R+.012,-.014),(R+.105,-.014),(R+.105,.014),(R+.012,.014)],64);m.add('oak',P+np.array((0,yc,0)),F,U,w);P,F,U=K.lathe([(R+.020,.0145),(R+.092,.0145)],64);m.add('paper',P+np.array((0,yc,0)),F[:,::-1] if 0 else F,U,(.93,.88,.74))
    o=M();ring(o,'brass',R+.016,.010,(0,0,0),_BR,n=60,q=8,rx=pi/2);m.merge(o,(0,yc,0),ry=.5)
    for i in range(4):
        a=pi/4+i*pi/2;x,z=np.sin(a),np.cos(a);r=R+.055;L(m,'oak',[(0,0),(.030,0),(.036,.04),(.020,.07),(.024,.14),(.040,.24),(.044,.32),(.026,.40),(.034,.44),(.022,.50),(.026,.68),(.036,.72),(.022,.775),(0,.785)],(x*r,0,z*r),w,n=18)
        q=pi/4+(i+1)*pi/2;T(m,'oak',[(x*r,.13,z*r),(x*.05,.20,z*.05)],.016,8,w,k=3)
    L(m,'oak',[(0,.13),(.07,.15),(.09,.20),(.05,.25),(.02,.34),(0,.36)],(0,0,0),w,n=20);deco(m,R,yc);return m
def _pt(lon,lat,R,yc):t=.40;p=np.array((np.cos(lat)*np.sin(lon),np.sin(lat),np.cos(lat)*np.cos(lon)))*R;return np.array((p[0]*np.cos(t)-p[1]*np.sin(t),p[0]*np.sin(t)+p[1]*np.cos(t)+yc,p[2]))
def _patch(m,mat,pts,R,yc,C,o=.0025):   # a flat outline (degrees) laid on the ball: fan of small triangles
    P=np.radians(np.array(pts,float));c=P.mean(0);n=len(P);k=5;V=[_pt(*c,R+o,yc)];U=[(0,0)]
    for j in range(1,k+1):
        for q in P:v=c+(q-c)*j/k;V.append(_pt(*v,R+o,yc));U.append(tuple(v))
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]
    for j in range(k-1):
        for i in range(n):a=1+j*n+i;b=1+j*n+(i+1)%n;F+=[(a,a+n,b+n),(a,b+n,b)]
    V=np.array(V);F=np.array(F);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);out=((V[F].mean(1)-np.array((0,yc,0)))*e).sum(1)<0;F[out]=F[out][:,::-1];m.add(mat,V,F,np.array(U),C)
def earth8():
    LND=[[(-165,65),(-140,70),(-100,70),(-82,62),(-60,55),(-66,45),(-76,36),(-81,27),(-90,30),(-97,25),(-88,16),(-80,8),(-95,15),(-107,23),(-117,33),(-124,45),(-135,58),(-155,58)],[(-78,8),(-62,10),(-50,0),(-35,-7),(-40,-22),(-55,-35),(-66,-48),(-72,-53),(-73,-38),(-70,-18),(-80,-5)],
     [(-10,36),(-9,44),(0,49),(8,54),(12,65),(25,71),(45,67),(40,55),(38,46),(27,40),(22,37),(14,40),(5,43)],[(-16,14),(-9,31),(10,36),(32,31),(43,11),(51,11),(40,-5),(35,-24),(20,-34),(12,-17),(9,3),(-7,5)],
     [(40,55),(50,68),(75,72),(110,76),(140,72),(178,66),(160,58),(140,50),(128,40),(121,30),(108,18),(103,3),(98,16),(88,22),(80,9),(72,20),(58,25),(44,14),(35,30),(38,42)],[(114,-22),(131,-12),(142,-12),(153,-27),(147,-38),(132,-32),(116,-34)],[(-52,60),(-42,60),(-22,70),(-25,81),(-50,81),(-58,75)]]
    def d(m,R,yc):
        for i,p in enumerate(LND):_patch(m,'matte',p,R,yc,[(.78,.66,.42),(.70,.70,.44),(.84,.62,.44),(.80,.72,.46),(.72,.62,.40),(.82,.58,.38),(.90,.88,.80)][i])
        for la in(-60,-30,0,30,60):K.tube(m,'matte',np.array([_pt(np.radians(a),np.radians(la),R+.003,yc) for a in np.linspace(0,360,41)]),.0012 if la else .0022,3,(.36,.26,.16))
        for lo in range(0,180,30):K.tube(m,'matte',np.array([_pt(np.radians(lo),np.radians(a),R+.003,yc) for a in np.linspace(0,360,41)]),.0012,3,(.36,.26,.16))
    return _globe(.36,(.55,.64,.60),'gloss',d)
def sky8():   # stars and the lines people drew between them
    r=np.random.default_rng(11)
    DIP=[(0,60),(6,56),(12,57),(18,54),(20,48),(30,48),(31,55),(18,54)];ORI=[(80,12),(92,10),(86,1),(94,-9),(78,-8),(84,1),(80,12)];CAS=[(-60,62),(-52,56),(-44,61),(-36,56),(-28,63)];CYG=[(-120,46),(-128,38),(-138,28)];CY2=[(-140,44),(-128,38),(-118,30)];LEO=[(150,12),(152,20),(158,24),(170,20),(180,14),(168,14),(150,12)];TRI=[(-100,8),(-140,45),(-80,38),(-100,8)]
    def d(m,R,yc):
        for Q in(DIP,ORI,CAS,CYG,CY2,LEO,TRI):
            for a,b in zip(Q[:-1],Q[1:]):T(m,'enamel',[tuple(_pt(np.radians(a[0]+(b[0]-a[0])*u),np.radians(a[1]+(b[1]-a[1])*u),R+.0035,yc)) for u in(0,.33,.67,1)],.0022,5,(1.,.90,.58),k=3)
            for q in Q:S(m,'enamel',.0085,tuple(_pt(np.radians(q[0]),np.radians(q[1]),R+.001,yc)),(1.,.90,.58),n=8)
        for i in range(120):S(m,'enamel',.0025+.003*r.random(),tuple(_pt(r.uniform(-pi,pi),np.arcsin(r.uniform(-.95,.95)),R+.001,yc)),(.95,.86,.60),n=5)
    return _globe(.36,_NV,'gloss',d)
def ast8():   # a wall clock with three rings: the hours, the sun's path, the moon
    m=M();R=.52;o=M();cX(o,'oak',0,0,0,0,0,WHT) if 0 else None
    def disc_(r,z0,z1,mat,C,n=64):L(o,mat,[(0,z0),(r,z0),(r,z1),(0,z1)],(0,0,0),C,n=n)
    disc_(R+.07,0,.05,'oak',_WD);L(o,'oak',[(R,.05),(R+.07,.05),(R+.055,.075),(R+.015,.080),(R,.060)],(0,0,0),_WD,n=64);disc_(R+.002,.045,.055,'enamel',(.13,.17,.30));disc_(R-.135,.055,.060,'enamel',(.30,.44,.60));disc_(.185,.060,.064,'enamel',(.52,.30,.20))
    m.merge(o,(0,0,0),rx=pi/2);ring(m,'brass',R-.135,.006,(0,0,.060),_GO,n=60,q=6,rx=pi/2);ring(m,'brass',R-.01,.007,(0,0,.056),_GO,n=60,q=6,rx=pi/2)
    for i in range(24):
        a=2*pi*i/24;p=M();h=.075 if i%6==0 else .05;b8(p,'brass',.018 if i%6==0 else .009,h,.005,0,0,0,_GO,r=.002);m.merge(p,((R-.072)*np.sin(a),(R-.072)*np.cos(a),.058),rz=-a)
    for i in range(48):a=2*pi*i/48;S(m,'brass',.004,((R-.125)*np.sin(a),(R-.125)*np.cos(a),.060),_GO,n=6)
    c=(.075,.085)   # the smaller ring that shows the seasons, off the middle
    ring(m,'brass',.215,.016,(*c,.070),_GO,n=56,q=6,rx=pi/2);ring(m,'brass',.165,.005,(*c,.070),_GO,n=48,q=6,rx=pi/2)
    for i in range(12):a=2*pi*i/12;T(m,'brass',[(c[0]+.165*np.sin(a),c[1]+.165*np.cos(a),.070),(c[0]+.215*np.sin(a),c[1]+.215*np.cos(a),.070)],.004,3,_GO,k=4)
    for i in range(36):x=r_=0;a=i*2.399;q=.05+.29*np.sqrt(i/36);S(m,'brass',.0035,(q*np.sin(a),q*np.cos(a),.0615),(.95,.90,.75),n=5)
    def hand(a,l,z,w=.012):p=M();b8(p,'brass',w,l,.005,0,l/2-.05,0,_GO,r=.002);m.merge(p,(0,0,z),rz=-a)
    hand(-.95,.40,.082);hand(1.9,.36,.088,.009);x,y=.27*np.sin(-.95),.27*np.cos(-.95);S(m,'brass',.030,(x,y,.088),_GO,n=18)
    for i in range(12):a=2*pi*i/12;T(m,'brass',[(x+.030*np.sin(a),y+.030*np.cos(a),.088),(x+.052*np.sin(a),y+.052*np.cos(a),.088)],.0035,3,_GO,k=4)
    x,y=.25*np.sin(1.9),.25*np.cos(1.9);S(m,'gloss',.024,(x,y,.094),(.92,.92,.90),n=16);S(m,'black',.0235,(x+.004,y,.0925),DK4,n=16);S(m,'brass',.016,(0,0,.092),_GO,n=14)
    for i in range(16):   # carved leaves round the frame
        a=2*pi*i/16;leaf(m,((R+.045)*np.sin(a),(R+.045)*np.cos(a),.070),-a+pi/2+.5,.09,.04,.02,_GO,.4,'oval',4,ns=2,mat='brass') if 0 else S(m,'brass',.012,((R+.036)*np.sin(a),(R+.036)*np.cos(a),.079),_GO,n=10)
    return m
def stv8():   # a tall stove of green glazed tiles in three tiers
    m=M();r=np.random.default_rng(2)
    b8(m,'stone',.94,.10,.66,0,.05,0,(.66,.62,.56),r=.006)
    def tier(W,D,y0,nx,nz,ny,h=.185):
        H=ny*h;b8(m,'gloss',W-.03,H,D-.03,0,y0+H/2,0,_TG)
        for j in range(ny):
            for f,(L_,n) in enumerate(((W,nx),(D,nz),(D,nz))):
                for i in range(n):
                    w=L_/n;o=M();c=1+.10*(r.random()-.5);C=tuple(q*c for q in _TG);b8(o,'gloss',w-.006,h-.006,.022,0,0,0,C,r=.006);P,F,U=K.lathe([(0,.006),(.030,.010),(.045,.016),(.058,.012),(.066,.0)],8);o.add('gloss',P[:,[0,2,1]]*np.array((w/.18,h/.18,1))+np.array((0,0,.011)),F,U,tuple(min(1,q*1.35) for q in C))
                    u=(i-(n-1)/2)*w;y=y0+h*(j+.5);m.merge(o,(u,y,D/2-.012) if f==0 else ((W/2-.012,y,-u) if f==1 else (-W/2+.012,y,u)),ry=0 if f==0 else pi/2 if f==1 else -pi/2)
        return y0+H
    def corn(W,D,y,h=.075):b8(m,'gloss',W+.05,h,D+.05,0,y+h/2,0,tuple(q*.8 for q in _TG),r=.022);b8(m,'gloss',W+.02,.03,D+.02,0,y+h+.012,0,_TG,r=.010);return y+h+.025
    for x in(-.38,.38):
        for z in(-.22,.22):L(m,'gloss',[(0,.10),(.055,.10),(.045,.13),(.06,.17),(.05,.22),(0,.22)],(x,0,z),_TG,n=16)
    y=corn(.88,.58,.21,.06);y=tier(.88,.58,y,5,3,3);y=corn(.88,.58,y);y=tier(.72,.46,y,4,3,4);y=corn(.72,.46,y);y=tier(.54,.36,y,3,2,1);y=corn(.54,.36,y,.06)
    for i in range(9):x=(i-4)*.054;h=.05+.11*np.cos(x/.5*pi)**2;b8(m,'gloss',.056,h,.05,x,y+h/2,.12,_TG,r=.008)
    L(m,'gloss',[(0,0),(.05,0),(.03,.03),(.07,.10),(.06,.16),(.02,.19),(0,.22)],(0,y,-.02),_TG,n=18)
    b8(m,'black',.26,.23,.03,0,.52,.295,DK4,r=.006);b8(m,'brass',.30,.27,.012,0,.52,.288,_BR,r=.005);S(m,'brass',.012,(.10,.52,.318),_BR,n=10);[b8(m,'brass',.05,.022,.012,-.125,y_,.306,_BR,r=.003) for y_ in(.45,.59)]
    return m
def orr8():   # the sun and its planets on turning arms
    m=M();cy(m,'oak',.17,.030,(0,.0,0),_WD,n=36);L(m,'brass',[(0,.03),(.075,.03),(.065,.045),(.018,.07),(.014,.12),(.024,.14),(.014,.16),(.012,.24),(0,.24)],(0,0,0),_BR,n=22);S(m,'brass',.046,(0,.285,0),_GO,n=26)
    for i,(R,s,C,a) in enumerate(((.085,.008,(.60,.56,.50),.4),(.120,.012,(.88,.74,.48),2.3),(.160,.013,(.22,.44,.66),4.0),(.200,.010,(.74,.34,.20),5.4),(.255,.027,(.82,.64,.46),1.2),(.320,.022,(.88,.78,.54),3.2))):
        y=.215-.013*i;x,z=R*np.sin(a),R*np.cos(a);T(m,'brass',[(0,y,0),(x*.5,y,z*.5),(x,y,z)],.0032,6,_BR,k=5);T(m,'brass',[(x,y,z),(x,.283-s,z)],.0026,3,_BR,k=5);S(m,'gloss',s,(x,.285,z),C,n=18);L(m,'brass',[(0,y-.005),(.022,y-.005),(.022,y+.005),(0,y+.005)],(0,0,0),_BR,n=18)
        if i==2:S(m,'gloss',.004,(x+.024,.292,z),(.9,.9,.88),n=8);T(m,'brass',[(x,.270,z),(x+.014,.274,z),(x+.024,.289,z)],.0014,6,_BR,k=4)
        if i==5:o=M();P,F,U=K.lathe([(.030,-.001),(.045,-.001),(.045,.001),(.030,.001)],36);o.add('brass',P,F,U,(.80,.70,.50));m.merge(o,(x,.285,z),rx=.4)
    return m
def gem8():   # a tray of stones and crystals, each in its own small square
    m=M();r=np.random.default_rng(7);K.B(m,'oak',.44,.012,.30,(0,.006,0),(.62,.52,.38),seg=.035);[b8(m,'oak',.44,.040,.012,0,.020,s*.144,_WD,r=.003) for s in(-1,1)];[b8(m,'oak',.012,.040,.30,s*.214,.020,0,_WD,r=.003) for s in(-1,1)]
    for i in(1,2,3):b8(m,'oak',.006,.028,.28,-.21+.105*i,.022,0,_WD,r=.001)
    for j in(1,2):b8(m,'oak',.42,.028,.006,0,.022,-.14+.093*j,_WD,r=.001)
    C=[(.55,.34,.72),(.30,.62,.48),(.86,.60,.20),(.92,.92,.95),(.18,.34,.62),(.74,.30,.24),(.84,.72,.78),(.24,.22,.24),(.62,.74,.40),(.90,.82,.58),(.44,.66,.72),(.66,.44,.28)]
    for k,c in enumerate(C):
        x=-.1575+.105*(k%4);z=-.0935+.0935*(k//4)
        if k%3==2:S(m,'gloss',.028,(x,.036,z),c,n=9)
        else:
            for q in range(6):a=q*1.9;u=.018*(q>0);h=.028+.034*r.random();L(m,'gloss',[(0,0),(.0095,0),(.0095,h*.72),(0,h)],(x+u*np.cos(a),.012,z+u*np.sin(a)),c,n=6)
    return m
_w=['#ffffff','#c98f60','#5a3524','#2b2523','#e9e4d6'];_s='Bohemian castle'
add12(_s,'Storage',[('ck_cur','Cabinet of curiosities','shells stones crystals coral collection museum glass '+_k,cur8,_w)])
add12(_s,'Little things',[('ck_orr','Model of the planets on turning arms','orrery sun solar system brass science '+_k,orr8,None),('ck_gem','Tray of stones and crystals','minerals gems collection '+_k,gem8,None)],'f')
add12(_s,'Little things',[('ck_glb','Great globe of the earth in a stand','world map geography '+_k,earth8,None),('ck_sky','Great globe of the stars in a stand','sky constellations astronomy '+_k,sky8,None)])
add12(_s,'Wall art',[('ck_clk','Clock of the hours, sun and moon','astronomical wall clock sky '+_k,ast8,None)],'w')
add12(_s,'Heating and cooling',[('ck_stv','Tall tile stove in three tiers','ceramic heater warm '+_k,stv8,['#ffffff','#e6d9b8','#7aa0c0','#c98a5a','#3a3a3a'])])
KIT2+=KIT12[K88:]
