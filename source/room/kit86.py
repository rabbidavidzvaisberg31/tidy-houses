"""Venetian: blown glass with flowers, mirrors framed in cut glass, painted and gilded furniture, paper with colored swirls, a carved oarlock."""
K86=len(KIT12);_k='venetian venice italian'
GDV=(.84,.64,.28);GRV=(.62,.74,.66);WLV=(.42,.27,.16);STV=(.92,.90,.85);RSV=((.86,.42,.46),(.95,.80,.52),(.52,.62,.84),(.92,.88,.84))
def lmb6(m,mat,p,w,d=None,C=(1,1,1),up=(0,0,1),k=7,n=10,sq=2.6,loop=False,cap=True):   # a bent stem, w wide and d deep (numbers, or lists along the way)
    p=np.array(p,float);p=(np.concatenate([p,p[:1]]) if loop else p);p=curve(p,k) if k else p;N=len(p);t=np.gradient(p,axis=0)
    if loop:t[0]=t[-1]=p[1]-p[-2]
    t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12;f=lambda v:np.interp(np.linspace(0,1,N),np.linspace(0,1,len(np.atleast_1d(v))),np.atleast_1d(v)) if np.ndim(v) else np.full(N,float(v));w=f(w);d=f(w if d is None else d);u=np.array(up,float);s=np.cross(t,u);s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9;b=np.cross(s,t);a=np.linspace(0,2*pi,n+1);c_,s_=np.cos(a),np.sin(a);r=1/(np.abs(c_)**sq+np.abs(s_)**sq)**(1/sq)
    P=p[:,None]+s[:,None]*(w/2)[:,None,None]*(r*c_)[None,:,None]+b[:,None]*(d/2)[:,None,None]*(r*s_)[None,:,None];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];U=np.stack(np.broadcast_arrays(a[None]/(2*pi)*(w.mean()+d.mean())*2,l[:,None]),-1).reshape(-1,2);i=np.arange(N*(n+1)).reshape(N,n+1);A,B_,Q,D=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[A,B_,Q],np.c_[A,Q,D]]);V=P.reshape(-1,3)
    if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F].mean(1)-p[np.minimum(F[:,0]//(n+1),N-1)]).sum()<0:F=F[:,::-1]
    m.add(mat,V,F,U,C)
    if cap and not loop:
        for e,sg in((0,-1),(N-1,1)):
            q=P[e,:-1];o=p[e]+t[e]*sg*min(w[e],d[e])*.18;V=np.concatenate([q,o[None]]);j=np.arange(n);F=np.c_[j,(j+1)%n,np.full(n,n)];nn=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])@t[e]*sg
            m.add(mat,V,F if nn>0 else F[:,::-1],V[:,:2],C)
    return m
def flo6(m,x,y,z,r,C,n=6,rx=0,mat='gloss',cen=(.95,.80,.35)):   # a flower of blown glass
    o=M();[S(o,mat,r*.46,(r*.60*np.cos(a),0,r*.60*np.sin(a)),C,sy=.40,n=8) for a in np.arange(n)*2*pi/n];S(o,mat,r*.30,(0,r*.14,0),cen,n=8);m.merge(o,(x,y,z),rx=rx)
def arm6(m,a,R,y0,y1,C,r=.011,mat='clear'):   # an arm that swings down, out and up
    P=[(0,y0,0),(R*.30,y0-.10,0),(R*.68,y0-.12,0),(R*.96,y1-.06,0),(R,y1,0)];c,s=np.cos(a),np.sin(a);T(m,mat,[(p[0]*c,p[1],p[0]*s) for p in P],r,8,C,k=6);return R*c,R*s
def glch(n=8,R=.42,C=(.93,.96,1.),F=RSV,LF=(.52,.74,.62),up=5):   # hangs from 0 down
    m=M();cy(m,'brass',.06,.02,(0,-.02,0),GDV);cy(m,'brass',.006,.30,(0,-.32,0),GDV,n=8);T(m,'clear',[(0,-.04,0),(0,-.34,0)],.014,10,C)
    L(m,'clear',[(0,-.98),(.022,-.97),(.055,-.92),(.030,-.87),(.085,-.80),(.105,-.74),(.060,-.68),(.030,-.63),(.040,-.52),(.075,-.44),(.050,-.38),(.020,-.33),(0,-.32)],C=C,n=22,sm=3);S(m,'gloss',.026,(0,-1.0,0),F[0],n=12)
    for i in range(n):
        a=2*pi*i/n;x,z=arm6(m,a,R,-.74,-.70,C);L(m,'clear',[(0,0),(.020,0),(.058,.022),(.062,.030),(.018,.018),(0,.018)],(x,-.70,z),C,n=16);cy(m,'white',.011,.075,(x,-.685,z),(.97,.94,.86),n=10);S(m,'glow',.013,(x,-.590,z),sy=1.9,n=10)
        for q in(.45,):flo6(m,R*q*np.cos(a),-.835,R*q*np.sin(a),.034,F[i%len(F)],rx=0)
        b=a+pi/n;T(m,'gloss',[(0,-.72,0),(R*.30*np.cos(b),-.60,R*.30*np.sin(b)),(R*.56*np.cos(b),-.62,R*.56*np.sin(b))],.006,6,LF,k=5);flo6(m,R*.58*np.cos(b),-.615,R*.58*np.sin(b),.040,F[(i+1)%len(F)])
        for h,l,e in((-.70,.20,.5),(-.78,.17,-.35)):leaf(m,(.05*np.cos(b),h,.05*np.sin(b)),b,e,l,.050,LF,.8,'oval',5,ns=2,mat='gloss')
        T(m,'clear',[((R*.98)*np.cos(a),-.735,(R*.98)*np.sin(a)),((R*.98)*np.cos(a),-.79,(R*.98)*np.sin(a))],.0025,4,C);L(m,'clear',[(0,-.055),(.012,-.04),(.004,-.006),(0,0)],((R*.98)*np.cos(a),-.785,(R*.98)*np.sin(a)),C,n=8)
    for i in range(up):   # a crown of leaves above
        a=2*pi*i/up+.2;leaf(m,(.03*np.cos(a),-.44,.03*np.sin(a)),a,1.0,.20,.045,LF,.9,'oval',6,ns=2,mat='gloss');flo6(m,.12*np.cos(a+.6),-.36,.12*np.sin(a+.6),.030,F[i%len(F)])
    return m
def gsco():   # wall light: glass arms and a flower
    m=M();L(m,'brass',[(0,0),(.055,0),(.050,.012),(0,.018)],(0,.17,0),GDV,n=24,rx=pi/2);C=(.93,.96,1.)
    for s in(-1,1):T(m,'clear',[(0,.17,.02),(s*.07,.11,.08),(s*.14,.12,.12),(s*.15,.20,.12)],.009,8,C,k=6);L(m,'clear',[(0,0),(.018,0),(.050,.020),(.054,.028),(.016,.016),(0,.016)],(s*.15,.20,.12),C,n=16);cy(m,'white',.010,.070,(s*.15,.213,.12),(.97,.94,.86),n=10);S(m,'glow',.012,(s*.15,.300,.12),sy=1.9,n=10);leaf(m,(0,.18,.03),0 if s>0 else pi,.6,.17,.05,(.52,.74,.62),.8,'oval',5,ns=2,mat='gloss')
    flo6(m,0,.17,.045,.052,RSV[0],rx=pi/2);leaf(m,(0,.19,.03),pi/2,1.35,.20,.05,(.52,.74,.62),.5,'oval',5,ns=2,mat='gloss');return m
def gmir(w=.86,h=1.16):   # a mirror framed in small mirrors, twisted glass and flowers
    m=M();X(m,'oak',w,h,.018,(0,0,.009),WLV);f=.105;X(m,'mirror',w-2*f,h-2*f,.012,(0,0,.026))
    for s in(-1,1):
        n=5
        for i in range(n):X(m,'mirror',f-.012,(h-2*f)/n-.008,.014,(s*(w/2-f/2),-h/2+f+(h-2*f)*(i+.5)/n,.026),(.90,.95,1.),r=.006)
        for i in range(3):X(m,'mirror',(w-2*f)/3-.008,f-.012,.014,(-w/2+f+(w-2*f)*(i+.5)/3,s*(h/2-f/2),.026),(.90,.95,1.),r=.006)
        for q in(-1,1):X(m,'mirror',f-.012,f-.012,.014,(s*(w/2-f/2),q*(h/2-f/2),.026),(.90,.95,1.),r=.006);flo6(m,s*(w/2-f/2),q*(h/2-f/2),.045,.040,RSV[(q+1)//2],rx=pi/2)
        for u in(w/2-f,w/2):T(m,'clear',[(s*u,-h/2+.004,.036),(s*u,h/2-.004,.036)],.007,7,(.86,.92,1.))
        for u in(h/2-f,h/2):T(m,'clear',[(-w/2+.004,s*u,.036),(w/2-.004,s*u,.036)],.007,7,(.86,.92,1.))
    upr(m,'mirror',[(-.20,h/2+.01),(.20,h/2+.01),(.17,h/2+.09),(.09,h/2+.12),(.05,h/2+.19),(-.05,h/2+.19),(-.09,h/2+.12),(-.17,h/2+.09)],.014,.014,(.90,.95,1.),.004);flo6(m,0,h/2+.10,.036,.055,RSV[0],rx=pi/2);[leaf(m,(s*.03,h/2+.09,.036),0 if s>0 else pi,.35,.17,.05,(.62,.80,.72),.4,'oval',5,ns=2,mat='gloss') for s in(-1,1)];return m
def frame6(m,w,h,H,z,C=GDV,mat='brass',rx=-.16,fab='velvet',pad=True):   # a carved back with a shell on top
    o=M();P=[(-w/2+.03,0),(-w/2,H*.35),(-w/2+.03,H*.75),(-w*.30,H*.90),(-w*.14,H*.97),(0,H),(w*.14,H*.97),(w*.30,H*.90),(w/2-.03,H*.75),(w/2,H*.35),(w/2-.03,0)];Q=[tuple(p[:2]) for p in curve([(a,b,0) for a,b in P],4)]
    pad and upr(o,fab,[(x*.93,.03+y*.92) for x,y in Q],-.022,.055,(1,1,1),.020);T(o,mat,[(x,y,0) for x,y in Q],.024,9,C);T(o,mat,[(-w/2+.03,.03,0),(w/2-.03,.03,0)],.022,8,C)
    [T(o,mat,[(0,H-.01,.018),(.075*np.sin(a)*.6,H+.045*np.cos(a)+.012,.030),(.085*np.sin(a),H+.085*np.cos(a),.012)],.010,6,C,k=3) for a in np.linspace(-1.35,1.35,7)];S(o,mat,.024,(0,H,.022),C,n=12)
    for s in(-1,1):leaf(o,(s*.09,H*.985,.02),0 if s>0 else pi,-.12,.16,.045,C,.4,'oval',5,ns=2,mat=mat)
    m.merge(o,(0,h,z),rx=rx)
def seat6(w=.66,ar=True,C=GDV,fr='brass'):
    m=M();d,h=.60 if w>1 or ar else .50,.43;cab4(m,w-.05,d-.05,h-.06,C,.021);n=max(1,round(w/.7))
    if fr!='brass':m=M();[lmb6(m,fr,[(s*(w/2-.04),h-.05,q*(d/2-.04)),(s*(w/2-.02),h*.62,q*(d/2-.02)),(s*(w/2-.055),.10,q*(d/2-.055)),(s*(w/2-.03),0,q*(d/2-.025))],[.05,.046,.026,.034],None,C,k=6) for s in(-1,1) for q in(-1,1)]
    bv2(m,fr,w-.05,.06,d-.05,0,h-.085,0,C,r=.016);BW(m,'velvet',w-.08,.11,d-.08,(0,h+.015,.01),r=.04,seg=.07,puff=.025)
    for i in range(1,n):bv2(m,fr,.04,h-.08,.04,(i/n-.5)*w,0,d/2-.06,C,r=.012)
    frame6(m,w-.05,h+.01,.62 if ar else .56,-d/2+.045,C,fr);[ (lambda x:flo6(m,x,h-.055,d/2-.02,.022,C,rx=pi/2,mat=fr,cen=C))(x) for x in np.linspace(-w/2+.2,w/2-.2,max(1,round(w/.4))) ]
    if ar:
        for s in(-1,1):lmb6(m,fr,[(s*(w/2-.05),h+.30,-d/2+.02),(s*(w/2-.015),h+.27,-.08),(s*(w/2-.005),h+.24,.10),(s*(w/2-.03),h+.12,.14),(s*(w/2-.045),h-.03,.16)],[.034,.042,.046,.034,.036],.034,C,up=(1,0,0),k=6);BW(m,'velvet',.055,.035,.18,(s*(w/2-.012),h+.275,.0),r=.016,seg=.05)
    return m
def bunch6(m,x,y,z,r=.07,k=0):   # a painted spray of flowers, almost flat against a front
    for i,(a,q) in enumerate(((0,0),(.6,.75),(2.0,.8),(3.5,.72),(5.0,.8))):c=RSV[(i+k)%4];o=M();[S(o,'matte',r*.20,(r*.24*np.cos(b),0,r*.24*np.sin(b)),c,sy=.18,n=5) for b in np.arange(5)*1.2566];S(o,'matte',r*.10,(0,.002,0),(.95,.82,.40),sy=.4,n=5);m.merge(o,(x+q*r*np.cos(a),y+q*r*np.sin(a),z),rx=pi/2)
    for a in(.1,1.3,2.8,4.3):leaf(m,(x+.5*r*np.cos(a),y+.5*r*np.sin(a),z+.001),0,a,.8*r,.32*r,(.30,.46,.30),0,'oval',3,ns=2,mat='matte') if 0 else S(m,'matte',r*.20,(x+1.12*r*np.cos(a),y+1.12*r*np.sin(a),z-.001),(.32,.48,.32),sy=.55,n=5)
def bomb(w=1.20,h=.88,d=.54):   # a chest whose front and sides swell, painted with flowers, a marbled top
    m=M();N=11;Y=np.linspace(.13,h-.035,N);g=lambda y:1+.085*np.sin(pi*(y-.13)/(h-.16))**1.0-.035*(1-(y-.13)/(h-.16));out=lambda k,y:[(x*k,z) for x,z in [(-w/2,-d/2),(w/2,-d/2),(w/2+.01,d*.10),(w*.40,d*.40),(w*.18,d*.47),(0,d*.50),(-w*.18,d*.47),(-w*.40,d*.40),(-w/2-.01,d*.10)]]
    Pq=[];Uq=[];Fq=[];M_=33;xs=np.linspace(-1,1,M_)
    for j,y in enumerate(Y):
        k=g(y);C_=curve([(x*k,0,(z+d/2)*k-d/2) for x,z in [(-w/2,-d/2),(-w/2-.01,d*.10),(-w*.40,d*.40),(-w*.18,d*.47),(0,d*.50),(w*.18,d*.47),(w*.40,d*.40),(w/2+.01,d*.10),(w/2,-d/2)]],4)
        for i,p in enumerate(C_):Pq.append((p[0],y,p[2]));Uq.append((i*.05,y))
    nq=len(C_);Fq=[t for j in range(N-1) for i in range(nq-1) for q in [j*nq+i] for t in((q,q+1,q+nq+1),(q,q+nq+1,q+nq))];Pq=np.array(Pq);Fq=np.array(Fq);nn=np.zeros_like(Pq);fn=np.cross(Pq[Fq[:,1]]-Pq[Fq[:,0]],Pq[Fq[:,2]]-Pq[Fq[:,0]]);[np.add.at(nn,Fq[:,c],fn) for c in range(3)];nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
    if nn[nq//2][2]<0:Fq=Fq[:,::-1];nn=-nn
    m.add('enamel',Pq,Fq,np.array(Uq),GRV,nn);slab(m,'enamel',[(x*g(.13),(z+d/2)*g(.13)-d/2) for x,z in out(1,0)],.13,.004,GRV,.001)
    slab(m,'stone',[(x,z) for x,z in out(1.03,0)],h-.034,.034,(.90,.74,.66),.010)
    zf=lambda x,y:((d*.50-(abs(x)/(w*.40))**1.7*d*.10)+d/2)*g(y)-d/2
    for y0,y1 in((.16,.47),(.50,.82)):
        for q in(y0+.012,y1-.012):T(m,'brass',[(x,q,zf(x,q)+.004) for x in np.linspace(-w*.40,w*.40,11)],.006,6,GDV)
        for s in(-1,1):T(m,'brass',[(s*w*.40,y,zf(w*.40,y)+.004) for y in np.linspace(y0+.012,y1-.012,5)],.006,6,GDV)
        y=(y0+y1)/2;bunch6(m,0,y,zf(0,y)+.010,.085,int(y0*10));[(bunch6(m,s*w*.27,y,zf(w*.27,y)+.012,.055,3),T(m,'brass',[(s*w*.135-.04,y+.02,zf(w*.15,y)+.012),(s*w*.135-.03,y-.015,zf(w*.15,y)+.030),(s*w*.135+.03,y-.015,zf(w*.15,y)+.030),(s*w*.135+.04,y+.02,zf(w*.15,y)+.012)],.006,6,GDV,k=4)) for s in(-1,1)]
    [cabr(m,'brass',x*(w/2-.06),z*(d/2-.06),.15,GDV,x,z,.022) for x in(-1,1) for z in(-1,1)];return m
def tab6(R=.60):   # round table with a top of polished stone chips
    m=M();h=.75;cyl2(m,'terrz' if 0 else 'stone',R,.034,0,h-.034,0,STV,n=52);g=rnd(8);C=[(.70,.34,.28),(.34,.42,.38),(.86,.66,.36),(.42,.36,.34),(.74,.62,.54)]
    for i in range(170):a,r=g.uniform(0,2*pi),R*.965*np.sqrt(g.rand());cy(m,'gloss',g.uniform(.008,.020),.0016,(r*np.cos(a),h-.0006,r*np.sin(a)),C[i%5],n=5)
    ring(m,'brass',R+.001,.014,(0,h-.018,0),GDV,q=7);L(m,'oak',[(0,.12),(.10,.12),(.115,.16),(.06,.22),(.05,.30),(.085,.42),(.095,.48),(.055,.58),(.05,h-.12),(.16,h-.05),(0,h-.034)],C=WLV,n=26,sm=3);ring(m,'brass',.058,.007,(0,.60,0),GDV,n=26,q=6)
    [lmb6(m,'oak',[(.05*np.cos(a),.22,.05*np.sin(a)),(.18*np.cos(a),.20,.18*np.sin(a)),(.30*np.cos(a),.08,.30*np.sin(a)),(.42*np.cos(a),.022,.42*np.sin(a))],[.08,.07,.052,.065],.055,WLV,up=(0,1,0),k=6) for a in np.arange(3)*2.0944+pi/2];return m
def bed6(w=1.78,l=2.14):
    m=M();h=.34;[cabr(m,'brass',x*(w/2-.05),z*(l/2-.05),.26,GDV,x,z,.028) for x in(-1,1) for z in(-1,1)];bv2(m,'enamel',w,.15,l,0,.22,0,GRV,r=.02);[T(m,'brass',[(s*(w/2+.002),y,-l/2+.03),(s*(w/2+.002),y,l/2-.03)],.008,6,GDV) for s in(-1,1) for y in(.24,.355)];[T(m,'brass',[(-w/2+.03,y,l/2+.002),(w/2-.03,y,l/2+.002)],.008,6,GDV) for y in(.24,.355)];[bunch6(m,x,.297,l/2+.006,.045,i) for i,x in enumerate(np.linspace(-w/2+.25,w/2-.25,5))]
    BW(m,'cotton',w-.06,.20,l-.08,(0,h,.02),(.97,.96,.93),r=.06,seg=.16,puff=.02);BW(m,'satnn',w+.02,.10,l*.66,(0,h+.135,l*.16),(1,1,1),r=.05,seg=.15,puff=.03);BW(m,'cotton',w-.02,.06,.24,(0,h+.19,-l*.185),(.97,.96,.93),r=.03,seg=.13)
    [BW(m,'cotton',.72,.18,.44,(s*.42,h+.18,-l/2+.36),(.97,.96,.93),r=.08,seg=.10,puff=.04,rx=-.5) for s in(-1,1)]
    o=M();P=[(-w/2,0),(-w/2-.01,.55),(-w/2+.08,.72),(-w*.32,.78),(-w*.20,.92),(0,1.04),(w*.20,.92),(w*.32,.78),(w/2-.08,.72),(w/2+.01,.55),(w/2,0)];Q=[tuple(p[:2]) for p in curve([(a,b,0) for a,b in P],5)];upr(o,'enamel',Q,-.02,.04,GRV,.010);T(o,'brass',[(x,y,.006) for x,y in Q],.026,9,GDV);R=[(x*.80,.20+(y-.10)*.72) for x,y in Q if y>.12];upr(o,'satnn',R,.016,.030,(1,1,1),.012);T(o,'brass',[(x,y,.036) for x,y in [*R,R[0]]],.010,7,GDV)
    [T(o,'brass',[(0,1.03,.03),(.09*np.sin(a),1.03+.09*np.cos(a),.05),(.13*np.sin(a),1.03+.13*np.cos(a),.02)],.014,7,GDV,k=3) for a in np.linspace(-1.35,1.35,9)];S(o,'brass',.035,(0,1.03,.036),GDV,n=12);[bunch6(o,s*w*.40,.50,.024,.06,s+1) for s in(-1,1)];m.merge(o,(0,.30,-l/2+.0));return m
def vas6():   # three vases blown in color
    m=M();L(m,'gloss',[(0,0),(.045,0),(.050,.01),(.085,.08),(.080,.16),(.035,.25),(.026,.32),(.045,.37),(.040,.372),(.020,.32),(0,.31)],(-.11,0,.0),(.16,.40,.62),n=30,sm=3);L(m,'gloss',[(0,0),(.04,0),(.045,.01),(.060,.05),(.068,.14),(.050,.20),(.056,.235),(.050,.236),(.044,.20),(0,.19)],(.07,0,.06),(.78,.24,.22),n=30,sm=3);L(m,'gloss',[(0,0),(.035,0),(.04,.008),(.018,.05),(.022,.09),(.062,.17),(.058,.24),(.022,.31),(.036,.345),(.030,.346),(.016,.31),(0,.30)],(.09,0,-.10),(.86,.62,.22),n=30,sm=3)
    for (x,z),R,ys in(((-.11,.0),.083,(.09,.12,.15)),((.07,.06),.066,(.08,.11,.14))):
        for y in ys:T(m,'white',[(x+(R+.0012)*np.cos(a),y+.006*np.sin(5*a),z+(R+.0012)*np.sin(a)) for a in np.linspace(0,2*pi,41)],.0022,4)
    return m
def bow6():   # a wide bowl with colored canes
    m=M();n=16;P=lambda r:.012+.10*(r/.20)**2.2
    L(m,'clear',[(0,.004),(.05,0),(.055,.006),(.10,.028),(.16,.070),(.20,.115),(.196,.117),(.15,.074),(.09,.034),(0,.014)],C=(.90,.95,1.),n=40,sm=2)
    for i in range(n*2):a=pi*i/n;T(m,'gloss',[(r*np.cos(a+r*3.2),P(r)-.003,r*np.sin(a+r*3.2)) for r in np.linspace(.055,.196,8)],.0036,5,RSV[i%4])
    ring(m,'gloss',.198,.0045,(0,.117,0),(.20,.42,.62),q=6);return m
def forc():   # the oarlock: a twisting branch of walnut on a block, admired as sculpture
    m=M();bv2(m,'stone',.20,.05,.20,0,0,0,(.20,.20,.20),r=.006);lmb6(m,'oak',[(0,.04,0),(0,.16,.0),(.035,.26,.01),(.015,.36,.0),(-.045,.44,-.01),(-.02,.54,.0),(.055,.58,.01),(.075,.65,.01)],[.10,.085,.095,.085,.085,.075,.060,.030],[.070,.060,.055,.055,.050,.045,.040,.024],WLV,up=(0,0,1),k=8);lmb6(m,'oak',[(-.03,.50,0),(-.075,.56,0),(-.085,.63,0)],[.065,.050,.026],[.045,.038,.022],WLV,up=(0,0,1),k=5);lmb6(m,'oak',[(.02,.30,.0),(.075,.33,0),(.095,.40,0)],[.060,.044,.024],[.045,.036,.022],WLV,up=(0,0,1),k=5);return m
def mask6(m,x,y,z,C,E,k,tilt=0):   # a half mask that covers the eyes
    o=M();P=[];U=[];nu,nv=22,8;W=.090
    def pt(u,v):
        x_=u*W;top=.036+.012*np.cos(u*3.1)+.016*abs(u)**1.5;bot=-.036-.018*np.exp(-(u/.22)**2)+.010*abs(u);y_=bot+(top-bot)*v;zz=.055*np.sqrt(max(0,1-(u*.93)**2))+.026*np.exp(-(u/.14)**2)*(1-v)**.8;return (x_,y_,zz)
    for i in range(nu+1):
        for j in range(nv+1):P.append(pt(-1+2*i/nu,j/nv));U.append((i/nu,j/nv))
    F=[]
    for i in range(nu):
        for j in range(nv):
            u=-1+2*(i+.5)/nu;v=(j+.5)/nv
            if ((abs(u)-.46)/.24)**2+((v-.55)/.20)**2<1:continue
            a=i*(nv+1)+j;b=a+nv+1;F+=[[a,b,b+1],[a,b+1,a+1]]
    _two(o,'gloss',np.array(P),np.array(F),np.array(U),C,off=.002)
    for s in(-1,1):
        T(o,'brass',[(lambda p:(p[0],p[1],p[2]+.002))(pt(s*(.46+.25*np.cos(a)),.55+.22*np.sin(a))) for a in np.linspace(0,2*pi,25)],.0024,5,GDV)
        T(o,'brass',[(lambda p:(p[0],p[1],p[2]+.002))(pt(s*u,.93-.10*np.sin(u*9)**2)) for u in np.linspace(.02,.97,16)],.0020,5,GDV)
    T(o,'brass',[(lambda p:(p[0],p[1],p[2]+.001))(pt(u,1)) for u in np.linspace(-1,1,25)],.0028,5,GDV);T(o,'brass',[(lambda p:(p[0],p[1],p[2]+.001))(pt(u,0)) for u in np.linspace(-1,1,25)],.0028,5,GDV)
    if k==1:[leaf(o,(s*.02 if s else 0,.046,.052),pi/2-s*.9 if 0 else (0 if s>0 else pi if s<0 else pi/2),1.25 if s else 1.5,.14 if s else .17,.036,E,.6,'oval',6,ns=2,mat='petal') for s in(-1,0,1)];S(o,'gloss',.012,(0,.046,.060),(.62,.14,.20),n=10)
    if k==2:[S(o,'gloss',.0055,(lambda p:(p[0],p[1],p[2]+.004))(pt(u,.80)),E,n=8) for u in np.linspace(-.9,.9,11)]
    m.merge(o,(x,y,z),rx=tilt)
def msks():   # three masks on a little rack
    m=M();bv2(m,'oak',.62,.022,.15,0,0,0,WLV,r=.006)
    for i,(C,E,k) in enumerate((((.93,.91,.86),(.86,.22,.24),2),((.14,.24,.36),(.90,.80,.52),1),((.70,.16,.18),(.95,.90,.80),0))):x=(i-1)*.20;cy(m,'brass',.005,.16+.05*(i==1),(x,.02,-.01),GDV,n=8);mask6(m,x,.20+.05*(i==1),-.01,C,E,k,-.12)
    return m
def papr():   # sheets of paper with swirled colors, a stack of small books bound in it
    m=M();g=rnd(4)
    def sheet(w,d,c,ry,cols,n=11):
        o=M();X(o,'paper',w,.0016,d,(0,0,0),cols[0],r=.0004)
        for i in range(n):
            x=(i+.5)/n*w-w/2;T(o,'paper',[(np.clip(x+.012*np.sin(7*t+i)+.006*np.sin(19*t+2*i),-w/2+.004,w/2-.004),.0012,t*d*.49) for t in np.linspace(-1,1,17)],.0030,4,cols[1+i%(len(cols)-1)])
        m.merge(o,c,ry=ry)
    A=[(.93,.89,.80),(.18,.34,.54),(.80,.50,.24),(.62,.20,.20)];B=[(.90,.92,.90),(.20,.48,.44),(.84,.70,.32),(.30,.26,.40)];D=[(.95,.90,.86),(.76,.36,.42),(.42,.52,.70),(.88,.76,.44)]
    sheet(.44,.32,(-.02,.001,.0),.12,A);sheet(.42,.31,(.03,.004,.01),-.10,B)
    y=.006
    for i,(w,h_,d,c) in enumerate(((.17,.030,.23,D),(.15,.024,.21,A),(.12,.020,.17,B))):
        X(m,'paper',w-.006,h_-.004,d-.008,(.09,y+h_/2,-.01),(.95,.92,.84),r=.001);o=M();sheet_=[X(m,'leather',.014,h_+.001,d+.001,(.09-w/2+.004,y+h_/2,-.01),(.42,.22,.14),r=.004)]
        for q in(0,h_-.002):
            X(m,'paper',w,.002,d,(.09,y+q+.001,-.01),c[0],r=.0005)
        [T(m,'paper',[(np.clip(.09+(j+.5)/5*w-w/2+.008*np.sin(8*t+j),.09-w/2+.02,.09+w/2-.004),y+h_+.0004,-.01+t*d*.48) for t in np.linspace(-1,1,13)],.0028,4,c[1+j%3]) for j in range(5)];y+=h_+.001
    return m
def bprs():   # a bookbinder's press of beech and iron
    m=M();Cb=(.74,.56,.36);bv2(m,'oak',.52,.07,.36,0,0,0,Cb,r=.008);[bv2(m,'oak',.07,.50,.12,s*.205,.07,0,Cb,r=.006) for s in(-1,1)];bv2(m,'oak',.56,.09,.15,0,.50,0,Cb,r=.010);cy(m,'steel',.020,.36,(0,.29,0),(.70,.70,.72),n=18);[ring(m,'steel',.0205,.0026,(0,.30+.016*i,0),(.62,.62,.64),n=18,q=5) for i in range(21)];bv2(m,'oak',.32,.045,.30,0,.245,0,Cb,r=.006);cy(m,'black',.034,.05,(0,.655,0),DGR,n=18);bar7(m,'black',(-.20,.68,0),(.20,.68,0),.010,DGR);[S(m,'black',.020,(s*.20,.68,0),DGR,n=12) for s in(-1,1)]
    y=.072
    for i,(w,h_,c) in enumerate(((.24,.045,(.42,.16,.14)),(.22,.055,(.18,.30,.26)),(.20,.050,(.52,.36,.20)))):X(m,'paper',w-.010,h_-.006,.27,(0,y+h_/2,0),(.94,.91,.84),r=.002);[X(m,'leather',w,.004,.28,(0,y+q,0),c,r=.001) for q in(.002,h_-.002)];X(m,'leather',.006,h_,.28,(-w/2,y+h_/2,0),c,r=.002);y+=h_+.002
    return m
def lan6():   # a boat's lantern: gilded, six panes, a small crown
    m=M();cy(m,'brass',.05,.016,(0,-.016,0),GDV);bar7(m,'brass',(0,-.016,0),(0,-.30,0),.006,GDV);R=.13;a=np.arange(6)*pi/3+pi/6
    for r,y in((R,-.42),(R*.80,-.78)):T(m,'brass',[(r*np.cos(t),y,r*np.sin(t)) for t in [*a,a[0]]],.009,6,GDV)
    for i,t in enumerate(a):
        u=a[(i+1)%6];bar7(m,'brass',(R*np.cos(t),-.42,R*np.sin(t)),(R*.8*np.cos(u*0+t),-.78,R*.8*np.sin(t)),.006,GDV,6);P=np.array([(R*.97*np.cos(t),-.42,R*.97*np.sin(t)),(R*.97*np.cos(u),-.42,R*.97*np.sin(u)),(R*.77*np.cos(u),-.78,R*.77*np.sin(u)),(R*.77*np.cos(t),-.78,R*.77*np.sin(t))]);_two(m,'clear',P,np.array([[0,1,2],[0,2,3]]),np.array([[0,1],[1,1],[1,0],[0,0]]),(1.,.93,.78),off=.004)
        T(m,'brass',[(R*np.cos(t),-.42,R*np.sin(t)),(R*.85*np.cos(t),-.35,R*.85*np.sin(t)),(.02*np.cos(t),-.29,.02*np.sin(t))],.006,6,GDV,k=4);leaf(m,(R*np.cos(t),-.415,R*np.sin(t)),t,1.2,.07,.045,GDV,.6,'oval',4,ns=2,mat='brass')
    L(m,'brass',[(0,-.90),(.014,-.885),(.022,-.86),(.010,-.83),(.05,-.80),(R*.80,-.785),(R*.80,-.775),(0,-.775)],C=GDV,n=20);cy(m,'white',.014,.10,(0,-.775,0),(.97,.94,.86),n=12);S(m,'glow',.018,(0,-.650,0),sy=1.9,n=12);return m
_s='Venetian';_vel=['#8f2f3b','#2f5a54','#33507a','#b98a3a','#e9dfc8','#6a4a72'];_gl=['#ffffff','#f3c9cf','#bfe0e6','#f1dba2','#c9d8c0']
add12(_s,'Lamps',[('ve_chd','Glass chandelier with flowers and leaves','ceiling hanging blown glass murano '+_k,glch,_gl),('ve_ch2','Small rose-colored glass chandelier','ceiling hanging blown glass '+_k,OO(glch,6,.30,(1.,.86,.88),((.90,.46,.54),(.98,.92,.86)),(.96,.80,.80),4)),('ve_lan','Gilded boat lantern','ceiling hanging lantern hall '+_k,lan6)],'c')
add12(_s,'Lamps',[('ve_sco','Wall light of blown glass with a flower','sconce candle '+_k,gsco,_gl)],'w')
add12(_s,'Wall art',[('ve_mir','Mirror framed in cut glass and flowers','wall mirror '+_k,gmir)],'w')
add12(_s,'Seating',[('ve_sof','Gilded sofa with a shell on its back','settee couch velvet '+_k,OO(seat6,1.86),_vel),('ve_arm','Gilded armchair with a shell on its back','velvet '+_k,OO(seat6,.70),_vel),('ve_chr','Painted dining chair with a shell','side chair '+_k,OO(seat6,.52,False,GRV,'enamel'),_vel)])
add12(_s,'Tables',[('ve_tab','Round table with a stone-chip top','dining hall terrazzo '+_k,tab6)])
add12(_s,'Storage',[('ve_com','Swelling chest painted with flowers','dresser commode drawers '+_k,bomb,['#ffffff','#f6e3b8','#f3cfc6','#bcd4ea'])])
add12(_s,'Beds',[('ve_bed','Painted bed with a gilded shell','double headboard '+_k,bed6,['#e9dfc8','#8f2f3b','#2f5a54','#7f98b8'])])
add12(_s,'Little things',[('ve_vas','Three vases of colored glass','blown glass vase '+_k,vas6,None),('ve_bwl','Glass bowl with colored canes','blown glass dish '+_k,bow6,None),('ve_msk','Three carnival masks on a rack','carnival party '+_k,msks,None),('ve_pap','Swirled paper and three small books','marbled paper stationery '+_k,papr,None),('ve_for','Carved oarlock on a stone base','boat sculpture walnut '+_k,forc,None)],'d')
add12(_s,'Workshop',[('ve_prs','Bookbinder’s press','craft book paper '+_k,bprs)],'d')
LAMP.update(ve_chd=(0,1.7),ve_ch2=(0,1.4),ve_lan=(0,1.2),ve_sco=(0,.8))
KIT2+=KIT12[K86:]
