"""For the house built into a hillside: round corners, oak with its bark edge, white plaster, stone; a stove with a warm bench, arched niches, books that follow a round wall."""
from math import sin,cos,pi
import types as _ty
_T0=T;_S0=S
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def S(m,mat,c,r,C=(1,1,1),n=16,sy=1):return _S0(m,mat,r,c,C,n=n,sy=sy)
K96=len(KIT12);_k='earth house hillside grass roof organic natural round '
_OK=(1.0,.93,.80);_OD=(.72,.58,.43);_PL=(.95,.93,.88);_ST=(.80,.78,.73);_BK=(.10,.10,.105)
def _pr(m,mat,Q,y0,y1,C=(1,1,1),e=.012,C2=None,ns=8):   # a flat shape Q (x,z) with some thickness and soft edges; C2: another color for its rim (bark)
    Q=np.array(Q,float);n=len(Q);A=.5*(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]).sum();Q=Q if A<0 else Q[::-1]   # so that the outline runs with its outside on the left when seen from above
    t=np.roll(Q,-1,0)-np.roll(Q,1,0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;o=np.stack([-t[:,1],t[:,0]],1);c=Q.mean(0)
    if ((Q-c)*o).sum()<0:o=-o
    I_=Q-o*e;R_=[(I_,y1,(0,1)),(Q-o*e*.3,y1-e*.3,(.7,.7)),(Q,y1-e,(1,.15)),(Q,y0+e,(1,-.15)),(I_,y0,(.3,-.95))];V=[];N=[]
    for P,y,(a,b) in R_:V.append(np.c_[P[:,0],np.full(n,y),P[:,1]]);v=np.c_[o[:,0]*a,np.full(n,b),o[:,1]*a];N.append(v/np.linalg.norm(v,axis=1,keepdims=True))
    V=np.concatenate(V);N=np.concatenate(N);F=[]
    for k in range(4):
        for i in range(n):j=(i+1)%n;F+=[[k*n+i,k*n+j,(k+1)*n+j],[k*n+i,(k+1)*n+j,(k+1)*n+i]]
    F=np.array(F);v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((v*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];U=np.c_[np.tile(L_,5),V[:,1]];m.add(mat,V,F,U,C2 or C,N)
    from shapely.geometry import Polygon
    from shapely import constrained_delaunay_triangles as cdt
    for y,s in((y1,1),(y0,-1)):
        P=[];G=[]
        for g in cdt(Polygon(I_)).geoms:k=len(P);P+=list(np.array(g.exterior.coords)[:3]);G.append([k,k+1,k+2])
        P=np.array(P);G=np.array(G);V=np.c_[P[:,0],np.full(len(P),y),P[:,1]];v=np.cross(V[G[:,1]]-V[G[:,0]],V[G[:,2]]-V[G[:,0]])[:,1]*s;G=np.where((v<0)[:,None],G[:,::-1],G);m.add(mat,V,G,P,C,np.tile((0.,s,0),(len(P),1)))
def _edge(w,d,seed,a=.02,n=15,ends=.04):   # the outline of a plank with its bark edges left on
    g=rnd(seed);f=lambda:sum(g.uniform(.3,1)*np.sin(np.linspace(0,2*pi*k,n)+g.uniform(0,6)) for k in(1,2,3))*a*.55
    x=np.linspace(-w/2,w/2,n);return [(p,-d/2+q) for p,q in zip(x,f())]+[(p,d/2+q) for p,q in zip(x[::-1],f())]
def _rrc(w,d,r,n=5):
    O=[]
    for cx_,cz_,a in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):O+=[(cx_+r*cos((a+90*i/n)*pi/180),cz_+r*sin((a+90*i/n)*pi/180)) for i in range(n+1)]
    return O
def _arch(w,h,n=12,r=None):   # an opening with a round head: (x,y) from the floor up
    r=r or w/2;return [(-w/2,0),(w/2,0)]+[(w/2*cos(t),h-r+r*sin(t)) for t in np.linspace(0,pi,n+1)]
def _up(o,z=0):q=M();q.merge(o,(0,0,z),rx=pi/2);return q   # something made lying on its back (x, up=towards you, z=down) stood up
def _face(m,mat,w,h,op,z0,z1,C):   # a wall w x h standing on the floor, with openings [(x,y,outline)]; its front at z1
    from shapely.geometry import Polygon
    from shapely import constrained_delaunay_triangles as cdt
    P0=Polygon([(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)]);H_=[np.array([(x+a,y+b) for a,b in q]) for x,y,q in op]
    for q in H_:P0=P0.difference(Polygon(q))
    P=[];G=[]
    for pg in getattr(P0,'geoms',[P0]):
        for g in cdt(pg).geoms:k=len(P);P+=list(np.array(g.exterior.coords)[:3]);G.append([k,k+1,k+2])
    P=np.array(P);G=np.array(G);V=np.c_[P,np.full(len(P),z1)];v=np.cross(V[G[:,1]]-V[G[:,0]],V[G[:,2]]-V[G[:,0]])[:,2];G=np.where((v<0)[:,None],G[:,::-1],G);m.add(mat,V,G,P,C,np.tile((0,0,1.),(len(P),1)))
    for q in H_:   # the inside of each opening
        n=len(q);c=q.mean(0);V=[];F=[];N=[]
        for i in range(n):
            a,b=q[i],q[(i+1)%n];d=b-a;l=np.hypot(*d)
            if l<1e-6:continue
            nn=np.array([-d[1],d[0]])/l;nn=nn if nn@(c-(a+b)/2)>0 else -nn;k=len(V);V+=[(*a,z1),(*b,z1),(*b,z0),(*a,z0)];N+=[(*nn,0)]*4;f=[[k,k+1,k+2],[k,k+2,k+3]];v=np.cross(np.array(V[k+1])-V[k],np.array(V[k+2])-V[k]);F+=f if v@np.array([*nn,0])>0 else [t[::-1] for t in f]
        V=np.array(V);m.add(mat,V,np.array(F),np.c_[V[:,0]+V[:,2],V[:,1]],tuple(np.array(C)*.90),np.array(N,float));V=np.c_[q,np.full(n,z0)];g=cdt(Polygon(q)).geoms;P=[];G=[]
        for t in g:k=len(P);P+=list(np.array(t.exterior.coords)[:3]);G.append([k,k+1,k+2])
        P=np.array(P);G=np.array(G);V=np.c_[P,np.full(len(P),z0)];v=np.cross(V[G[:,1]]-V[G[:,0]],V[G[:,2]]-V[G[:,0]])[:,2];G=np.where((v<0)[:,None],G[:,::-1],G);m.add(mat,V,G,P,tuple(np.array(C)*.78),np.tile((0,0,1.),(len(P),1)))
def _pot(m,x,y,z,k,s=1.,C=(.72,.42,.26)):
    q=[[(0,0),(.045,0),(.075,.05),(.070,.10),(.030,.14),(.036,.17),(.026,.17),(.022,.14),(0,.12)],[(0,0),(.04,0),(.085,.055),(.092,.085),(.086,.085),(.075,.05),(.03,.012),(0,.012)],[(0,0),(.05,0),(.062,.09),(.05,.16),(.058,.19),(.050,.19),(.042,.16),(0,.12)],[(0,0),(.03,0),(.048,.03),(.044,.075),(.038,.085),(.032,.075),(0,.05)]][k%4];o=M();L(o,'ceramic',q,n=24,C=C);m.merge(o,(x,y,z),k=s)
_PC=[(.72,.42,.26),(.86,.82,.72),(.30,.42,.44),(.55,.58,.40),(.80,.60,.30),(.34,.26,.22)]
def _logs(m,x0,x1,y0,z,r=.045,rows=3,seed=2,l=.26):
    g=rnd(seed);n=int((x1-x0)/(2*r));k=0
    for j in range(rows):
        for i in range(n-(j%2)):
            q=r*g.uniform(.86,1.);x=x0+r+(i+.5*(j%2))*2*r;y=y0+r+j*r*1.74;o=M();cy(o,'bark',q,l,(0,0,0),(.50,.38,.28),n=11);cy(o,'pine',q*.86,.004,(0,l-.001,0),(.86,.68,.46),n=11);m.merge(o,(x,y,z-l),rx=pi/2);k+=1
def ehstv():   # a heavy plaster stove that warms slowly, with a bench on its side that stays warm all evening
    m=M();b=M();W,H_,D=1.04,1.92,.66
    _pr(m,'matte',[(x-.42,z) for x,z in _rrc(W,D,.16)],0,.09,(.60,.57,.52),.01)
    o=M();q=_arch(.52,.50);f=_arch(.40,.28)
    # the body: rounded sides and back, a flat face with the openings
    Q=_rrc(W,D,.16,6);Q=[p for p in Q if p[1]<=D/2-.15] if 0 else Q;V=[];N=[]
    zf=D/2
    side=[(x,z) for x,z in Q if z<D/2-.159+.001];side=[(W/2,D/2-.16)]+[p for p in Q if p[1]<D/2-.17]+[(-W/2,D/2-.16)] if 0 else None
    P=np.array(_rrc(W,D,.16,7));i0=[i for i,p in enumerate(P) if p[1]>D/2-1e-6];keep=[i for i in range(len(P))];n=len(P);t=np.roll(P,-1,0)-np.roll(P,1,0);t/=np.linalg.norm(t,axis=1,keepdims=True);nn=np.stack([t[:,1],-t[:,0]],1);nn=np.where(((P*nn).sum(1)<0)[:,None],-nn,nn)
    fx=[p[0] for p in P if p[1]>D/2-1e-6];fw=max(fx)-min(fx)
    Y=[(.09,0),(H_-.10,0),(H_-.03,.03),(H_,.10)]
    V=np.concatenate([np.c_[P[:,0]-nn[:,0]*e,np.full(n,y),P[:,1]-nn[:,1]*e] for y,e in Y]);N=np.concatenate([np.c_[nn[:,0]*c_,np.full(n,s_),nn[:,1]*c_] for c_,s_ in((1,0),(1,0),(.7,.7),(.1,.99))]);F=[]
    for k in range(3):
        for i in range(n):
            j=(i+1)%n
            if k==0 and P[i][1]>D/2-1e-6 and P[j][1]>D/2-1e-6:continue   # the face is made apart
            F+=[[k*n+i,k*n+j,(k+1)*n+j],[k*n+i,(k+1)*n+j,(k+1)*n+i]]
    F=np.array(F);v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((v*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);o.add('matte',V,F,V[:,:2],_PL,N)
    top=P-nn*.10;c=len(top);o.add('matte',np.r_[np.c_[top[:,0],np.full(n,H_),top[:,1]],[[0,H_,0]]],np.array([[n,(i+1)%n,i] for i in range(n)])[:, ::-1 if np.cross(np.r_[top[1]-0,0],np.r_[top[0]-0,0])[2]<0 else 1],np.r_[top,[[0,0]]],_PL,np.tile((0,1.,0),(n+1,1)))
    a=M();_face(a,'matte',fw,H_-.19,[(0,.50,q),(0,.03,f)],-.26,0,_PL);o.merge(a,(0,.09,D/2))
    # iron frame and glass of the fire door, the fire, wood in the niche below
    A=[(x,y+.59) for x,y in _arch(.52,.50)];T(o,'black',[(x,y,D/2+.004) for x,y in A+[A[0]]],.014,_BK,n=6);T(o,'black',[(0,.59,D/2+.004),(0,1.09,D/2+.004)],.007,_BK,n=6);T(o,'brass',[(.05,.80,D/2+.004),(.05,.80,D/2+.035),(.05,.90,D/2+.035),(.05,.90,D/2+.004)],.006,(.75,.55,.28),n=6)
    g=rnd(3)
    for x,y,r_ in((-.10,.635,.4),(.09,.635,-.3),(0,.705,.15)):w_=M();cy(w_,'bark',.038,.34,(0,-.17,0),(.22,.15,.11),n=9);o.merge(w_,(x*.6,y,D/2-.14),rz=pi/2+r_*.35,ry=r_)
    [S(o,'glow',(g.uniform(-.17,.17),.60+g.uniform(.02,.10),D/2-.14+g.uniform(-.06,.05)),g.uniform(.018,.034),(1.,.42,.12),n=7) for _ in range(14)]
    _logs(o,-.185,.185,.125,D/2-.03,.042,2);m.merge(o,(-.42,0,0))
    # the bench, warm from the smoke that runs through it, a slab of oak on top, a cushion
    x0=.02;L_=.92;_pr(m,'matte',[(x+x0+L_/2,z-.02) for x,z in _rrc(L_+.16,.58,.14)],0,.42,_PL,.02);_pr(m,'oak',[(x+x0+L_/2+.02,z-.0) for x,z in _edge(L_+.10,.60,5,.014)],.42,.468,_OK,.012,_OD)
    cush(m,.80,.07,.46,(x0+L_/2+.02,.503,.02),C=(.62,.66,.52),puff=.02);_pot(m,-.79,H_,.06,2,1.3,_PC[2]);_pot(m,-.07,H_,.08,1,1.1,_PC[0]);return m
def ehsof(w=2.30):   # a deep sofa on a slab of oak
    m=M();_pr(m,'oak',_edge(w+.16,.98,7,.022,21),.13,.20,_OK,.016,_OD)
    for x in(-w*.36,w*.36):_pr(m,'oak',[(x+a,b) for a,b in _rrc(.34,.62,.10)],0,.13,_OD,.01)
    n=2 if w<2 else 3;d=.86
    for i in range(n):x=-w/2+.02+(w-.04)*(i+.5)/n;cush(m,(w-.04)/n-.012,.23,d-.06,(x,.315,.05),C=(1,1,1),puff=.03)
    o=M()
    for i in range(n):x=-w/2+.10+(w-.20)*(i+.5)/n;q=M();cush(q,(w-.20)/n-.012,.46,.22,(0,.23,0),C=(.97,.97,.97),puff=.045);m.merge(q,(x,.40,-.30),rx=-.14)
    for s in(-1,1):   # round bolsters for arms
        q=M();r=.13;L(q,'linen',[(0,-.30),(r*.7,-.30),(r,-.27),(r,.27),(r*.7,.30),(0,.30)],n=20,C=(.95,.95,.95));m.merge(q,(s*(w/2-.10),.53,.10),rx=pi/2)
    for x,c_ in((-w*.26,(.62,.66,.50)),(w*.22,(.80,.56,.38))):q=M();cush(q,.44,.42,.14,(0,0,0),C=c_,puff=.05);m.merge(q,(x,.64,-.08),rx=-.32,rz=.05)
    return m
def ehchr():   # a round chair: a bent shell of oak round a deep cushion
    m=M();A=np.linspace(-pi*.86,pi*.86,41)-0;r=.40;n=len(A);V=[];N=[]
    h=lambda t:.42+.36*np.clip(cos(t*.60),0,1)**1.3 if abs(t)<pi else .42
    for rr,s in((r,1),(r-.022,-1)):
        for t in A:
            for y in(.09,None):V.append((rr*sin(t)*(1+.10*(y is None)),h(t) if y is None else y,-rr*cos(t)*(1+.16*(y is None))));N.append((s*sin(t),-.1*s,-s*cos(t)))
    V=np.array(V);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);F=[]
    for b in(0,2*n):
        for i in range(n-1):k=b+2*i;F+=[[k,k+1,k+3],[k,k+3,k+2]]
    F=np.array(F);v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((v*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);m.add('oak',V,F,np.c_[np.tile(np.repeat(A*r,2),2),V[:,1]],_OK,N)
    rim=[tuple((V[2*i+1]+V[2*n+2*i+1])/2) for i in range(n)];T(m,'oak',rim,.015,_OK,n=7);[T(m,'oak',[tuple((V[2*i]+V[2*n+2*i])/2),rim[i]],.013,_OK,n=7) for i in(0,n-1)]
    _pr(m,'oak',[(.385*cos(t),.385*sin(t)) for t in np.linspace(0,2*pi,33)[:-1]],.09,.15,_OD,.01);[cy(m,'oak',.022,.09,(.26*a,0,.26*b),_OD,n=10) for a in(-1,1) for b in(-1,1)]
    L(m,'linen',[(0,.15),(.345,.15),(.372,.19),(.375,.36),(.33,.43),(.2,.445),(0,.44)],n=36);q=M();cush(q,.52,.36,.13,(0,0,0),C=(.96,.96,.96),puff=.05);m.merge(q,(0,.60,-.25),rx=-.26);return m
def ehtab(w=2.20,d=.96,h=.75):   # a table from one wide slab; two arched legs
    m=M();_pr(m,'oak',_edge(w,d,11,.03,25),h-.055,h,_OK,.012,_OD);0
    for x in(-w*.32,w*.32):
        o=M();t=np.linspace(0,pi,13);q=[(-.36,0),(-.36,h-.055),(.36,h-.055),(.36,0),(.25,0)]+[(.25*cos(a),.40*sin(a)) for a in t[1:-1]]+[(-.25,0)];_pr(o,'oak',[(a,-b) for a,b in q],-.035,.035,_OK,.006);m.merge(_up(o),(x,0,0),ry=pi/2)
    X(m,'oak',w*.64-.07,.07,.035,(0,h-.12,0),_OD);return m
def ehdch():   # a dining chair: a round bent back, a seat woven of cord
    m=M();s=.45
    for a in(-1,1):
        T(m,'oak',[(a*.19,0,.19),(a*.185,s-.01,.175)],.016,_OK,n=8);T(m,'oak',[(a*.20,0,-.20),(a*.195,s,-.185),(a*.205,.62,-.20),(a*.21,.70,-.17)],.016,_OK,n=8);T(m,'oak',[(a*.187,s-.03,.175),(a*.193,s-.03,-.185)],.013,_OK,n=8);T(m,'oak',[(a*.19,.20,.183),(a*.196,.20,-.19)],.009,_OK,n=6)
    for z,y in((.175,s-.03),(-.185,s-.03)):T(m,'oak',[(-.19,y,z),(.19,y,z)],.013,_OK,n=8)
    t=np.linspace(-.62*pi,.62*pi,19);T(m,'oak',[(.235*sin(a),.715+.02*cos(a),-.235*cos(a)+.0) for a in t],.019,_OK,n=8);T(m,'oak',[(.215*sin(a),.60,-.215*cos(a)-.0) for a in np.linspace(-.38*pi,.38*pi,11)],.011,_OK,n=6)
    _pr(m,'cord',_rrc(.395,.385,.05),s-.022,s+.006,(.88,.78,.60),.01);[X(m,'cord',.375,.003,.004,(0,s+.0062,z),(.62,.50,.34),r=0) for z in np.linspace(-.165,.165,16)];return m
def ehbed(w=1.60,l=2.06):   # a low wide bed: the headboard is a slab with its bark edge
    m=M();o=M();_pr(o,'oak',[(x,-z-.62) for x,z in _edge(w+.62,.62,17,.03,23)],-.03,.03,_OK,.012,_OD);q=M();q.merge(_up(o),(0,0,0));m.merge(q,(0,0,-l/2-.07),rx=-.06) if 0 else m.merge(q,(0,0,-l/2-.05))
    for x in(-w*.38,w*.38):X(m,'oak',.09,.34,.05,(x,.17,-l/2-.05),_OD)
    _pr(m,'oak',_rrc(w+.22,l+.12,.14),.13,.22,_OK,.014);_pr(m,'oak',_rrc(w-.35,l-.45,.10),0,.13,_OD,.01)
    cush(m,w,.22,l-.02,(0,.33,0),C=(.96,.95,.92),puff=.015);q=[(-w/2-.05,.27),(-w/2-.035,.45),(-w/2+.04,.485),(0,.497),(w/2-.04,.485),(w/2+.035,.45),(w/2+.05,.27)]
    z0,z1=-.42,l/2+.03;V=[];g=rnd(5)
    zz=np.linspace(z0,z1,13);xx=np.array([np.interp(np.linspace(0,1,23),np.linspace(0,1,7),[a[0] for a in q]),np.interp(np.linspace(0,1,23),np.linspace(0,1,7),[a[1] for a in q])]).T
    for j,z in enumerate(zz):
        for i,(x,y) in enumerate(xx):V.append((x,y+.010*sin(i*1.1+j*.7)*cos(j*1.3-i*.4)*(1 if 3<i<19 else .3)-(.19 if j==12 else 0),z+(.028 if j==12 else 0)))
    V=np.array(V);F=[]
    for j in range(12):
        for i in range(22):a=j*23+i;F+=[[a,a+23,a+1],[a+1,a+23,a+24]]
    F=np.array(F);v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=F if v[:,1].sum()>0 else F[:,::-1];m.add('linen',V,F,V[:,[0,2]],(1,1,1),smooth(V,F))
    B_=M();cush(B_,w+.10,.05,.34,(0,.505,-.42),C=(.97,.96,.93),puff=.01);m.merge(B_,(0,0,0))
    for s in(-1,1):q=M();cush(q,.68,.44,.17,(0,0,0),C=(.98,.97,.95),puff=.06);m.merge(q,(s*.38,.60,-l/2+.26),rx=-1.02)
    q=M();cush(q,.50,.34,.13,(0,0,0),C=(.72,.58,.42),puff=.05);m.merge(q,(0,.63,-l/2+.48),rx=-.9);return m
def ehdrm(r=.25,h=.50):   # a drum with narrow staves: a night table
    m=M();n=30;L(m,'oak',[(0,.02),(r-.022,.02),(r-.022,h-.03),(0,h-.03)],n=30,C=_OD)
    for i in range(n):a=2*pi*i/n;o=M();cy(o,'oak',.0245,h-.03,(0,0,0),_OK,n=8);m.merge(o,((r-.022)*cos(a),0,(r-.022)*sin(a)))
    _pr(m,'oak',[(r*1.04*cos(t)*(1+.02*sin(3*t)),r*1.04*sin(t)*(1+.02*sin(3*t))) for t in np.linspace(0,2*pi,37)[:-1]],h-.035,h,_OK,.01,_OD);return m
def _reed(m,w,h,x,y,z,n=None):   # a front of narrow rounded staves
    n=n or round(w/.042);V=[];F=[];N=[]
    for i in range(n):
        c=x-w/2+w*(i+.5)/n;r=w/n/2-.0012
        for j,t in enumerate(np.linspace(pi,0,5)):
            for yy in(y-h/2,y+h/2):V.append((c+r*cos(t),yy,z+r*.75*sin(t)));N.append((cos(t),0,sin(t)))
        k=i*10
        for j in range(4):a=k+2*j;F+=[[a,a+2,a+3],[a,a+3,a+1]]
    V=np.array(V);N=np.array(N,float);F=np.array(F);v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((v*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);m.add('oak',V,F,V[:,:2],_OK,N);X(m,'oak',w,h,.004,(x,y,z-.001),_OD,r=0)
def ehdrs():   # six drawers behind staves of oak
    m=M();w,h,d=1.40,.80,.48;_pr(m,'oak',_rrc(w-.12,d-.10,.05),0,.08,_OD,.006);X(m,'oak',w,h-.13,d-.03,(0,.08+(h-.13)/2,-.012),_OK,r=.012)
    for j in range(2):
        for i in(-1,1):_reed(m,w/2-.035,.300,i*(w/4-.004),.245+j*.318,d/2-.026);T(m,'brass',[(i*w/4-.05,.245+j*.318+.115,d/2-.006),(i*w/4-.05,.245+j*.318+.115,d/2+.018),(i*w/4+.05,.245+j*.318+.115,d/2+.018),(i*w/4+.05,.245+j*.318+.115,d/2-.006)],.005,(.70,.52,.28),n=6)
    _pr(m,'oak',_edge(w+.05,d+.03,23,.010),h-.05,h,_OK,.012,_OD);return m
def ehwar(open_=0):   # two tall arched doors of staves
    m=M();w,h,d=1.30,2.05,.60;X(m,'oak',w,h,d-.03,(0,h/2,-.015),_OK,r=.02);X(m,'oak',w+.02,.05,d,(0,h-.005,0),_OD,r=.012);X(m,'oak',w-.06,.07,d-.05,(0,.035,.0),_OD)
    for s in(-1,1):
        c=s*w/4;W=w/2-.05;H_=1.78;n=13
        for i in range(n):
            x=c-W/2+W*(i+.5)/n;t=(x-c)/(W/2);y1=.11+H_-W*.34*(1-np.sqrt(max(0,1-t*t*.97)));_reed(m,W/n,y1-.11,x,(y1+.11)/2,d/2-.026,1)
        A=[(c-W/2,.11),(c+W/2,.11)]+[(c+W/2*cos(a),.11+H_-W*.34+W*.34*sin(a)) for a in np.linspace(0,pi,15)];T(m,'oak',[(x,y,d/2-.020) for x,y in A+[A[0]]],.011,_OD,n=6);T(m,'brass',[(s*.045,.95,d/2-.012),(s*.045,.95,d/2+.022),(s*.045,1.17,d/2+.022),(s*.045,1.17,d/2-.012)],.006,(.70,.52,.28),n=6)
    return m
def ehnic():   # niches in white plaster, arched, with things on their shelves
    m=M();w,h,d=1.84,2.12,.32;q=_arch(.48,1.62,12);r=.05;_face(m,'matte',w,h,[(x,.32,q) for x in(-.58,0,.58)],d/2-.24,d/2,_PL)
    for V,nn in(([(-w/2,0,d/2),(-w/2,h,d/2),(-w/2,h,-d/2),(-w/2,0,-d/2)],(-1,0,0)),([(w/2,0,d/2),(w/2,h,d/2),(w/2,h,-d/2),(w/2,0,-d/2)],(1,0,0)),([(-w/2,h,d/2),(w/2,h,d/2),(w/2,h,-d/2),(-w/2,h,-d/2)],(0,1,0))):V=np.array(V,float);f=np.array([[0,1,2],[0,2,3]]);f=f if np.cross(V[1]-V[0],V[2]-V[0])@np.array(nn)>0 else f[:,::-1];m.add('matte',V,f,V[:,:2],_PL,np.tile(np.array(nn,float),(4,1)))
    k=0
    for x in(-.58,0,.58):
        for j,y in enumerate((.32,.74,1.14,1.50)):
            if j:X(m,'oak',.478,.026,.235,(x,y,d/2-.122),_OK)
            y+=.013 if j else 0;k+=1
            if (k*5)%7 in(0,3) and j<3:m.merge(shelf4(lambda u,x=x:(np.array([x-.22+u,0,d/2-.06]),0),.44,y,.36,rnd(k)),(0,0,0))
            elif j<3:_pot(m,x-.11,y,d/2-.12,k,1.05,_PC[k%6]);_pot(m,x+.10,y,d/2-.11,k+1,.95,_PC[(k*2+1)%6])
            else:_pot(m,x,y,d/2-.12,1,.9,_PC[(k+2)%6])
    X(m,'oak',w+.02,.045,d+.02,(0,h+.02,0),_OK,r=.01);return m
def ehrug():   # a rug with the outline of a river pebble
    m=M();t=np.linspace(0,2*pi,49)[:-1];f=lambda s:[(s*1.42*cos(a)*(1+.07*cos(2*a+.6)+.05*sin(3*a)),s*1.02*sin(a)*(1+.09*sin(2*a)+.04*cos(3*a+1))) for a in t];_pr(m,'wool',f(1.),0,.014,(.80,.74,.62),.007)
    for s,c_ in((.80,(.62,.55,.42)),(.56,(.40,.44,.28)),(.30,(.58,.36,.22))):Q=np.array(f(s));P=np.r_[np.c_[Q[:,0],np.full(48,.0145+(1-s)*.002),Q[:,1]],[[0,.0145+(1-s)*.002,0]]];F=np.array([[48,(i+1)%48,i] for i in range(48)]);v=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]);F=F if v[1]>0 else F[:,::-1];m.add('wool',P,F,P[:,[0,2]],c_,np.tile((0,1.,0),(49,1)))
    return m
def _base(w,top=1,d=.62,h=.91):   # a kitchen cupboard with a front of staves and a stone top
    m=M();X(m,'black',w-.02,.09,d-.09,(0,.045,-.03),(.14,.12,.11),r=0);y1=h-.04 if top else .64;X(m,'oak',w,y1-.09,d-.04,(0,(y1+.09)/2,-.012),_OK,r=.003)
    if not top:   # under a sink the body stops below the bowl
        [X(m,'oak',.018,.25,d-.04,(s*(w/2-.009),.75,-.012),_OK,r=.002) for s in(-1,1)];X(m,'oak',w-.02,.25,.018,(0,.75,-d/2+.017),_OK,r=.002);[X(m,'oak',w/2-.33,.25,.018,(s*(w/4+.165),.75,d/2-.041),_OK,r=.002) for s in(-1,1)]
    if top:_pr(m,'stone',_rrc(w+.004,d+.03,.012,2),h-.04,h,_ST,.006)
    return m
def ehbas(w=.90,drw=0):
    m=_base(w);d=.62;n=2 if w>.7 else 1
    if drw:[(_reed(m,w-.02,.245,0,.225+j*.255,d/2-.030),T(m,'brass',[(-.07,.225+j*.255+.10,d/2-.01),(-.07,.225+j*.255+.10,d/2+.014),(.07,.225+j*.255+.10,d/2+.014),(.07,.225+j*.255+.10,d/2-.01)],.005,(.70,.52,.28),n=6)) for j in range(3)]
    else:
        for i in range(n):x=(i-(n-1)/2)*w/n;_reed(m,w/n-.016,.745,x,.475,d/2-.030);s=1 if i==0 else -1;xx=x+s*(w/n/2-.05) if n>1 else x+w/2-.07;T(m,'brass',[(xx,.68,d/2-.01),(xx,.68,d/2+.016),(xx,.82,d/2+.016),(xx,.82,d/2-.01)],.005,(.70,.52,.28),n=6)
    return m
def ehcrn(w=1.07):   # the cupboard in the corner: half its front goes on behind the next one
    m=_base(w);_reed(m,.42,.745,-w/2+.22,.475,.31-.030);X(m,'oak',w-.45,.745,.012,(.215,.475,.285),_OK,r=.002);T(m,'brass',[(-w/2+.38,.68,.30),(-w/2+.38,.68,.326),(-w/2+.38,.82,.326),(-w/2+.38,.82,.30)],.005,(.70,.52,.28),n=6);return m
def ehsnk():   # a trough of stone let into the counter
    m=_base(.90,0);d=.62;_pr(m,'stone',_rrc(.12,d+.03,.01,2) and [(a-.39,b) for a,b in _rrc(.124,d+.03,.01,2)],.87,.91,_ST,.005);_pr(m,'stone',[(a+.39,b) for a,b in _rrc(.124,d+.03,.01,2)],.87,.91,_ST,.005);X(m,'stone',.66,.04,.13,(0,.89,-.26),_ST,r=.003)
    X(m,'stone',.66,.26,.05,(0,.785,.315),(.74,.72,.67),r=.012)
    for w_,h_,d_,p in((.03,.22,.46,(-.315,.80,.06)),(.03,.22,.46,(.315,.80,.06)),(.66,.22,.03,(0,.80,-.185)),(.66,.02,.50,(0,.69,.05))):X(m,'stone',w_,h_,d_,p,(.70,.68,.63),r=0)
    for i in(-1,1):_reed(m,.434,.54,i*.225,.37,d/2-.030);T(m,'brass',[(i*.05,.48,d/2-.01),(i*.05,.48,d/2+.016),(i*.05,.60,d/2+.016),(i*.05,.60,d/2-.01)],.005,(.70,.52,.28),n=6)
    T(m,'brass',[(0,.91,-.255),(0,1.16,-.255)]+[(0,1.16+.09*sin(a),-.165-.09*cos(a)) for a in np.linspace(.2,pi,8)]+[(0,1.12,-.075)],.011,(.70,.52,.28),n=9);[(cy(m,'brass',.014,.05,(s*.10,.91,-.255),(.70,.52,.28),n=12),T(m,'brass',[(s*.10,.955,-.255),(s*.15,.965,-.245)],.005,(.70,.52,.28),n=6)) for s in(-1,1)];return m
def ehckt():   # a cooktop of black glass over an oven
    m=_base(.76);d=.62;X(m,'gloss',.60,.008,.50,(0,.914,.0),(.03,.03,.035),r=.002)
    for x,z,r in((-.15,-.12,.085),(.15,-.12,.07),(-.15,.12,.07),(.15,.12,.085)):T(m,'steel',[(x+r*cos(a),.9185,z+r*sin(a)) for a in np.linspace(0,2*pi,25)],.0012,(.55,.55,.56),n=4)
    X(m,'gloss',.60,.52,.02,(0,.47,d/2-.02),(.04,.04,.045),r=.004);T(m,'brass',[(-.24,.70,d/2-.01),(-.24,.70,d/2+.03),(.24,.70,d/2+.03),(.24,.70,d/2-.01)],.007,(.70,.52,.28),n=7);X(m,'black',.60,.08,.02,(0,.79,d/2-.02),(.10,.10,.10),r=.003);[(lambda q:(cy(q,'brass',.017,.022,(0,0,0),(.70,.52,.28),n=14),m.merge(q,(x,.79,d/2-.012),rx=pi/2)))(M()) for x in(-.21,-.07,.07,.21)];return m
def ehshf(w=1.20):   # one thick plank with its bark edge, bowls and jars on it
    m=M();_pr(m,'oak',[(x,z+.13) for x,z in _edge(w,.24,31,.012)],0,.05,_OK,.010,_OD);[T(m,'black',[(x,-.10,.006),(x,-.012,.20)],.007,_BK,n=6) for x in(-w*.36,w*.36)];[X(m,'black',.03,.14,.008,(x,-.06,.004),_BK,r=0) for x in(-w*.36,w*.36)]
    for i,x in enumerate(np.linspace(-w/2+.14,w/2-.14,5)):
        if i==1:[L(m,'ceramic',[(0,0),(.05,0),(.095,.045),(.088,.045),(.045,.010),(0,.010)],(x,.05+j*.022,.13),_PC[j%6],n=22) for j in range(4)]
        elif i==3:[L(m,'ceramic',[(0,0),(.085,0),(.105,.012),(.10,.014),(0,.006)],(x,.05+j*.011,.13),(.88,.85,.77),n=24) for j in range(6)]
        else:_pot(m,x,.05,.13,(2,0,3)[i//2],1.0,_PC[(i+2)%6])
    return m
def ehvan():   # a bowl of river stone on a slab of oak
    m=M();_pr(m,'oak',_edge(1.10,.52,41,.014),.74,.80,_OK,.012,_OD);[X(m,'oak',.07,.74,.40,(x,.37,0),_OD,r=.008) for x in(-.42,.42)];X(m,'oak',.77,.03,.38,(0,.24,0),_OK,r=.004)
    t=np.linspace(0,2*pi,33);o=M();L(o,'stone',[(0,0),(.12,0),(.21,.05),(.235,.115),(.215,.12),(.19,.07),(.10,.028),(0,.025)],n=34,C=(.62,.60,.56));m.merge(o,(0,.80,.02));T(m,'brass',[(0,.80,-.19),(0,1.06,-.19),(0,1.085,-.16),(0,1.075,-.06)],.012,(.70,.52,.28),n=9);T(m,'brass',[(0,1.06,-.19),(0,1.10,-.20)],.007,(.70,.52,.28),n=6)
    for i in range(3):q=M();cush(q,.30,.055,.24,(0,0,0),'terry',C=((.92,.90,.84),(.62,.66,.52),(.92,.90,.84))[i],puff=.012) if 0 else X(q,'terry',.30,.05,.24,(0,0,0),((.92,.90,.84),(.62,.66,.52),(.92,.90,.84))[i],r=.018);m.merge(q,(-.18,.283+i*.052,.03))
    L(m,'basket' if 0 else 'cord',[(0,0),(.11,0),(.13,.09),(.135,.18),(.125,.18),(.118,.09),(.10,.012),(0,.012)],(.20,.255,.02),(.80,.68,.50),n=24);return m
def ehmir():   # a mirror with the outline of a pebble
    m=M();t=np.linspace(0,2*pi,41)[:-1];f=lambda s:[(s*(.33*cos(a)*(1+.06*cos(2*a+1)+.05*sin(3*a))),s*(.43*sin(a)*(1+.05*sin(2*a+.4)))) for a in t];o=M();_pr(o,'oak',[(x,-y) for x,y in f(1.)],0,.026,_OK,.008,_OD);m.merge(_up(o),(0,0,0))
    Q=np.array(f(.93));P=np.r_[np.c_[Q,np.full(40,.0268)],[[0,0,.0268]]];F=np.array([[40,i,(i+1)%40] for i in range(40)]);v=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]);F=F if v[2]>0 else F[:,::-1];m.add('mirror',P,F,P[:,:2],(1,1,1),np.tile((0,0,1.),(41,1)));return m
def ehtub():   # a deep egg of pale stone
    m=M();n=44;prof=[(.55,0),(.70,.02),(.90,.22),(1.0,.44),(1.03,.58),(1.0,.60),(.95,.56),(.90,.40),(.78,.20),(.60,.12),(.0,.11)];V=[];A=np.linspace(0,2*pi,n,endpoint=False)
    for s,y in prof:
        for a in A:x=s*.82*cos(a);z=s*(.40+.035*cos(a))*sin(a);V.append((x,y+(.055*cos(a)**2*(y/.6)**3 if y>.3 else 0),z))
    V=np.array(V);F=[]
    for k in range(len(prof)-1):
        for i in range(n):j=(i+1)%n;F+=[[k*n+i,(k+1)*n+i,(k+1)*n+j],[k*n+i,(k+1)*n+j,k*n+j]]
    F=np.array(F);N=smooth(V,F);N=N if N[2*n][0]>0 else -N;v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((v*N[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F);m.add('matte',V,F,V[:,[0,2]],(.90,.88,.83),N)
    cy(m,'brass',.03,.006,(0,.108,0),(.70,.52,.28),n=20);T(m,'brass',[(.0,0,-.50),(.0,.86,-.50),(.0,.92,-.46),(.0,.92,-.34),(.0,.88,-.31)],.014,(.70,.52,.28),n=9);cy(m,'brass',.05,.012,(0,0,-.50),(.70,.52,.28),n=20);T(m,'brass',[(-.07,.62,-.50),(.07,.62,-.50)],.008,(.70,.52,.28),n=7);return m
def ehpnd(l=1.35):   # a broad shell of thin plaster, white inside
    m=M();L(m,'matte',[(0,0),(.06,0),(.055,-.03),(0,-.032)][::-1],n=20,C=(.9,.88,.82));T(m,'black',[(0,-.03,0),(0,-l+.22,0)],.004,(.2,.2,.2));R_=.34;q=[(.03+(R_-.03)*sin(t),-l+.22-(.22)*(1-cos(t))) for t in np.linspace(0,pi/2,11)];L(m,'matte',(q+[(R_-.008,-l)]+[(a-.010,b-.008) for a,b in q[::-1]][1:])[::-1],n=44,C=(.86,.83,.76));S(m,'glow',(0,-l+.10,0),.065,(1.,.86,.62));cy(m,'brass',.022,.05,(0,-l+.165,0),(.70,.52,.28),n=14);return m
def ehbnc():   # a bench from half a trunk under an oak back that leans
    m=M();_pr(m,'oak',[(x,z+.03) for x,z in _edge(1.42,.42,51,.018)],.40,.47,_OK,.014,_OD)
    for x in(-.50,.50):_pr(m,'oak',[(x+a,b+.03) for a,b in _rrc(.10,.34,.03)],0,.40,_OD,.006)
    o=M();_pr(o,'oak',[(x,-z) for x,z in _edge(1.38,.26,53,.014)],-.018,.018,_OK,.008,_OD);q=M();q.merge(_up(o),(0,0,0));m.merge(q,(0,.76,-.245),rx=-.20)
    for x in(-.45,.45):T(m,'oak',[(x,.42,-.15),(x,.62,-.198),(x,.84,-.243)],.018,_OD,n=8)
    q=M();cush(q,1.20,.06,.36,(0,.50,.05),C=(.62,.66,.52),puff=.015);m.merge(q,(0,0,0));return m
def ehpeg():   # a branch with its twigs cut short, to hang coats on
    m=M();g=rnd(9);P=[(x,.02*sin(x*4),.045+.008*cos(x*7)) for x in np.linspace(-.62,.62,15)];T(m,'oak',P,.022,(.70,.54,.38),n=9);[S(m,'oak',p,.0225,(.86,.70,.48),n=9) for p in(P[0],P[-1])]
    for i in range(6):x=-.50+i*.20;y=.02*sin(x*4);T(m,'oak',[(x,y,.055),(x+.012*(-1)**i,y+.025,.095),(x+.02*(-1)**i,y+.075,.12)],.0105,(.66,.50,.34),n=7);S(m,'oak',(x+.02*(-1)**i,y+.076,.12),.0108,(.86,.70,.48),n=8)
    [cy(m,'black',.012,.03,(x,-.015,.012),_BK,n=8) for x in(-.40,.40)];return m
def ehsoi():   # what lies under the grass, behind glass
    m=M();W,H_=.52,.92;[X(m,'oak',w,h,.05,(x,y,.025),_OD,r=.004) for w,h,x,y in((W,.035,0,H_/2-.017),(W,.035,0,-H_/2+.017),(.035,H_,-W/2+.017,0),(.035,H_,W/2-.017,0))];g=rnd(4);b=[.40,.345,.17,-.05,-.27,-.425];C=[(.30,.44,.16),(.20,.13,.08),(.40,.26,.15),(.62,.44,.26),(.52,.50,.46)];n=17;xs=np.linspace(-W/2+.03,W/2-.03,n);ln=[np.full(n,.425)]+[y+.012*np.sin(xs*17+i*2)+.008*np.sin(xs*41+i) for i,y in enumerate(b[1:-1])]+[np.full(n,-.425)];ln[0]=b[0]+.006*np.sin(xs*60)
    for i,c in enumerate(C):
        V=np.array([(x,y,.030) for x,y in zip(xs,ln[i])]+[(x,y,.030) for x,y in zip(xs,ln[i+1])]);F=[]
        for k in range(n-1):F+=[[k,n+k,n+k+1],[k,n+k+1,k+1]]
        m.add('soil' if i in(1,2) and 0 else 'matte',V,np.array(F),V[:,:2],c,np.tile((0,0,1.),(2*n,1)))
    X(m,'matte',W-.04,.05,.004,(0,.415,.012),(.80,.88,.92),r=0)
    for _ in range(46):x=g.uniform(-.22,.22);T(m,'leafm',[(x,.392,.034),(x+g.uniform(-.012,.012),.392+g.uniform(.015,.045),.036)],.0022,(.36,.55,.20),n=4)
    for _ in range(9):   # roots
        x=g.uniform(-.2,.2);y=.36;P=[(x,y,.033)]
        for _ in range(4):x+=g.uniform(-.02,.02);y-=g.uniform(.02,.06);P.append((float(np.clip(x,-.22,.22)),y,.033))
        T(m,'pine',P,.0018,(.80,.68,.48),n=4)
    for i,(lo,hi,k,r0,r1) in enumerate(((-.03,.15,12,.006,.014),(-.24,-.07,16,.010,.024),(-.41,-.29,17,.024,.046))):
        for _ in range(k):r=g.uniform(r0,r1);S(m,'stone',(g.uniform(-.21+r,.21-r),g.uniform(lo,hi),.030),r,(g.uniform(.5,.78),)*3,n=9,sy=.7)
    return m
def ehcut():   # a model cut in half: the house under its hill
    m=M();_pr(m,'oak',_rrc(.60,.34,.02),0,.02,_OD,.004);n=25;xs=np.linspace(-.28,.28,n);h=lambda x:.035+.115*np.exp(-(x/.16)**2);zz=[-.14,-.09,-.04,.0]
    V=[(x,h(x)*(.6+.4*(z+.14)/.14)+.02,z) for z in zz for x in xs];F=[]
    for j in range(3):
        for i in range(n-1):a=j*n+i;F+=[[a,a+n,a+1],[a+1,a+n,a+n+1]]
    V=np.array(V);F=np.array(F);v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=F if v[:,1].sum()>0 else F[:,::-1];m.add('matte',V,F,V[:,[0,2]],(.34,.48,.18),smooth(V,F))
    b=M();_face(b,'matte',.56,.16,[(-.075,.012,_arch(.13,.075,8,.03)),(.075,.012,_arch(.13,.075,8,.03))],-.10,0,(.50,.35,.22));V2=[]   # the cut face, cropped to the hill by a plain stack of strips
    for i in range(n-1):
        x0,x1=xs[i],xs[i+1];lo=.02;c=(x0+x1)/2;ins=[q for q in(-.075,.075) if abs(c-q)<.062];y0=.02+(.088 if ins else 0);V=np.array([(x0,y0,.0),(x1,y0,.0),(x1,h(x1)+.02,.0),(x0,h(x0)+.02,.0)]);m.add('matte',V,np.array([[0,1,2],[0,2,3]]),V[:,:2],(.48,.33,.21),np.tile((0,0,1.),(4,1)))
    for q in(-.075,.075):X(m,'matte',.125,.088,.004,(q,.064,-.10),_PL,r=0);X(m,'oak',.125,.004,.10,(q,.022,-.05),_OK,r=0);X(m,'matte',.125,.004,.10,(q,.106,-.05),_PL,r=0);X(m,'glow',.012,.012,.012,(q,.096,-.05),(1.,.85,.6),r=.004);X(m,'linen',.05,.018,.025,(q-.02,.034,-.06),(.62,.66,.5),r=.004);[X(m,'matte',.004,.088,.10,(q+s*.0625,.064,-.05),_PL,r=0) for s in(-1,1)]
    for x,z,s in((-.22,-.06,1),(.21,-.09,.8),(-.17,-.11,.7)):y=h(x)*.8+.02;cy(m,'pine',.004,.05*s,(x,y-.005,z),(.85,.82,.76),n=6);S(m,'leafm',(x,y+.06*s,z),.026*s,(.42,.58,.24),n=9,sy=1.3)
    return m
_g=dict(lbcrv.__globals__);_g['RW4']=2.695;_lb=_ty.FunctionType(lbcrv.__code__,_g,'ehlib',lbcrv.__defaults__)
_YS=[.09,.45,.80,1.14,1.47,1.79]
ehlib=lambda seed=5:_lb(2.24,40.,False,seed,_YS,.32)
_F=['#e9e2d2','#c9bfa6','#8f9a74','#b98a5e','#6f7a80','#a65a3c','#4f5a48'];_W=['#ffffff','#e0b98c','#a87452','#6b4a38','#2f2a27'];_PT=['#ffffff','#efe4cf','#e4cdb2','#d8b69a','#c3c9b0','#b9c3c4']
add12('Earth house','Seating',[('eh_sof','Deep sofa on an oak slab','couch linen bolster live edge '+_k,ehsof,_F),('eh_so2','Small sofa on an oak slab','couch loveseat linen bolster live edge '+_k,lambda:ehsof(1.62),_F),('eh_chr','Round chair of bent oak','armchair barrel lounge '+_k,ehchr,_F),('eh_dch','Dining chair with a cord seat','chair woven bent wood kitchen '+_k,ehdch,_W),('eh_bnc','Slab bench with a leaning back','bench hall entry live edge cushion '+_k,ehbnc,_F)])
add12('Earth house','Tables',[('eh_tab','Dining table from one wide slab','table kitchen live edge oak wood '+_k,ehtab,_W),('eh_dsk','Writing desk from one slab','desk office table live edge oak '+_k,lambda:ehtab(1.50,.66,.74),_W),('eh_drm','Drum night table','side table nightstand bedside staves '+_k,ehdrm,_W)])
add12('Earth house','Beds',[('eh_bed','Low bed with a slab headboard','queen bed live edge oak linen '+_k,ehbed,_F)])
add12('Earth house','Storage',[('eh_drs','Dresser with staves','drawers chest reeded fluted oak '+_k,ehdrs,_W),('eh_war','Wardrobe with arched doors','closet armoire reeded fluted oak '+_k,ehwar,_W),('eh_nic','Three arched niches','shelves plaster display wall alcove '+_k,ehnic,_PT),('eh_lib','Bookcase for a round wall','library shelves books curved '+_k,ehlib,_W),('eh_li2','Bookcase for a round wall, other books','library shelves curved '+_k,lambda:ehlib(23),_W)])
add12('Earth house','Kitchen',[('eh_bas','Kitchen cupboard with staves','base cabinet counter stone reeded fluted '+_k,ehbas,_W),('eh_dra','Kitchen drawers with staves','base cabinet counter stone reeded fluted drawers '+_k,lambda:ehbas(.60,1),_W),('eh_crn','Corner cupboard with staves','base cabinet blind corner counter stone '+_k,ehcrn,_W),('eh_snk','Stone trough sink','kitchen sink farmhouse counter reeded '+_k,ehsnk,_W),('eh_ckt','Glass cooktop over an oven','stove range induction oven cooker '+_k,ehckt,_W)])
add12('Earth house','Storage',[('eh_shf','Bark-edge shelf with bowls','wall shelf open kitchen dishes '+_k,ehshf,_W)],'w')
add12('Earth house','Bathroom',[('eh_van','Stone bowl on an oak slab','vanity sink washbasin vessel '+_k,ehvan,_W),('eh_tub','Egg-shaped tub','bath bathtub soaking stone freestanding '+_k,ehtub,_PT)])
add12('Earth house','Bathroom',[('eh_mir','Pebble mirror','mirror round organic wall '+_k,ehmir,_W)],'w')
add12('Earth house','Rugs',[('eh_rug','Pebble-shaped wool rug','rug carpet oval round '+_k,ehrug,_F)])
add12('Earth house','Lamps',[('eh_pnd','Broad plaster shell lamp','pendant hanging lamp dome bowl '+_k,ehpnd,_PT),('eh_pn2','Broad plaster shell lamp, short','pendant hanging lamp dome bowl low ceiling '+_k,lambda:ehpnd(.62),_PT),('eh_pn3','Broad plaster shell lamp, long','pendant hanging lamp dome bowl high ceiling table '+_k,lambda:ehpnd(2.0),_PT)],'c')
add12('Earth house','Heating and cooling',[('eh_stv','Plaster stove with a warm bench','masonry heater wood burning fire fireplace mass bench '+_k,ehstv,_PT)])
add12('Earth house','Storage',[('eh_peg','Branch with coat pegs','coat rack hooks hats wall hall '+_k,ehpeg,_W)],'w')
add12('Earth house','Wall art',[('eh_soi','A slice of the ground behind glass','soil layers earth science picture '+_k,ehsoi)],'w')
add12('Earth house','Little things',[('eh_cut','Cut-open model of a hill house','model toy building section '+_k,ehcut)])
LAMP.update(eh_pnd=(0,1.7),eh_pn2=(0,1.6),eh_pn3=(0,1.7),eh_stv=(0,1.1))
KIT2+=KIT12[K96:]
