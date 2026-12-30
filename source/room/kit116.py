"""For the wave house: furniture poured, bent and hollowed like the shells above it. Curved white seats, pebble tables, lamps of thin petals, a stone tub. Our own designs."""
from math import pi,sin,cos
K116=len(KIT12);_k='wave house curved shell organic sculptural concrete white brazil '
CR=(.93,.90,.84);PL=(1.,.985,.95);IP=(.50,.33,.22);IPD=(.34,.22,.15);TE=(.80,.55,.36);BZ=(.80,.62,.38);SN=(.86,.80,.70)
def surf(m,mat,G,C,flip=False):   # a smooth sheet through a grid of points [i][j]
    G=np.asarray(G,float);a,b=G.shape[:2];P=G.reshape(-1,3);k=(np.arange(a-1)[:,None]*b+np.arange(b-1)).ravel();F=np.concatenate([np.stack([k,k+1,k+b],1),np.stack([k+1,k+b+1,k+b],1)]);F=F[:,::-1] if flip else F
    v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,j],v) for j in range(3)]
    for i,j in((0,-1),):   # closed rings: the seam is smooth
        if np.allclose(G[:,0],G[:,-1]):Q=N.reshape(a,b,3);s=Q[:,0]+Q[:,-1];Q[:,0]=s;Q[:,-1]=s
        if np.allclose(G[0],G[-1]):Q=N.reshape(a,b,3);s=Q[0]+Q[-1];Q[0]=s;Q[-1]=s
    for i in(0,a-1):   # rings drawn together in one point
        if np.ptp(G[i],axis=0).max()<1e-9:N.reshape(a,b,3)[i]=N.reshape(a,b,3)[i].sum(0)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=0),axis=2).max(1))];w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=1),axis=2).max(0))]
    m.add(mat,P,F,np.stack([np.repeat(u,b),np.tile(w,a)],1),C,N);return m
def out(m,mat,G,C):   # the same, with its good side turned away from the middle
    G=np.asarray(G,float);a,b=G.shape[:2];v=np.cross(G[1:,:-1]-G[:-1,:-1],G[:-1,1:]-G[:-1,:-1]);c=G.reshape(-1,3).mean(0);return surf(m,mat,G,C,((v*(G[:-1,:-1]-c)).sum()>0))
def peb(a,b,q=2.4,e=.10,n=44):   # the outline of a pebble, seen from above
    t=np.linspace(0,2*pi,1441);r=1+e*np.cos(t-.7)+e*.5*np.cos(2*t+.5);P=np.stack([a*r*np.sign(np.cos(t))*np.abs(np.cos(t))**(2/q),b*r*np.sign(np.sin(t))*np.abs(np.sin(t))**(2/q)],1)
    d=np.diff(P,axis=0);l=np.linalg.norm(d,axis=1);h=np.unwrap(np.arctan2(d[:,1],d[:,0]));w=l/l.sum()*.35+np.r_[0,np.abs(np.diff(h))]/(2*pi)*.65;w=np.r_[0,np.cumsum(w)];w/=w[-1];k=np.linspace(0,1,n+1);O=np.stack([np.interp(k,w,P[:,j]) for j in(0,1)],1);O[-1]=O[0];return O   # points close together where it bends
def body(m,mat,O,prof,C,c=(0,0,0)):   # an outline carried up through (scale, height); the ends close by themselves
    return out(m,mat,[[(c[0]+x*s,c[1]+y,c[2]+z*s) for x,z in O] for s,y in prof],C)
def arc_(R,a0,a1,P,n=36):   # an outline (radius, height) swept round the y axis
    return [[(r*sin(a),y,-r*cos(a)) for r,y in P] for a in np.linspace(a0,a1,n)]
def rnd(r0,r1,y0,y1,q=.05,n=4):
    O=[]
    for x,y,a in((r1-q,y1-q,0),(r0+q,y1-q,90),(r0+q,y0+q,180),(r1-q,y0+q,270)):O+=[(x+q*cos((a+90*i/n)*pi/180),y+q*sin((a+90*i/n)*pi/180)) for i in range(n+1)]
    return O+[O[0]]
def swp(m,mat,R,a0,a1,P,C,n=36,end=.10):   # a cushion along a bend; both ends roll off softly
    P=np.array(P,float);c=P.mean(0);G=[];L=(a1-a0)*R
    for t in np.concatenate([np.sin(np.linspace(-pi/2,0,7))*end+end,np.linspace(end,L-end,n)[1:-1],L-end+np.sin(np.linspace(0,pi/2,7))*end]):
        d=min(t,L-t);k=np.sqrt(max(0,1-(1-min(1,d/end))**2)) if d<end else 1.;h=1-(1-k)*min(1.,.5*end/ (np.ptp(P[:,1])/2)) if k>.02 else 0.;h=k**.55 if d<end else 1.;a=a0+t/R;G.append([((c[0]+(r-c[0])*h)*sin(a),c[1]+(y-c[1])*h,-(c[0]+(r-c[0])*h)*cos(a)) for r,y in P])
    return out(m,mat,G,C)
# ---------- seats
def onsof(h=46):   # a sofa that bends round its guests, back and seat like two waves
    m=M();o=M();a=h*pi/180;R=1.55;swp(o,'oak',R+.45,-a+.05,a-.05,rnd(R+.10,R+.80,0,.07,.02,2),IPD,30,.04);swp(o,'linen',R+.42,-a,a,[(R+x,y) for x,y in((.02,.11),(.0,.20),(.0,.36),(.05,.435),(.16,.452),(.40,.435),(.60,.42),(.64,.30),(.62,.11),(.30,.095),(.02,.11))],PL,34,.14)
    swp(o,'linen',R+.72,-a,a,[(R+x,y) for x,y in((.60,.10),(.56,.30),(.565,.52),(.60,.68),(.68,.755),(.78,.74),(.845,.64),(.86,.42),(.84,.20),(.80,.10),(.60,.10))],(.97,.955,.92),34,.16)
    for s,c_ in((-.66,(.30,.42,.44)),(.62,(.82,.66,.44)),(.34,(.90,.86,.78))):q=M();cush(q,.44,.40,.12,(0,0,0),C=c_,puff=.05);t=M();t.merge(q,(0,0,0),rx=-.26);g=s*a;o.merge(t,((R+.49)*sin(g),.655,-(R+.49)*cos(g)),ry=-g)
    m.merge(o,(0,0,(R+.86+R*cos(a))/2));return m
def onarm():   # a deep chair scooped out of one round form, turning on a plate
    m=M();n=40;T_=np.linspace(0,2*pi,n+1);hi=lambda t:.42+.34*(.5+.5*cos(t))**.9   # the rim: low in front, high behind (t=0 behind)
    def ring_(k,r):return [(r(t)*sin(t),y(t),-r(t)*cos(t)) for t in T_ for y in(k,)]
    prof=[(.0,lambda t:.075),(.30,lambda t:.075),(.36,lambda t:.10),(.395,lambda t:.22),(.41,lambda t:hi(t)*.62),(.415,lambda t:hi(t)-.05),(.395,lambda t:hi(t)-.008),(.355,lambda t:hi(t)),(.315,lambda t:hi(t)-.02),(.295,lambda t:hi(t)-.10),(.285,lambda t:min(hi(t)-.12,.44)),(.26,lambda t:.405),(.0,lambda t:.40)]
    surf(m,'wool',[[(r*sin(t),y(t),-r*cos(t)) for t in T_] for r,y in prof],PL,True)
    L(m,'wool',[(0,.395),(.20,.395),(.262,.405),(.275,.435),(.25,.468),(.16,.480),(0,.482)],(0,0,.015),(.98,.96,.93),n=36,sm=4);L(m,'steel',[(0,0),(.22,0),(.22,.012),(.04,.02),(.04,.078),(0,.078)],n=36);return m
def onchr():   # a dining chair: one bent wooden petal on a white tulip foot? no: on three splayed wooden legs
    m=M();u=np.linspace(-1,1,13);A=[]
    for v,(z,y) in zip(np.linspace(0,1,16),curve([(.235,.415),(.20,.452),(.06,.446),(-.10,.438),(-.195,.462),(-.245,.56),(-.275,.72),(-.292,.84)],3)[:16] if 0 else [(float(p[1]),float(p[2])) for p in curve([(0,.235,.415),(0,.20,.452),(0,.06,.446),(0,-.10,.438),(0,-.195,.462),(0,-.245,.56),(0,-.275,.72),(0,-.292,.84)],3)][:22:1][::1][:22]):A.append((z,y))
    A=np.array([(float(p[1]),float(p[2])) for p in curve([(0,.235,.415),(0,.20,.452),(0,.06,.446),(0,-.10,.438),(0,-.195,.462),(0,-.245,.56),(0,-.275,.72),(0,-.292,.84)],3)]);n=len(A);V=np.linspace(0,1,n);w=np.interp(V,np.linspace(0,1,49),curve([(q,0,0) for q in(.16,.226,.236,.225,.198,.200,.216,.205,.10)],6)[:,0]);tn=np.gradient(A,axis=0);tn/=np.linalg.norm(tn,axis=1,keepdims=True)
    f=lambda o,e=0:[[(q*(w[i]-e),A[i,1]+.030*q*q*(V[i]<.55)*1.+o*(-tn[i,0])*-1 if 0 else A[i,1]+.030*q*q*np.interp(V[i],[0,.5,.7],[1,1,0])+o*abs(tn[i,0]),A[i,0]+.045*q*q*np.interp(V[i],[.5,.75,1],[0,1,1])+o*abs(tn[i,1])) for q in u] for i in range(n)]
    surf(m,'oak',f(.006),TE,False);surf(m,'oak',f(-.006),TE,True);g,b=np.array(f(.006)),np.array(f(-.006));E=lambda G:np.concatenate([G[0,:],G[1:,-1],G[-1,::-1][1:],G[::-1,0][1:]]);e1,e2=E(g),E(b);surf(m,'oak',np.stack([e1,(e1+e2)/2+np.array([0,0,0]),e2],1),(.70,.47,.30),True);surf(m,'oak',np.stack([e1,e2],1),(.70,.47,.30),False)
    for x,z,X_,Z_ in((-.13,.12,-.21,.21),(.13,.12,.21,.21),(-.11,-.13,-.19,-.24),(.11,-.13,.19,-.24)):T(m,'oak',[(x,.436,z),((x+X_)/2,.22,(z+Z_)/2),(X_,.0,Z_)],.0135,8,IPD,k=3)
    [T(m,'oak',[(-.13,.425,z),(.13,.425,z)],.011,6,IPD) for z in(.12,-.13)];return m
def onbnc():   # a low bench like a stone the water has worn
    m=M();O=peb(.78,.23,2.6,.03);body(m,'conc',O,[(.0,.0),(.66,.0),(.74,.012),(.80,.10),(.93,.26),(1.,.355),(1.,.385),(.975,.412),(.90,.424),(.0,.418)],(1.05,1.03,.98));return m
def onstl():   # a stool for the island, its seat a shallow leaf
    m=M();O=peb(.20,.165,2.3,.03);body(m,'oak',O,[(0,.632),(.80,.634),(.97,.644),(1.,.656),(.96,.667),(.80,.664),(.45,.650),(0,.645)],TE)
    for i in range(4):a=pi/4+i*pi/2;T(m,'steel',[(.09*cos(a),.638,.08*sin(a)),(.13*cos(a),.40,.125*sin(a)),(.20*cos(a),.008,.19*sin(a))],.0085,8,(.95,.94,.92),k=3)
    T(m,'steel',[(.158*cos(t),.21,.150*sin(t)) for t in np.linspace(0,2*pi,33)],.0075,6,(.95,.94,.92));return m
def onham():   # a hammock on its own bow of bent wood
    m=M();B_=[(-1.52,.98),(-1.44,.62),(-1.10,.24),(-.55,.075),(0,.045),(.55,.075),(1.10,.24),(1.44,.62),(1.52,.98)]
    for s in(-1,1):T(m,'oak',[(x,y,s*.018) for x,y in B_],.030,10,TE,k=5);T(m,'oak',[(s*.72,.055,-.52),(s*.72,.10,0),(s*.72,.055,.52)],.027,8,TE,k=5);T(m,'black',[(s*1.52,.97,-.02),(s*1.52,.97,.02)],.012,8)
    n=25;X_=np.linspace(-1.02,1.02,n);d=lambda x:.44+.30*(x/1.02)**2;W_=lambda x:.36*(1-.16*(x/1.02)**2);u=np.linspace(-1,1,13);G=[[(x,d(x)+.17*q*q,q*W_(x)) for q in u] for x in X_];st=[(1,.99,.96) if i%6 else (.36,.52,.54) for i in range(n)]
    surf(m,'cotton',G,PL,False);surf(m,'cotton',(np.array(G)-(0,.006,0)).tolist(),(.93,.91,.87),True)
    for s in(-1,1):
        i=0 if s<0 else n-1;[T(m,'jute',[tuple(G[i][j]),(s*1.30,.86+.0*j,G[i][j][2]*.30),(s*1.50,.965,0)],.0038,5,(.92,.86,.74)) for j in range(0,13,2)];T(m,'jute',[(s*1.40,.915,0),(s*1.52,.975,0)],.010,6,(.92,.86,.74));T(m,'oak',[(G[i][0][0],G[i][0][1]+.0,G[i][0][2]-.03),tuple(G[i][6]),(G[i][12][0],G[i][12][1],G[i][12][2]+.03)],.013,8,TE,k=5)
    for k in range(9):[T(m,'jute',[(X_[1+k*2+2],d(X_[1+k*2+2])+.17-.004,s*W_(X_[1+k*2+2])),(X_[2+k*2+2],d(X_[2+k*2+2])+.06,s*(W_(X_[2+k*2+2])+.02)),(X_[3+k*2+2],d(X_[3+k*2+2])+.17-.004,s*W_(X_[3+k*2+2]))],.0035,5,(.92,.86,.74),k=5) for s in(-1,1)]
    q=M();cush(q,.36,.13,.50,(0,0,0),C=(.36,.52,.54),puff=.045);m.merge(q,(-.80,.725,0),rz=-.42);return m
# ---------- tables
def oncof():   # two pebbles: a low broad one, a small one that slides over it
    m=M()
    def tb(a,b,h,c,C,q,mat='gloss'):O=peb(a,b,2.3,.08);body(m,mat,O,[(0,h-.060),(.72,h-.056),(.92,h-.044),(1.,h-.022),(1.,h-.012),(.97,h-.002),(.90,h),(0,h)],C,(c[0],0,c[1]));P=peb(a*.42,b*.42,2.2,.06,30);body(m,mat,P,[(0,0),(.90,0),(1.,.012),(.92,h*.35),(.80,h*.6),(.98,h-.05),(1.1,h-.045)],C,(c[0]+q,0,c[1]))
    tb(.60,.42,.300,(-.10,.0),(.93,.92,.89),.04);tb(.27,.23,.415,(.60,.16),IP,.02,'oak');return m
def ondin(l=1.30,b=.56):   # an oval dining table on one swelling foot
    m=M();O=peb(l,b,2.5,.0,60);body(m,'oak',O,[(0,.712),(.86,.712),(.955,.722),(1.,.736),(1.,.744),(.99,.750),(0,.750)],TE)
    P=peb(l*.40,b*.46,2.2,0,40);body(m,'conc',P,[(0,0),(.97,0),(1.,.012),(.99,.04),(.80,.20),(.66,.36),(.70,.52),(.92,.66),(1.14,.708),(0,.710)],(1.08,1.06,1.02));return m
def onsid():   # a side table like a mushroom of white stone
    m=M();L(m,'gloss',[(0,0),(.14,0),(.15,.015),(.125,.10),(.075,.24),(.065,.34),(.10,.42),(.19,.465),(.235,.482),(.240,.495),(.228,.503),(0,.503)],C=(.93,.92,.89),n=40,sm=4);return m
def ondsk():   # a desk: one sheet that starts as a leg, becomes the top and curls into a shelf
    m=M();P=[(-.80,.0),(-.79,.30),(-.75,.62),(-.62,.725),(-.40,.738),(.0,.738),(.45,.738),(.68,.72),(.78,.60),(.79,.44),(.70,.335),(.52,.325),(.36,.325)];c_=curve([(x,y,0) for x,y in P],5);t=np.gradient(c_[:,:2],axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);n_=np.stack([t[:,1],-t[:,0]],1)*.016;D=.32
    a,b=c_[:,:2]+n_,c_[:,:2]-n_
    for q,f in((a,1),(b,0)):surf(m,'oak',[[(x,y,z) for z in(-D,0,D)] for x,y in q],TE,bool(f))
    for z,f in((D,0),(-D,1)):surf(m,'oak',[[(*a[i],z),(*b[i],z)] for i in range(len(a))],(.70,.47,.30),bool(f))
    [surf(m,'oak',[[(*a[i],z) for z in(-D,D)],[(*b[i],z) for z in(-D,D)]],(.70,.47,.30),s) for i,s in((0,False),(-1,True))]
    [T(m,'steel',[(x,.325 if 0 else .722,z),(x+.03,.35,z*1.02),(x+.055,.0,z*1.04)],.0085,8,(.95,.94,.92),k=3) for x,z in((.60,.26),(.60,-.26))];return m
# ---------- bed, cupboards
def onbed(w=1.62):   # a bed on a floating oval, its headboard a wave that wraps round the pillows
    m=M();D=2.04;O=peb((w/2+.19),D/2+.10,5.,0,60);body(m,'oak',O,[(0,.135),(.90,.135),(.985,.15),(1.,.175),(1.,.205),(.985,.222),(0,.222)],TE,(0,0,.02));body(m,'black',peb(w/2-.18,D/2-.22,5.,0,40),[(1.,0),(1.,.14)],(.3,.3,.3))
    n=33;u=np.linspace(-1,1,n);X_=(w/2+.36)*np.sin(u*pi/2*.94)/sin(pi/2*.94);Z_=-D/2-.13+.44*np.abs(u)**3.2;H_=.98-.40*np.abs(u)**2.2;t=.05
    G=[]
    for i in range(n):
        j=np.array([X_[min(n-1,i+1)]-X_[max(0,i-1)],Z_[min(n-1,i+1)]-Z_[max(0,i-1)]]);j/=np.hypot(*j);nx,nz=-j[1],j[0];h=H_[i];k=.04 if i in(0,n-1) else .72 if i in(1,n-2) else 1.
        G.append([(X_[i]+nx*a*k,y,Z_[i]+nz*a*k) for a,y in((t,.22),(t*1.25,.45),(t*1.1,h-.10),(t*.75,h-.025),(0,h),(-t*.75,h-.025),(-t,h-.10),(-t,.45),(-t,.12),(t,.12),(t,.22))])
    out(m,'wool',G,(.96,.94,.90));[T(m,'wool',[(X_[i]+0,y,Z_[i]+t*1.28) for y in(.40,.6,H_[i]-.09)],.004,5,(.80,.77,.72)) for i in range(4,n-4,4)]
    BW(m,'cotton',w,.20,D-.06,(0,.325,.01),(1.,1.,.99),r=.06,puff=.008,seg=.12)
    P=[];zz=np.linspace(-.42,D/2+.035,15);xx=np.r_[np.linspace(-w/2-.035,w/2+.035,17)]
    G=[[(x*(1.0),.448+.010*sin(z*7+x*3)+.008*sin(x*9) if abs(x)<w/2-.02 else .33 if abs(x)>w/2+.02 else .435,z) for x in np.r_[-w/2-.045,-w/2-.030,xx[1:-1],w/2+.030,w/2+.045]] for z in zz];surf(m,'linen',G,(.88,.86,.80),True);surf(m,'linen',[[(x,y-(0 if k else 0),z) if k==0 else (x,.27,z+.012) for x,y,z in G[-1]] for k in(0,1)],(.88,.86,.80),True)
    [surf(m,'linen',[[(s*(w/2+.045),.448-.0,z),(s*(w/2+.055),.36,z),(s*(w/2+.052),.25,z)] for z in zz],(.88,.86,.80),s>0) for s in(-1,1)]
    BW(m,'cotton',w+.06,.022,.26,(0,.452,-.44),(1,1,.99),r=.01,puff=.004,seg=.1)
    for s in(-1,1):
        for z,c_,rx in((-.86,(1,1,.99),-.55),(-.73,(.36,.50,.52),-.50)):q=M();cush(q,.66 if z<-.8 else .52,.42 if z<-.8 else .36,.15,(0,0,0),mat='cotton' if z<-.8 else 'linen',C=c_,puff=.06);m.merge(q,(s*w*.245,.60,z),rx=rx)
    return m
def oncre():   # a long low cupboard with doors that roll in waves
    m=M();w,d,h=1.90,.44,.56;y0=.16;n=77;x=np.linspace(-w/2,w/2,n);z=lambda q:d/2-.035+.028*np.cos(q/w*2*pi*6)
    surf(m,'oak',[[(q,y,float(z(q))) for y in(y0+.02,y0+h-.02)] for q in x],TE,True)
    b0(m,'oak',w+.02,.026,d+.02,0,y0+h,0,IP,r=.010);b0(m,'oak',w+.02,.022,d+.02,0,y0+.009,0,IP,r=.008);[b0(m,'oak',.022,h,d-.05,s*(w/2-.0),y0+h/2,-.015,IP,r=.006) for s in(-1,1)];b0(m,'oak',w,h,.010,0,y0+h/2,-d/2+.012,(.5,.36,.24),r=.002)
    for i in(1,3,5):q=-w/2+w*i/6;pb9(m,'black',.004,h-.04,.004,q,y0+h/2,float(z(q))+.001,(.2,.2,.2))
    for s in(-1,1):
        for zz in(-.15,.15):T(m,'steel',[(s*(w/2-.20),y0+.002,zz),(s*(w/2-.14),0,zz*1.12)],.010,8,(.95,.94,.92))
    return m
def onshl():   # an open shelf with a rolling outline, each board as long as the wave at that height
    m=M();H_=2.02;f=lambda y:.60+.13*sin(y/H_*2*pi*1.0+.5);D=.32;ys=np.linspace(0,H_,49)
    for s in(-1,1):
        X_=np.array([s*(f(y)+(.05 if s>0 else 0)*sin(y*3)) for y in ys])
        for o,fl in((.014,s>0),(-.014,s<0)):surf(m,'gloss',[[(X_[i]+o,ys[i],z) for z in(-D/2,D/2)] for i in range(49)],PL if 0 else (.95,.945,.92),not fl)
        for z,fl in((D/2,1),(-D/2,0)):surf(m,'gloss',[[(X_[i]-.014,ys[i],z),(X_[i]+.014,ys[i],z)] for i in range(49)],(.95,.945,.92),bool(fl))
        surf(m,'gloss',[[(X_[-1]+q,H_,z) for q in(-.014,.014)] for z in(-D/2,D/2)],(.95,.945,.92),False)
    for y in(.05,.42,.78,1.12,1.45,1.76,H_-.014):a=f(y);b=a+.05*sin(y*3);b0(m,'oak',a+b-.024,.024,D-.012,(b-a)/2,y,0,TE,r=.004)
    return m
def onnst():   # a nightstand: a drum with one drawer
    m=M();L(m,'oak',[(0,.06),(.205,.06),(.225,.075),(.232,.14),(.232,.40),(.222,.442),(.20,.452),(0,.452)],C=TE,n=44,sm=0);L(m,'black',[(.232,.262),(.2335,.262),(.2335,.267),(.232,.267)],n=44);L(m,'black',[(0,0),(.17,0),(.17,.062),(0,.062)],n=30,C=(.3,.3,.3));T(m,'steel',[(-.05,.335,.238),(0,.330,.252),(.05,.335,.238)],.006,8,(.95,.94,.92),k=4);return m
def onisl(w=2.10):   # a kitchen island hollowed under its counter for knees, with a sink of its own? no: a clear top to work on
    m=M();O=peb(w/2,.50,4.2,0,64);body(m,'conc',O,[(0,.866),(.90,.866),(.985,.874),(1.,.888),(1.,.904),(.99,.914),(0,.916)],(1.12,1.10,1.06));P=peb(w/2-.10,.30,4.0,0,60)
    rows=[(1.,.055),(1.,.86)];n=len(P);G=[[(x+(0),y,z-.10) for x,z in P] for _,y in rows];t=np.linspace(0,1,n)
    for i in range(0,n-1):   # upright laths round about
        a,b=P[i],P[i+1];l=np.hypot(*(b-a));k=max(1,round(l/.042))
        for j in range(k):
            c=a+(b-a)*(j+.5)/k;an=np.arctan2(*(b-a)[::-1]);o=M();pb9(o,'oak',l/k-.007,.80,.018,0,0,0,TE);m.merge(o,(c[0],.462,c[1]-.10),ry=-an)
    body(m,'black',peb(w/2-.113,.287,4.0,0,40),[(1.,.05),(1.,.862)],(.35,.33,.31),(0,0,-.10));body(m,'black',peb(w/2-.17,.23,4.,0,40),[(1.,0),(1.,.06)],(.25,.25,.25),(0,0,-.10));return m
# ---------- lamps
def petal(m,y0,H_,R,n,C,mat='paper',tw=.5,o=.35):   # thin petals leaning over each other round a light
    for i in range(n):
        a=2*pi*i/n;G=[]
        for v in np.linspace(0,1,11):
            r=R*sin(pi*(.12+.80*v))**.8;w=.62*(2*pi/n)*(1.35-.5*v);G.append([((r+.016*q)*sin(a+q*w+tw*v),y0+H_*v,(r+.016*q)*cos(a+q*w+tw*v)) for q in np.linspace(-1,1,7)])
        surf(m,mat,G,C,False);surf(m,mat,G,C,True)
def onpnd(l=1.5,R=.27):   # hanging: a bud of nine petals
    m=M();L(m,'gloss',[(0,-.03),(.05,-.028),(.055,0),(0,0)],n=24,C=(.95,.94,.92));T(m,'black',[(0,-.02,0),(0,-l+.42,0)],.0032,6,(.9,.88,.84));petal(m,-l,.44,R,9,(1.,.97,.90));S(m,'glow',R*.40,(0,-l+.21,0),(1.,.88,.68));L(m,'gloss',[(0,-l+.40),(R*.42,-l+.40),(R*.36,-l+.43),(0,-l+.445)],n=26,C=(.95,.94,.92));return m
def onpn3():   # five shells on one long bow, for a table
    m=M();T(m,'steel',[(x,-1.02+.10*(x/.95)**2,0) for x in np.linspace(-.95,.95,17)],.010,8,(.95,.94,.92));[T(m,'black',[(s*.10,-.02,0),(s*.62,-.978,0)],.003,5,(.9,.88,.84)) for s in(-1,1)];L(m,'gloss',[(0,-.03),(.16,-.028),(.165,0),(0,0)],n=30,C=(.95,.94,.92))
    for i,x in enumerate((-.88,-.44,0,.44,.88)):
        y=-1.02+.10*(x/.95)**2;l=.26+.10*(i%2);T(m,'black',[(x,y,0),(x,y-l+.14,0)],.0028,5,(.9,.88,.84));n=30;t=np.linspace(0,2*pi,n+1)
        for f,k in((False,0),(True,.004)):surf(m,'enamel',[[(x+(r-k)*(1+.10*cos(2*a)*v)*cos(a),y-l+.15-h+k+.030*v*cos(2*a),(r-k)*(1+.10*cos(2*a)*v)*sin(a)) for a in t] for r,h,v in((.012,0.,0),(.045,.010,0),(.085,.040,.3),(.115,.085,.7),(.130,.130,1))],(1.02,1.0,.96) if not k else (1.1,1.0,.80),f)
        S(m,'glow',.042,(x,y-l+.075,0),(1.,.88,.68))
    return m
def onflo():   # a standing lamp: a tall stem that bows under one big shell
    m=M();L(m,'conc',[(0,0),(.17,0),(.18,.015),(.16,.04),(.05,.055),(0,.058)],(-.28,0,0),(1.1,1.08,1.04),n=36,sm=3);T(m,'steel',[(-.28,.05,0),(-.33,.6,0),(-.33,1.15,0),(-.24,1.58,0),(-.02,1.82,0),(.22,1.80,0),(.32,1.69,0)],.0115,10,(.95,.94,.92),k=6)
    n=36;t=np.linspace(0,2*pi,n+1)
    for f,k in((False,0),(True,.005)):surf(m,'enamel',[[(.34+(r-k)*cos(a),1.70-h+k*1.2+.045*v*cos(2*a),(r-k)*sin(a)) for a in t] for r,h,v in((.01,0.,0),(.08,.012,0),(.15,.05,.2),(.21,.12,.6),(.245,.20,1))],(1.02,1.,.96) if not k else (1.1,1.,.80),f)
    S(m,'glow',.075,(.34,1.575,0),(1.,.88,.68));return m
def ontab():   # a lamp like a folded leaf on a pebble
    m=M();body(m,'conc',peb(.095,.075,2.2,.06,30),[(0,0),(.9,0),(1.,.02),(.92,.055),(.6,.078),(0,.082)],(1.05,1.03,.98));T(m,'steel',[(0,.07,0),(0,.20,0)],.006,8,(.95,.94,.92));petal(m,.16,.27,.135,6,(1.,.97,.90),tw=.7);S(m,'glow',.052,(0,.29,0),(1.,.88,.68));return m
def onsco():   # a wall light: one shell cupped against the wall, shining up and down
    m=M();n=17;U=np.linspace(-1,1,n)
    for f,k in((False,0),(True,.006)):surf(m,'enamel',[[(.115*sin(q*pi/2)*sin(pi*(.14+.72*v))**.7,-.17+.34*v,max(.004,(.095-k)*cos(q*pi/2)*sin(pi*(.14+.72*v))**.7+.004)) for q in U] for v in np.linspace(0,1,13)],(1.02,1.,.96) if not k else (1.1,1.,.80),f)
    S(m,'glow',.036,(0,0,.045),(1.,.88,.68));b0(m,'steel',.06,.16,.010,0,0,.006,(.95,.94,.92),r=.004);return m
# ---------- bath, kitchen
def ontub():   # a bath like a pebble, thick at the lip
    m=M();O=peb(.86,.41,2.5,.03,52);body(m,'matte',O,[(0,0),(.62,0),(.70,.01),(.80,.10),(.92,.32),(1.,.50),(1.,.535),(.985,.553),(.955,.558),(.93,.548),(.915,.52),(.86,.34),(.76,.17),(.66,.125),(0,.118)],(.90,.89,.86));L(m,'steel',[(0,.1185),(.028,.1185),(.028,.124),(0,.125)],(.0,0,0),(.8,.8,.82),n=20)
    T(m,'steel',[(-.0,.0,-.53),(0,.45,-.53),(0,.88,-.53),(0,.97,-.47),(0,.965,-.36),(0,.91,-.32)],.015,10,(.86,.86,.88),k=5);b0(m,'steel',.055,.020,.055,0,.010,-.53,(.86,.86,.88),r=.004);cX(m,'steel',.011,.11,.05,.74,-.53,(.86,.86,.88));return m
def onvan(w=1.40):   # a stone counter on the wall with a hollowed basin like a wave pool
    m=M();d=.50;y=.86;t=.12;a,b=.30,.155;n=48;T_=np.linspace(0,2*pi,n+1);sq=lambda t,e:np.sign(t)*np.abs(t)**(2/e)
    R_=[(w/2*sq(cos(q),14),d/2*sq(sin(q),14)) for q in T_];Q=[(a*sq(cos(q),2.5),b*sq(sin(q),2.5)+.02) for q in T_]
    rows=[[(x*.985,y-t,z*.985) for x,z in R_],[(x,y-t+.012,z) for x,z in R_],[(x,y-.012,z) for x,z in R_],[(x*.99,y,z*.985) for x,z in R_],[(x*1.04,y,(z-.02)*1.04+.02) for x,z in Q],[(x*1.0,y-.008,z) for x,z in Q]]+[[(x*s,y-h,(z-.02)*s+.02) for x,z in Q] for s,h in((.96,.05),(.88,.095),(.70,.115),(.0,.122))]
    surf(m,'conc',[[(x,yy,z+d/2) for x,yy,z in r] for r in rows],(1.12,1.10,1.06),True);surf(m,'conc',[[(x,yy,z+d/2) for x,yy,z in rows[0]],[(0,y-t,d/2)]*(n+1)],(1.0,.98,.94),False)
    L(m,'steel',[(0,y-.1225),(.022,y-.1225),(.022,y-.118),(0,y-.117)],(0,0,d/2+.02),(.86,.86,.88),n=18);T(m,'steel',[(0,y+.0,.055),(0,y+.12,.055),(0,y+.185,.085),(0,y+.185,.17),(0,y+.155,.195)],.0115,9,(.86,.86,.88),k=5);cX(m,'steel',.008,.07,.05,y+.055,.055,(.86,.86,.88))
    b0(m,'oak',w-.12,.022,d-.10,0,.40,d/2-.02,TE,r=.006);[b0(m,'oak',.022,.36,d-.12,s*(w/2-.07),.57,d/2-.03,TE,r=.004) for s in(-1,1)]
    [(cush(m,.34,.055,.26,(x_,.44+.056*j,.22),mat='cotton',C=c_,puff=.008)) for x_,cs in((-.36,((1,1,.98),(.36,.50,.52))),(.36,((.86,.80,.70),(1,1,.98)))) for j,c_ in enumerate(cs)];return m
def onmir():   # a mirror like a drop of water
    m=M();O=peb(.36,.50,2.15,.06,56);P=np.array([(x,z) for x,z in O]);T(m,'oak',[(x,z,.016) for x,z in P],.013,8,IP);C_=P[:-1].mean(0);V=np.array([(*C_,.012)]+[(x*.985,z*.985,.012) for x,z in P[:-1]]);k=len(V)-1;F=np.array([[0,i+1,(i+1)%k+1] for i in range(k)]);F=F if np.cross(V[F[0][1]]-V[0],V[F[0][2]]-V[0])[2]>0 else F[:,::-1];m.add('mirror',V,F,V[:,:2],(1,1,1),np.tile((0,0,1.),(k+1,1)));m.add('black',V-(0,0,.010),F[:,::-1],V[:,:2],(.3,.3,.3),np.tile((0,0,-1.),(k+1,1)));return m
# ---------- fire, plants, art
def onfir():   # a white hood that grows out of the wall like a wave about to break, over a hearth of dark stone
    m=M();n=33;U=np.linspace(-1,1,n);yt=2.60
    prof=[(.70,.47,.86),(.74,.50,.90),(.72,.49,.98),(.60,.42,1.15),(.45,.33,1.42),(.34,.27,1.80),(.29,.245,2.20),(.28,.24,yt)]   # half width, depth, height
    g=lambda e,p:[[((w-e)*np.sign(sin(q*pi/2))*abs(sin(q*pi/2))**.85,y+.10*cos(q*pi)*max(0,(1.0-y)*2)*0,max(0.,(d-e)*cos(q*pi/2)**.75)+.003) for q in U] for w,d,y in p];surf(m,'matte',g(0,prof),(.95,.94,.91),False);surf(m,'matte',g(.045,prof[:4]),(.42,.40,.38),True);a=np.array(g(0,prof[:1])[0]);b=np.array(g(.045,prof[:1])[0]);surf(m,'matte',[a,b],(.93,.92,.89),True)
    O=peb(.95,.62,2.8,0,48);H_=[(x,max(z,-.0)) for x,z in O];G=[[(x*s,y,max(.0,z)*s) for x,z in O] for s,y in((1.,0),(1.,.23),(.985,.25),(.0,.252))];surf(m,'stonef',G,(.34,.34,.35),True)
    b0(m,'black',1.30,.62,.012,0,.56,.010,(.6,.55,.5),r=.004)
    for i,(x,z,r_,l,t) in enumerate(((-.05,.20,.050,.52,.12),(.03,.31,.046,.50,-.10),(-.02,.25,.042,.44,.35))):o=M();cX(o,'bark',r_,l,0,0,0,(.70,.52,.38),n=12);[cX(o,'oak',r_*.94,.004,s*l/2,0,0,(.95,.74,.52),n=12) for s in(-1,1)];m.merge(o,(x,.30+(.085 if i==2 else 0),z),ry=t)
    [T(m,'black',[(x,.262,.10),(x,.275,.25),(x,.262,.40)],.009,6) for x in(-.18,.18)]
    r=np.random.RandomState(5)
    for i in range(9):
        x=-.20+.05*i;h=.16+.20*abs(sin(i*1.9+.6));z=.25+.05*sin(i*2.3);o=M();P=[[(q*.032*sin(pi*min(1,.15+.85*(1-v)))**.8+.016*sin(v*5+i),h*v,.010*q) for q in(-1,0,1)] for v in np.linspace(0,1,8)];surf(o,'glow',P,(1.0,.50,.14),False);surf(o,'glow',P,(1.0,.50,.14),True);m.merge(o,(x,.33,z),ry=r.rand()*2)
    S(m,'glow',.03,(0,.335,.26),(1.,.38,.10),sx=5.,sy=.5);return m
def onplt():   # a tall pot like a seed, with a leafy palm of the forest floor
    m=M();L(m,'conc',[(0,0),(.13,0),(.17,.03),(.215,.20),(.205,.36),(.15,.47),(.145,.49),(.125,.49),(.13,.44),(0,.44)],C=(1.10,1.08,1.04),n=40,sm=4);cy(m,'soil',.125,.012,(0,.44,0),n=24);r=np.random.RandomState(3)
    for i in range(15):
        a=i*2.4;h=.75+.42*r.rand();o_=.30+.20*r.rand();st=curve([(0,.45,0),(.12*o_*cos(a),.45+h*.55,.12*o_*sin(a)),(o_*.8*cos(a),.45+h*.96,o_*.8*sin(a))],6);T(m,'leafm',[tuple(p) for p in st],.006,6,(.40,.58,.26));p=st[-1];e=np.array((cos(a),-.45,sin(a)));e/=np.linalg.norm(e);s_=np.array((-sin(a),0,cos(a)));L_=.36+.10*r.rand();n=11
        G=[[tuple(p+e*L_*v+s_*q*.115*sin(pi*min(1,.10+.90*v))**.75*(1-.0*v)+np.array((0,.045*abs(q)-.10*v*v,0))) for q in(-1,-.5,0,.5,1)] for v in np.linspace(0,1,n)];c_=np.array((.30,.52,.24))*(.85+.35*r.rand());surf(m,'leafm',G,tuple(c_),False);surf(m,'leafm',G,tuple(c_*.9),True)
    return m
def onrel():   # a panel carved in rolling waves
    m=M();w,h=1.60,.90;nx,ny=65,30;X_=np.linspace(-w/2,w/2,nx);Y_=np.linspace(-h/2,h/2,ny);f=lambda x,y:.030+.022*sin(9*y+1.8*sin(2.3*x+.4)+.9*x)
    G=[[(x,y,float(f(x,y)) if 0<i<nx-1 and 0<j<ny-1 else .004) for i,x in enumerate(X_)] for j,y in enumerate(Y_)];Z=np.array(G)[...,2];e=np.clip((Z-.008)/.044,0,1);sl=np.gradient(Z,Y_,axis=0);k=np.clip((.50+.50*e**.7)*(1-.9*sl),.25,1.08);surf(m,'matte',G,np.array((.94,.92,.87))*k.reshape(-1,1),False);b0(m,'oak',w+.02,h+.02,.006,0,0,.003,IPD,r=.001);return m
def onbwl():   # a wide wooden bowl that rises on one side, with fruit
    m=M();n=40;t=np.linspace(0,2*pi,n+1);k=lambda a:1+.35*cos(a)
    surf(m,'oak',[[(r*(1+.12*cos(a))*cos(a),y*(k(a) if y>.03 else 1),r*sin(a)) for a in t] for r,y in((0,0),(.075,0),(.09,.006),(.15,.045),(.195,.085),(.198,.090),(.190,.090),(.145,.052),(.08,.020),(0,.014))],IP,True)
    for x,y,z,r,c_ in((-.05,.066,.02,.042,(.86,.42,.10)),(.045,.064,-.045,.040,(.88,.46,.12)),(.05,.070,.05,.038,(.48,.56,.16)),(-.01,.118,.005,.040,(.86,.40,.10)),(-.075,.064,-.055,.030,(.42,.52,.14))):S(m,'plas',r,(x,y,z),c_,n=16)
    return m
def mid_(f,d):
    def g():m=M();m.merge(f(),(0,0,-d));return m
    return g
_F=['#ffffff','#e9e0cf','#c9b79a','#8fa6a3','#4d6a6c','#c98a5a','#7c5a46','#3a3f42'];_W=['#ffffff','#e0b98c','#a87452','#6b4a38','#2f2a27'];_C=['#ffffff','#d8d2c6','#a9a59b','#6f7270','#c9a98a'];_P=['#ffffff','#f3e2bd','#e8b98a','#9fc0be','#d98f78']
_n='Wave house'
add12(_n,'Seating',[('on_sof','Long sofa bent like a bay','couch round curve '+_k,onsof,_F),('on_so2','Short sofa bent like a bay','couch loveseat round curve '+_k,lambda:onsof(28),_F),('on_arm','Round chair that turns','swivel armchair lounge '+_k,onarm,_F),('on_chr','Bent wooden dining chair','petal plywood desk chair '+_k,onchr,_W),('on_stl','Leaf-seat counter stool','bar stool kitchen island '+_k,onstl,_W),('on_bnc','Bench like a worn stone','concrete garden hall '+_k,onbnc,_C),('on_ham','Hammock on a wooden bow','rest nap stand cotton '+_k,onham,_F)])
add12(_n,'Tables',[('on_cof','Two pebble tables','coffee table nesting '+_k,oncof,_F),('on_din','Oval dining table on a stone foot','dinner eight '+_k,ondin,_W),('on_sid','White mushroom side table','small end table '+_k,onsid,_F),('on_dsk','Desk of one curling board','work study '+_k,ondsk,_W)])
add12(_n,'Beds',[('on_bed','Bed with a wave for a headboard','queen double pillows '+_k,onbed,_F),('on_bd1','Single bed with a wave for a headboard','twin child pillows '+_k,lambda:onbed(1.02),_F)])
add12(_n,'Storage',[('on_cre','Low cupboard with rolling doors','credenza sideboard media '+_k,oncre,_W),('on_shl','Shelf with a rolling outline','bookcase open shelves '+_k,onshl,_F),('on_nst','Round nightstand','bedside drum drawer '+_k,onnst,_W)])
add12(_n,'Kitchen',[('on_isl','Rounded kitchen island','counter laths stone '+_k,onisl,_W)])
add12(_n,'Lamps',[('on_pnd','Hanging bud of paper petals','pendant ceiling light '+_k,onpnd,_P),('on_pn2','Hanging bud on a long cord','pendant ceiling light high '+_k,lambda:onpnd(3.4,.42),_P),('on_pn3','Five shells on a bow','pendant chandelier dining '+_k,onpn3,_P)],'c')
add12(_n,'Lamps',[('on_flo','Standing lamp with one shell','floor light arc reading '+_k,onflo,_P),('on_tab','Petal lamp on a pebble','table light bedside '+_k,ontab,_P)])
add12(_n,'Lamps',[('on_sco','Shell on the wall','sconce light '+_k,onsco,_P)],'w')
add12(_n,'Bathroom',[('on_tub','Pebble bathtub','bath soaking freestanding '+_k,ontub,_F)]);add12(_n,'Bathroom',[('on_van','Stone counter with a hollowed basin','sink vanity towels '+_k,mid_(onvan,.25),_C)])
add12(_n,'Wall art',[('on_mir','Mirror like a drop of water','round looking glass '+_k,onmir,_W),('on_rel','Panel carved in waves','relief sculpture white '+_k,onrel,_F)],'w')
add12(_n,'Heating and cooling',[('on_fir','Fireplace like a breaking wave','hearth hood fire wood '+_k,mid_(onfir,.31),_F)])
add12(_n,'Plants',[('on_plt','Broad leaves in a seed-shaped pot','plant palm planter '+_k,onplt,_C)])
add12(_n,'Little things',[('on_bwl','Rising wooden bowl of oranges','fruit kitchen '+_k,onbwl,_W)])
LAMP.update(on_pnd=(2,1.7),on_pn2=(0,1.9),on_pn3=(2,1.9),on_flo=(2,1.5),on_tab=(2,1.1),on_sco=(2,1.1),on_fir=(0,1.3))
KIT2+=KIT12[K116:]
