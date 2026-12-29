"""Made for the postmodern house of 1986 (runs in kit2's namespace, after kit30): balls, cones, half moons, steps and stripes in candy colors. All our own drawing; no maker's design copied."""
CO1=(.95,.42,.36);TE1=(.10,.52,.54);YE1=(.97,.76,.20);BL1=(.20,.32,.72);MI1=(.62,.86,.76);LI1=(.70,.60,.86);PI1=(.97,.70,.72);BK1=(.045,.045,.05);WH1=(.97,.97,.95);CR1=(.82,.83,.85)
FB1=['#e9786a','#2a8c8c','#f0c24a','#4a62c0','#b9a2dc','#f2b6bc','#8fd0b6','#3a3a40','#efeae2'];EN1=['#f4f1ea','#f2b6bc','#9fd8c4','#c3b0e4','#f3d071','#7fa6e0','#e9786a','#2f3034']
P1='plas'
from basin import bowl,cut,ring_
def bx1(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):BW(m,mat,w,h,d,(x,y+h/2,z),C,r=r,**k)   # y is the under side
def ball1(m,x,y,z,r,C,mat=P1,n=20):S(m,mat,r,(x,y,z),C,n=n)
def cone1(m,x,y,z,r,h,C,mat=P1,n=30,r2=.0015):cy(m,mat,r,h,(x,y,z),C,r2=r2,n=n)
def bow1(m,mat,R0,R1,a0,a1,x,y,z,t,C,n=20):   # a slice of a flat ring standing up, z is its back
    a=np.linspace(a0,a1,n+1);c,s=np.cos(a),np.sin(a);o=M()
    def q(A,B,N_):
        V=np.r_[A,B];j=np.arange(n);F=np.r_[np.c_[j,j+1,j+n+2],np.c_[j,j+n+2,j+n+1]];NN=np.r_[N_,N_];e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F=np.where(((e*NN[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);o.add(mat,V,F,V[:,:2],C,NN)
    p=lambda R,zz:np.stack([R*c,R*s,0*a+zz],1);nz=np.tile((0,0,1.),(n+1,1));q(p(R0,t),p(R1,t),nz);q(p(R0,0),p(R1,0),-nz);rd=np.stack([c,s,0*a],1);q(p(R1,0),p(R1,t),rd);q(p(R0,0),p(R0,t),-rd)
    for k,sg_ in((0,-1),(n,1)):
        A=np.array([p(R0,0)[k],p(R1,0)[k],p(R1,t)[k],p(R0,t)[k]]);nn=np.array([-s[k],c[k],0])*sg_*(1 if a1>a0 else -1);F=np.array([[0,1,2],[0,2,3]]);e=np.cross(A[1]-A[0],A[2]-A[0])@nn;o.add(mat,A,F if e>0 else F[:,::-1],A[:,:2],C,np.tile(nn,(4,1)))
    m.merge(o,(x,y,z))
def half1(m,mat,R,x,y,z,t,C,a0=0,a1=pi,n=22):a=np.linspace(a0,a1,n);upr(m,mat,np.r_[[(0,0)],np.c_[R*np.cos(a),R*np.sin(a)]] if abs(a1-a0)<3.1 else np.c_[R*np.cos(a),R*np.sin(a)],z,t,C,.002,c=(x,y,0))
def tri1(m,mat,Q,z,t,C,x=0,y=0,r=.002):upr(m,mat,np.array(Q,float),z,t,C,r,c=(x,y,0))
def chk1(m,w,h,x,y,z,nx,ny,A=BK1,B_=WH1,mat=P1,t=.004):[bx1(m,mat,w/nx+.0005,h/ny+.0005,t,x-w/2+w*(i+.5)/nx,y+h*j/ny,z,A if (i+j)%2 else B_,r=.0006,seg=1) for i in range(nx) for j in range(ny)]
def strp1(m,r,h,x,y,z,n,A,B_,mat=P1,k=24):[cy(m,mat,r,h/n,(x,y+h*i/n,z),A if i%2 else B_,n=k) for i in range(n)]   # a striped column
def tub1(m,rx,rz,h,dp,W,D,mat='ceramic',C=WH1,e=.6,rim=None,x=0,z=0,RC=(1,1,1)):   # an open bowl sunk in a rectangular top
    a=np.linspace(0,2*pi,49)[:-1];sgn=lambda v,p:np.sign(v)*np.abs(v)**p;Q=lambda kx,kz,y:np.stack([x+kx*sgn(np.cos(a),e),0*a+y,z+kz*sgn(np.sin(a),e)],1);R_=[Q(rx,rz,h),Q(rx*.93,rz*.95,h-dp*.25),Q(rx*.84,rz*.88,h-dp*.8),Q(rx*.60,rz*.72,h-dp)];n=len(a);V=np.concatenate(R_+[[[x,h-dp-.003,z]]]);j=np.arange(n);j2=(j+1)%n;F=[]
    for k in range(3):F+=[np.c_[j+n*k,j2+n*k,j2+n*(k+1)],np.c_[j+n*k,j2+n*(k+1),j+n*(k+1)]]
    F.append(np.c_[j+3*n,j2+3*n,np.full(n,4*n)]);F=np.concatenate(F);ee=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);tg=np.array([x,h+.3,z])-V[F].mean(1);F=np.where(((ee*tg).sum(1)<0)[:,None],F[:,::-1],F);m.add(mat,V,F,V[:,[0,2]],C,flat(V,F))
    q=lambda v:np.sign(v)*np.minimum(1,np.abs(v)*1.42);O=np.stack([W/2*q(np.cos(a)),0*a+h,D/2*q(np.sin(a))],1);V=np.r_[O,R_[0]];F=np.r_[np.c_[j,j2,j2+n],np.c_[j,j2+n,j+n]];ee=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,1];F=np.where((ee<0)[:,None],F[:,::-1],F);m.add(rim or mat,V,F,V[:,[0,2]],RC,np.tile((0,1.,0),(2*n,1)))
def tap1(m,x,y,z,C=CO1,q=1):   # a bent spout and two ball handles
    T(m,P1,[(x,y,z),(x,y+.16*q,z),(x,y+.20*q,z+.05*q),(x,y+.15*q,z+.11*q)],.011*q,10,C,k=5)
    for s in(-1,1):cy(m,P1,.009*q,.045*q,(x+s*.075*q,y,z),YE1,n=10);ball1(m,x+s*.075*q,y+.058*q,z,.019*q,TE1,n=12)
# ---------- seats
def pmsof(w=2.05):   # a sofa between a roll and a half moon
    m=M();D=.88;bx1(m,P1,w-.24,.11,D-.10,0,.10,0,BK1);[ball1(m,a*(w/2-.22),.06,b*(D/2-.14),.06,(CO1,YE1,TE1,BL1)[(a>0)*2+(b>0)],n=16) for a in(-1,1) for b in(-1,1)]
    k=(w-.42)/2;[cush(m,k-.01,.20,D-.12,(s*k/2,.31,.03),'linen',puff=.035) for s in(-1,1)]
    o=M();cush(o,w-.42,.50,.17,(0,.25,0),'linen',puff=.05);m.merge(o,(0,.38,-D/2+.13),rx=-.13)
    cy(m,'linen',.17,D-.02,(-w/2+.17,.44,-D/2+.01),n=36,rx=pi/2);cy(m,P1,.105,.012,(-w/2+.17,.44,D/2-.008),YE1,n=30,rx=pi/2);cy(m,P1,.045,.016,(-w/2+.17,.44,D/2-.004),BK1,n=22,rx=pi/2);bx1(m,P1,.20,.18,D-.10,-w/2+.17,.12,0,BK1)
    o=M();a=np.linspace(0,pi,26);upr(o,P1,np.r_[[(-D/2+.01,-.42)],np.c_[-(D/2-.01)*np.cos(a),(D/2-.01)*.62*np.sin(a)],[(D/2-.01,-.42)]],-.07,.14,TE1,.012);cy(o,P1,.075,.012,(0,.02,.066),CO1,n=26,rx=pi/2);m.merge(o,(w/2-.10,.52,0),ry=pi/2);return m
def pmarm():   # armchair held between two discs
    m=M();D=.80;w=.60
    for s in(-1,1):cy(m,P1,.40,.09,(s*(w/2+.055)-.045,.40,0),(CO1,TE1)[s>0],n=52,rz=-pi/2);cy(m,P1,.13,.012,(s*(w/2+.10)-(.006 if s>0 else .006),.40,0),YE1,n=30,rz=-pi/2);bx1(m,P1,.10,.05,.40,s*(w/2+.055),0,0,BK1)
    cush(m,w,.20,D-.12,(0,.34,.04),'linen',puff=.04);o=M();cush(o,w,.56,.17,(0,.28,0),'linen',puff=.05);m.merge(o,(0,.40,-D/2+.10),rx=-.18);bx1(m,P1,w,.12,D-.20,0,.13,0,BK1);return m
def pmdin():   # side chair: a ring for a back, three colors of leg
    m=M();h=.45;cy(m,'linen',.215,.055,(0,h-.03,0),n=40);cy(m,P1,.20,.022,(0,h-.052,0),BK1,n=36)
    for a,b,C in((-1,1,CO1),(1,1,TE1)):cone1(m,a*.13,0,b*.13,.012,h-.05,C,r2=.026,n=16)
    for s in(-1,1):T(m,P1,[(s*.15,0,-.20),(s*.145,h,-.185),(s*.13,.62,-.205)],.013,10,BK1,k=4)
    o=M();bow1(o,P1,.105,.175,0,2*pi,0,0,-.015,.03,YE1,44);bx1(o,P1,.40,.030,.032,0,-.015,0,BK1);[ball1(o,s*.205,0,0,.026,CO1 if s<0 else TE1,n=14) for s in(-1,1)];m.merge(o,(0,.755,-.232),rx=-.10);return m
def pmdar():   # dining armchair: a half moon back that wraps round
    m=M();h=.45;cush(m,.50,.07,.46,(0,h,0),'linen',puff=.015);bx1(m,P1,.46,.03,.42,0,h-.065,0,BK1);[cone1(m,a*.19,0,b*.17,.013,h-.06,(CO1,YE1,TE1,BL1)[(a>0)*2+(b>0)],r2=.028,n=16) for a in(-1,1) for b in(-1,1)]
    a=np.linspace(-.25,pi+.25,30);T(m,P1,[(.27*np.cos(q),.665+.06*max(np.sin(q),0),-.02-.23*np.sin(q)) for q in a],.022,10,BK1);[ball1(m,s*.265,.665,.040,.032,(CO1,YE1)[s>0]) for s in(-1,1)];[T(m,P1,[(.24*np.cos(q),h-.03,-.02-.20*np.sin(q)),(.268*np.cos(q),.665+.06*max(np.sin(q),0),-.02-.23*np.sin(q))],.010,8,WH1) for q in(.15,.75,1.25,pi/2+.32,pi-.75,pi-.15)];return m
def pmsto(h=.70):   # bar stool: ball, cone and disc
    m=M();cy(m,P1,.21,.025,(0,0,0),BK1,n=44);cone1(m,0,.025,0,.15,.26,TE1,r2=.03);cy(m,'steel',.022,h-.36,(0,.28,0),CR1,n=16);ball1(m,0,.36,0,.055,CO1);ring(m,'steel',.17,.010,(0,.27,0),CR1,n=36);cy(m,P1,.17,.02,(0,h-.075,0),YE1,n=40);cy(m,'linen',.185,.06,(0,h-.055,0),n=40);return m
def pmott():m=M();cy(m,'linen',.30,.28,(0,.09,0),n=48);cy(m,P1,.305,.035,(0,.20,0),BK1,n=48);[ball1(m,.20*np.cos(a),.048,.20*np.sin(a),.048,C,n=14) for a,C in zip((.8,2.4,3.9,5.5),(CO1,YE1,TE1,BL1))];return m
def pmlou():   # a long chair shaped like one wave, with a roll for the head
    m=M();x=np.linspace(-.82,.82,40);t=.37+.20*np.clip((-x-.05)/.77,0,1)**1.7-.055*np.exp(-((x+.05)/.28)**2)+.03*np.exp(-((x-.42)/.2)**2);o=M();n=len(x)
    for a,b in zip(range(n-1),range(1,n)):
        X=np.array([(x[a],t[a]),(x[b],t[b]),(x[b],t[b]-.12),(x[a],t[a]-.12)]);V=np.concatenate([np.c_[X,np.full(4,z)] for z in(-.29,.29)]);d=np.array([-(t[b]-t[a]),x[b]-x[a]]);d/=np.hypot(*d)
        for ii,nn in(((0,1,5,4),(*d,0)),((3,2,6,7),(*-d,0)),((0,1,2,3),(0,0,-1)),((4,5,6,7),(0,0,1))):P=V[list(ii)];F=np.array([[0,1,2],[0,2,3]]);e=np.cross(P[1]-P[0],P[2]-P[0])@np.array(nn);o.add('linen',P,F if e>0 else F[:,::-1],P[:,[0,2]],(1,1,1),np.tile(np.array(nn,float),(4,1)))
    [bx1(o,'linen',.012,.115,.58,s*.822,(t[-1] if s>0 else t[0])-.118,0,r=.003) for s in(-1,1)];m.merge(o);cy(m,P1,.075,.60,(-.70,.62,-.30),CO1,n=28,rx=pi/2);bx1(m,P1,.10,.36,.50,-.60,0,0,TE1);tri1(m,P1,[(-.16,0),(.16,0),(0,.27)],-.22,.44,YE1,.52);return m
def pmdsk():   # desk chair on wheels
    m=M();[(T(m,P1,[(0,.10,0),(.27*np.cos(a),.075,.27*np.sin(a))],.016,8,BK1),ball1(m,.27*np.cos(a),.032,.27*np.sin(a),.032,CO1,n=12)) for a in np.arange(5)*2*pi/5+.3];cy(m,'steel',.025,.32,(0,.10,0),CR1,n=16);cush(m,.48,.08,.46,(0,.47,0),'linen',puff=.02);cy(m,P1,.15,.03,(0,.40,0),TE1,n=30)
    T(m,P1,[(0,.42,-.12),(0,.44,-.27),(0,.62,-.27)],.016,8,BK1,k=5);o=M();half1(o,P1,.25,0,0,-.03,.026,YE1);m.merge(o,(0,.62,-.235),rx=-.10);cush(m,.36,.12,.06,(0,.71,-.215),'linen',puff=.015);[(T(m,P1,[(s*.20,.43,0),(s*.29,.45,0),(s*.29,.66,0)],.012,8,BK1,k=5),bx1(m,P1,.05,.025,.26,s*.29,.65,.0,TE1,r=.01)) for s in(-1,1)];return m
def pmben():   # hall bench: two arches under a long seat, a ball at each end
    m=M();w=1.25;[bow1(m,P1,.13,.20,0,pi,s*.38,.18,-.17,.34,(CO1,TE1)[s>0]) for s in(-1,1)];[bx1(m,P1,.07,.18,.34,s*.38+q*.165,0,0,(CO1,TE1)[s>0]) for s in(-1,1) for q in(-1,1)];bx1(m,P1,w-.02,.03,.38,0,.378,0,BK1);cush(m,w-.06,.075,.40,(0,.443,0),'linen',puff=.015);[ball1(m,s*(w/2+.03),.42,0,.075,YE1) for s in(-1,1)];return m
# ---------- tables
def pmdtb():   # a thick glass top on a cone, a cube, a ball and a column
    m=M();w,d,h=1.90,.98,.75;a=w/2-.32;b=d/2-.20;slab(m,'clear',wavy(w/2,d/2,e=5),h-.018,.018,(.80,.92,.90),.004)
    cone1(m,-a,0,-b,.15,h-.10,CO1,r2=.03);[bx1(m,P1,.20,.18,.20,a,.18*i,-b,(TE1,MI1,TE1,MI1)[i],ry=.0) for i in range(4)];strp1(m,.075,h-.02,a,0,b,8,BK1,WH1);cone1(m,-a,0,b,.05,.28,BL1,r2=.05);ball1(m,-a,.40,b,.145,YE1,n=28);cone1(m,-a,.53,b,.05,h-.55,BL1,r2=.05)
    cy(m,P1,.10,.08,(-a,h-.10,-b),BK1,n=24);bx1(m,P1,.24,.012,.24,a,h-.030,-b,BK1);[bx1(m,P1,.035,.035,2*b,s*a,.32,0,BK1) for s in(-1,1)] if 0 else None;return m
def pmcof():   # coffee table: a round top and a wedge top that overlap
    m=M();cy(m,'enamel',.40,.035,(-.22,.36,0),n=60);cy(m,P1,.405,.010,(-.22,.350,0),BK1,n=60);tri1(M(),P1,[(0,0),(1,0),(0,1)],0,1,BK1);slab(m,P1,[(-.10,-.36),(.62,-.10),(.44,.40)],.272,.032,YE1,.006);strp1(m,.10,.35,-.36,0,.06,6,BK1,WH1);cone1(m,.36,0,-.02,.14,.272,TE1,r2=.05);ball1(m,-.05,.12,-.20,.12,CO1,n=26);cy(m,P1,.022,.14,(-.05,.22,-.20),BK1,n=14);return m
def pmsid():   # side table: discs on a striped column
    m=M();cy(m,P1,.18,.03,(0,0,0),BK1,n=44);strp1(m,.055,.42,0,.03,0,7,CO1,WH1);cy(m,P1,.13,.03,(0,.45,0),TE1,n=36);cy(m,P1,.085,.03,(0,.48,0),YE1,n=30);cy(m,'enamel',.25,.03,(0,.51,0),n=56);return m
def pmcon():   # hall table: a half moon top, an arch at one end, a column at the other
    m=M();h=.82;bx1(m,'enamel',1.30,.045,.36,0,h-.045,0);bx1(m,P1,1.26,.05,.32,0,h-.095,0,BK1);bow1(m,P1,.13,.22,0,pi,-.38,h-.317,-.13,.26,CO1);[bx1(m,P1,.09,h-.315,.26,-.38+q*.175,0,0,CO1) for q in(-1,1)];strp1(m,.075,h-.20,.42,.05,0,7,TE1,MI1);bx1(m,P1,.24,.05,.24,.42,0,0,YE1);bx1(m,P1,.24,.05,.24,.42,h-.145,0,YE1);return m
def pmdes():   # desk: a stack of drawers on one side, a cone on the other
    m=M();w,d,h=1.40,.66,.75;bx1(m,'enamel',w,.04,d,0,h-.04,0,r=.005);bx1(m,P1,w-.04,.016,d-.04,0,h-.055,0,BK1)
    for i in range(3):bx1(m,P1,.42,.215,d-.10,w/2-.25,.05+.22*i,0,(CO1,PI1,YE1)[i]);ball1(m,w/2-.25,.16+.22*i,d/2-.035,.022,BK1,n=12)
    bx1(m,P1,.38,.05,d-.16,w/2-.25,0,0,BK1);cone1(m,-w/2+.24,0,0,.19,h-.055,TE1,r2=.06);[ball1(m,-w/2+.24+q*.0,.0,0,.0001,BK1,n=6) for q in()];bx1(m,P1,.72,.03,.03,-.10,.30,-d/2+.10,BK1);half1(m,P1,.24,-.16,h,-d/2+.015,.02,LI1);return m
def pmnst():   # nightstand: a cube with a quarter moon door
    m=M();w,d=.46,.42;bx1(m,'enamel',w,.44,d,0,.10,0);[ball1(m,a*.16,.05,b*.14,.05,(CO1,YE1,TE1,BL1)[(a>0)*2+(b>0)],n=14) for a in(-1,1) for b in(-1,1)];bx1(m,P1,w+.04,.025,d+.03,0,.54,0,BK1);bx1(m,P1,w-.05,.10,.012,0,.42,d/2,MI1);ball1(m,0,.47,d/2+.02,.016,CO1,n=12);a=np.linspace(0,pi/2,16);tri1(m,P1,np.r_[[(0,0)],np.c_[.27*np.cos(a),.27*np.sin(a)]],d/2,.012,PI1,-w/2+.04,.13);ball1(m,-.02,.20,d/2+.02,.016,BK1,n=12);return m
def pmbrk():   # breakfast table: a cone under a round top with a checked edge
    m=M();h=.75;cy(m,P1,.30,.03,(0,0,0),BK1,n=52);cone1(m,0,.03,0,.24,.42,CO1,r2=.06,n=40);ball1(m,0,.49,0,.085,YE1,n=26);cone1(m,0,.53,0,.05,h-.56,TE1,r2=.20,n=40);cy(m,'enamel',.52,.034,(0,h-.034,0),n=72);n=36;[bx1(m,P1,.092,.036,.008,.520*np.sin(a),h-.035,.520*np.cos(a),BK1 if i%2 else WH1,r=.001,ry=a) for i,a in enumerate(np.arange(n)*2*pi/n)];return m
# ---------- storage
def pmbkc():   # bookcase like a small stepped tower with an arch through its foot
    m=M();d=.32;t=.03;W=[1.32,1.32,.96,.96,.60];y=0;Cs=[CO1,PI1,TE1,MI1,YE1]
    for i,w in enumerate(W):
        h=.42 if i==0 else .36;[bx1(m,P1,t,h,d,s*(w/2-t/2),y,0,Cs[i]) for s in(-1,1)];bx1(m,'enamel',w+(.04 if i%2 or i==4 else 0),t,d+.02,0,y+h-t,0);bx1(m,'enamel',w-.02,h-t,.012,0,y,-d/2+.006,(.80,.80,.80))
        if i in(1,):[bx1(m,P1,t,h-t,d-.03,x,y,0,BL1) for x in(-.22,.22)]
        if i==2:bx1(m,P1,t,h-t,d-.03,.10,y,0,CO1)
        y+=h
    [bx1(m,P1,.40,.39,d-.01,s*.45,0,0,(CO1,CO1)[s>0]) for s in(-1,1)];bow1(m,P1,.25,.275,0,pi,0,.12,d/2-.02,.024,BK1);half1(m,P1,.20,0,y,-.05,.10,LI1);ball1(m,0,y+.25,0,.055,CO1);return m
def pmwar():   # wardrobe like a little temple: two striped columns, a split triangle on top
    m=M();w,d,h=1.18,.58,1.92;bx1(m,'enamel',w-.14,h-.08,d-.04,0,.08,-.01);bx1(m,P1,w,.08,d,0,0,0,BK1);bx1(m,P1,w+.04,.09,d+.03,0,h,0,BK1);[strp1(m,.055,h-.08,s*(w/2-.055),.08,d/2-.055,9,TE1,WH1) for s in(-1,1)]
    for s in(-1,1):bx1(m,P1,(w-.24)/2-.01,h-.20,.016,s*(w-.24)/4,.14,d/2-.03,PI1);half1(m,P1,.09,s*.012,1.02,d/2-.012,.022,YE1,-pi/2 if s>0 else pi/2,pi/2 if s>0 else 3*pi/2);[bx1(m,P1,.20,.20,.006,s*(w-.24)/4,.32+1.18*j-(.0),d/2-.013,LI1,r=.002) for j in(0,1)]
    for s in(-1,1):tri1(m,P1,[(s*.09,0),(s*(w/2+.02),0),(s*.09,.27)],-.05,.16,CO1,0,h+.09)
    ball1(m,0,h+.17,.03,.075,YE1,n=22);return m
def pmchs():   # chest of drawers with a skyline for a top
    m=M();d=.46;X=0;y0=.08
    for i,(w,h,n) in enumerate(((.40,.86,4),(.40,1.10,5),(.40,.70,3))):
        x=-.41+.41*i;bx1(m,'enamel',w,h-y0,d,x,y0,0);bx1(m,P1,w-.06,y0,d-.06,x,0,0,BK1);bx1(m,P1,w+.012,.025,d+.02,x,h,0,(CO1,YE1,TE1)[i]);k=(h-y0-.03)/n
        for j in range(n):bx1(m,P1,w-.04,k-.015,.014,x,y0+.02+k*j,d/2,(PI1,MI1,LI1)[(i+j)%3]);ball1(m,x,y0+.02+k*(j+.5)-.007,d/2+.028,.020,BK1 if (i+j)%2 else CO1,n=12)
    tri1(m,P1,[(-.20,0),(.20,0),(0,.16)],-.03,.06,CO1,-.41,.885);return m
def pmsbd():   # sideboard on cones, with a checked strip
    m=M();w,d=1.70,.46;bx1(m,'enamel',w,.56,d,0,.20,0);bx1(m,P1,w+.04,.03,d+.03,0,.76,0,BK1);[cone1(m,a*(w/2-.14),0,b*.14,.018,.20,(CO1,YE1,TE1,BL1)[(a>0)*2+(b>0)],r2=.06) for a in(-1,1) for b in(-1,1)];chk1(m,w-.04,.08,0,.665,d/2,34,2,t=.008)
    for i in range(4):x=-w/2+.02+(w-.04)*(i+.5)/4;bx1(m,P1,(w-.04)/4-.012,.42,.014,x,.225,d/2,(PI1,MI1,LI1,YE1)[i]);s=1 if i%2 else -1;half1(m,P1,.055,x-s*.175,.435,d/2+.014,.018,(TE1,CO1,TE1,BL1)[i],-pi/2 if s>0 else pi/2,pi/2 if s>0 else 3*pi/2)
    return m
def pmmed():   # a low case for the television, with an arch at each end
    m=M();w,d=1.60,.48;bx1(m,'enamel',w-.50,.05,d,0,.44,0);bx1(m,P1,w-.50,.05,d-.04,0,.06,0,BK1);bx1(m,P1,w-.50,.03,d-.06,0,.26,0,BK1);bx1(m,P1,w-.52,.38,.014,0,.08,-d/2+.02,(.20,.20,.22));bx1(m,P1,.03,.17,d-.06,0,.28,0,YE1);[ball1(m,x,.03,z,.032,CO1,n=12) for x in(-.4,.4) for z in(-.16,.16)]
    for s,C in((-1,TE1),(1,CO1)):bx1(m,P1,.27,.52,d,s*(w/2-.135),0,0,C);half1(m,P1,.135,s*(w/2-.135),.52,-d/2,d,C);bow1(m,P1,.070,.090,0,pi,s*(w/2-.135),.50,d/2,.008,WH1);[bx1(m,P1,.02,.28,.008,s*(w/2-.135)+q*.08,.22,d/2+.004,WH1,r=.001) for q in(-1,1)];ball1(m,s*(w/2-.135),.36,d/2+.018,.022,YE1,n=12)
    return m
def pmcst():   # tall column of round shelves
    m=M();cy(m,P1,.24,.05,(0,0,0),BK1,n=44);strp1(m,.035,1.62,0,.05,0,13,BK1,WH1,k=18);[cy(m,'enamel',.23-.02*i,.022,(0,.36+.33*i,0),n=44) for i in range(5)];cone1(m,0,1.67,0,.13,.20,CO1);ball1(m,0,1.89,0,.04,YE1);return m
def pmbox():   # toy and blanket chest
    m=M();w,d=1.0,.48;bx1(m,'enamel',w,.36,d,0,.07,0);chk1(m,w-.02,.09,0,.09,d/2,20,2,CO1,WH1,t=.008);bx1(m,P1,w+.03,.05,d+.03,0,.43,0,TE1);half1(m,P1,.09,0,.31,d/2,.02,YE1,pi,2*pi);[ball1(m,a*.42,.04,b*.17,.042,BK1,n=14) for a in(-1,1) for b in(-1,1)];return m
def pmtdy():   # wall-tall closet drawers on wheels
    m=M();[(bx1(m,'enamel',.44,.17,.44,0,.10+.18*i,0),bx1(m,P1,.40,.13,.012,0,.12+.18*i,.22,(CO1,YE1,MI1,LI1,PI1)[i]),bx1(m,P1,.14,.02,.02,0,.175+.18*i,.235,BK1)) for i in range(5)];bx1(m,P1,.46,.02,.46,0,1.0,0,BK1);[ball1(m,a*.17,.05,b*.17,.05,BK1,n=14) for a in(-1,1) for b in(-1,1)];return m
# ---------- beds
def duv1(m,w,l):   # plain quilt with three colored bands near the foot
    duv0(m,w,l,st=False);x=np.linspace(-(w/2+.026),w/2+.026,25);prof=lambda z:.5935+.0205*np.clip(1-(np.abs(x)/(w/2+.02))**4,0,1)
    for i in range(3):   # strips of cloth that follow the quilt
        z0=l*(.18+.075*i);V=np.concatenate([np.c_[x,prof(0),np.full(25,z)] for z in(z0,z0+.09)]);j=np.arange(24);F=np.r_[np.c_[j,j+25,j+26],np.c_[j,j+26,j+1]];m.add('cotton',V,F,V[:,[0,2]],(CO1,YE1,TE1)[i],np.tile((0,1.,0),(50,1)))
def pmbed():   # queen bed with a split triangle behind the pillows
    m=M();w,l=1.58,2.08;bx1(m,'enamel',w+.10,.20,l,0,.10,0);[cy(m,P1,.07,.10,(a*(w/2-.10),0,b*(l/2-.14)),BK1,n=22) for a in(-1,1) for b in(-1,1)];bx1(m,'enamel',w+.16,.80,.08,0,.08,-l/2-.02);chk1(m,w+.14,.10,0,.74,-l/2+.02,28,2,t=.008)
    for s in(-1,1):tri1(m,P1,[(s*.13,0),(s*(w/2+.08),0),(s*.13,.42)],-l/2-.06,.08,PI1,0,.88);strp1(m,.05,1.0,s*(w/2+.12),0,-l/2-.02,8,TE1,WH1);ball1(m,s*(w/2+.12),1.05,-l/2-.02,.075,YE1)
    ball1(m,0,1.02,-l/2-.02,.115,CO1,n=28);BW(m,'linen',w-.02,.26,l-.10,(0,.40,0),r=.05,seg=.08);duv1(m,w,l);return m
def pmbd2():   # single bed: half moon at the head, striped posts at the foot
    m=M();w,l=.98,2.00;bx1(m,'enamel',w+.08,.20,l,0,.10,0);[cy(m,P1,.06,.10,(a*(w/2-.10),0,b*(l/2-.14)),BK1,n=22) for a in(-1,1) for b in(-1,1)];bx1(m,P1,w+.10,.62,.07,0,.08,-l/2-.02,BL1);half1(m,P1,w/2+.05,0,.70,-l/2-.055,.07,CO1,n=30);half1(m,P1,.26,0,.70,-l/2+.012,.012,YE1)
    for s in(-1,1):strp1(m,.04,.62,s*(w/2+.02),0,l/2,7,BK1,WH1);ball1(m,s*(w/2+.02),.67,l/2,.060,(TE1,CO1)[s>0])
    BW(m,'linen',w-.02,.26,l-.10,(0,.40,0),r=.05,seg=.08);duv1(m,w,l);return m
# ---------- heat, light
def pmfir():   # fireplace: a small temple front in three colors
    m=M();W,D=1.56,.36;w,h=.70,.66;z=D/2-.03;[bx1(m,'enamel',(W-w)/2,1.0,D-.06,s*(W+w)/4,0,-.03) for s in(-1,1)];bx1(m,'enamel',w+.01,1.0-h,D-.06,0,h,-.03)
    for s in(-1,1):x=s*(W/2-.15);cy(m,P1,.10,.06,(x,.0,z+.02),BK1,n=30);cy(m,P1,.075,.80,(x,.06,z+.02),(CO1,TE1)[s>0],r2=.065,n=30);bx1(m,P1,.22,.10,.20,x,.86,z+.02,YE1)
    for i,(k,C) in enumerate(((W+.06,PI1),(W-.20,MI1),(W-.52,LI1))):bx1(m,P1,k,.085,D+.05-.05*i,0,.96+.085*i,.0,C)
    [bx1(m,'gloss',.075,h+.075,.02,s*(w/2+.037),0,z-.012,BK1) for s in(-1,1)];bx1(m,'gloss',w,.075,.02,0,h,z-.012,BK1);bx1(m,'matte',w+.02,h+.02,.02,0,0,-D/2+.02,(.09,.085,.085));[bx1(m,'matte',.02,h,D-.08,s*(w/2+.005),0,-.02,(.10,.095,.09)) for s in(-1,1)];bx1(m,'matte',w,.02,D-.08,0,h,-.02,(.07,.07,.07));bx1(m,'black',w-.12,.03,.20,0,.08,-.02,IR0);[bx1(m,'black',.012,.10,.012,-w/2+.08+i*(w-.16)/9,.08,.085,IR0,r=.002) for i in range(10)];flames0(m,0,.13,-.01,.34);bx1(m,'gloss',W-.04,.03,.40,0,0,D/2+.17,BK1);return m
def glo1(m,x,y,z,r):S(m,'glow',r,(x,y,z),(1,.94,.82),n=20)
def pmpen():   # hanging lamp: cone, disc and a glowing ball
    m=M();cy(m,P1,.055,.03,(0,-.03,0),BK1,n=24);T(m,P1,[(0,-.03,0),(0,-.42,0)],.004,6,BK1);ball1(m,0,-.43,0,.030,YE1);cone1(m,0,-.62,0,.17,.18,CO1,r2=.02,n=40);cy(m,P1,.20,.014,(0,-.634,0),TE1,n=44);glo1(m,0,-.68,0,.075);return m
def pmchd():   # chandelier: a black cross with four colored cones
    m=M();cy(m,P1,.07,.03,(0,-.03,0),BK1,n=26);strp1(m,.018,.34,0,-.37,0,7,BK1,WH1,k=14);ball1(m,0,-.42,0,.060,CO1)
    for i,C in enumerate((YE1,TE1,PI1,BL1)):a=i*pi/2+pi/4;x,z=.34*np.cos(a),.34*np.sin(a);T(m,P1,[(0,-.42,0),(x,-.42,z)],.010,8,BK1);cone1(m,x,-.56,z,.095,.14,C,r2=.012);ball1(m,x,-.41,z,.022,WH1,n=12);glo1(m,x,-.59,z,.055)
    return m
def pmbul():m=M();bx1(m,P1,.32,.02,.32,0,-.02,0,TE1);[bx1(m,P1,.05,.022,.05,a*.13,-.040,b*.13,YE1) for a in(-1,1) for b in(-1,1)];cy(m,P1,.125,.02,(0,-.04,0),CO1,n=36);S(m,'glow',.11,(0,-.045,0),(1,.94,.82),sy=.72,n=24);return m
def pmwal():   # wall light: a half moon with light behind its top edge
    m=M();o=M();cy(o,P1,.17,.10,(0,0,0),CO1,n=44);half1(m,P1,.17,0,.18,.0,.10,CO1,pi,2*pi,n=26);bx1(m,'glow',.30,.012,.075,0,.178,.05,(1,.94,.82),r=.003);bx1(m,P1,.40,.016,.016,0,.16,.105,BK1);[ball1(m,s*.20,.168,.105,.020,YE1,n=12) for s in(-1,1)];cone1(m,0,-.06,.05,.004,.07,TE1,r2=.035);return m
def pmtbl():   # table lamp: cube, ball, cone shade
    m=M();bx1(m,P1,.13,.09,.13,0,0,0,TE1);ball1(m,0,.145,0,.062,YE1,n=24);cy(m,P1,.030,.05,(0,.20,0),BK1,n=16);cone1(m,0,.25,0,.05,.05,LI1,r2=.012);cy(m,'steel',.006,.06,(0,.28,0),CR1,n=8);cy(m,'shade',.15,.19,(0,.32,0),(1.05,.98,.90),r2=.045,n=40);ball1(m,0,.52,0,.018,CO1,n=12);return m
def pmflo():   # standing lamp: a striped mast that throws light at the ceiling
    m=M();cy(m,P1,.16,.03,(0,0,0),BK1,n=40);cone1(m,0,.03,0,.10,.16,CO1,r2=.02);strp1(m,.018,1.42,0,.18,0,14,BK1,WH1,k=14);ball1(m,0,1.62,0,.045,YE1);cone1(m,0,1.65,0,.03,.16,TE1,r2=.20,n=44);S(m,'glow',.155,(0,1.80,0),(1,.94,.82),sy=.22,n=24);return m
def pmneo():   # neon: a squiggle, a triangle and a ring on a black board
    m=M();bx1(m,P1,1.04,.46,.03,0,0,.015,BK1);x=np.linspace(-.42,-.02,60);T(m,'neon',[(a,.23+.10*np.sin((a+.42)*42),.055) for a in x],.009,8,(1.,.30,.62));T(m,'neon',[(.05,.12,.055),(.25,.12,.055),(.15,.33,.055),(.05,.12,.055)],.009,8,(.25,.95,.95));ring(m,'neon',.070,.009,(.375,.24,.055),(1.,.85,.25),n=30,rx=pi/2);return m
# ---------- walls
def pmmir():   # tall mirror between a zigzag and a column
    m=M();w,H=.62,1.36;bx1(m,P1,w,H,.02,0,0,.010,BK1);bx1(m,'mirror',w-.18,H-.12,.004,0,.06,.022,r=.001);strp1(m,.034,H,w/2-.034,0,.034,11,TE1,WH1,k=18)
    for i in range(8):tri1(m,P1,[(0,0),(.075,H/16),(0,H/8)],.018,.022,CO1,-w/2+.004,i*H/8)
    half1(m,P1,.18,0,H,.0,.03,YE1);bx1(m,P1,w+.08,.03,.10,0,-.03,.05,'' and BK1 or PI1);return m
def pmrmr():   # round mirror sitting in a stepped shelf
    m=M();cy(m,P1,.30,.02,(0,.36,0),BK1,n=60,rx=pi/2);cy(m,'mirror',.275,.004,(0,.36,.020),n=60,rx=pi/2);[bx1(m,P1,.72-.16*i,.045,.13-.03*i,0,.0+.045*i,.065-.015*i,(TE1,MI1,YE1)[i]) for i in range(3)];[ball1(m,s*.31,.36,.02,.035,CO1,n=16) for s in(-1,1)];return m
def pmclk():   # wall clock: a tilted square, a ball for the pendulum
    m=M();o=M();bx1(o,P1,.30,.30,.03,0,-.15,.018,PI1);m.merge(o,(0,.42,0),rz=pi/4);cy(m,P1,.125,.012,(0,.42,.033),WH1,n=44,rx=pi/2)
    for i in range(12):a=i*pi/6;(ball1 if i%3==0 else ball1)(m,.103*np.sin(a),.42+.103*np.cos(a),.046,.011 if i%3==0 else .005,BK1 if i%3 else CO1,n=10)
    for a,l,w,C in((-.95,.060,.012,BK1),(.42,.086,.008,TE1)):o=M();bx1(o,P1,w,l,.004,0,-.012,0,C,r=.001);m.merge(o,(0,.42,.052),rz=-a)
    T(m,P1,[(0,.24,.02),(0,.07,.02)],.004,6,BK1);ball1(m,0,.05,.025,.040,YE1);return m
def pmart():   # wall piece: solids cut in half on a white board
    m=M();bx1(m,P1,.98,.72,.02,0,0,.010,BK1);bx1(m,P1,.94,.68,.012,0,.02,.020,WH1);half1(m,P1,.17,-.22,.36,.026,.04,CO1);cone1(M(),0,0,0,.1,.1,CO1);tri1(m,P1,[(0,0),(.24,0),(.24,.30)],.026,.030,TE1,.10,.10);[bx1(m,P1,.035,.20,.03,-.36+.055*i,.10,.041,BK1 if i%2 else YE1) for i in range(5)];cy(m,P1,.075,.035,(.28,.53,.026),YE1,n=34,rx=pi/2);T(m,P1,[(-.06+.035*i,.60+(.03 if i%2 else -.03),.040) for i in range(8)],.007,6,BL1);chk1(m,.16,.16,.0,.12,.030,4,4,t=.02);return m
def pmhok():   # coat rail: four different knobs
    m=M();bx1(m,'enamel',.80,.10,.025,0,.05,.0125);[cy(m,P1,.012,.05,(x,.10,.025),BK1,n=10,rx=pi/2) for x in(-.30,-.10,.10,.30)];ball1(m,-.30,.10,.085,.028,CO1);o=M();cone1(o,0,0,0,.032,.055,TE1);m.merge(o,(-.10,.10,.065),rx=pi/2);bx1(m,P1,.048,.048,.04,.10,.076,.085,YE1);cy(m,P1,.034,.018,(.30,.10,.075),BL1,n=24,rx=pi/2);[tri1(m,P1,[(-.05,0),(.05,0),(0,.06)],.0,.02,LI1,x,.15) for x in(-.2,.2)];return m
# ---------- small things
def pmvas():   # vase built from a cube, a ball and a funnel, with three stiff flowers
    m=M();bx1(m,'enamel',.10,.07,.10,0,0,0);ball1(m,0,.115,0,.058,YE1,n=22);cone1(m,0,.155,0,.025,.10,CO1,r2=.060,n=28)
    for x,h,C in((-.045,.44,PI1),(.01,.53,YE1),(.055,.40,LI1)):T(m,'matte',[(x*.3,.20,0),(x,h,0)],.0035,6,(.20,.42,.22));ball1(m,x,h,0,.026,C,'matte',n=14);[S(m,'matte',.016,(x+.030*np.cos(a),h+.030*np.sin(a),0),C,n=9) for a in np.arange(6)*pi/3]
    return m
def pmtea():   # tea set: a cone pot, two cups, a round tray
    m=M();cy(m,P1,.20,.010,(0,0,0),BK1,n=48);cone1(m,-.04,.010,-.03,.085,.13,MI1,'gloss',r2=.035,n=34);ball1(m,-.04,.155,-.03,.020,CO1,n=14);cy(m,'gloss',.036,.008,(-.04,.138,-.03),YE1,n=24);T(m,'gloss',[(.02,.05,-.03),(.07,.09,-.03),(.085,.125,-.03)],.010,8,BL1,k=4);bow1(m,'gloss',.032,.048,pi/2,3*pi/2,-.095,.075,-.037,.014,CO1);[(cone1(m,x,.010,z,.018,.05,C,'gloss',r2=.036,n=24),cy(m,'matte',.030,.003,(x,.054,z),(.30,.15,.07),n=20)) for x,z,C in((.10,.08,YE1),(-.02,.12,PI1))];return m
def pmbwl():m=M();cone1(m,0,0,0,.09,.07,TE1,r2=.02);L(m,'gloss',[(0,.07),(.05,.075),(.13,.115),(.165,.165),(.158,.167),(.12,.122),(.05,.084),(0,.082)],C=CO1,n=44);[ball1(m,.165*np.cos(a),.170,.165*np.sin(a),.012,YE1,n=10) for a in np.arange(12)*pi/6];return m
def pmcdl():m=M();bx1(m,P1,.08,.03,.08,0,0,0,BK1);ball1(m,0,.062,0,.034,CO1,n=16);cone1(m,0,.09,0,.012,.07,TE1,r2=.034);cy(m,'matte',.010,.17,(0,.16,0),(.97,.90,.62),n=12);cone1(m,0,.333,0,.006,.026,(1,.86,.5),'glow',n=10);return m
def pmcus():   # cushion with loose shapes on it
    m=M();o=M();cush(o,.42,.42,.13,(0,0,0),'linen',puff=.055);[cy(o,'linen',r,.004,(x,y,.108-1.4*(x*x+y*y)),C,n=22,rx=pi/2) for x,y,r,C in((-.08,.07,.05,CO1),(.10,-.09,.030,YE1))];tri1(o,'linen',[(0,0),(.09,0),(.045,.08)],.096,.006,TE1,.03,.03);T(o,'linen',[(-.13+.03*i,-.09+(.018 if i%2 else -.018),.084) for i in range(5)],.006,5,BK1);m.merge(o,(0,.205,0),rx=-.22);return m
def pmfrm():m=M();o=M();bx1(o,P1,.20,.25,.014,0,0,0,CO1);bx1(o,'paper',.13,.17,.002,0,.04,.008,(.80,.86,.92));half1(o,P1,.045,-.01,.075,.009,.0015,(.55,.42,.40));cy(o,P1,.026,.0015,(-.01,.145,.009),(.86,.68,.58),n=20,rx=pi/2);tri1(o,P1,[(0,0),(.05,0),(.05,.05)],.008,.01,YE1,.05,0);ball1(o,-.10,.25,.0,.018,TE1,n=12);m.merge(o,(0,.004,0),rx=-.14);tri1(m,P1,[(0,0),(.05,0),(0,.16)],-.005,.008,BK1,0,0) if 0 else bx1(m,P1,.03,.15,.008,0,.005,-.055,BK1,rx=.25);return m
def pmpho():   # telephone: a wedge with round buttons, the receiver across the back
    m=M();o=M();bx1(o,'enamel',.21,.05,.19,0,0,0,r=.008);[cy(o,P1,.0085,.008,(-.03+.028*i,.050,-.02+.028*j),(CO1,YE1,TE1)[i] if j<3 else BK1,n=14) for i in range(3) for j in range(4)];m.merge(o,(0,.012,0),rx=.16);[bx1(m,P1,.05,.05,.055,s*.09,.075,-.055,BK1,r=.01) for s in(-1,1)];bx1(m,P1,.24,.030,.036,0,.112,-.055,CO1,r=.012);a=np.linspace(0,1,70);T(m,P1,[(-.12-.02*np.sin(t*3),.09-.075*t+.006*np.sin(t*90),-.02+.10*t+.006*np.cos(t*90)) for t in a],.0028,5,BK1);return m
def pmgam():   # arcade cabinet, a made-up game
    m=M();w,d,H=.66,.78,1.72;q=[(-d/2,0),(d/2-.10,0),(d/2-.10,.86),(d/2,.92),(d/2,1.00),(d/2-.24,1.06),(d/2-.36,1.44),(d/2-.08,1.52),(d/2-.08,H),(-d/2,H)]
    for s in(-1,1):   # sides, cut into pieces that lie flat
        for Q in([(-d/2,0),(d/2-.10,0),(d/2-.10,.86),(-d/2,.86)],[(-d/2,.86),(d/2-.10,.86),(d/2,.92),(d/2,1.0),(d/2-.24,1.06),(-d/2,1.06)],[(-d/2,1.06),(d/2-.24,1.06),(d/2-.36,1.44),(-d/2,1.44)],[(-d/2,1.44),(d/2-.36,1.44),(d/2-.08,1.52),(d/2-.08,H),(-d/2,H)]):o=M();upr(o,'enamel',np.array([(-x,y) for x,y in Q]),-.0125,.025,(1,1,1),.0005);m.merge(o,(s*(w/2-.0125),0,0),ry=pi/2)
    I=w-.05;bx1(m,P1,I,.84,.02,0,.04,d/2-.13,BK1);[bx1(m,P1,.14,.20,.02,s*.10,.16,d/2-.12,(.16,.16,.18)) for s in(-1,1)];[bx1(m,P1,.03,.05,.012,s*.10,.26,d/2-.108,CO1) for s in(-1,1)];bx1(m,P1,I,H-.10,.02,0,.06,-d/2+.02,BK1);bx1(m,P1,I,.02,d-.10,0,H-.022,-.04,BK1)
    o=M();bx1(o,P1,I,.02,.27,0,0,0,BL1);cy(o,'steel',.007,.07,(-.17,.02,.02),CR1,n=10);ball1(o,-.17,.10,.02,.022,CO1,n=14);[cy(o,P1,.018,.012,(.06+.07*i,.02,.02-.02*(i%2)),(YE1,TE1,CO1)[i],n=18) for i in range(3)];m.merge(o,(0,.965,d/2-.125),rx=.22)
    o=M();bx1(o,P1,I,.42,.016,0,0,0,BK1);bx1(o,'led',.46,.35,.004,0,.035,.010,(.03,.04,.12));[bx1(o,'led',.075,.012,.002,x,y,.013,(1,1,1),r=.0005) for x,y in((-.13,.31),(-.105,.322),(.11,.335))];bx1(o,'led',.44,.045,.002,0,.04,.013,(.20,.50,.85),r=.0005);[tri1(o,'led',[(0,0),(.11,0),(.055,.075)],.014,.001,(.28,.60,.42),x,.084) for x in(-.215,-.02,.105)];tri1(o,'led',[(0,0),(0,.075),(.050,0)],.016,.001,CO1,.012,.082);tri1(o,'led',[(0,0),(0,.055),(-.038,0)],.016,.001,YE1,.006,.082);bx1(o,'led',.085,.014,.002,.010,.064,.016,WH1,r=.0005);[bx1(o,'led',.012,.012,.002,-.18+.062*i,.20+.035*abs(3-i)/3,.013,YE1,r=.0005) for i in range(7)];m.merge(o,(0,1.05,d/2-.255),rx=-.305)
    bx1(m,'led',I,.18,.012,0,1.525,d/2-.092,(.98,.42,.60));[bx1(m,'led',.05,.09,.004,-.20+.08*i,1.57,d/2-.084,(YE1,WH1)[i%2],r=.001) for i in range(6)] if 0 else [tri1(m,'led',[(0,0),(.09,0),(.045,.08)],d/2-.087,.004,(.99,.85,.30),x,1.575) for x in(-.26,.17)];T(m,'led',[(-.12+.035*i,1.615+(.03 if i%2 else -.03),d/2-.082) for i in range(8)],.008,6,(.30,.95,.95));return m
def pmcas():   # cassette rack
    m=M();bx1(m,'enamel',.36,.02,.13,0,0,0);[bx1(m,'enamel',.012,.30,.13,s*.174,.02,0) for s in(-1,1)];bx1(m,P1,.38,.02,.14,0,.32,0,BK1);g=np.random.RandomState(8);Cs=[CO1,TE1,YE1,BL1,LI1,WH1,MI1,BK1]
    for r in range(2):
        for i in range(16):
            if g.rand()<.90:C=Cs[g.randint(8)];bx1(m,P1,.0165,.108,.072,-.158+.0208*i,.026+.150*r,.012,C,r=.0015,seg=1);bx1(m,'paper',.010,.080,.001,-.158+.0208*i,.040+.150*r,.0485,(.95,.94,.90),r=.0002,seg=1)
    bx1(m,'enamel',.34,.012,.125,0,.158,0);return m
# ---------- kitchen and bath
def kdr1(m,w,h,d,Cs,sink=0):   # base cabinet body with doors in several colors
    bx1(m,P1,w-.06,.09,d-.08,0,0,-.02,BK1);bx1(m,'enamel',w,h-.13,d-.02,0,.09,-.01);n=len(Cs);k=(w-.02)/n
    for i,C in enumerate(Cs):x=-w/2+.01+k*(i+.5);bx1(m,P1,k-.012,h-.18,.018,x,.11,d/2-.018,C);s=1 if i%2 else -1;(half1(m,P1,.045,x-s*(k/2-.030),h-.24,d/2,.018,BK1,-pi/2 if s>0 else pi/2,pi/2 if s>0 else 3*pi/2) if n>1 else bx1(m,P1,.16,.025,.022,x,h-.17,d/2+.008,BK1))
def pmbas():m=M();kdr1(m,.60,.90,.62,[PI1]);bx1(m,'gloss',.602,.035,.64,0,.865,0,WH1,r=.004);return m
def pmdrw():
    m=M();w,h,d=.60,.90,.62;bx1(m,P1,w-.06,.09,d-.08,0,0,-.02,BK1);bx1(m,'enamel',w,h-.13,d-.02,0,.09,-.01);[(bx1(m,P1,w-.03,hh-.012,.018,0,y,d/2-.018,C),ball1(m,0,y+hh/2,d/2+.016,.022,BK1,n=12)) for y,hh,C in((.11,.27,MI1),(.38,.25,YE1),(.63,.21,CO1))];bx1(m,'gloss',w+.002,.035,.64,0,.865,0,WH1,r=.004);return m
def pmsin():
    m=M();kdr1(m,.90,.90,.62,[MI1,LI1]);[bx1(m,'gloss',.902,.035,.012,0,.865,s*.314,WH1,r=.003) for s in(-1,1)];[bx1(m,'gloss',.012,.035,.64,s*.445,.865,0,WH1,r=.003) for s in(-1,1)];cut(m,ring_(.31,.19,3.33,48,0,.04)[:-1],.69,.93);tub1(m,.31,.19,.90,.19,.90,.64,'steel',CR1,rim='gloss',z=.04,RC=WH1);tap1(m,0,.90,-.23);return m
def pmupr():   # wall cabinet with a stepped top
    m=M();w,h,d=.80,.62,.33;bx1(m,'enamel',w,h,d,0,0,d/2);[bx1(m,P1,w/2-.012,h-.02,.016,s*w/4,.01,d+.006,(YE1,TE1)[s>0]) for s in(-1,1)];[half1(m,P1,.045,s*.004,.10,d+.014,.016,BK1,-pi/2 if s>0 else pi/2,pi/2 if s>0 else 3*pi/2) for s in(-1,1)];[bx1(m,P1,w-.16*i,.035,d-.03*i,0,h+.035*i,(d-.03*i)/2,(PI1,CO1,LI1)[i]) for i in range(3)];return m
def pmisl():   # kitchen island on two fat columns
    m=M();w,d,h=1.60,.85,.92;bx1(m,'gloss',w,.045,d,0,h-.045,0,WH1,r=.006);bx1(m,P1,w-.04,.03,d-.04,0,h-.075,0,BK1);bx1(m,'enamel',.90,h-.165,d-.20,-.26,.09,0);bx1(m,P1,.86,.09,d-.26,-.26,0,0,BK1);[cy(m,P1,.095,h-.075,(w/2-.16,0,s*(d/2-.16)),(CO1,TE1)[s>0],n=34) for s in(-1,1)];chk1(m,.90,.10,-.26,.70,(d-.20)/2,18,2,t=.008);[bx1(m,P1,.42,.52,.014,-.26+s*.22,.13,(d-.20)/2,(LI1,YE1)[s>0]) for s in(-1,1)];[ball1(m,-.26+s*.045,.42,(d-.20)/2+.03,.02,BK1,n=12) for s in(-1,1)];return m
def pmbsn():   # wash basin on a fat column
    m=M();cy(m,P1,.17,.05,(0,0,0),BK1,n=40);cy(m,'enamel',.115,.62,(0,.05,0),r2=.10,n=40);cy(m,P1,.13,.05,(0,.67,0),CO1,n=36);cone1(m,0,.72,0,.10,.06,TE1,r2=.22,n=40);w,d=.62,.48;[bx1(m,'ceramic',w,.08,.012,0,.78,s*(d/2-.006),WH1,r=.004) for s in(-1,1)];[bx1(m,'ceramic',.012,.08,d,s*(w/2-.006),.78,0,WH1,r=.004) for s in(-1,1)];bx1(m,'ceramic',w-.01,.006,d-.01,0,.78,0,WH1,r=.001);tub1(m,.21,.15,.86,.075,w,d,z=.03);tap1(m,0,.86,-.185,q=.8);return m
def pmwc():   # toilet in one color, a half moon behind the tank
    m=M();E='enamel';L(m,E,[(0,0),(.14,0),(.135,.03),(.11,.12),(.14,.27),(.19,.36),(.195,.385),(0,.385)],(0,0,.08),n=40);a=np.linspace(0,2*pi,41)[:-1];slab(m,P1,np.c_[.20*np.cos(a),.08+.235*np.sin(a)],.385,.035,BK1,.012);bx1(m,E,.44,.36,.18,0,.38,-.22,r=.012);bx1(m,P1,.46,.03,.20,0,.74,-.22,CO1,r=.006);half1(m,P1,.13,0,.77,-.24,.04,YE1);cy(m,P1,.022,.014,(.12,.66,-.13),TE1,n=16,rx=pi/2);bx1(m,E,.20,.36,.24,0,0,-.12,r=.02);return m
def pmtub():   # bath with two steps along its side
    m=M();w,l,h=.84,1.80,.58;[bx1(m,'enamel',.024,h-.01,l,s*(w/2-.012),0,0) for s in(-1,1)];[bx1(m,'enamel',w-.04,h-.01,.024,0,0,s*(l/2-.012)) for s in(-1,1)];tub1(m,w/2-.10,l/2-.12,h,.44,w,l,rim='enamel');[bx1(m,P1,.20,.19*(2-i),1.0-.24*0,w/2+.10+.20*i,0,0,(TE1,YE1)[i]) for i in range(2)];[bx1(m,P1,.012,.05,l-.04,s*(w/2+.004) if s<0 else w/2+.004,h-.10,0,BK1) for s in(-1,1)];o=M();tap1(o,0,0,0);m.merge(o,(0,h,-l/2+.05));return m
def pmtow():   # towel ladder with a ball on each rung
    m=M();h=1.15;[strp1(m,.016,h,s*.26,0,0,9,BK1,WH1,k=12) for s in(-1,1)];[(T(m,P1,[(-.26,y,0),(.26,y,0)],.010,8,C),[ball1(m,s*.29,y,0,.022,C,n=12) for s in(-1,1)]) for y,C in((.35,CO1),(.62,YE1),(.89,TE1))];[bx1(m,P1,.05,.03,.30,s*.26,0,0,BK1) for s in(-1,1)];bx1(m,'terry',.36,.42,.030,-.02,.50,0,(.95,.72,.74),r=.012,seg=.05);bx1(m,'terry',.30,.36,.030,.04,.265+.02,.0,(.70,.88,.80),r=.012,seg=.05);return m
# ---------- outside
def pmgbn():   # garden bench: colored slats between two half moons
    m=M();w=1.40;[(half1(o:=M(),P1,.36,0,0,-.03,.06,(CO1,TE1)[s>0],n=28),m.merge(o,(s*(w/2),.0,0),ry=pi/2)) for s in(-1,1)];[bx1(m,'enamel',w-.04,.03,.075,0,.30,-.19+.095*i) for i in range(5)];[cone1(m,x,.33,-.28,.02,.42,YE1,r2=.02,n=12) for x in np.linspace(-.6,.6,7)];bx1(m,P1,w-.04,.05,.05,0,.74,-.28,BK1);[ball1(m,s*.66,.80,-.28,.045,CO1,n=16) for s in(-1,1)];[bx1(m,P1,.04,.30,.42,s*.45,0,0,BK1) for s in(-1,1)];return m
def pmpla():   # stepped planter with three balls of green
    m=M();[bx1(m,'enamel' if i%2 else P1,.52-.08*i,.13,.52-.08*i,0,.13*i,0,(1,1,1) if i%2 else (CO1,0,TE1)[i]) for i in range(3)];bx1(m,'soil',.30,.02,.30,0,.385,0);cy(m,'oak',.016,.62,(0,.39,0),(.42,.32,.24),n=10);g=np.random.RandomState(3)
    for y,r in((.62,.17),(.89,.125),(1.09,.085)):
        S(m,'matte',r*.93,(0,y,0),(.13,.22,.11),n=16)
        for i in range(int(900*r)+40):
            v=g.normal(size=3);v/=np.linalg.norm(v);t=g.normal(size=3);t-=v*(t@v);t/=np.linalg.norm(t);u=np.cross(v,t);p=v*r;sz=.020+.008*g.rand();V=np.array([p-u*sz*.45,p+t*sz*.2+v*.004,p+u*sz*.45,p+t*sz*1.1+v*.012]);F=np.array([[0,1,3],[1,2,3]]);e=np.cross(V[1]-V[0],V[3]-V[0])@v;c=.75+.5*g.rand();n_=v+.5*t;n_/=np.linalg.norm(n_);m.add('matte',V+[0,y,0],F if e>0 else F[:,::-1],np.zeros((4,2)),(.20*c,.36*c,.16*c),np.tile(n_,(4,1)))
    return m
def pmgat():   # a small arch for the garden, in blocks
    m=M();[(bx1(m,P1,.34,.10,.34,s*.70,0,0,BK1),strp1(m,.13,1.70,s*.70,.10,0,8,(CO1,TE1)[s>0],WH1),bx1(m,P1,.34,.12,.34,s*.70,1.80,0,YE1)) for s in(-1,1)];bow1(m,'enamel',.55,.86,0,pi,0,1.92,-.13,.26,(1,1,1),30);ball1(m,0,2.90,0,.12,CO1,n=24);return m
def pmpyr():m=M();bx1(m,P1,.44,.10,.44,0,0,0,BK1);bx1(m,'enamel',.36,.16,.36,0,.10,0);cone1(m,0,.26,0,.17,.80,TE1,n=4);ball1(m,0,1.09,0,.055,YE1);return m
# ---------- the list
KM31={};DN='Postmodern'
add12(DN,'Sofas & chairs',[('pm_sof','Sofa with a roll and a half moon','couch settee 1980s colorful living',pmsof,FB1),('pm_arm','Two-disc armchair','easy chair 1980s colorful round',pmarm,FB1),('pm_din','Ring-back chair','dining side chair 1980s colorful',pmdin,FB1),('pm_dar','Curved armchair with cone legs','dining desk chair 1980s colorful',pmdar,FB1),('pm_sto','Ball and cone stool','bar counter kitchen stool 1980s',pmsto,FB1),('pm_ott','Drum footstool on balls','ottoman pouf 1980s',pmott,FB1),('pm_lou','Wave lounge chair','chaise long recliner reading 1980s',pmlou,FB1),('pm_dsk','Half-moon desk chair','office rolling wheels 1980s',pmdsk,FB1),('pm_ben','Bench on two arches','hall entry seat 1980s',pmben,FB1)])
add12(DN,'Tables',[('pm_dtb','Glass table on four shapes','dining 1980s colorful cone ball',pmdtb),('pm_cof','Overlapping coffee table','living round triangle 1980s',pmcof,EN1),('pm_sid','Striped column side table','end lamp table 1980s',pmsid,EN1),('pm_con','Arch and column hall table','console entry 1980s',pmcon,EN1),('pm_des','Drawer-stack and cone desk','writing study computer 1980s',pmdes,EN1),('pm_nst','Nightstand on balls','bedside table drawer 1980s',pmnst,EN1),('pm_brk','Cone breakfast table','kitchen round checkered 1980s',pmbrk,EN1)])
add12(DN,'Storage',[('pm_bkc','Stepped tower bookcase','shelves library display 1980s colorful',pmbkc,EN1),('pm_war','Temple wardrobe','armoire closet bedroom columns 1980s',pmwar,EN1),('pm_chs','Skyline chest of drawers','dresser bureau bedroom 1980s colorful',pmchs,EN1),('pm_sbd','Checkered sideboard','buffet server dining cabinet 1980s',pmsbd,EN1),('pm_med','TV stand with two arches','media console television 1980s',pmmed,EN1),('pm_cst','Round shelf tower','column display corner 1980s',pmcst,EN1),('pm_box','Checkered chest','toy blanket trunk storage 1980s',pmbox,EN1),('pm_tdy','Rolling drawer tower','closet organizer cart 1980s',pmtdy,EN1),('pm_cas','Cassette tape rack','music tapes 1980s shelf',pmcas,EN1)])
add12(DN,'Beds',[('pm_bed','Split-triangle bed','queen bedroom 1980s colorful',pmbed,EN1),('pm_bd2','Half-moon single bed','twin kids bedroom 1980s colorful',pmbd2,EN1)])
add12(DN,'Heating and cooling',[('pm_fir','Block-tower fireplace','mantel hearth columns living 1980s',pmfir,EN1)])
add12(DN,'Lamps',[('pm_pen','Cone and disc hanging lamp','light ceiling pendant 1980s',pmpen),('pm_chd','Four-cone chandelier','light ceiling dining 1980s colorful',pmchd),('pm_bul','Square and dome ceiling light','flush closet bathroom 1980s',pmbul)],'c')
add12(DN,'Lamps',[('pm_wal','Half-moon wall light','sconce hallway 1980s',pmwal),('pm_neo','Neon shapes sign','light wall squiggle game room 1980s',pmneo)],'w')
add12(DN,'Lamps',[('pm_tbl','Cube and ball table lamp','light bedside desk 1980s',pmtbl),('pm_flo','Striped standing lamp','light floor lamp uplight 1980s',pmflo),('pm_cdl','Little stacked candlestick','candle light 1980s',pmcdl)])
add12(DN,'Wall art',[('pm_mir','Zigzag and column mirror','looking glass tall hall bedroom 1980s',pmmir),('pm_rmr','Round mirror on steps','looking glass bathroom 1980s',pmrmr),('pm_clk','Diamond wall clock','time pendulum 1980s',pmclk),('pm_art','Wall piece with shapes','sculpture relief abstract 1980s colorful',pmart),('pm_hok','Coat rail with four shapes','hooks hall entry 1980s',pmhok,EN1)],'w')
add12(DN,'Kitchen',[('pm_upr','Stepped wall cabinet','upper kitchen 1980s colorful',pmupr,EN1)],'w')
add12(DN,'Kitchen',[('pm_bas','Coral-door base cabinet','lower kitchen counter 1980s',pmbas,EN1),('pm_drw','Three-color drawer cabinet','base kitchen counter 1980s',pmdrw,EN1),('pm_sin','Sink cabinet with ball taps','kitchen faucet 1980s',pmsin,EN1),('pm_isl','Island on two columns','kitchen counter 1980s',pmisl,EN1)])
add12(DN,'Bathroom',[('pm_bsn','Wash basin on a column','sink pedestal 1980s',pmbsn,EN1),('pm_wc','Half-moon toilet','wc 1980s',pmwc,EN1),('pm_tub','Bath with two steps','bathtub tub 1980s',pmtub,EN1),('pm_tow','Towel ladder with balls','rack rail stand 1980s',pmtow)])
add12(DN,'Little things',[('pm_vas','Stacked vase with stiff flowers','flowers 1980s',pmvas,EN1),('pm_tea','Cone tea set','teapot cups tray 1980s',pmtea),('pm_bwl','Bowl on a cone','fruit centerpiece 1980s',pmbwl),('pm_cus','Loose-shapes cushion','throw pillow 1980s',pmcus,FB1),('pm_frm','Picture frame with a corner','photo desk 1980s',pmfrm)])
add12(DN,'Electronics',[('pm_pho','Push-button telephone','phone desk cord 1980s',pmpho,EN1),('pm_gam','Arcade game','video cabinet joystick game room 1980s',pmgam,EN1)])
add12(DN,'Garden',[('pm_gbn','Half-moon garden bench','seat porch 1980s',pmgbn,EN1),('pm_pla','Stepped planter with three balls','topiary box entry 1980s',pmpla,EN1),('pm_gat','Block arch for the garden','gate arbor columns 1980s',pmgat,EN1),('pm_pyr','Little garden pyramid','obelisk ornament 1980s',pmpyr,EN1)])
_h=[('linen','sof arm din dar sto ott lou dsk ben cus'),('enamel','cof sid con des nst brk bkc war chs sbd med cst box tdy cas bed bd2 fir hok upr bas drw sin isl bsn wc tub vas pho gam gbn pla gat pyr')]
for _m,_l in _h:KM31.update({'pm_'+i:_m for i in _l.split()})
LAMP.update(pm_pen=(0,1.6),pm_chd=(0,2.3),pm_bul=(0,1.5),pm_wal=(0,.8),pm_neo=(0,.5),pm_tbl=(0,.9),pm_flo=(0,1.5),pm_cdl=(0,.14),pm_fir=(0,1.1),pm_gam=(0,.25))
