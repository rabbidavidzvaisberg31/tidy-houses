"""For the old Cairo merchant's house: turned wood screens, low divans, brass, inlay, water jugs that cool themselves, everyday food. Our own designs."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K130=len(KIT12);_k='old cairo egypt egyptian merchant '
WN=(.92,.92,.90);WD=(.40,.21,.11);WL=(.58,.33,.17);BR=(.94,.74,.38);MP=(.93,.90,.82);CL=(.74,.44,.29);DK=(.09,.08,.08);TQ=(.10,.40,.42);RD=(.56,.12,.08);GD=(.86,.62,.20);BL=(.10,.24,.44);CR=(.90,.84,.70)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def K_smooth(V,F):
    N=np.zeros_like(V);c=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    for i in range(3):np.add.at(N,F[:,i],c)
    return V,F,V[:,:2]*3
def net(m,x0,x1,y0,y1,z,p=.05,C=WL,al=True):   # a panel of turned rods with a bead at every crossing
    n=max(2,round((x1-x0)/p));k=max(2,round((y1-y0)/p));f=(lambda x,y:(x,y,z)) if al else (lambda x,y:(z,y,x))
    for i in range(1,n):x=x0+(x1-x0)*i/n;b_(m,'oak',.007,y1-y0,.007,*f(x,(y0+y1)/2),C,0)
    for j in range(1,k):y=y0+(y1-y0)*j/k;b_(m,'oak',*((x1-x0,.007,.007) if al else (.007,.007,x1-x0)),*f((x0+x1)/2,y),C,0)
    for i in range(1,n):
        for j in range(1,k):x,y=x0+(x1-x0)*i/n,y0+(y1-y0)*j/k;b_(m,'oak',*((.019,.019,.013) if al else (.013,.019,.019)),*f(x,y),C,0)
def star(m,mat,r,c,C,d=.004,k=2,**q):   # a flat star of eight points: two squares laid across each other
    for i in range(k):X_=M();b_(X_,mat,r*1.42,r*1.42,d+.0008*i,0,0,0,C,0);m.merge(X_,c,0,1.,q.get('rx',0),i*pi/4)
def fount():   # an eight-sided marble basin, inlaid, with a small jet
    m=M();n=8;o=M();R_=.76
    L(o,'stone',[(0,0),(R_,0),(R_,.20),(R_-.02,.22),(R_-.13,.22),(R_-.15,.20),(R_-.17,.05),(0,.05)],(0,0,0),(.94,.93,.90),n);m.merge(o,(0,0,0),pi/8,1.);L(m,'water',[(0,.158),(R_-.19,.158)][::-1],(0,0,0),(.62,.84,.84),32)
    ap=(R_)*cos(pi/8)
    for i in range(n):
        a=i*pi/4
        for u,C in((-.17,RD),(0,BL),(.17,RD)):o=M();b_(o,'gloss',.115,.115,.006,u,.105,ap+.002,C,0);X_=M();b_(X_,'gloss',.070,.070,.008,0,0,0,CR,0);o.merge(X_,(u,.105,ap+.002),0,1.,0,pi/4);m.merge(o,(0,0,0),a,1.)
    L(m,'stone',[(0,.05),(.055,.05),(.040,.09),(.032,.20),(.05,.26),(.15,.31),(.165,.33),(.15,.335),(.05,.30),(0,.30)],(0,0,0),(.94,.93,.90),24);L(m,'water',[(0,.318),(.115,.318)][::-1],(0,0,0),(.62,.84,.84),24);L(m,'brass',[(0,.31),(.012,.31),(.010,.36),(0,.362)],(0,0,0),BR,12)
    for i in range(6):a=i*pi/3;T(m,'water',[(0,.36,0),(.03*cos(a),.46,.03*sin(a)),(.065*cos(a),.44,.065*sin(a)),(.10*cos(a),.325,.10*sin(a))],.004,12,(.80,.92,.94))
    return m
def divan(w):   # a long low seat along a wall: a base of turned screens, a mattress, stiff back cushions
    m=M();d=.82;h=.27;zf=d/2-.03;b_(m,'oak',w,.05,d,0,h,0,WD,.008);b_(m,'oak',w,.045,d-.04,0,.045,0,WD,.006);b_(m,'matte',w-.06,.20,.02,0,.155,zf-.06,DK,.001);n=max(2,round(w/.55))
    for i in range(n+1):[b_(m,'oak',.045,h,.045,-w/2+.025+(w-.05)*i/n,h/2,z,WD,.006) for z in(zf-.01,-zf)]
    for i in range(n):net(m,-w/2+.05+(w-.05)*i/n,-w/2+(w-.05)*(i+1)/n,.07,h-.025,zf-.01)
    for s in(-1,1):b_(m,'oak',.022,.18,d-.10,s*(w/2-.03),.155,0,WL,.002)
    BW(m,'linen',w-.03,.15,d-.02,(0,h+.095,0),(.93,.90,.82),r=.04,seg=16,puff=.02);k=max(2,round(w/.70))
    for i in range(k):
        x=-w/2+(w)*(i+.5)/k;q=w/k-.03;o=M();BW(o,'canvas',q,.38,.16,(0,0,0),WN,r=.05,seg=10,puff=.035);[b_(o,'canvas',.020,.355,.166,u*q,0,0,CR,.008) for u in(-.30,-.24,.24,.30)];m.merge(o,(x,h+.355,-d/2+.12),0,1.,-.12)
    for s in(-1,1):o=M();cy(o,'canvas',.085,d*.62,(0,0,0),WN,24,rx=pi/2);[cy(o,'canvas',.087,.018,(0,0,z),CR,24,rx=pi/2) for z in(-.20,.20)];[S(o,'canvas',.022,(0,0,z*(d*.31+.008)),CR,n=10) for z in(-1,1)];m.merge(o,(s*(w/2-.10),h+.255,.09),0,1.)
    return m
def tray(R_=.44,h=.46):   # a big brass tray on a folding stand of turned wood
    m=M();L(m,'brass',[(0,h),(R_-.03,h),(R_,h+.028),(R_+.006,h+.028),(R_-.022,h-.006),(0,h-.006)],(0,0,0),BR,56)
    for r_ in(.12,.24,.34):ring(m,'brass',r_*R_/.44,.0022,(0,h+.001,0),(.70,.48,.20),44)
    for i in range(16):a=i*pi/8;S(m,'brass',.013,(.29*R_/.44*cos(a),h+.001,.29*R_/.44*sin(a)),(.72,.50,.22),sy=.12,n=8)
    star(m,'brass',.05,(0,h+.0015,0),(.72,.50,.22),.002,rx=pi/2);n=6;q=R_*.62
    for i in range(n):
        a=2*pi*i/n;b=a+2*pi/3*.82
        P=[(q*cos(a),.0,q*sin(a)),(q*cos(b),h-.012,q*sin(b))];rod(m,'oak',P[0],P[1],.012,WD,10)
        for t in(.14,.32,.5,.68,.86):p=np.array(P[0])*(1-t)+np.array(P[1])*t;S(m,'oak',.021,tuple(p),WL,sy=.9,n=10)
    return m
def lamp_(s,n=8):   # a lantern of pierced brass over colored glass, hung on chains
    m=M();f=lambda r,y:(r*s,y*s);H=1.10*s;rod(m,'brass',(0,0,0),(0,-.42*s,0),.005,BR);L(m,'brass',[(0,0),(.05,0),(.04,-.028),(0,-.03)][::-1],(0,0,0),BR,20);S(m,'brass',.024*s,(0,-.42*s,0),BR,n=12)
    pr=[(.02,-.44),(.05,-.47),(.10,-.50),(.145,-.55),(.165,-.61)];L(m,'brass',([(0,-.44*s)]+[f(*p) for p in pr]+[(0,-.61*s)])[::-1],(0,0,0),BR,n)
    y0,y1=-1.0*s,-.62*s;R1,R0=.165*s,.12*s;cols=((.82,.24,.12),(.14,.40,.56),(.88,.62,.16),(.16,.48,.32))
    L(m,'brass',[(0,y1),(R1+.016*s,y1),(R1+.016*s,y1+.022*s),(0,y1+.022*s)],(0,0,0),BR,n);L(m,'brass',[(0,y0-.06*s),(.05*s,y0-.05*s),(R0+.012*s,y0),(R0+.012*s,y0+.016*s),(0,y0+.016*s)],(0,0,0),BR,n);S(m,'brass',.022*s,(0,y0-.075*s,0),BR,n=12)
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n;p=lambda t,y,o=0.,a=a,b=b:((lambda R:((R+o)*((1-t)*cos(a)+t*cos(b)),y,(R+o)*((1-t)*sin(a)+t*sin(b))))(R0+(R1-R0)*(y-y0)/(y1-y0)))
        rod(m,'brass',p(0,y0),p(0,y1),.0065*s,BR,8)
        for j in range(3):
            u,v=y0+(y1-y0)*j/3,y0+(y1-y0)*(j+1)/3;P=np.array([p(0,u),p(1,u),p(1,v),p(0,v)]);m.add('glow',P,np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),cols[(i+j)%4]);rod(m,'brass',p(0,v),p(1,v),.004*s,BR,6)
            c=np.array(p(.5,(u+v)/2,.003));e1=np.array(p(1,(u+v)/2))-p(0,(u+v)/2);e1/=np.linalg.norm(e1);e2=np.array((0,1.,0));rr=.034*s
            for k in range(4):q=k*pi/4;d_=e1*cos(q)+e2*sin(q);rod(m,'brass',tuple(c-d_*rr*1.25),tuple(c+d_*rr*1.25),.0028*s,BR,5)
    return m
def inlay(m,w,h,c,z,k):   # squares of shell and dark wood in a row
    for i in range(k):x=c[0]-w/2+w*(i+.5)/k;X_=M();b_(X_,'gloss',h,h,.003,0,0,0,MP if i%2==0 else DK,0);m.merge(X_,(x,c[1],z),0,1.,0,pi/4)
def chest():   # a wide chest with a lid, inlaid with shell
    m=M();w,h,d=1.16,.50,.52;[b_(m,'oak',.07,.10,.07,s*(w/2-.05),.05,q*(d/2-.05),WD,.008) for s in(-1,1) for q in(-1,1)];b_(m,'oak',w,h-.10,d,0,.10+(h-.10)/2,0,WD,.010);b_(m,'oak',w+.03,.05,d+.03,0,h+.030,0,WD,.012)
    z=d/2+.002
    for y in(.145,.455):inlay(m,w-.06,.026,(0,y),z,30)
    for i in range(3):
        c=(-.37+.37*i,.30,z);b_(m,'oak',.32,.25,.006,c[0],c[1],z,WL,.001)
        for r_,C in((.105,MP),(.086,DK),(.062,MP),(.034,RD)):star(m,'gloss',r_,(c[0],c[1],z+.006+.0030*[.105,.086,.062,.034].index(r_)),C,.002)
        for x in(-.135,.135):
            for y in(-.10,.10):X_=M();b_(X_,'gloss',.030,.030,.003,0,0,0,MP,0);m.merge(X_,(c[0]+x,c[1]+y,z+.006),0,1.,0,pi/4)
    b_(m,'brass',.055,.07,.010,0,.485,z+.018,BR,.003);S(m,'brass',.012,(0,.475,z+.030),BR,n=10);return m
def cupb():   # a tall cupboard: screens of turned wood in the upper doors, carved stars below
    m=M();w,h,d=1.16,1.98,.44;b_(m,'oak',w,h-.08,d,0,.08+(h-.08)/2,0,WD,.010);b_(m,'oak',w-.06,.08,d-.05,0,.04,0,WD,.004);b_(m,'oak',w+.08,.07,d+.07,0,h+.015,.015,WD,.014);b_(m,'oak',w+.04,.04,d+.035,0,h-.04,.01,WL,.010);z=d/2
    for s in(-1,1):
        x=s*(w/4-.004);W_=w/2-.05
        b_(m,'oak',W_,1.04,.020,x,1.36,z+.010,WL,.004);b_(m,'matte',W_-.12,.92,.004,x,1.36,z+.0215,DK,0);net(m,x-W_/2+.06,x+W_/2-.06,.90,1.82,z+.028,.047,WL)
        b_(m,'oak',W_,.64,.020,x,.47,z+.010,WL,.004);[star(m,'oak',r_,(x,.47,z+.021+.004*i),C,.005) for i,(r_,C) in enumerate(((.15,WD),(.115,WL),(.07,WD)))]
        [S(m,'brass',.015,(s*.050,y,z+.036),BR,n=10) for y in(1.30,.50)]
    inlay(m,w-.10,.030,(0,.815),z+.002,26);return m
def jugs():   # porous clay jugs on a copper tray, set in a draft to cool the water inside
    m=M();b_(m,'brass',.62,.012,.24,0,.006,0,(.86,.50,.30),.004);[b_(m,'brass',.62,.026,.008,0,.018,s*.118,(.86,.50,.30),.002) for s in(-1,1)];[b_(m,'brass',.008,.026,.24,s*.307,.018,0,(.86,.50,.30),.002) for s in(-1,1)]
    for i,(x,k) in enumerate(((-.20,1.),(0,1.06),(.20,.98))):
        P=[(0,0),(.040,0),(.050,.012),(.084,.07),(.088,.105),(.070,.15),(.036,.185),(.030,.205),(.034,.27),(.043,.325),(.046,.335),(.040,.335),(.030,.27),(0,.262)];L(m,'terra',[(r*k,y*k) for r,y in P],(x,.012,0),(.80,.62,.46),30);[ring(m,'terra',r*k,.0025,(x,.012+y*k,0),(.62,.42,.28),30) for r,y in((.0875,.095),(.079,.135),(.032,.215))]
        cy(m,'brass',.042*k,.010,(x,.012+.342*k,0),BR,22);L(m,'brass',[(.040*k,0),(.030*k,.022),(.012,.034),(.006,.052),(0,.056)],(x,.012+.347*k,0),BR,20)
    return m
def hanging():   # a wall hanging in the manner of the tentmakers' street: cut cotton shapes stitched on cloth
    m=M();s=1.5;b_(m,'cotton',s,s,.010,0,0,0,BL,.002);z=.0055;t=0
    def pc(w,h,x,y,a,C,l):X_=M();b_(X_,'cotton',w,h,.0022,0,0,0,C,0);m.merge(X_,(x,y,z+.0011+.0018*l),0,1.,0,a)
    for q,W_,C in((.70,.075,RD),(.615,.030,CR)):
        for i in range(4):a=i*pi/2;pc(2*q+W_,W_,-q*sin(a),q*cos(a),a,C,0)
    for i in range(4):
        a=i*pi/2
        for k in range(9):u=-.60+.15*k;pc(.040,.040,u*cos(a)-.70*sin(a),u*sin(a)+.70*cos(a),a+pi/4,GD if k%2 else CR,1)
    for l,(r_,C) in enumerate(((.50,CR),(.455,RD),(.34,GD),(.305,BL),(.20,CR),(.17,TQ),(.085,GD))):
        for i in(0,1):pc(r_*1.414,r_*1.414,0,0,i*pi/4,C,1+l)
    for i in range(8):a=(i+.5)*pi/4;pc(.10,.10,.365*cos(a),.365*sin(a),a+pi/4,CR,3);pc(.055,.055,.365*cos(a),.365*sin(a),a+pi/4,TQ,4)
    for x in(-1,1):
        for y in(-1,1):
            for r_,C,l in((.105,CR,1),(.080,TQ,2),(.040,GD,3)):[pc(r_*1.414,r_*1.414,x*.49,y*.49,i*pi/4,C,l) for i in(0,1)]
    rod(m,'oak',(-.80,s/2+.012,-.004),(.80,s/2+.012,-.004),.014,WD,12);[S(m,'oak',.026,(x*.81,s/2+.012,-.004),WL,n=12) for x in(-1,1)];return m
def bed(w):   # a bed with a head of turned screens
    m=M();L_=2.02;z0=-L_/2+.03
    def end(z,h,y0):
        [b_(m,'oak',.07,h,.07,s*(w/2-.0),h/2,z,WD,.010) for s in(-1,1)];[S(m,'oak',.048,(s*(w/2),h+.035,z),WL,sy=1.1,n=14) for s in(-1,1)];b_(m,'oak',w,.08,.05,0,h-.08,z,WD,.010);b_(m,'oak',w,.07,.05,0,y0,z,WD,.008);n=3 if w>1.3 else 2;q=w/n
        for i in range(1,n):b_(m,'oak',.05,h-.10-y0,.045,-w/2+q*i,(h-.08+y0)/2,z,WD,.006)
        for i in range(n):net(m,-w/2+q*i+.03,-w/2+q*(i+1)-.03,y0+.035,h-.12,z,.056)
    end(z0,1.20,.52);end(-z0,.66,.26);[b_(m,'oak',.05,.16,L_-.06,s*(w/2-.02),.30,0,WD,.008) for s in(-1,1)];b_(m,'oak',w-.05,.03,L_-.08,0,.30,0,WL,.002)
    BW(m,'cotton',w-.06,.20,L_-.12,(0,.42,0),WN,r=.06,seg=14,puff=.02);BW(m,'linen',w+.0,.07,L_*.64,(0,.525,L_*.145),WN,r=.03,seg=14,puff=.02);BW(m,'cotton',w+.01,.05,.32,(0,.560,-L_*.165),CR,r=.02,seg=12,puff=.012);n=2 if w>1.3 else 1
    for z in(.18,.26,.70,.78):b_(m,'cotton',w+.012,.03,.030,0,.556,z,CR,.010)
    for i in range(n):x=(i-(n-1)/2)*w*.47;BW(m,'cotton',w*.44 if n>1 else w*.72,.15,.42,(x,.60,-L_/2+.34),WN,r=.06,seg=10,puff=.07)
    return m
def coffee():   # small long-handled pots, a bowl of ground coffee, cups without handles, on a brass tray
    m=M();L(m,'brass',[(0,0),(.20,0),(.215,.014),(.220,.014),(.205,-.0),(0,.004)][:4]+[(.200,.005),(0,.005)],(0,0,0),BR,44)
    for x,z,k,a in((-.085,-.05,1.,.5),(.035,-.10,.78,.2)):L(m,'brass',[(0,0),(.036*k,0),(.041*k,.012),(.036*k,.050*k),(.026*k,.072*k),(.032*k,.092*k),(.029*k,.092*k),(.023*k,.072*k),(0,.066*k)],(x,.005,z),(.86,.50,.28),26);T(m,'oak',[(x+.030*k*cos(a),.005+.080*k,z-.030*k*sin(a)),(x+.09*cos(a),.10*k+.012,z-.09*sin(a)),(x+.17*cos(a),.115*k+.018,z-.17*sin(a))],.006,12,WD)
    for x,z in((-.10,.09),(-.01,.12),(.08,.09)):L(m,'ceramic',[(0,0),(.018,0),(.030,.040),(.032,.050),(.029,.050),(.026,.040),(0,.038)],(x,.005,z),WN,24);cy(m,'gloss',.026,.002,(x,.047,z),(.14,.07,.04),20);ring(m,'gloss',.0315,.0014,(x,.053,z),(.16,.36,.56),24)
    L(m,'brass',[(0,0),(.028,0),(.034,.05),(.024,.062),(0,.064)],(.125,.005,.0),BR,22);L(m,'brass',[(.022,.062),(.012,.085),(.004,.095),(0,.096)],(.125,.005,0),BR,18);return m
def koshari():   # rice, lentils, macaroni and chickpeas under tomato sauce and fried onions
    m=M();r=rnd(4);R_=.150;L(m,'ceramic',[(0,0),(.075,0),(.080,.012),(.135,.055),(R_,.078),(R_-.006,.080),(.125,.056),(0,.050)],(0,0,0),WN,40);ring(m,'gloss',R_-.004,.003,(0,.080,0),(.12,.32,.46),40);L(m,'matte',[(0,.05),(.130,.062),(.110,.080),(.06,.095),(0,.100)],(0,0,0),(.66,.46,.28),30)
    h=lambda q:.100-.036*(q/.125)**2
    for i in range(150):a=i*2.4;q=.122*((i+.5)/150)**.5;C=((.88,.78,.58),(.34,.20,.12),(.90,.80,.60),(.36,.22,.12))[i%4];S(m,'matte',.0052,(q*cos(a),h(q),q*sin(a)),C,sy=.6,n=5)
    for i in range(34):a=r.uniform(0,6.28);q=.118*r.uniform(.15,1)**.5;o=M();cy(o,'matte',.0050,.022,(0,0,0),(.92,.80,.54),8,rz=pi/2);m.merge(o,(q*cos(a),h(q)+.004,q*sin(a)),r.uniform(0,3),1.,0,r.uniform(-.3,.3))
    for i in range(14):a=r.uniform(0,6.28);q=.11*r.uniform(.1,1)**.5;S(m,'matte',.0078,(q*cos(a),h(q)+.006,q*sin(a)),(.86,.66,.36),n=8)
    L(m,'gloss',[(0,.090),(.060,.092),(.055,.100),(.030,.106),(0,.107)],(0,0,0),(.66,.14,.05),22)
    for i in range(46):a=r.uniform(0,6.28);q=.050*r.uniform(0,1)**.5;b=r.uniform(0,3);x,y,z=q*cos(a),.108+r.uniform(0,.016),q*sin(a);T(m,'matte',[(x-.013*cos(b),y,z-.013*sin(b)),(x,y+.005,z+.003),(x+.013*cos(b),y-.002,z+.013*sin(b))],.0018,6,(.46,.22,.08))
    return m
def loaves():   # round flat loaves on a crate of palm ribs, straight from the bakery
    m=M();r=rnd(5);w,d=.92,.56;C=(.78,.62,.38)
    for q in(-1,1):[b_(m,'oak',w,.018,.024,0,y,q*(d/2-.012),C,.004) for y in(.012,.095)]
    for q in(-1,1):[b_(m,'oak',.024,.018,d,q*(w/2-.012),y,0,C,.004) for y in(.030,.113)]
    for i in range(9):b_(m,'oak',.022,.014,d-.03,-w/2+.05+(w-.10)*i/8,.028,0,C,.004)
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.016,.12,.016,s*(w/2-.012),.062,q*(d/2-.012),C,.003)
        [b_(m,'oak',.012,.10,.012,-w/2+.12+(w-.24)*i/5,.055,s*(d/2-.012),C,.002) for i in range(6)]
    for l in range(3):
        for i in range(4):
            for j in range(2):x,z=-.315+.21*i+r.uniform(-.012,.012)+.03*(l%2),-.12+.24*j+r.uniform(-.01,.01);k=r.uniform(.94,1.04);L(m,'matte',[(0,0),(.088*k,0),(.102*k,.012),(.090*k,.026),(.05*k,.033),(0,.035)],(x-.015,.036+.033*l,z),(.80*k,.60*k,.36*k),22);[S(m,'matte',.013,(x-.015+r.uniform(-.05,.05),.066+.033*l,z+r.uniform(-.05,.05)),(.52,.32,.16),sy=.25,n=7) for _ in range(4)]
    return m
def mangoes():   # a palm rib crate of mangoes
    m=M();r=rnd(8);w,h,d=.50,.24,.34;C=(.78,.62,.38);[b_(m,'oak',.020,h,.020,s*(w/2-.012),h/2,q*(d/2-.012),C,.004) for s in(-1,1) for q in(-1,1)]
    for y in(.014,.075,.135,.195):[b_(m,'oak',w,.016,.018,0,y,q*(d/2-.010),C,.004) for q in(-1,1)];[b_(m,'oak',.018,.016,d,s*(w/2-.010),y+.014,0,C,.004) for s in(-1,1)]
    [b_(m,'oak',.030,.010,d-.03,-w/2+.04+(w-.08)*i/7,.024,0,C,.003) for i in range(8)]
    for l in range(3):
        for i in range(5):
            for j in range(3):
                if l==0 and 0<i<4 and j==1:continue
                g_=r.uniform(0,1);o=M();L(o,'matte',[(0,-.062),(.018,-.057),(.036,-.036),(.043,-.008),(.040,.022),(.027,.048),(.010,.059),(0,.060)],(0,0,0),(.74-.50*g_,.30-.02*g_,.05+.02*g_),16);S(o,'matte',.0045,(0,.061,0),(.30,.18,.08),n=6);m.merge(o,(-.170+.085*i+r.uniform(-.006,.006),.070+.064*l,-.092+.092*j+r.uniform(-.006,.006)),r.uniform(-.5,.5)+(pi if (i+j)%2 else 0),1.,pi/2+r.uniform(-.2,.2))
    return m
def oud():   # a pear-shaped lute with a bent-back peg box, on a small stand
    m=M();o=M();n=40;sh=lambda t:.178*(np.sin(pi*min(t,.999)**.62)**.72)*(1-.10*t)
    ts=np.linspace(0,1,n);Ln=.50;V=[];F=[];k=14
    for t in ts:
        w=max(sh(t),.018 if t>.5 else .001)
        for j in range(k+1):a=pi*j/k;V.append((w*cos(a),Ln*t,-.92*w*sin(a)))
    V=np.array(V);N_=k+1
    for i in range(n-1):
        for j in range(k):
            a=i*N_+j;f=[(a,a+N_,a+1),(a+1,a+N_,a+N_+1)];F+=f
    F=np.array(F);nn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);
    if nn[:,2].sum()>0:F=F[:,[0,2,1]]
    Ck=np.array([(WL if (j//2)%2 else WD) for _ in ts for j in range(k+1)],float);o.add('oak',*K_smooth(V,F),Ck)
    P=[];Q=[]
    for i,t in enumerate(ts):w=max(sh(t),.018 if t>.5 else .001);P+=[(-w,Ln*t,.0),(w,Ln*t,.0)]
    for i in range(n-1):a=2*i;Q+=[(a,a+1,a+2),(a+1,a+3,a+2)]
    o.add('oak',np.array(P),np.array(Q),np.array(P)[:,:2]*3,(.92,.74,.48))
    for x,y,r_ in((0,.285,.052),(-.068,.215,.022),(.068,.215,.022)):cy(o,'gloss',r_,.003,(x,y,.001),DK,28,rx=pi/2);ring(o,'gloss',r_+.004,.003,(x,y,.002),MP,28,rx=pi/2)
    b_(o,'oak',.13,.014,.010,0,.095,.005,WD,.003);b_(o,'oak',.040,.24,.024,0,.60,-.008,WD,.005);b_(o,'oak',.036,.30,.004,0,.55,.006,DK,.001);X_=M();b_(X_,'oak',.032,.17,.020,0,.085,0,WD,.004);[rod(X_,'oak',(-.045,.03+.025*i,0),(.045,.03+.025*i,0),.0045,DK,8) for i in range(6)];o.merge(X_,(0,.715,-.012),0,1.,-1.15)
    for i in range(6):rod(o,'alu',(-.030+.012*i,.10,.012),(-.013+.0052*i,.715,.010),.0007,(.90,.88,.82),4)
    m.merge(o,(0,.115,.045),0,1.,-.20)
    for s in(-1,1):T(m,'oak',[(s*.13,0,.16),(s*.11,.09,.09),(s*.10,.13,-.02),(s*.09,.02,-.16),(s*.09,0,-.17)],.010,16,DK);rod(m,'oak',(s*.11,.105,.115),(s*.11,.125,.05),.012,DK,10)
    rod(m,'oak',(-.105,.115,.03),(.105,.115,.03),.010,DK,10);return m
_n='Old Cairo';_1=['#ffffff'];_c=['#ffffff','#b5503c','#3f6b62','#c79a4a','#46607f','#8a4a5c']
add12(_n,'Seating',[('eg_div','Long low divan on turned wood screens','couch sofa bench seat cushion '+_k,lambda:divan(2.24),_c),('eg_dv2','Short low divan on turned wood screens','couch sofa bench seat cushion '+_k,lambda:divan(1.50),_c)])
add12(_n,'Tables',[('eg_trn','Brass tray on a folding turned stand','coffee table round tray '+_k,tray,_1)])
add12(_n,'Lamps',[('eg_lan','Large lantern of pierced brass and colored glass','ceiling lamp hanging light '+_k,lambda:lamp_(1.25),_1),('eg_ln2','Small lantern of pierced brass and colored glass','ceiling lamp hanging light '+_k,lambda:lamp_(.72),_1)],'c')
add12(_n,'Storage',[('eg_che','Chest inlaid with shell','trunk box blanket '+_k,chest,_1),('eg_cup','Cupboard with turned wood screens','cabinet wardrobe closet armoire '+_k,cupb,_1)])
add12(_n,'Beds',[('eg_bed','Bed with a head of turned screens','double bed bedroom '+_k,lambda:bed(1.62),_c),('eg_be1','Single bed with a head of turned screens','bed bedroom '+_k,lambda:bed(1.02),_c)])
add12(_n,'Little things',[('eg_jug','Clay water jugs on a tray','drinking water cool pitcher '+_k,jugs,_1),('eg_cof','Coffee tray with long-handled pots','coffee cups tray '+_k,coffee,_1)])
add12(_n,'Food',[('eg_kos','Bowl of koshari','rice lentils macaroni chickpeas dinner lunch '+_k,koshari,_1),('eg_brd','Bakery crate of flat loaves','bread pita baladi '+_k,loaves,_1),('eg_man','Palm rib crate of mangoes','fruit mango '+_k,mangoes,_1)])
add12(_n,'Music',[('eg_oud','Oud on a stand','lute string instrument music '+_k,oud,_1)])
add12(_n,'Outdoors',[('eg_fnt','Eight-sided inlaid fountain','water basin court pool '+_k,fount,_1)])
add12(_n,'Wall art',[('eg_tnt','Stitched cotton hanging with stars','textile wall hanging quilt applique '+_k,hanging,_1)],'w')
LAMP.update(eg_lan=(-.98,1.5),eg_ln2=(-.56,1.0))
KIT2+=KIT12[K130:]
