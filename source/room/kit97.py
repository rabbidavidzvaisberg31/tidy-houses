"""For the painted row house: golden oak with rows of turned spindles, green tiles, painted harbor chests, poppies in colored glass, hills in fog. All our own drawing."""
from math import sin,cos,pi,hypot
K97=len(KIT12);_k='painted row house bay window golden oak spindles 1890s '
O_=(1.0,.90,.72);OD=(.74,.56,.38);GR_=(.30,.46,.38);BR_=(.84,.62,.26);WH=(.95,.93,.88)
_T0=T;_S0=S
def S(m,mat,r,c,C=(1,1,1),n=12):return _S0(m,mat,r,c,C,n=n)
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=O_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)   # foot at y
def spn(m,x0,x1,y,h,z,n,r=.010,C=O_,ax='x',mat='oak'):spn6(m,x0,x1,y,h,z,n,r,C,ax,mat)
def leg(m,x,z,h,r=.030,y=0,C=O_,mat='oak'):L(m,mat,[(0,0),(r*.55,0),(r*.60,.03*h),(r*.95,.07*h),(r*.62,.12*h),(r*.70,.16*h),(r*1.0,.60*h),(r*.70,.66*h),(r*1.15,.72*h),(r*.80,.78*h),(r*1.1,.82*h),(r*1.1,h),(0,h)],(x,y,z),C,n=6 if r<.017 else 10)
def slab(m,mat,Q,y0,y1,C):   # a flat outline (x,z) with a thickness
    from shapely.geometry import Polygon
    from shapely import constrained_delaunay_triangles as cdt
    Q=np.array(Q,float);n=len(Q);A=.5*(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]).sum()
    if A>0:Q=Q[::-1]
    for i in range(n):
        a,b=Q[i],Q[(i+1)%n];t=(b-a)/hypot(*(b-a));o=(-t[1],t[0]);P=np.array([(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])]);F=np.array([[0,1,2],[0,2,3]]);N=(o[0],0,o[1]);v=np.cross(P[1]-P[0],P[2]-P[0])@np.array(N);F=F if v>0 else F[:,::-1];m.add(mat,P,F,np.c_[P[:,0]+P[:,2],P[:,1]],C,np.tile(N,(4,1)))
    for y,s in((y1,1),(y0,-1)):
        P=[];G=[]
        for g in cdt(Polygon(Q)).geoms:k=len(P);P+=list(np.array(g.exterior.coords)[:3]);G.append([k,k+1,k+2])
        P=np.array(P);G=np.array(G);V=np.c_[P[:,0],np.full(len(P),y),P[:,1]];v=np.cross(V[G[:,1]]-V[G[:,0]],V[G[:,2]]-V[G[:,0]])[:,1]*s;G=np.where((v<0)[:,None],G[:,::-1],G);m.add(mat,V,G,P,C,np.tile((0.,s,0),(len(P),1)))
def _bay(e,d):   # the outline of the bench: e in from the walls of the bay, d deep; open toward the room (+z)
    # the bay as seen by the bench: straight wall 2.06 long at z=0, cheeks slanting out to 3.30 at z=1.0
    n=1/hypot(1,.62);k=(1-.62*n)/n if 0 else None
    def ln(t):   # line t in from the three walls: its two corners and its two ends
        s=.62;c=hypot(1,s);x0=1.03+0;f=lambda z:x0+s*z-t*c;return [(-f(.94),.94),(-f(t),t),(f(t),t),(f(.94),.94)]
    a,b=ln(e),ln(e+d);return a+b[::-1]
def sfbay():   # a window seat that follows the three walls of a slanted bay
    m=M();slab(m,'oak',_bay(.045,.40),.03,.355,O_);slab(m,'oak',_bay(.035,.43),.0,.05,OD);slab(m,'oak',_bay(.030,.445),.355,.385,O_)
    b=_bay(.045,.40);S_=[(np.array(b[4+i]),np.array(b[5+i])) for i in range(3)]
    for p,q in S_:   # carved panels and spindles on the faces toward the room
        v=q-p;l=hypot(*v);t=v/l;o=np.array([-t[1],t[0]]);o=o if o@(np.array([0,.9])-(p+q)/2)>0 else -o;k=max(1,round(l/.42));a=np.arctan2(-t[1],t[0]);f=l/k
        for i in range(k):
            c=p+t*(f*(i+.5))+o*.004;u=M();[bx6(u,'oak',f-.10,.028,.014,0,y,.006,O_) for y in(.075,.30)];[bx6(u,'oak',.028,.25,.014,s*(f/2-.064),.076,.006,O_) for s in(-1,1)];spn6(u,-f/2+.08,f/2-.08,.103,.197,.008,max(3,round((f-.16)/.045)),.009,OD,'x','oak');m.merge(u,(c[0],0,c[1]),ry=a if (np.array([sin(a),cos(a)])@o)>0 else a+pi)
    for t,y0,y1 in((.0,.385,.455),(.012,.455,.475)):slab(m,'velvet',_bay(.055+t,.405-2*t),y0,y1,(1,1,1))
    return m
def _fire(m,z,w=.56):   # a coal grate that burns
    IR=(.08,.08,.085);bx6(m,'black',w,.02,.20,0,.12,z,IR);[T(m,'black',[(-w/2+.02,.15+.042*j,z+.09),(-w/2+.08,.15+.042*j,z+.13),(w/2-.08,.15+.042*j,z+.13),(w/2-.02,.15+.042*j,z+.09)],.007,IR,6) for j in range(4)];g=rnd(11)
    for i in range(40):x,q=g.uniform(-w*.38,w*.38),g.uniform(-.07,.08);y=.165+.15*g.rand()*(1-abs(x)*2.4);hot=g.rand()<.45;S(m,'glow' if hot else 'matte',.030+.014*g.rand(),(x,y,z+q),(1,.45+.3*g.rand(),.15) if hot else (.05,.045,.045),n=6)
def sfman():   # golden oak mantel with green tiles, columns, and small shelves round a mirror
    m=M();W=1.60;Dd=.34;[ob(m,.22,1.10,Dd-.06,s*.69,0,-.03) for s in(-1,1)];ob(m,W-.02,.30,Dd-.06,0,.84,-.03);bx6(m,'black',.72,.62,.02,0,.0,-.15,(.09,.09,.10));[bx6(m,'black',.02,.62,.22,s*.35,0,-.05,(.09,.09,.10)) for s in(-1,1)]
    g=rnd(5)   # a surround of small glazed tiles
    bx6(m,'ceramic',1.16,.86,.006,0,0,.063,(.78,.76,.70)) if 0 else None;[bx6(m,'matte',.21,.84,.05,s*.475,0,.02,(.70,.68,.62)) for s in(-1,1)];bx6(m,'matte',.74,.22,.05,0,.62,.02,(.70,.68,.62))
    for i in range(16):
        for j in range(12):
            x=-.58+.0725*(i+.5);y=.07*(j+.5)
            if abs(x)<.37 and y<.63:continue
            k=g.uniform(.80,1.12);pbx(m,'gloss',.068,.064,.006,(x,y,.049),(GR_[0]*k,GR_[1]*k,GR_[2]*k))
    _fire(m,-.03);bx6(m,'brass',.76,.03,.02,0,.625,.055,BR_);[bx6(m,'brass',.03,.63,.02,s*.365,0,.055,BR_) for s in(-1,1)];[S(m,'brass',.016,(s*.365,.64,.068),BR_,10) if 0 else None for s in(-1,1)]
    for s in(-1,1):leg(m,s*.69,.115,.98,.038,.06);ob(m,.12,.06,.12,s*.69,0,.115);ob(m,.13,.05,.13,s*.69,1.04,.115)
    ob(m,W+.12,.045,Dd+.08,0,1.09,.0);ob(m,W+.04,.03,Dd+.02,0,1.062,.0,OD);spn(m,-.55,.55,.90,.13,.122,24,.010,OD);[ob(m,1.12,.02,.03,0,y,.122) for y in(.885,1.03)]
    z=-Dd/2+.05;H=1.135;ob(m,W-.08,1.12,.03,0,H,z-.03);bx6(m,'mirror',.78,.74,.006,0,H+.14,z-.012,(1,1,1));[ob(m,.05,.84,.03,s*.415,H+.09,z) for s in(-1,1)];[ob(m,.88,.05,.03,0,H+y,z) for y in(.09,.88)]
    for s in(-1,1):   # little shelves on turned posts at both sides of the glass
        for y in(.34,.66):ob(m,.32,.022,.17,s*.60,H+y,z+.065);spn(m,s*.60-.14,s*.60+.14,H+y+.022,.05,z+.14,7,.006,OD);ob(m,.30,.012,.014,s*.60,H+y+.072,z+.14)
        [leg(m,s*x,z+.13,.32,.014,H+y) for x in(.465,.735) for y in(.02,.345)]
    ob(m,W+.02,.05,.20,0,H+1.0,z+.06);spn(m,-.74,.74,H+1.05,.09,z+.13,30,.008,OD);ob(m,W-.06,.02,.03,0,H+1.14,z+.13);[L(m,'oak',[(0,0),(.03,0),(.022,.02),(.036,.06),(.02,.10),(.008,.14),(0,.15)],(s*.77,H+1.05,z+.13),O_,n=14) for s in(-1,1)]
    P=[(-.40,0),(.40,0)]+[(.40*cos(t),.02+.24*sin(t)) for t in np.linspace(0,pi,15)];upr(m,'oak',np.array(P)+[0,H+1.05],z-.02,.03,O_)
    for i in range(11):t=pi*(i+.5)/11;pbx(m,'oak',.028,.15,.012,(.23*cos(t),H+1.08+.15*sin(t),z+.012),OD) if 0 else T(m,'oak',[(.09*cos(t),H+1.07+.06*sin(t),z+.012),(.34*cos(t),H+1.07+.19*sin(t),z+.012)],.011,OD,6)
    sun6(m,0,H+1.075,z+.022,.055,BR_);return m
def sfscr():   # a folding screen: turned spindles above, pleated cloth below
    m=M();H=1.75;w=.56
    for k,(x,z,a) in enumerate(((-.52,.0,.42),(0,.0,-.42),(.52,.0,.42))):
        u=M();[leg(u,s*(w/2-.02),0,H,.020) for s in(-1,1)];[ob(u,w-.04,.035,.024,0,y,0) for y in(.12,.98,1.02,1.30,1.62)];spn(u,-w/2+.05,w/2-.05,1.335,.285,0,9,.011,OD);[T(u,'oak',[(-w/2+.05+q*(w-.10)/4,1.055,0),(-w/2+.05+(q+1)*(w-.10)/4,1.30,0)],.007,OD) for q in range(4)];[T(u,'oak',[(-w/2+.05+(q+1)*(w-.10)/4,1.055,0),(-w/2+.05+q*(w-.10)/4,1.30,0)],.007,OD) for q in range(4)]
        n=33;xs=np.linspace(-w/2+.035,w/2-.035,n);zz=.010*np.sin(np.arange(n)*pi/2)
        for s in(1,-1):
            P=np.concatenate([np.c_[xs,np.full(n,y),zz+s*.002] for y in(.155,.98)]);i=np.arange(n-1);F=np.r_[np.c_[i,i+1,n+i+1],np.c_[i,n+i+1,n+i]];F=F if s>0 else F[:,::-1];dz=np.gradient(zz,xs);N=np.c_[-dz,0*dz,np.ones(n)]*s;N/=np.linalg.norm(N,axis=1,keepdims=True);m0=u;m0.add('linen',P,F,P[:,:2],(1,1,1),np.r_[N,N])
        [S(u,'oak',.026,(s*(w/2-.02),H+.012,0),O_,12) for s in(-1,1)];m.merge(u,(x,0,z),ry=a)
    return m
def sfbed():   # a big bed: a tall headboard with a rising sun of turned rays
    m=M();W=1.66;Lb=2.08;zb=-Lb/2+.04;[leg(m,s*(W/2-.04),zb,1.62,.045) for s in(-1,1)];[L(m,'oak',[(0,0),(.05,0),(.03,.03),(.055,.08),(.035,.13),(.012,.17),(0,.18)],(s*(W/2-.04),1.62,zb),O_,n=16) for s in(-1,1)]
    ob(m,W-.10,.62,.035,0,.34,zb);[ob(m,W-.10,.05,.06,0,y,zb) for y in(.32,.94,1.02,1.50)];spn(m,-W/2+.12,W/2-.12,.985,.04,zb,26,.007,OD);[ob(m,.44,.44,.012,x,.42,zb+.022,OD) for x in(-.50,0,.50)];[ob(m,.36,.36,.012,x,.46,zb+.030) for x in(-.50,0,.50)];[sun6(m,x,.64,zb+.0375,.075,BR_) for x in(-.50,0,.50)]
    for i in range(17):   # the rays
        t=pi*(i+.5)/17;l=min(.70,(.42)/max(sin(t),.01),(.72)/max(abs(cos(t)),.01));T(m,'oak',[(.12*cos(t),1.075+.12*sin(t),zb),(l*cos(t),1.075+l*sin(t),zb)],.011,O_ if i%2 else OD)
    P=[(-.13,0),(.13,0)]+[(.13*cos(t),.13*sin(t)) for t in np.linspace(0,pi,13)];upr(m,'oak',np.array(P)+[0,1.07],zb-.015,.045,OD);P=[(-W/2+.02,0),(W/2-.02,0),(W/2-.02,.05),(.42,.12),(.30,.24),(0,.30),(-.30,.24),(-.42,.12),(-W/2+.02,.05)];upr(m,'oak',np.array(P)+[0,1.55],zb-.022,.045,O_);sun6(m,0,1.70,zb+.026,.075,BR_)
    zf=Lb/2-.04;[leg(m,s*(W/2-.04),zf,.80,.042) for s in(-1,1)];[S(m,'oak',.045,(s*(W/2-.04),.83,zf),O_,16) for s in(-1,1)];[ob(m,W-.10,.05,.05,0,y,zf) for y in(.32,.68)];spn(m,-W/2+.12,W/2-.12,.37,.31,zf,19,.013,O_);[ob(m,.035,.16,Lb-.10,s*(W/2-.045),.28,0) for s in(-1,1)]
    q_=lambda mt,w_,h_,d_,c_,C:BW(m,mt,w_,h_,d_,c_,C,r=min(.045,h_*.42),seg=.16,puff=.012,wr=.004);q_('linen',W-.13,.24,Lb-.13,(0,.50,0),WH);q_('cotton',W-.02,.085,1.38,(0,.635,.27),(1,1,1));q_('linen',W-.03,.03,.30,(0,.685,-.36),WH)
    for s in(-1,1):o=M();BW(o,'cotton',.68,.16,.44,(0,0,0),WH,r=.06,seg=.09,puff=.05,wr=.004);m.merge(o,(s*.38,.76,-.72),rx=-.45)
    BW(m,'velvet',.50,.13,.30,(0,.80,-.50),(1,1,1),r=.05,seg=.08,puff=.05,wr=.003);return m
def sffan():   # a light chair whose back opens like a fan
    m=M();ob(m,.46,.035,.43,0,.415,0);[leg(m,x*.19,z,.42,.020) for x in(-1,1) for z in(-.17,.18)];[T(m,'oak',[(-.19,y,.18),(.19,y,.18)],.008,OD) for y in(.14,.20)];[T(m,'oak',[(s*.19,.17,-.17),(s*.19,.17,.18)],.008,OD) for s in(-1,1)]
    cush(m,.41,.055,.38,(0,.475,.005),'velvet',.02,C=(1,1,1));b=lambda u,v:(u,.45+v,-.19-.20*v)   # the back leans
    n=11;c=[b(.50*sin(t)*.60,.10+.50*cos(t)*(1.0)) for t in np.linspace(-1.05,1.05,n)]
    for i,t in enumerate(np.linspace(-1.05,1.05,n)):p=b(.05*sin(t),.0);q=b(.30*sin(t),.10+.50*cos(t));T(m,'oak',[p,q],.0075,OD if i%2 else O_)
    a=np.linspace(-1.12,1.12,19);T(m,'oak',[b(.30*sin(t),.10+.50*cos(t)) for t in a],.019,O_,8);T(m,'oak',[b(.17*sin(t),.06+.27*cos(t)) for t in a],.011,O_,8);[S(m,'oak',.024,b(.30*sin(t),.10+.50*cos(t)),O_,12) for t in(-1.12,0,1.12)]
    [T(m,'oak',[(s*.19,.44,-.19),b(s*.265,.32)],.012,O_) for s in(-1,1)];return m
def sfpop():   # a hanging panel of colored glass: poppies on a hill, held by dark lines
    m=M();W,H=.62,.80;LD=(.10,.10,.11);z=0;[bx6(m,'black',W,.018,.02,0,y,z,LD) for y in(0,H-.018)];[bx6(m,'black',.018,H,.02,s*(W/2-.009),0,z,LD) for s in(-1,1)]
    def pan(Q,C,mat='shade'):
        from shapely.geometry import Polygon
        q=np.array(Q,float);upr(m,mat,q,z-.003,.006,C,r=.0) 
    w=W/2-.018;hz=.34
    sk=[(.72,.86,.92),(.80,.90,.93),(.95,.90,.78),(.98,.84,.62)]
    for i in range(4):y0=hz+.02+(H-.018-hz-.02)*(3-i)/4;y1=hz+.02+(H-.018-hz-.02)*(4-i)/4;[pan([(a+.003,y0+.003),(b-.003,y0+.003),(b-.003,y1-.003),(a+.003,y1-.003)],tuple(c*k for c in sk[i])) for a,b,k in((-w,-w/3,1.),(-w/3,w/3,.96),(w/3,w,1.02))];bx6(m,'black',2*w,.006,.012,0,y0-.003,z,LD)
    [bx6(m,'black',.006,H-hz-.04,.012,s*w/3,hz+.02,z,LD) for s in(-1,1)]
    f=lambda x:hz-.02+.05*sin(x*7+1)
    xs=np.linspace(-w,w,7);[pan([(a,.02),(b,.02),(b,f(b)),(a,f(a))],((.42,.60,.34),(.50,.66,.38),(.38,.56,.36))[i%3]) for i,(a,b) in enumerate(zip(xs,xs[1:]))];T(m,'black',[(x,f(x)+.004,z) for x in np.linspace(-w,w,20)],.006,LD);[bx6(m,'black',.006,f(x)-.02,.012,x,.02,z,LD) for x in xs[1:-1]]
    pan([(.16+.05*cos(t),.68+.05*sin(t)) for t in np.linspace(0,2*pi,16,endpoint=False)],(1.,.80,.36)) if 0 else None
    for x,y,r,d in((-.17,.43,.085,0),(.05,.53,.10,.3),(.19,.36,.08,-.2),(-.05,.24,.075,.1)):   # the flowers: four petals each, a dark heart
        T(m,'black',[(x,y-.02,z+.006),(x*.9+.01,y*.5,z+.006),(x*.8,.02,z+.006)],.0045,(.16,.30,.16))
        for k in range(4):
            a=d+pi/4+k*pi/2;c=np.array([x+.50*r*cos(a),y+.50*r*sin(a)]);e=[c+r*.56*np.array([cos(t),sin(t)]) for t in np.linspace(0,2*pi,12,endpoint=False)];o=M();upr(o,'shade',np.array(e),0,.006,(1.,.46+.05*k,.12),r=.0);m.merge(o,(0,0,z+.004+.0012*k));T(m,'black',[(*p,z+.011+.0012*k) for p in e+[e[0]]],.0032,LD,5)
        S(m,'black',.016,(x,y,z+.014),(.12,.09,.05),10)
    [T(m,'brass',[(s*(W/2-.06),H,0),(0,H+.26,0)],.002,BR_,5) for s in(-1,1)];S(m,'brass',.012,(0,H+.26,0),BR_,10);return m
def sftrm():   # a toy tram for steep hills, with open benches at both ends
    m=M();R_=(.62,.16,.13);C_=(.95,.89,.74);bx6(m,'gloss',.34,.022,.115,0,.030,0,(.30,.20,.14));bx6(m,'gloss',.15,.052,.100,0,.052,0,R_);bx6(m,'gloss',.152,.006,.102,0,.104,0,BR_);bx6(m,'oak',.15,.05,.096,0,.110,0,O_)
    for s in(-1,1):[bx6(m,'clear',.034,.036,.002,x,.117,s*.049,(1,1,1)) for x in(-.046,0,.046)]
    bx6(m,'gloss',.35,.010,.125,0,.166,0,C_);bx6(m,'gloss',.24,.014,.070,0,.176,0,R_);[bx6(m,'gloss',.30,.004,.004,0,.172,s*.056,R_) for s in(-1,1)]
    for s in(-1,1):
        [cy(m,'brass',.0028,.126,(s*.155,.042,q),BR_,n=6) for q in(-.052,.052)];[bx6(m,'oak',.070,.006,.026,s*.118,.066,q,O_) for q in(-.030,.030)];[bx6(m,'oak',.070,.030,.005,s*.118,.072,q*.35,O_) for q in(-.03,.03)];bx6(m,'gloss',.012,.045,.10,s*.166,.045,0,C_);S(m,'glow',.007,(s*.176,.088,0),(1,.85,.5),8);[cy(m,'steel',.017,.008,(s*.085,.017,q-.004),(.35,.35,.37),rx=pi/2,n=16) for q in(-.045,.045)]
    bx6(m,'oak',.40,.010,.16,0,0,0,OD);[bx6(m,'steel',.39,.004,.006,0,.010,q,(.6,.6,.62)) for q in(-.042,.042)];L(m,'brass',[(0,0),(.012,0),(.010,.008),(.005,.014),(0,.015)],(0,.190,0),BR_,n=12);return m
def _house(m,x,w,C,T_,h=.30,flip=1):   # one narrow painted front
    d=.13;bx6(m,'card',w-.004,h,d,x,.018,0,C,r=.002);gx=x-flip*w*.18;g=.13;P=np.array([(-w/2,0),(w/2,0),(0,g)]);upr(m,'card',P+[x,.018+h],-d/2,d,C,r=.0)
    for s in(-1,1):o=M();bx6(o,'matte',hypot(w/2,g)+.012,.006,d+.022,0,0,0,(.27,.26,.28));m.merge(o,(x+s*w/4,.018+h+g/2-.001,0),rz=-s*np.arctan2(g,w/2))
    for y in(.05,.155,):   # the bay, slanted, over two floors
        Q=[(gx-.040,d/2-.002),(gx-.022,d/2+.024),(gx+.022,d/2+.024),(gx+.040,d/2-.002)];slab(m,'card',Q,.018+y-.02,.018+y+.085,C);slab(m,'card',[(a+(a-gx)*.16,b+(.004 if b>d/2 else 0)) for a,b in Q],.018+y+.080,.018+y+.090,T_);[bx6(m,'gloss',.015,.052,.002,gx+q,.018+y+.012,d/2+.024,(.20,.26,.32)) for q in(-.011,.011)]
    dx=x+flip*w*.27;bx6(m,'card',.030,.072,.003,dx,.018+.045,d/2,(.35,.20,.12));bx6(m,'card',.044,.008,.030,dx,.018+.125,d/2+.012,T_);[cy(m,'card',.0022,.08,(dx+q,.063,d/2+.024),T_,n=6) for q in(-.018,.018)];[bx6(m,'card',.040,.0085*(5-i),.011,dx,.018,d/2+.005+.010*i,(.80,.78,.74)) for i in range(5)]
    bx6(m,'gloss',.018,.045,.002,x,.018+h+.012,d/2,(.20,.26,.32));bx6(m,'card',w-.002,.012,.010,x,.018+h-.006,d/2+.003,T_);[T(m,'card',[(x+.012*cos(t),.018+h+.068+.012*sin(t),d/2+.002),(x+.030*cos(t),.018+h+.068+.022*sin(t),d/2+.002)],.0016,T_,4) for t in np.linspace(.2,pi-.2,7)];bx6(m,'gloss',.017,.044,.002,dx,.018+.185,d/2,(.20,.26,.32))
def sfmod():   # three painted houses on a steep street
    m=M();n=[((.55,.68,.72),WH),((.86,.66,.44),(.96,.94,.88)),((.64,.50,.62),WH)];bx6(m,'oak',.56,.018,.24,0,0,0,O_)
    for i,(c,t) in enumerate(n):
        u=M();_house(u,0,.165,c,t);y=.045*(2-i) if 0 else .040*i;m.merge(u,((i-1)*.168,y,0));bx6(m,'matte',.166,y+.002,.16,(i-1)*.168,.018,0,(.55,.53,.49)) if y else None
    P=[(-.27,0),(.27,0),(.27,.095),(-.27,.006)];upr(m,'matte',np.array(P)+[0,.018],.085,.030,(.42,.42,.43));return m
def sffog():   # a framed picture: hills and rooftops standing out of the fog
    m=M();W,H=1.05,.66;z=0;[bx6(m,'oak',W,.05,.03,0,y,z,O_) for y in(0,H-.05)];[bx6(m,'oak',.05,H,.03,s*(W/2-.025),0,z,O_) for s in(-1,1)];bx6(m,'paper',W-.06,H-.06,.004,0,.03,-.006,(.95,.93,.88));w,h=W/2-.11,H-.22;y0=.11
    q=lambda P,k,C:(lambda p:m.add('paper',np.c_[p,np.full(len(p),-.0035+.0011*k)],np.array([[0,i,i+1] for i in range(1,len(p)-1)]),p,C,np.tile((0,0,1.),(len(p),1))))(np.array(P,float))
    q([(-w,y0),(w,y0),(w,y0+h),(-w,y0+h)],0,(.97,.72,.48));q([(-w,y0+h*.62),(w,y0+h*.62),(w,y0+h),(-w,y0+h)],.4,(.72,.80,.86));q([(.20+.045*cos(t),y0+h*.74+.045*sin(t)) for t in np.linspace(0,2*pi,24,endpoint=False)],.8,(1.,.90,.55))
    for k,(b,a,f,p,C) in enumerate(((.62,.055,3.1,.4,(.60,.70,.78)),(.47,.055,4.3,2.2,(.36,.51,.62)),(.32,.05,5.2,4.4,(.18,.33,.43)))):   # ridges, each with fog lying before it
        g=lambda x:y0+h*(b+a*sin(x*f*2+p)+a*.4*sin(x*f*5+p*2))
        for x,x2 in zip(np.linspace(-w,w,29),np.linspace(-w,w,29)[1:]):q([(x,y0+h*max(b-.24,0)),(x2,y0+h*max(b-.24,0)),(x2,g(x2)),(x,g(x))],1+2*k,C)
        for j,(l,o) in enumerate(((.95,.10),(.80,.145))):
            for x,x2 in zip(np.linspace(-w,w,23),np.linspace(-w,w,23)[1:]):e=lambda x:y0+h*(b-o+.018*sin(x*9+k*2+j));q([(x,y0+h*max(b-.26,0)),(x2,y0+h*max(b-.26,0)),(x2,e(x2)),(x,e(x))],1.6+2*k+.2*j,tuple(c*(.93+.04*j) for c in(.96,.95,.93)))
    g=rnd(9);x=-w
    while x<w-.03:   # rooftops at the foot
        a=min(g.uniform(.045,.075),w-x);t=y0+h*(.10+.05*g.rand());c=((.30,.33,.38),(.42,.30,.28),(.34,.38,.36))[g.randint(3)];q([(x,y0),(x+a,y0),(x+a,t),(x+a/2,t+a*.55),(x,t)],8,c);q([(x+a*.38,t-.022),(x+a*.62,t-.022),(x+a*.62,t),(x+a*.38,t)],8.4,(.98,.82,.46)) if g.rand()<.7 else None;x+=a
    bx6(m,'clear',W-.10,H-.10,.002,0,.05,.010,(1,1,1)) if 0 else None;return m
def sfumb():   # an umbrella stand with turned bars and a brass pan
    m=M();w=.30;[leg(m,s*w/2,q*.13,.62,.018) for s in(-1,1) for q in(-1,1)];[S(m,'oak',.022,(s*w/2,.635,q*.13),O_,12) for s in(-1,1) for q in(-1,1)]
    for y in(.10,.54):[ob(m,w,.028,.020,0,y,q*.13) for q in(-1,1)];[ob(m,.020,.028,.26,s*w/2,y,0) for s in(-1,1)]
    [spn(m,-w/2+.03,w/2-.03,.128,.412,q*.13,6,.009,OD) for q in(-1,1)];[spn(m,-.10,.10,.128,.412,s*w/2,4,.009,OD,'z') for s in(-1,1)];ob(m,w-.02,.016,.24,0,.085,0);bx6(m,'brass',w-.04,.02,.21,0,.10,0,BR_)
    for x,q,C,l,a in((-.06,.03,(.12,.13,.16),.80,.10),(.05,-.04,(.45,.13,.14),.76,-.08),(.02,.05,(.24,.34,.30),.72,.05)):u=M();L(u,'canvas',[(0,0),(.006,0),(.022,.16),(.030,.42),(.018,.50),(.006,.52),(0,.52)],(0,0,0),C,n=12);T(u,'oak',[(0,.50,0),(0,l,0),(.012,l+.045,0),(.045,l+.055,0),(.062,l+.03,0),(.06,l,0)],.009,OD,8);m.merge(u,(x,.12,q),rz=a)
    return m
def sfsea():   # a sailor's chest: painted, with rope handles and a small ship on the lid's front
    m=M();w,h,d=1.02,.44,.50;C=(1,1,1);bx6(m,'card',w,h,d,0,.05,0,C,r=.008);ob(m,w+.05,.09,d+.05,0,0,0,OD);bx6(m,'card',w+.03,.055,d+.03,0,h+.055,0,C,r=.012);[bx6(m,'black',.045,h+.02,.006,s*.36,.07,d/2+.002,(.12,.12,.13)) for s in(-1,1)];[bx6(m,'black',.045,.006,d+.034,s*.36,h+.108,0,(.12,.12,.13)) for s in(-1,1)];bx6(m,'brass',.075,.09,.012,0,h-.04,d/2+.006,BR_)
    [T(m,'ropeb',[(s*(w/2+.005),.36,-.10),(s*(w/2+.045),.33,-.09),(s*(w/2+.06),.25,-.05),(s*(w/2+.062),.24,.05),(s*(w/2+.045),.33,.09),(s*(w/2+.005),.36,.10)],.014,(1,1,1),8) for s in(-1,1)];[ob(m,.05,.06,.16,s*(w/2+.012),.34,0,OD) for s in(-1,1)]
    z=d/2+.0035;q=lambda P,C,e=0:m.add('card',np.c_[np.array(P,float),np.full(len(P),z+e)],np.array([[0,i,i+1] for i in range(1,len(P)-1)]),np.array(P,float),C,np.tile((0,0,1.),(len(P),1)))
    q([(-.27,.12),(.27,.12),(.27,.36),(-.27,.36)],(.88,.84,.72));q([(-.255,.135),(.255,.135),(.255,.20),(-.255,.20)],(.28,.42,.52),.001);q([(-.13,.20),(-.10,.165),(.10,.165),(.14,.205)],(.30,.17,.10),.002);[q([(x-.004,.20),(x+.004,.20),(x+.003,.335),(x-.003,.335)],(.25,.15,.09),.0025) for x in(-.06,.035)]
    for x in(-.06,.035):[q([(x-a,y),(x+a+.008,y),(x+a*.8+.012,y+.034),(x-a*.8,y+.034)],(.97,.95,.88),.003) for a,y in((.046,.215),(.038,.254),(.029,.293))]
    q([(.10,.205),(.155,.225),(.075,.31)],(.97,.95,.88),.003);return m
def sfdre():   # a kitchen dresser: painted below, open shelves with a spindle rail above, dishes on them
    m=M();w,d=1.30,.50;PA=(1,1,1);bx6(m,'card',w,.80,d,0,.06,0,PA,r=.005);ob(m,w-.06,.06,d-.05,0,0,-.01,OD);ob(m,w+.06,.035,d+.04,0,.86,.01)
    for s in(-1,0,1):x=s*.43;bx6(m,'card',.39,.14,.018,x,.70,d/2+.006,PA,r=.004);bx6(m,'card',.39,.58,.018,x,.09,d/2+.006,PA,r=.004);[bx6(m,'card',.27,.012,.008,x,y,d/2+.019,PA) for y in(.17,.58)];[bx6(m,'card',.012,.42,.008,x+e*.129,.17,d/2+.019,PA) for e in(-1,1)];S(m,'brass',.013,(x,.77,d/2+.026),BR_,10);S(m,'brass',.013,(x+.15,.45,d/2+.026),BR_,10)
    z=-d/2+.15;bx6(m,'card',w,1.16,.02,0,.895,-d/2+.01,PA);[bx6(m,'card',.026,1.16,.28,s*(w/2-.013),.895,z,PA) for s in(-1,1)];[ob(m,w-.04,.024,.26,0,y,z) for y in(1.24,1.62)];bx6(m,'card',w+.08,.05,.36,0,2.05,z+.02,PA);bx6(m,'card',w+.02,.03,.31,0,2.02,z+.01,PA);spn(m,-w/2+.04,w/2-.04,1.95,.075,z+.125,26,.008,OD);ob(m,w-.05,.014,.020,0,1.937,z+.125)
    for y in(1.264,1.644):ob(m,w-.05,.010,.012,0,y+.055,z+.12);spn(m,-w/2+.04,w/2-.04,y,.055,z+.12,18,.005,OD)
    g=rnd(4)
    for y,cs in((1.264,((.35,.50,.62),(.94,.92,.86))),(1.644,((.94,.92,.86),(.62,.70,.52)))):
        for i in range(5):o=M();r=.118;L(o,'ceramic',[(0,0),(.05,0),(r*.7,.006),(r,.020),(r,.024),(r*.7,.011),(0,.006)],(0,0,0),cs[i%2],n=24);m.merge(o,(-.50+.25*i,y+r+.004,z-.085),rx=pi/2-.20)
    for i in range(5):c=((.94,.92,.86),(.35,.50,.62),(.80,.45,.32))[i%3];x=-.46+.23*i;L(m,'ceramic',[(0,0),(.026,0),(.040,.03),(.043,.075),(.040,.075),(.036,.03),(0,.008)],(x,.895,z+.05),c,n=18);T(m,'ceramic',[(x+.041,.955,z+.05),(x+.068,.945,z+.05),(x+.062,.915,z+.05),(x+.038,.913,z+.05)],.005,c,6)
    return m
_W=dict(w=1) if '_W' not in globals() else _W
_VE=['#7f8f6e','#7a2f3a','#2f4a5a','#a9803e','#c9bda4','#5d3f5e','#ffffff'];_PA=['#8fae9b','#f1ebdd','#6f8ea6','#c98f5a','#a9616a','#3f5f4c']
add12('Painted row house','Seating',[('sf_bay','Window seat for a slanted bay','bench cushion corner built in '+_k,sfbay,_VE),('sf_fan','Chair with a fan back','side chair parlor '+_k,sffan,_VE)])
add12('Painted row house','Heating and cooling',[('sf_man','Golden oak mantel with green tiles','fireplace fire hearth coal grate mirror shelves overmantel '+_k,sfman)])
add12('Painted row house','Storage',[('sf_scr','Folding screen with spindles','room divider cloth '+_k,sfscr,_VE),('sf_umb','Umbrella stand with turned bars','hall umbrellas canes '+_k,sfumb),('sf_sea','Painted sea chest','trunk sailor ship harbor blanket '+_k,sfsea,_PA),('sf_dre','Painted kitchen dresser with dishes','hutch cupboard shelves plates cups '+_k,sfdre,_PA)])
add12('Painted row house','Beds',[('sf_bed','Golden oak bed with a rising sun','double queen bed headboard '+_k,sfbed,_VE)])
add12('Painted row house','Wall art',[('sf_fog','Picture of hills in the fog','print framed landscape city '+_k,sffog),('sf_pop','Hanging glass panel with poppies','stained glass window flowers suncatcher '+_k,sfpop)],'w')
add12('Painted row house','Little things',[('sf_trm','Toy tram for steep hills','cable tram toy model '+_k,sftrm),('sf_mod','Three little painted houses','model street shelf ornament '+_k,sfmod)])
FEAST_=None
KIT2+=KIT12[K97:]
