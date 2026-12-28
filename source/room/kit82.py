"""Holidays and traditions, first part: helpers, the Jewish year, the Christian year (kit6's namespace, after kit81). Our own designs. No writing, no holy books, no figures of anyone holy.
FE[id]=which holiday it belongs to; RT=things used in a ritual, which rest on a table, a shelf or a wall."""
K82=len(KIT12);RED8=(.72,.06,.07);GRN8=(.05,.24,.09);BLU8=(.08,.20,.52);LBL8=(.42,.62,.86);WAX=(1.06,1.02,.92);BRD8=(.70,.38,.14);PUR8=(.36,.14,.46);YEL8=(.98,.76,.20);NAVY=(.06,.10,.24)
def flm8(m,x,y,z,h=.032):L(m,'glow',[(0,0),(h*.11,h*.10),(h*.15,h*.32),(h*.07,h*.72),(0,h)],c=(x,y,z),n=10)
def can8(m,x,z,r,h,C=WAX,y=0,fl=True,mat='matte'):
    cy(m,mat,r,h,(x,y,z),C,n=18);cy(m,'black',.0012,.008,(x,y+h-.001,z),(.2,.15,.12),n=6)
    if fl:flm8(m,x,y+h+.004,z,max(.022,min(.040,r*5)))
def fan8(m,mat,pts,z0,z1,C,c=(0,0,0),**k):   # a flat star-like outline standing up, z0 back, z1 front
    P=np.array(pts,float);n=len(P)
    if np.sum(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1))<0:P=P[::-1]
    import mapbox_earcut as E;o=M();i=np.arange(n);F=E.triangulate_float64(np.ascontiguousarray(P),np.array([n],np.uint32)).reshape(-1,3).astype(int);a,b=P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]];x=a[:,0]*b[:,1]-a[:,1]*b[:,0]<0;F[x]=F[x][:,::-1]
    for z,s in((z1,1),(z0,-1)):o.add(mat,np.c_[P,np.full(n,z)],F if s>0 else F[:,::-1],P*2.,C,np.tile([0,0,float(s)],(n,1)))
    a,b=P,np.roll(P,-1,0);t=b-a;N=np.c_[t[:,1],-t[:,0]]/(np.linalg.norm(t,axis=1)[:,None]+1e-9)
    Q=np.concatenate([np.c_[a,np.full(n,z0)],np.c_[b,np.full(n,z0)],np.c_[b,np.full(n,z1)],np.c_[a,np.full(n,z1)]]);o.add(mat,Q,np.concatenate([np.c_[i,i+n,i+2*n],np.c_[i,i+2*n,i+3*n]]),Q[:,[0,2]]*2,C,np.tile(np.c_[N,np.zeros(n)],(4,1)));return m.merge(o,c,**k)
def star8(n,R,r=.42,rot=0):a=np.arange(2*n)*pi/n+rot;q=np.where(np.arange(2*n)%2==0,R,R*r);return np.c_[q*np.sin(a),q*np.cos(a)]
def dome8(m,mat,pts,z0,h,C,c=(0,0,0),**k):   # star with a raised middle, both sides
    P=np.array(pts,float);n=len(P)
    if np.sum(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1))<0:P=P[::-1]
    o=M();i=np.arange(n)
    for s in(1,-1):
        a=np.c_[P,np.full(n,z0)];b=np.roll(a,-1,0);t=np.tile([0,0,z0+s*h],(n,1));Q=np.concatenate([a,b,t] if s>0 else [b,a,t]);N=np.cross(Q[n:2*n]-Q[:n],Q[2*n:]-Q[:n]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;o.add(mat,Q,np.c_[i,i+n,i+2*n],Q[:,:2]*2,C,np.tile(N,(3,1)))
    return m.merge(o,c,**k)
def bow8(m,mat,s,c,C,ry=0,rx=0):   # a tied bow lying on top (rx=pi/2: facing forward)
    q=M()
    for sd in(-1,1):
        u,v,F=grid(16,3);g=u*2*pi;x=sd*(s*.5*(1-np.cos(g)))*1.0;y=.10*s+s*.26*np.sin(g)*np.sin(g/2)+.0;w=(v-.5)*s*.42*(.45+.55*np.sin(g/2));_two(q,mat,np.stack([x,np.maximum(y,.003)+s*.10*np.sin(g/2),w],1),F if sd>0 else F[:,::-1],np.stack([u,v],1),C,off=.0006)
        u,v,F=grid(8,2);_two(q,mat,np.stack([sd*s*(.12+.85*u),.004+.02*s*np.sin(u*6),s*(.10+.55*u)+(v-.5)*s*.30],1),F,np.stack([u,v],1),C,off=.0006)
    S(q,mat,s*.17,(0,s*.14,0),C,sy=.8,n=12);m.merge(q,c,ry=ry,rx=rx)
def gift8(m,x,z,w,h,d,C,R,ry=0,y=0,mat='card',bow=True):
    q=M();b0(q,mat,w,h,d,0,h/2,0,C,r=.002);t=min(w,d)*.13;b0(q,'satnn',t,h+.003,d+.003,0,h/2,0,R,r=.001);b0(q,'satnn',w+.003,h+.0028,t,0,h/2,0,R,r=.001)
    if bow:bow8(q,'satnn',min(w,d)*.42,(0,h,0),R,ry=.5)
    m.merge(q,(x,y,z),ry=ry)
def need8(m,pts,ln,n,C=GRN8,w=.0035,seed=1,mat='leafm',flat=.35,tip=None):   # fir needles all along a line
    P=np.array(pts,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];g=rnd(seed);t=np.sort(g.rand(n))*s[-1];O=np.stack([np.interp(t,s,P[:,i]) for i in range(3)],1);D=np.stack([np.interp(np.minimum(t+.01*s[-1],s[-1]),s,P[:,i])-np.interp(np.maximum(t-.01*s[-1],0),s,P[:,i]) for i in range(3)],1);D/=np.linalg.norm(D,axis=1)[:,None]+1e-9
    R=g.randn(n,3);R-=D*(R*D).sum(1)[:,None];R/=np.linalg.norm(R,axis=1)[:,None]+1e-9;V=R+D*.75;V/=np.linalg.norm(V,axis=1)[:,None];W=np.cross(V,g.randn(n,3));W/=np.linalg.norm(W,axis=1)[:,None]+1e-9;l=(ln*(.7+.5*g.rand(n)))[:,None];A=O-W*w;B_=O+W*w;T_=O+V*l
    N=R*.8+[0,.6,0];N/=np.linalg.norm(N,axis=1)[:,None];i=np.arange(n);q=(.65+.6*g.rand(n))[:,None]*np.array(C);tp=q*1.35 if tip is None else np.tile(tip,(n,1));f=np.cross(B_-A,T_-A);f/=np.linalg.norm(f,axis=1)[:,None]+1e-9;f*=.0004;m.add(mat,np.concatenate([A+f,B_+f,T_+f,A-f,B_-f,T_-f]),np.concatenate([np.c_[i,i+n,i+2*n],np.c_[i+4*n,i+3*n,i+5*n]]),np.zeros((6*n,2)),np.concatenate([q*.7,q*.7,tp]*2),np.tile(N,(6,1)))   # two skins, or the thinning would take a flat needle for nothing
def berries8(m,pts,r,C=RED8,mat='gloss',n=10):[S(m,mat,r,tuple(p),C,n=n) for p in pts]
def plate8(m,r=.12,C=W_,y=0,c=(0,0),mat='ceramic',rim=None):
    L(m,mat,[(0,.002),(r*.62,0),(r*.66,.004),(r,.014),(r*.985,.0165),(r*.68,.0075),(0,.006)],c=(c[0],y,c[1]),C=C,n=44)
    if rim is not None:ring(m,mat,r*.99,.0016,(c[0],y+.0155,c[1]),rim,n=44,q=6)
def loaf8(m,ln,r,C,c=(0,0,0),ry=0,seed=1,top=(.96,.88,.66)):   # a braided loaf
    q=M();k=8
    for j in range(3):
        t=np.linspace(0,1,34);e=np.sin(pi*np.clip(t*.92+.04,0,1))**.55;a=t*k*pi/1.5+j*2*pi/3;p=np.stack([(t-.5)*ln,r*.62+r*.42*e*np.cos(a*1.0)*.55+r*.10,r*.72*e*np.sin(a)],1)
        for i in range(len(p)-1):S(q,'matte',r*.52*(.45+.55*e[i]),tuple(p[i]),np.array(C)*(.86+.22*((p[i][1]-r*.3)/r)),n=10,sx=1.25)
    g=rnd(seed);[b0(q,'matte',.0032,.0014,.0018,(g.rand()-.5)*ln*.8,r*1.42*(1-.10*g.rand()),(g.rand()-.5)*r*.8,top,r=.0005,seg=1,ry=g.rand()*3) for _ in range(60)];m.merge(q,c,ry=ry)
def jug8(m,x,z,r,h,C,mat='clear',liq=None,y=0):
    L(m,mat,[(0,y+.003),(r*.8,y),(r,y+h*.12),(r*1.05,y+h*.40),(r*.55,y+h*.78),(r*.62,y+h),(r*.55,y+h),(r*.48,y+h*.78)],c=(x,0,z),C=C,n=26,sm=3)
    if liq is not None:L(m,'gloss',[(0,y+.006),(r*.74,y+.006),(r*.93,y+h*.14),(r*.96,y+h*.40),(r*.80,y+h*.55),(0,y+h*.55)],c=(x,0,z),C=liq,n=22)
def cup8(m,x,z,h=.14,r=.036,mat='steel',C=None,y=0,liq=(.24,.02,.07),band=None):   # a goblet
    C=SV7 if C is None else C;L(m,mat,[(0,0),(r*.92,0),(r*.96,h*.02),(r*.80,h*.06),(r*.24,h*.12),(r*.18,h*.22),(r*.30,h*.30),(r*.20,h*.38),(r*.55,h*.46),(r*.95,h*.62),(r,h*.80),(r*1.05,h),(r*.98,h),(r*.93,h*.80),(r*.80,h*.62),(0,h*.55)],c=(x,y,z),C=C,n=30)
    if liq is not None:L(m,'gloss',[(0,h*.86),(r*.95,h*.86)][::-1],c=(x,y,z),C=liq,n=24)
    if band is not None:L(m,mat,[(r*1.005,h*.66),(r*1.03,h*.70),(r*1.03,h*.78),(r*1.02,h*.82)],c=(x,y,z),C=band,n=30)
def bowl8(m,x,z,r,h,C,mat='ceramic',y=0,fill=None,fm='matte',lv=.72):
    L(m,mat,[(0,.003),(r*.42,0),(r*.46,.004),(r*.80,h*.42),(r,h),(r*.955,h),(r*.75,h*.45),(r*.38,.010),(0,.009)],c=(x,y,z),C=C,n=34)
    if fill is not None:L(m,fm,[(r*(.60+.37*lv),h*lv),(r*.5,h*(lv+.07)),(0,h*(lv+.10))],c=(x,y,z),C=fill,n=26)
def rnds(seed):g=rnd(seed);return g
def string8(m,pts,r=.0012,C=(.10,.16,.10),mat='black'):T(m,mat,pts,r,n=5,C=C)
def swag8(w,sag,n=33,k=1):   # points of a cord hung in k bows
    t=np.linspace(0,1,n);u=(t*k)%1;u[-1]=1;return np.stack([(t-.5)*w,-sag*4*u*(1-u),np.full(n,.012)],1)
SV8=(.86,.87,.90)
# ---------------------------------------------------------------- Jewish: every week and all year
def jcan8(mat='brass',C=None,mod=0):
    C=GO7 if C is None else C;m=M();
    if not mod:tray7(m,.26,.13,_c7(*C),mat,.010)
    for x in(-.062,.062):
        if mod:L(m,'gloss',[(0,0),(.034,0),(.036,.004),(.020,.030),(.026,.070),(.016,.105),(.017,.118),(.012,.118),(.011,.108),(0,.106)],c=(x,0,0),C=C if x<0 else (.93,.92,.88),n=30,sm=3);can8(m,x,0,.0098,.15,y=.108)
        else:L(m,mat,[(0,.006),(.033,.006),(.035,.010),(.028,.016),(.012,.024),(.010,.040),(.020,.052),(.012,.064),(.008,.085),(.008,.110),(.016,.124),(.011,.136),(.013,.146),(.022,.150),(.022,.153),(.0105,.153),(.0105,.140),(0,.140)],c=(x,0,0),C=C,n=30);can8(m,x,0,.0098,.13,y=.142)
    return m
def jkid8():m=M();L(m,'steel',[(0,.002),(.062,0),(.075,.010),(.073,.012),(.060,.004),(0,.005)],C=SV8,n=40);cup8(m,0,0,.135,.036,'steel',SV8,.004,band=(.70,.72,.78));return m
def jcha8():
    m=M();b0(m,'walnut',.44,.020,.26,0,.012,0,r=.008);[b0(m,'walnut',.020,.006,.20,s*.19,.003,0,r=.002) for s in(-1,1)];loaf8(m,.32,.050,BRD8,(-.01,.022,-.045),.05);loaf8(m,.31,.048,BRD8,(.01,.022,.062),-.04,2)
    u,v,F=grid(26,18);X=(u-.5)*.30+.055;Z=(v-.5)*.27+.01;R=lambda z,c:np.sqrt(np.clip(1-((Z-c)/.066)**2,0,1));y=.028+.078*np.maximum(R(Z,-.045),R(Z,.062))+.004*np.sin(u*17+v*9);y=np.where(np.abs(Z)>.118,.026,y);_two(m,'velvet',np.stack([X,y,Z],1),F[:,::-1],np.stack([u*.3,v*.27],1),BLU8,off=.0012)
    for a in np.linspace(0,1,41):pass
    q=lambda s,t:(X.min()+.30*s,float(np.interp(0,[0],[0]))+.0,(t-.5)*.27+.01)
    yy=lambda z:.0305+.078*max(np.sqrt(max(0,1-((z+.045)/.066)**2)),np.sqrt(max(0,1-((z-.062)/.066)**2))) if abs(z)<=.118 else .0285
    for s in(.03,.97):T(m,'brass',[(-.095+.30*s,yy(z)+.002,z) for z in np.linspace(-.124,.144,40)],.0016,n=5,C=GO7)
    ce=.062;[T(m,'brass',[(.055+r*np.cos(a),yy(ce+r*np.sin(a))+.0022,ce+r*np.sin(a)) for a in np.linspace(0,2*pi,28)],.0013,n=5,C=GO7) for r in(.022,.042)];[T(m,'brass',[(.055+r*np.cos(a),yy(ce+r*np.sin(a))+.0022,ce+r*np.sin(a)) for r in(.024,.040)],.0013,n=5,C=GO7) for a in np.arange(12)*pi/6];return m
def jhav8():
    m=M();tray7(m,.30,.20,SV8,'steel',.012);cup8(m,-.085,.02,.125,.034,'steel',SV8,.006)
    q=M();b0(q,'steel',.040,.006,.040,0,.003,0,SV8);cy(q,'steel',.006,.050,(0,.005,0),SV8,n=14);b0(q,'steel',.044,.040,.044,0,.075,0,SV8,r=.002);[b0(q,'black',.010,.018,.0455,x,.075,0,(.1,.1,.12),r=.0004) for x in(-.011,.011)];[b0(q,'black',.0455,.018,.010,0,.075,x,(.1,.1,.12),r=.0004) for x in(-.011,.011)];cyl(q,'steel',.030,.040,(0,.095,0),.002,4,SV8,0);S(q,'steel',.004,(0,.138,0),SV8,n=10);T(q,'steel',[(0,.138,0),(0,.150,0)],.001,n=5,C=SV8);m.merge(q,(.0,.006,-.045),ry=.785)
    q=M();L(q,'steel',[(0,0),(.034,0),(.036,.004),(.014,.012),(.013,.030),(.018,.040),(.018,.052),(.015,.052),(.015,.040),(0,.036)],C=SV8,n=28)
    for j,C in enumerate((WAX,BLU8,WAX)):t=np.linspace(0,1,40);a=t*5.5*2*pi/2+j*2*pi/3;T(q,'matte',np.stack([.0078*np.cos(a),.036+.20*t,.0078*np.sin(a)],1),.0068,n=8,C=C)
    [flm8(q,.006*np.cos(a),.238,.006*np.sin(a),.040) for a in(0,2.1,4.2)];m.merge(q,(.085,.006,.02));return m
def jtze8():
    m=M();u=[(np.cos(a)*.062,np.sin(a)*.062) for a in np.arange(6)*pi/3];cyl(m,'olive' if 0 else 'oak',.066,.012,(0,0,0),.066,6,(.60,.42,.24),0);cyl(m,'enamel',.058,.105,(0,.012,0),.058,6,(.14,.34,.42),0);cyl(m,'oak',.066,.012,(0,.117,0),.066,6,(.60,.42,.24),0);cyl(m,'oak',.052,.028,(0,.129,0),.012,6,(.60,.42,.24),0);b0(m,'black',.032,.002,.005,0,.1575,0,(.05,.04,.03),r=.0005);cy(m,'oak',.020,.004,(0,.1535,0),(.60,.42,.24),n=20)
    [m.merge((lambda q:(fan8(q,'brass',star8(4,.022,.45),0,.002,GO7),q)[1])(M()),(.0508*np.sin(a),.064,.0508*np.cos(a)),ry=a) for a in np.arange(6)*pi/3+pi/6]
    [cy(m,'brass' if i%2 else 'steel',.011,.0018,(.085+.012*np.cos(i*2.2),.0018*i,.045+.010*np.sin(i*2.2)),GO7 if i%2 else SV8,n=20) for i in range(5)];return m
def jmez8():   # a case for the doorpost
    m=M();b0(m,'steel',.024,.128,.010,0,0,.005,SV8,r=.004);b0(m,'enamel',.017,.092,.006,0,0,.010,(1,1,1),r=.003);[b0(m,'steel',.026,.007,.017,0,s*.054,.0085,SV8,r=.002) for s in(-1,1)];S(m,'steel',.005,(0,.036,.0135),SV8,n=12);[cy(m,'steel',.0022,.002,(0,s*.0605,.010),SV7,rx=pi/2,n=10) for s in(-1,1)];return m
def jwas8():
    m=M();L(m,'steel',[(0,0),(.17,0),(.19,.05),(.215,.095),(.210,.098),(.184,.052),(.165,.006),(0,.006)][0:1]+[(.105,0),(.150,.070),(.165,.074),(.163,.078),(.146,.074),(.100,.006),(0,.006)],C=SV8,n=44)
    q=M();L(q,'steel',[(0,0),(.034,0),(.037,.003),(.040,.030),(.046,.090),(.050,.120),(.047,.120),(.043,.090),(.036,.008),(0,.006)],C=SV8,n=32);[T(q,'steel',[(s*.045,.100,0),(s*.080,.104,0),(s*.084,.070,0),(s*.070,.036,0),(s*.040,.028,0)],.0045,k=4,n=9,C=SV8) for s in(-1,1)];ring(q,'steel',.0435,.0018,(0,.074,0),SV7,q=6);m.merge(q,(0,.007,-.005),ry=.5)
    b0(m,'terry',.10,.020,.16,.235,.012,.02,(1,1,1),r=.009);b0(m,'terry',.10,.018,.155,.235,.030,.02,(.97,.98,1),r=.008);[b0(m,'cotton',.1015,.0035,.012,.235,.0400,.02+z,BLU8,r=.0008) for z in(.050,.066)];return m
def jmem8():m=M();L(m,'clear',[(0,0),(.030,0),(.032,.003),(.034,.066),(.0315,.066),(.029,.006),(0,.005)],C=(.93,.97,1),n=30);cy(m,'matte',.0285,.040,(0,.006,0),WAX,n=26);cy(m,'black',.0011,.008,(0,.045,0),n=6);flm8(m,0,.050,0,.026);return m
# the Jewish year
def jsho8():
    m=M();b0(m,'walnut',.20,.018,.07,0,.009,0,r=.004);[T(m,'walnut',[(x,.016,0),(x,h,0)],.005,n=10) or T(m,'walnut',[(x,h+.016,-.018),(x,h,-.012),(x,h-.004,0),(x,h,.012),(x,h+.016,.018)],.004,k=3,n=8) for x,h in((-.065,.070),(.06,.058))]
    t=np.linspace(0,1,42);p=curve([(-.16,.108,0),(-.065,.090,0),(.03,.074,0),(.105,.082,0),(.150,.125,0),(.158,.175,0)],41);p=np.array(p);t=np.linspace(0,1,len(p));r=np.interp(t,[0,.03,.3,.7,1],[.0068,.0075,.012,.021,.031]);T0=np.gradient(p,axis=0);T0/=np.linalg.norm(T0,axis=1)[:,None];n=22;P=[];C=[]
    for i in range(len(p)):
        N=np.cross(T0[i],[0,0,1]);N/=np.linalg.norm(N);a=np.linspace(0,2*pi,n+1);w=r[i]*(1+.05*np.sin(t[i]*60));P.append(p[i]+np.outer(np.cos(a)*w,N)+np.outer(np.sin(a)*w*.72,[0,0,1]));k=.5+.5*np.sin(t[i]*9+a*2)*np.interp(t[i],[0,.2,1],[.2,1,1]);C.append(np.outer(1-k,(.26,.19,.13))+np.outer(k,(.74,.62,.44)))
    nn=len(p);F=np.array([[i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1] for i in range(nn-1) for j in range(n)]+[[i*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1] for i in range(nn-1) for j in range(n)]);P=np.concatenate(P);_two(m,'gloss',P,F,np.c_[P[:,0]*3,P[:,1]*3],np.concatenate(C),off=.0014);return m
def appl8(m,x,y,z,r=.036,C=(.70,.08,.07)):q=M();a,v,F=grid(26,14);g=a*2*pi;R=r*np.sin(pi*v)**.62*(1.06-.16*v**2);q.add('gloss',np.stack([R*np.cos(g),r*.92*(-np.cos(pi*v))-(.20*r*np.exp(-((1-v)*7)**2)),R*np.sin(g)],1),F,np.stack([a,v],1),np.array(C)*(1+.35*np.sin(g*3+v*4)[:,None]*np.array([.2,.9,.4])*.3));T(q,'oak',[(0,r*.70,0),(.003,r*1.12,.002)],.0016,n=6,C=(.4,.3,.2));m.merge(q,(x,y+r*.92,z))
def slc8(m,x,y,z,ry=0,C=(.70,.08,.07)):q=M();a=np.linspace(-1.25,1.25,12);fan8(q,'matte',[(.030*np.sin(t),.030*np.cos(t)-.008) for t in a],-.005,.005,(1.04,.99,.80));T(q,'gloss',[(.0305*np.sin(t),.0305*np.cos(t)-.008,0) for t in a],.0052,n=7,C=C);m.merge(q,(x,y+.006,z),ry=ry,rx=-1.35)
def jhon8():
    m=M();plate8(m,.15,W_,rim=GO7,);q=M();L(q,'clear',[(0,.002),(.030,0),(.046,.018),(.046,.036),(.036,.052),(.034,.052),(.043,.036),(.043,.019),(.028,.004),(0,.005)],C=(1,.97,.88),n=34,sm=2);L(q,'gloss',[(0,.006),(.027,.006),(.041,.020),(.0415,.034),(0,.034)],C=(.90,.52,.08),n=30);T(q,'oak',[(.010,.030,0),(.060,.105,.0)],.003,n=8,C=(.72,.52,.30));[ring(q,'oak',.0085-.001*abs(i-2),.0022,(.010+.0032*i,.028+.005*i,0),(.72,.52,.30),n=16,q=6) for i in range(5)];m.merge(q,(0,.007,0))
    [slc8(m,.094*np.cos(a),.011,.094*np.sin(a),-a+pi/2,(.70,.08,.07) if i%2 else (.60,.70,.16)) for i,a in enumerate(np.arange(12)*pi/6)];appl8(m,.20,0,.05,.038);appl8(m,.185,0,-.045,.036,(.62,.70,.18));return m
def jrch8():   # round challah
    m=M();cy(m,'bamboo',.155,.016,(0,0,0),(.80,.62,.42),n=48);t=np.linspace(0,1,64);a=t*2.35*2*pi;R=.098*(1-t)**.85+.004;Y=.040+.055*t;r=.034*(.92+.12*np.sin(t*40))*(1-.15*t);p=np.stack([R*np.cos(a),Y,R*np.sin(a)],1);[S(m,'matte',r[i],tuple(p[i]),np.array(BRD8)*(.85+.25*t[i]),n=12) for i in range(64)];g=rnd(3);[b0(m,'matte',.003,.0014,.0018,x,y,z,(.97,.90,.70),r=.0005,seg=1,ry=g.rand()*3) for x,y,z in [(p[i][0]+r[i]*.5*np.cos(b),p[i][1]+r[i]*.87,p[i][2]+r[i]*.5*np.sin(b)) for i,b in zip(g.randint(5,64,70),g.rand(70)*6.3)]];return m
def pom8(m,x,y,z,r=.040,C=(.66,.09,.10),ry=0):q=M();S(q,'gloss',r,(0,r*.96,0),C,sy=.96,n=26);L(q,'gloss',[(r*.30,r*1.84),(r*.26,r*2.04),(r*.36,r*2.24),(r*.30,r*2.22),(r*.18,r*2.02)],C=np.array(C)*.85,n=6);m.merge(q,(x,y,z),ry=ry,rz=.25*np.sin(ry*3))
def jpom8():
    m=M();bowl8(m,0,0,.145,.070,(.18,.34,.50),'gloss');[pom8(m,.072*np.cos(a),.030,.072*np.sin(a),.042,ry=a) for a in np.arange(5)*1.2566+.3];pom8(m,0,.078,0,.043,ry=1);q=M();u,v,F=grid(26,9);S(q,'gloss',.040,(0,.040,0),(.66,.09,.10),n=24,sy=.95);cy(q,'matte',.036,.002,(0,.058,0),(1.0,.93,.74),n=26);g=rnd(2);[S(q,'gloss',.0045,(.029*np.sqrt(t)*np.cos(b),.061,.029*np.sqrt(t)*np.sin(b)),(.70,.05,.12),n=7) for t,b in zip(g.rand(46),g.rand(46)*6.3)];m.merge(q,(.19,.006,.05),rx=.5);return m
def jbrk8():   # to break the fast
    m=M();b0(m,'marble' if 0 else 'ceramic',.46,.010,.26,0,.005,0,W_,r=.004)
    for i in range(6):x=-.165+.075*(i%3);z=-.06+.10*(i//3);q=M();ring(q,'matte',.026,.0165,(0,.0165,0),(.72,.43,.18),n=26,q=12);g=rnd(i);[S(q,'matte',.0016,((.026+.008*np.cos(b))*np.cos(a),.031,(.026+.008*np.cos(b))*np.sin(a)),(.98,.94,.80) if i%2 else (.10,.09,.10),n=5) for a,b in zip(g.rand(34)*6.3,g.rand(34)*6.3)];m.merge(q,(x,.010,z))
    bowl8(m,.085,-.065,.042,.040,W_,y=.010,fill=(1.05,1.03,.98));[leaf(m,(.055+.036*(i%4),.013+.003*(i%2),.045+.030*(i//4)),i*1.7,.10,.060,.034,(.95,.45,.26),.15,'oval',4,.1,mat='gloss',ns=3) for i in range(8)];[cy(m,'gloss',.017,.004,(.155+.018*(i%3),.010+.0015*i,-.085+.020*(i//3)),(.86,.16,.10),n=18) for i in range(6)];[cy(m,'gloss',.013,.003,(.145+.02*(i%3),.010,-.025+.016*(i//3)),(.66,.80,.50),n=16) for i in range(5)];jug8(m,.285,-.02,.045,.19,(.95,.98,1),liq=(.98,.62,.10));return m
def jsuk8(w=3.0,d=2.4,big=0):
    m=M();h=2.25;P_=(.80,.60,.38);C=(1.04,1.0,.92)
    xs=np.linspace(-w/2,w/2,3 if w<3.5 else 4)
    for x in xs:
        for z in(-d/2,d/2):
            if z>0 and 0<abs(x)<w/2-.1:pass
            if z>0 and abs(x)<w/2-.1 and len(xs)==3:continue
            b0(m,'pine',.07,h,.07,x,h/2,z,P_,r=.004)
    for z in(-d/2,d/2):b0(m,'pine',w+.16,.09,.05,0,h+.0,z,P_,r=.004)
    for x in(-w/2,w/2):b0(m,'pine',.05,.09,d+.10,x,h-.01,0,P_,r=.004);b0(m,'pine',.05,.06,d,x,.35,0,P_,r=.004)
    b0(m,'pine',w,.06,.05,0,.35,-d/2,P_,r=.004)
    def cl(ln,c,ry,seed,cut=0):
        u,v,F=grid(40,12);t=(u-.5)*ln;q=M();y=.10+(h-.18)*v;_two(q,'canvas',np.stack([t,y,.016*np.sin(u*ln*9+seed)*(1-.6*v)],1),F,np.stack([t,y],1),C,off=.002)
        for yy in(.55,.62):
            u,v,F=grid(40,1);t=(u-.5)*ln;_two(q,'canvas',np.stack([t,yy+.045*(v-.5)*(1 if yy<.6 else .4),.016*np.sin(u*ln*9+seed)*(1-.6*(yy-.1)/(h-.18))],1),F,np.stack([t,v],1),BLU8 if yy<.6 else (.80,.62,.24),off=.004)
        m.merge(q,c,ry=ry)
    cl(w-.06,(0,0,-d/2),0,0);cl(d-.06,(-w/2,0,0),pi/2,1);cl(d-.06,(w/2,0,0),pi/2,2)
    if w>3.4:[cl(w*.26,(s*(w/2-w*.13),0,d/2),0,3+s) for s in(-1,1)]
    n=int(w/.42);[b0(m,'pine',.035,.045,d+.42,-w/2+(i+.5)*w/n,h+.065,0,P_,r=.003) for i in range(n)]
    g=rnd(5);k=int((d+.4)/.055)
    for i in range(k):z=-(d+.3)/2+i*(d+.3)/(k-1);T(m,'bamboo',[(-w/2-.22+.08*g.rand(),h+.10+.012*g.rand(),z),(0,h+.105,z+.02*g.randn()),(w/2+.22-.08*g.rand(),h+.10+.012*g.rand(),z)],.010+.004*g.rand(),n=6,C=(.70+.2*g.rand(),.62+.1*g.rand(),.30))
    [leaf(m,((g.rand()-.5)*w*1.02,h+.125,(g.rand()-.5)*d*1.05),g.rand()*6.3,.12*g.rand(),.70+.25*g.rand(),.17,G[g.randint(4)],.25,'split',9,.2,ns=2) for _ in range(int(26*w*d/7))]
    F_=[lambda q:appl8(q,0,-.06,0,.036),lambda q:pom8(q,0,-.09,0,.040),lambda q:[S(q,'gloss',.012,(.012*np.cos(j*2.4),-.02-.010*j*.7,.012*np.sin(j*2.4)),(.34,.12,.34),n=8) for j in range(12)],lambda q:S(q,'plas',.036,(0,-.036,0),(.95,.50,.08),n=18),lambda q:L(q,'matte',[(0,-.16),(.040,-.14),(.050,-.10),(.022,-.05),(.026,-.02),(.006,0),(0,0)],C=(.86,.62,.20),n=18,sm=2)]
    nn=9 if w<3.5 else 15
    for i in range(nn):x=(i%(nn//3)-(nn//3-1)/2)*w/(nn//3+.4);z=(i//(nn//3)-1)*d*.30;l=.18+.16*g.rand();T(m,'black',[(x,h+.08,z),(x,h+.08-l,z)],.0012,n=4,C=(.45,.36,.22));q=M();F_[i%5](q);m.merge(q,(x,h+.08-l,z),ry=i)
    for z in np.linspace(-d*.42,d*.42,4):
        t=np.linspace(0,1,41);k_=4;u=(t*k_)%1;pts=np.stack([(t-.5)*(w-.1),h-.04-.20*4*u*(1-u),np.full(41,z)],1);string8(m,pts,.002);[S(m,'glow',.013,tuple(pts[j]-[0,.014,0]),n=8) for j in range(2,41,4)]
    return m
def jlul8():
    m=M();b0(m,'walnut',.34,.014,.14,0,.007,0,r=.004);q=M();cy(q,'walnut',.026,.055,(0,0,0),n=20);g=rnd(4)
    [T(q,'leafm',[(.004*np.cos(a),.05,.004*np.sin(a)),(.008*np.cos(a),.34,.008*np.sin(a)),(.013*np.cos(a),.60+.05*g.rand(),.013*np.sin(a))],.0035,k=2,n=6,C=(.42+.1*g.rand(),.58,.20)) for a in np.arange(14)*.45]
    for s,n,Q in((1,9,(.10,.26,.08)),(-1,7,(.36,.50,.22))):
        for b in range(3 if s>0 else 2):
            x0=s*.012;T(q,'leafm',[(x0,.06,.006*(b-1)),(x0+s*(.012+.012*b),.34,.012*(b-1))],.0016,n=5,C=(.35,.30,.16))
            for j in range(n*2):t=j/(n*2-1);p=(x0+s*(.012+.012*b)*t,.10+.26*t,.012*(b-1)*t);leaf(q,p,j*2.4,.9,.034 if s>0 else .062,.013 if s>0 else .012,Q,.3,'lance',3,.2,ns=2)
    cy(q,'leafm',.024,.05,(0,.075,0),(.66,.62,.30),n=16);m.merge(q,(-.09,.014,0),rz=.02)
    q=M();b0(q,'steel',.115,.046,.085,0,.028,0,SV8,r=.012);[S(q,'steel',.006,(x,.005,z),SV8,n=10) for x in(-.045,.045) for z in(-.03,.03)];b0(q,'linen',.10,.012,.070,0,.050,0,(1.1,1.08,1.0),r=.006);o=M();b0(o,'steel',.115,.030,.085,0,.015,.0425,SV8,r=.012);q.merge(o,(0,.052,-.043),rx=-1.75);L(q,'gloss',[(0,-.046),(.008,-.043),(.016,-.034),(.026,-.012),(.027,.006),(.018,.026),(.008,.036),(.005,.044),(0,.045)],c=(0,.066,.002),C=(.97,.84,.16),n=22,sm=2,rz=pi/2);m.merge(q,(.075,.014,0));return m
def jfrt8():   # fruit, gourds and paper on a cord
    m=M();pts=swag8(1.6,.10,41,2);string8(m,pts,.0022,(.45,.36,.22));g=rnd(3)
    F_=[lambda q:appl8(q,0,-.075,0,.034),lambda q:pom8(q,0,-.105,0,.036),lambda q:S(q,'plas',.034,(0,-.045,0),(.95,.50,.08),n=18),lambda q:L(q,'matte',[(0,-.17),(.038,-.15),(.046,-.11),(.020,-.06),(.024,-.03),(.005,0),(0,0)],C=(.86,.62,.20),n=18,sm=2),lambda q:[S(q,'gloss',.011,(.011*np.cos(j*2.4),-.02-.008*j,.011*np.sin(j*2.4)),(.34,.12,.34),n=8) for j in range(12)],lambda q:[leaf(q,(0,-.005,0),a,-.7,.09,.05,(.70,.34,.08) if a>2 else (.62,.50,.12),.5,'oval',4,.2,ns=2) for a in(0,2.1,4.2)]]
    for i,j in enumerate(range(2,40,3)):q=M();F_[[0,5,3,2,5,1,4][i%7]](q);m.merge(q,(pts[j][0],pts[j][1],.045),ry=i*1.3)
    return m
def jchn8():
    m=M();pts=swag8(1.8,.14,57,2);CC=[RED8,YEL8,BLU8,(.16,.50,.26),(.90,.45,.12),PUR8]
    for i in range(56):
        q=M();u,v,F=grid(18,1);g=u*2*pi;_two(q,'paper',np.stack([.024*np.cos(g),.024*np.sin(g),(v-.5)*.016],1),F,np.stack([u,v],1),CC[i%6],off=.0004);d=pts[i+1]-pts[i];m.merge(q,tuple((pts[i]+pts[i+1])/2+[0,0,.016]),rz=float(np.arctan2(d[1],d[0]))) if i%2==0 else m.merge((lambda o:(o.merge(q,(0,0,0),rx=pi/2),o)[1])(M()),tuple((pts[i]+pts[i+1])/2+[0,0,.016]),rz=float(np.arctan2(d[1],d[0])))
    return m
def jflg8():   # children's flags with an apple and a candle on top
    m=M();L(m,'gloss',[(0,0),(.045,0),(.052,.01),(.056,.11),(.052,.11),(.047,.012),(0,.010)],C=(.16,.36,.56),n=32)
    for i,(C,D) in enumerate(((BLU8,W_),(RED8,YEL8),((.12,.44,.24),(1,.85,.4)))):
        q=M();T(q,'oak',[(0,0,0),(0,.44,0)],.0036,n=8,C=(.80,.62,.40));u,v,F=grid(16,3);_two(q,'paper',np.stack([.004+.20*u,.29+.135*v,.012*np.sin(u*5)],1),F,np.stack([u,v],1),C,off=.0004)
        for a,b,c_,d_ in((.03,.97,.06,.12),(.03,.97,.88,.94)):u,v,F=grid(16,1);uu=a+(b-a)*u;vv=c_+(d_-c_)*v;_two(q,'paper',np.stack([.004+.20*uu,.29+.135*vv,.012*np.sin(uu*5)],1),F,np.stack([u,v],1),D,off=.0012)
        [m2.merge(o_,(0,0,0)) for m2,o_ in ()];o=M();fan8(o,'paper',star8(6 if i==0 else 8,.036,.577 if i==0 else .7),-.0015,.0015,D);q.merge(o,(.105,.3575,.012*np.sin(2.62)),ry=-.10)
        if i<2:appl8(q,0,.435,0,.026);can8(q,0,0,.0045,.045,y=.482,fl=False)
        m.merge(q,(.022*np.cos(i*2.1),.012,.022*np.sin(i*2.1)),ry=i*.5-.4,rz=(-.10,.12,.02)[i],rx=(.05,-.06,.10)[i])
    return m
def hol8(m,mat,C,x,y,z,r=.0085,h=.012):L(m,mat,[(r*.5,0),(r*1.25,h*.4),(r*1.25,h),(r*.95,h),(r*.95,h*.5),(0,h*.45)],c=(x,y,z),C=C,n=14)
HC8=[BLU8,(.95,.94,.90),LBL8,(.95,.94,.90),BLU8,(.95,.94,.90),LBL8,(.95,.94,.90)]
def jha18(mat='brass',C=None):   # curved arms
    C=GO7 if C is None else C;m=M();L(m,mat,[(0,0),(.070,0),(.073,.006),(.052,.014),(.022,.024),(.012,.040),(.018,.052),(.010,.064),(.008,.12),(.014,.135),(.008,.15),(.008,.225)],C=C,n=36)
    for i in range(1,5):R=.036*i;T(m,mat,[(R*np.sin(a),.205-R*np.cos(a)*(.92),0) for a in np.linspace(-pi/2,pi/2,25)],.0046,n=9,C=C)
    [hol8(m,mat,C,.036*i,.204,0) for i in range(-4,5) if i];hol8(m,mat,C,0,.236,0);T(m,mat,[(0,.2,0),(0,.238,0)],.006,n=9,C=C)
    [can8(m,.036*i,0,.0056,.085,HC8[(i+4)%8],.210) for i in range(-4,5) if i];can8(m,0,0,.0056,.085,(.95,.94,.90),.242);return m
def jha28():   # a line of steel
    m=M();b0(m,'walnut',.36,.030,.055,0,.015,0,r=.004);b0(m,'steel',.352,.006,.040,0,.033,0,SV8,r=.001);[cy(m,'steel',.010,.014,(.040*i-.0,.035,0),SV8,n=18) for i in range(-4,5) if i];b0(m,'steel',.022,.052,.022,0,.060,0,SV8,r=.002);[can8(m,.040*i,0,.0058,.088,(1.05,1.03,.98),.044) for i in range(-4,5) if i];can8(m,0,0,.0058,.088,(1.05,1.03,.98),.084);return m
def jha38():   # stone
    m=M();u=[(-.18,0),(.18,0),(.18,.055),(.165,.075),(-.165,.075),(-.18,.055)];o=M();fan8(o,'stone',u,-.036,.036,(1.02,.93,.78));m.merge(o);b0(m,'stone',.050,.034,.066,0,.090,0,(1.02,.93,.78),r=.004);[b0(m,'stone',.012,.040,.004,.040*i,.036,.0365,(.92,.82,.66),r=.0015) for i in range(-4,5)];[hol8(m,'brass',GO7,.039*i,.072,0) for i in range(-4,5) if i];hol8(m,'brass',GO7,0,.105,0);[can8(m,.039*i,0,.0057,.082,WAX,.077) for i in range(-4,5) if i];can8(m,0,0,.0057,.082,WAX,.110);return m
def jha48():   # made by a child
    m=M();b0(m,'pine',.40,.018,.070,0,.009,0,(.80,.62,.40),r=.003);CC=[RED8,(.95,.50,.10),YEL8,(.20,.60,.28),(.12,.40,.75),PUR8,(.92,.40,.60),(.30,.70,.72)]
    for i in range(-4,5):
        x=.043*i
        if i==0:b0(m,'pine',.032,.030,.032,0,.033,0,(.95,.60,.30),r=.003)
        y=.048 if i==0 else .018;k=M();a=np.arange(6)*pi/3;L(k,'steel',[(.0065,.0),(.0125,.0),(.0130,.002),(.0130,.010),(.0125,.012),(.0065,.012)],C=SV7,n=6);m.merge(k,(x,y,0));can8(m,x,0,.0056,.080,CC[(i+4)%8],y+.002)
        if i:q=M();fan8(q,'paper',star8(5,.013,.5),0,.0012,CC[(i+6)%8]);m.merge(q,(x,.009,.0352))
    g=rnd(1);[S(m,'gloss',.0034,(-.19+.38*g.rand(),.0185,(-1)**i*.026),CC[g.randint(8)],n=7,sy=.5) for i in range(26)];return m
def jha58():   # oil
    m=M();b0(m,'steel',.30,.012,.080,0,.006,0,SV8,r=.004);o=M();a=np.linspace(0,pi,25);fan8(o,'steel',[(-.145,0),(.145,0)]+[(.145*np.cos(t),.075+.085*np.sin(t)**.8+(.012 if j%4==2 else 0)) for j,t in enumerate(a)],-.034,-.029,SV8);m.merge(o,(0,.012,0));[ring(m,'steel',.030,.0016,(x,.115,-.028),SV7,rx=pi/2,n=26,q=6) or [T(m,'steel',[(x,.115,-.028),(x+.028*np.cos(b),.115+.028*np.sin(b),-.028)],.0012,n=5,C=SV7) for b in np.arange(8)*pi/4] for x in(-.07,.07)];ring(m,'steel',.036,.002,(0,.125,-.028),SV7,rx=pi/2,n=30,q=6)
    for i in range(8):x=-.119+.034*i;L(m,'clear',[(0,.012),(.010,.012),(.0135,.020),(.0135,.040),(.012,.040),(.0115,.022),(0,.018)],c=(x,0,.012),C=(.95,.98,1),n=16);cy(m,'gloss',.0112,.014,(x,.019,.012),(.86,.72,.18),n=14);cy(m,'black',.0008,.010,(x,.031,.012),n=5);flm8(m,x,.040,.012,.022)
    x=.13;T(m,'steel',[(.132,.10,-.028),(.140,.112,-.010),(.135,.112,.006)],.003,k=3,n=8,C=SV8);L(m,'clear',[(0,.112),(.010,.112),(.0125,.120),(.0125,.138),(.011,.138),(0,.117)],c=(.135,0,.010),C=(.95,.98,1),n=16);cy(m,'gloss',.0104,.012,(.135,.118,.010),(.86,.72,.18),n=14);flm8(m,.135,.136,.010,.022);return m
def jha68():   # electric, for the window
    m=M();o=M();b0(m,'plas',.40,.022,.075,0,.011,0,W_,r=.006)
    for i in range(1,5):R=.043*i;T(m,'plas',[(R*np.sin(a),.20-R*np.cos(a)*.95,0) for a in np.linspace(-pi/2,pi/2,25)],.0062,n=9,C=W_)
    T(m,'plas',[(0,.02,0),(0,.235,0)],.0075,n=10,C=W_)
    for i in range(-4,5):x=.043*i;y=.198 if i else .232;cy(m,'plas',.0085,.055,(x,y,0),W_,n=16);L(m,'glow',[(0,0),(.007,.002),(.0125,.016),(.009,.030),(0,.042)],c=(x,y+.055,0),n=14,sm=2)
    return m
def drd8(m,x,z,C,ry=0,lie=0,s=1.,mat='gloss'):
    q=M();h=.034*s;w=.030*s;b0(q,mat,w,h,w,0,h*.5+.020*s,0,C,r=.002);P,F,U=lathe([(0,0),(w*.70,.020*s+.002)],4);o=M();o.add(mat,P,F,U,C,flat(P,F));q.merge(o,(0,0,0),ry=pi/4);cy(q,mat,.0035*s,.022*s,(0,h+.019*s,0),C,n=10)
    for k in range(4):o=M();fan8(o,'card',star8((3,4,5,6)[k],.0095*s,.5 if k else .62),0,.0007,(1.05,1.0,.88));q.merge(o,(w*.5*np.sin(k*pi/2),h*.5+.020*s,w*.5*np.cos(k*pi/2)),ry=k*pi/2)
    if lie:m.merge(q,(x,w*.5,z),ry=ry,rx=pi/2)
    else:m.merge(q,(x,0,z),ry=ry,rx=.25)
def jdre8():m=M();[drd8(m,x,z,C,r,l,s) for x,z,C,r,l,s in((-.07,.01,BLU8,.4,1,1.2),(.02,-.045,(.80,.14,.14),2.1,1,1.),(.05,.035,(.90,.68,.36),1.1,1,1.),(-.02,.055,(.92,.92,.95),3.6,1,.9))];g=rnd(2);[cy(m,'brass',.0135,.0026,(.10*g.randn()*.5+.03,.0002+.0004*i,.10*g.randn()*.5),(1.0,.76,.24),n=22) for i in range(12)];[cy(m,'brass',.0135,.0026,(.105,.0027*i,-.02),(1.0,.76,.24),n=22) for i in range(6)];return m
def jlat8():
    m=M();plate8(m,.15,LBL8,rim=W_);g=rnd(4)
    for i in range(8):
        a=i*2.4;r=.030*np.sqrt(i)*.92;q=M();u,v,F=grid(26,5);t=u*2*pi;R=.040*(1+.06*np.sin(t*5+i)+.05*np.sin(t*9));q_=np.sin(pi*v)**.5;q.add('matte',np.stack([R*(np.sin(pi*v)**.35 if 0 else np.interp(v,[0,.2,.8,1],[0,1,.98,0]))*np.cos(t),.012*np.interp(v,[0,.2,.8,1],[0,.15,.95,1])+.0012*np.sin(t*13+v*9),R*np.interp(v,[0,.2,.8,1],[0,1,.98,0])*np.sin(t)],1),F,np.stack([u,v],1),np.array((.72,.40,.12))*(.75+.45*g.rand(len(u)))[:,None]);m.merge(q,(r*np.cos(a),.008+.009*(i%3)+.002*i,r*np.sin(a)),ry=i,rx=.10*np.sin(i))
    bowl8(m,.21,-.05,.045,.036,W_,fill=(1.08,1.06,1.02));bowl8(m,.21,.06,.045,.036,W_,fill=(.90,.70,.28),fm='gloss');T(m,'steel',[(.215,.030,.062),(.262,.052,.085)],.0022,n=7,C=SV7);return m
def jsuf8():
    m=M();b0(m,'steel',.32,.006,.22,0,.004,0,SV8,r=.003);[ring4(.32,.22,.010,.003,m,'steel',SV8)];g=rnd(6)
    for i in range(6):
        x=-.10+.10*(i%3);z=-.05+.10*(i//3);q=M();L(q,'matte',[(0,.000),(.030,.002),(.041,.014),(.043,.024),(.040,.036),(.026,.047),(0,.050)],C=(.76,.45,.18),n=26,sm=2);L(q,'matte',[(.0435,.021),(.0438,.0235),(.0435,.026)],C=(.98,.86,.62),n=26);L(q,'matte',[(.036,.041),(.026,.0485),(0,.0512)],C=(1.12,1.12,1.10),n=26);S(q,'gloss',.0085,(0,.052,0),(.62,.04,.08),sy=.6,n=14);m.merge(q,(x,.007,z))
    return m
def star6(m,s,z,C,c,mat='paper',t=.0016,w=.16):   # two triangles, woven
    for k in(0,pi):
        a=np.arange(4)*2*pi/3+k;p=[(s*np.sin(t_),s*np.cos(t_)) for t_ in a]
        for i in range(3):(x0,y0),(x1,y1)=p[i],p[i+1];q=M();d=np.hypot(x1-x0,y1-y0);b0(q,mat,d+s*w*.5,s*w,t*2,0,0,0,C,r=.0004);m.merge(q,((x0+x1)/2+c[0],(y0+y1)/2+c[1],z+(t if k else 0)),rz=float(np.arctan2(y1-y0,x1-x0)))
def jgar8():
    m=M();pts=swag8(1.8,.11,49,3);string8(m,pts,.0014,(.90,.90,.94),'cotton')
    for i,j in enumerate(range(2,48,4)):
        x,y=pts[j][0],pts[j][1]
        if i%2==0:T(m,'cotton',[(x,y,.012),(x,y-.03,.012)],.0008,n=4,C=(.9,.9,.94));star6(m,.050,.012,BLU8 if i%4==0 else SV8,(x,y-.080),'card' if i%4==0 else 'steel')
        else:o=M();fan8(o,'card',[(-.026,.030),(.026,.030),(.026,-.012),(0,-.042),(-.026,-.012)],0,.003,LBL8 if i%4==1 else W_);b0(o,'card',.010,.026,.003,0,.042,.0015,LBL8 if i%4==1 else W_,r=.001);fan8(o,'card',star8(4,.014,.45),.003,.0045,W_ if i%4==1 else BLU8,(0,.008,0));m.merge(o,(x,y-.058,.010))
    return m
def jtub8():
    m=M();plate8(m,.17,(.78,.42,.24),mat='gloss',rim=(.95,.80,.50));g=rnd(3);[S(m,'gloss',.0095,(.085*np.cos(a)*1.0+.030*np.cos(b)*r,.018+.004*(i%2),.085*np.sin(a)+.030*np.sin(b)*r),C,n=9,sx=k) for a,C,k in((0,(.32,.14,.06),1.7),(1.05,(.36,.12,.32),1.),(2.1,(.42,.46,.12),1.2),(3.15,(.55,.30,.10),1.),(4.2,(.86,.52,.14),1.),(5.24,(.92,.78,.52),1.3)) for i,(b,r) in enumerate(zip(g.rand(9)*6.3,np.sqrt(g.rand(9))))];pom8(m,0,.012,0,.034);[T(m,'straw' if 0 else 'matte',[(.20+.006*i,.0,-.10),(.20+.010*(i-3),.18+.02*(i%2),-.10+.02*(i%3))],.0014,n=5,C=(.90,.72,.36)) or [S(m,'matte',.0042,(.20+.010*(i-3)*(1+.08*k),.18+.012*k+.02*(i%2),-.10+.02*(i%3)),(.92,.72,.34),n=6,sy=1.7) for k in range(5)] for i in range(7)];cy(m,'jute',.014,.012,(.203,.085,-.095),(1,1,1),n=14);return m
def jalm8():
    m=M();L(m,'ceramic',[(0,0),(.045,0),(.060,.04),(.062,.10),(.035,.17),(.024,.21),(.028,.225),(.022,.225),(.018,.205),(0,.19)],C=(.62,.74,.78),n=36,sm=3);g=rnd(7)
    for k,(a,l) in enumerate(((.3,.62),(2.3,.55),(4.2,.68),(5.4,.50))):
        p=[(0,.12,0),(.02*np.cos(a),.24,.02*np.sin(a)),(.10*np.cos(a),.24+l*.45,.10*np.sin(a)),(.20*np.cos(a+.3),.24+l*.80,.20*np.sin(a+.3))];q=np.array(curve(p,8));T(m,'oak',q,.0042,n=6,C=(.30,.20,.15))
        for i in range(8,len(q),1):
            if g.rand()<.85:
                c=q[i]+g.randn(3)*.008;b=g.rand()*6.3;o=M();[leaf(o,(0,0,0),j*1.2566,.55,.019,.016,(1.10,.92,.96),.2,'oval',3,.25,ns=2,mat='petal') for j in range(5)];S(o,'matte',.0032,(0,.004,0),(.86,.30,.40),n=7);m.merge(o,tuple(c),ry=b,rx=g.randn()*.8,rz=g.randn()*.8)
        for j in range(3):s=q[12+4*j] if len(q)>12+4*j else q[-1];e=s+np.array([.05*np.cos(a+j*2),.07,.05*np.sin(a+j*2)]);T(m,'oak',[tuple(s),tuple(e)],.002,n=5,C=(.30,.20,.15));[(lambda o:([leaf(o,(0,0,0),i*1.2566,.55,.017,.015,(1.12,.96,.99),.2,'oval',3,.25,ns=2,mat='petal') for i in range(5)],m.merge(o,tuple(s+(e-s)*t),rx=.4,ry=t*5)))(M()) for t in(.5,1.)]
    return m
def jgra8():
    m=M();q=M();T(q,'oak',[(0,0,0),(0,.17,0)],.009,n=12,C=(.55,.24,.12));L(q,'enamel',[(0,-.012),(.012,-.010),(.013,.002),(0,.004)],C=RED8,n=16);b0(q,'pine',.16,.050,.030,.070,.195,0,(.98,.76,.24),r=.004);[b0(q,'pine',.006,.052,.034,.0+.048*i,.195,0,[BLU8,RED8,(.16,.50,.26),PUR8][i%4],r=.001) for i in range(4)];cy(q,'enamel',.012,.075,(0,.158,0),RED8,n=18);ring(q,'oak',.014,.004,(0,.170,0),(.5,.3,.16),q=6,n=20);m.merge(q,(-.02,.030,0),rz=pi/2+.0,ry=.4)
    [L(m,'enamel',[(0,0),(.034,0),(.036,.004),(.036,.022),(.034,.026),(0,.026)],c=(.10,.0,.07),C=(.12,.46,.62),n=30)];q=M();fan8(q,'card',star8(5,.022,.5),0,.001,YEL8);m.merge(q,(.10,.0268,.07),rx=-pi/2);return stand0(m)
def jham8():
    m=M();plate8(m,.15,W_,rim=PUR8);
    for i in range(8):
        a=i*2.4;r=.036*np.sqrt(i)*.95;q=M();P=[];s=.036
        for k in range(3):t=k*2*pi/3;q2=M();S(q2,'matte',.0125,(0,.010,0),(.86,.60,.30),n=12,sx=2.5,sy=.95);q.merge(q2,(s*.50*np.cos(t),0,s*.50*np.sin(t)),ry=-t+pi/2)
        cyl(q,'matte',s*.9,.006,(0,0,0),s*.9,3,(.88,.64,.34),0,ry=pi/3) if 0 else L(q,'matte',[(0,0),(.026,0),(.028,.006),(0,.007)],C=(.88,.64,.34),n=20);S(q,'gloss',.0145,(0,.010,0),[(.08,.05,.06),(.78,.36,.08),(.62,.06,.12)][i%3],n=14,sy=.55);m.merge(q,(r*np.cos(a),.008+.016*(i>4),r*np.sin(a)),ry=i*1.1)
    return m
def jmis8():
    m=M();u,v,F=grid(44,8);g=u*2*pi;R=.11+.03*v;_two(m,'rattan',np.stack([R*np.cos(g)*1.25,.10*v+.003*np.sin(g*22),R*np.sin(g)*.85],1),F[:,::-1],np.stack([u*2.4,v*.4],1),(1.0,.86,.62),off=.003);L(m,'rattan',[(0,.004),(.108,.004)][::-1],C=(1,.86,.62),n=30,);T(m,'rattan',[(-.17,.10,0),(-.15,.24,0),(0,.31,0),(.15,.24,0),(.17,.10,0)],.007,k=5,n=9,C=(.95,.80,.55));T(m,'rattan',[(.142*1.25*np.cos(a),.102,.142*.85*np.sin(a)) for a in np.linspace(0,2*pi,40)],.006,n=7,C=(.95,.80,.55))
    b0(m,'paper',.24,.010,.15,0,.055,0,(.90,.70,.86),r=.004);appl8(m,-.09,.060,.03,.034);S(m,'plas',.034,(-.02,.095,.055),(.95,.50,.08),n=18);jar7(m,.075,-.02,.030,.085,(.93,.70,.28),GO7,y=.060,mat='clear',lm='brass');cy(m,'gloss',.028,.048,(.075,.063,-.02),(.62,.06,.12),n=20)
    for i,(x,z,r) in enumerate(((.02,-.05,.2),(.075,.055,1.2),(-.075,-.045,2.2))):q=M();S(q,'matte',.032,(0,.012,0),(.86,.60,.30),n=3 if 0 else 14,sy=.45);S(q,'gloss',.013,(0,.021,0),(.08,.05,.06),n=12,sy=.6);m.merge(q,(x,.080,z),ry=r,rx=.5)
    bow8(m,'satnn',.055,(0,.305,.0),PUR8);return m
def crn8(m,x,y,z,C,J,r=.085,ry=0,mat='satnn'):
    q=M();u,v,F=grid(60,3);g=u*2*pi;top=.055+.035*np.abs(((u*8)%1)*2-1);_two(q,mat,np.stack([r*np.cos(g),v*top,r*np.sin(g)],1),F[:,::-1],np.stack([u,v],1),C,off=.0012);[S(q,'gloss',.007,(r*1.01*np.cos(a),.095,r*1.01*np.sin(a)),J,n=10) for a in np.arange(9)[:8]*pi/4+0];[S(q,'gloss',.0065,(r*1.02*np.cos(a),.024,r*1.02*np.sin(a)),J,n=10,sy=1.3) for a in np.arange(8)*pi/4+.39];ring(q,mat,r+.001,.004,(0,.004,0),np.array(C)*.85,n=48,q=6);m.merge(q,(x,y,z),ry=ry)
def msk8(m,c,C,D,ry=0,rx=0,f=None):   # an eye mask for a party
    q=M();u,v,F=grid(40,12);s=(u-.5)*2;h=.036+.018*np.abs(s)**1.5-.010*np.exp(-(s*7)**2);y=(v-.5)*2*h+.012*np.abs(s)**2;X=s*.092;Z=-.040*np.abs(s)**2.2+.010*np.exp(-(s*6)**2)*(v<.5);P=np.stack([X,y,Z],1);ey=lambda p:((np.abs(p[:,0])-.040)/.0235)**2+((p[:,1]-.004)/.0125)**2;ce=P[F].mean(1);F=F[ey(ce)>1];_two(q,'satnn',P,F,np.stack([u,v],1),C,off=.0012)
    for sd in(-1,1):T(q,'brass',[(sd*.040+.0245*np.cos(a),.004+.0135*np.sin(a),.003-.040*abs((sd*.040+.0245*np.cos(a))/.092)**2.2) for a in np.linspace(0,2*pi,25)],.0016,n=5,C=GO7)
    if f is not None:[leaf(q,(.012*(k-2),.040,.002),pi/2+(k-2)*.0,1.45-abs(k-2)*.0,.13-.012*abs(k-2),.030,f[k%len(f)],.35,'lance',6,.2,roll=(k-2)*.45,mat='petal',ns=3) for k in range(5)]
    m.merge(q,c,ry=ry,rx=rx)
def jmas8():m=M();crn8(m,-.12,0,-.03,(.98,.76,.24),(.70,.06,.12));msk8(m,(.085,.055,.02),PUR8,GO7,ry=-.2,rx=-.35,f=[(.30,.70,.55),(.95,.75,.25),(.75,.20,.45)]);msk8(m,(.0,.012,.13),(.10,.45,.42),GO7,rx=-1.45,ry=.2);return stand0(m)
def jsed8():   # seder plate
    m=M();plate8(m,.19,W_,rim=BLU8,);ring(m,'ceramic',.128,.0016,(0,.0085,0),BLU8,n=50,q=5);g=rnd(1)
    for k in range(6):
        a=k*pi/3+pi/6;x,z=.098*np.cos(a),.098*np.sin(a);bowl8(m,x,z,.038,.020,LBL8 if k%2 else W_,y=.008)
        if k==0:q=M();L(q,'matte',[(0,-.024),(.012,-.021),(.019,-.006),(.018,.008),(.010,.022),(0,.027)],C=(.90,.72,.54),n=20,sm=2,rz=1.4);m.merge(q,(x,.036,z),ry=.5)
        if k==1:T(m,'ceramic',[(x-.030,.026,z-.012),(x+.010,.030,z+.006),(x+.036,.034,z+.014)],.0065,n=9,C=(1.0,.92,.80));S(m,'matte',.013,(x-.022,.030,z-.008),(.52,.26,.14),n=12,sx=1.5);[S(m,'ceramic',.008,(x+.038,.034+.008*s,z+.015),(1.0,.92,.80),n=10) for s in(-1,1)]
        if k==2:[leaf(m,(x+.008*np.cos(j*2.4),.018,z+.008*np.sin(j*2.4)),j*2.4,.9,.045,.022,(.12,.36,.08),.8,'split',5,.3,ns=3) for j in range(9)]
        if k==3:[S(m,'matte',.007,(x+.020*np.sqrt(g.rand())*np.cos(b),.024+.005*g.rand(),z+.020*np.sqrt(g.rand())*np.sin(b)),(.42+.1*g.rand(),.22,.12),n=7) for b in g.rand(18)*6.3]
        if k==4:[S(m,'matte',.006,(x+.020*np.sqrt(g.rand())*np.cos(b),.024+.004*g.rand(),z+.020*np.sqrt(g.rand())*np.sin(b)),(1.05,1.0,.90),n=6) for b in g.rand(16)*6.3]
        if k==5:[leaf(m,(x+.006*j-.012,.020,z),1.2+.3*j,.35,.060,.028,(.36,.56,.18),.4,'oval',5,.35,ns=3) for j in range(5)]
    bowl8(m,0,0,.034,.022,BLU8,'gloss',y=.008,fill=(.80,.92,.98),fm='gloss');return m
def mtz8(m,y,ry=0,x=0,z=0,s=.18,tl=0):
    q=M();u,v,F=grid(18,18);g=rnd(int(y*1e4)%99);br=np.clip(g.rand(len(u))*1.6-.9,0,1);h=.0035+.0016*np.sin(u*57)+.001*np.sin(v*31);C=np.outer(1-br*.55,(.98,.86,.62))+np.outer(br*.55,(.42,.20,.07));q.add('matte',np.stack([(u-.5)*s,h,(v-.5)*s],1),F[:,::-1],np.stack([u,v],1),C);b0(q,'matte',s,.0032,s,0,.0016,0,(.92,.76,.50),r=.001);m.merge(q,(x,y,z),ry=ry,rx=tl)
def jmat8():
    m=M();plate8(m,.16,SV8,mat='steel');[mtz8(m,.010+.0075*i,.05*i) for i in range(3)]
    q=M();u,v,F=grid(24,24);X=(u-.5)*.25;Z=(v-.5)*.25;d=np.maximum(np.abs(X),np.abs(Z));y=np.interp(d,[0,.092,.105,.125],[.0385,.0385,.030,.018])+.002*np.sin(u*13+v*5)*(d>.09);y=np.where((X+Z)>.095,y+.022*np.clip((X+Z-.095)/.1,0,1),y);_two(q,'satnn',np.stack([X-.0*Z,y,Z],1),F[(X[F].mean(1)+Z[F].mean(1))<.10][:,::-1],np.stack([u,v],1),(1.06,1.04,.98),off=.0012);[T(q,'brass',[(r*np.cos(a)-.012,.0405,r*np.sin(a)-.012) for a in np.linspace(0,2*pi,40)],.0012,n=5,C=GO7) for r in(.048,.060)];[leaf(q,(-.012+.012*np.cos(a),.041,-.012+.012*np.sin(a)),a,.02,.030,.013,BLU8,.02,'oval',3,.05,mat='satnn',ns=2) for a in np.arange(8)*pi/4];m.merge(q,(0,0,0),ry=.0);return m
def jeli8():m=M();cup8(m,-.055,0,.19,.044,'steel',SV8,band=(1.0,.76,.30));cup8(m,.060,.01,.165,.042,'gloss',(.14,.42,.55),liq=(.80,.92,.98),band=(.92,.86,.62));return m
def bk8(m,y,w,d,h,C,ry,x=0,z=0,pic=None):
    q=M();b0(q,'card',w,h,d,0,h/2,0,C,r=.0012);b0(q,'paper',w-.004,h*.80,d-.006,.003,h/2,0,(1.02,.98,.88),r=.0006)
    if pic:pic(q,h)
    m.merge(q,(x,y,z),ry=ry)
def jhag8():
    m=M();CC=[(.55,.08,.12),(.10,.26,.42),(.86,.62,.22),(.14,.38,.28)];pc=lambda q,h:(cup8(q,0,.0,.0,0) if 0 else None,m2(q,h));
    def m2(q,h):o=M();fan8(o,'brass',[(-.026,.045),(.026,.045),(.020,.010),(.005,-.004),(.005,-.030),(.020,-.040),(-.020,-.040),(-.005,-.030),(-.005,-.004),(-.020,.010)],0,.0008,GO7);q.merge(o,(0,h,0),rx=-pi/2);[b0(q,'brass',.13,.0006,.002,0,h+.0002,s*.095,GO7,r=.0002) for s in(-1,1)]
    y=0
    for i in range(4):bk8(m,y,.165,.225,.012,CC[i],(-.05,.06,-.02,.10)[i],pic=m2 if i==3 else None);y+=.012
    q=M();bk8(q,0,.165,.225,.012,CC[0],0,pic=m2);m.merge(q,(.17,.004,.03),ry=-.35);return stand0(m)
def jchz8():
    m=M();b0(m,'cotton',.24,.004,.18,0,.002,0,(1.06,1.04,.98),r=.001);q=M();L(q,'brass',[(0,0),(.040,0),(.042,.005),(.012,.010),(.011,.022),(0,.020)],C=GO7,n=28);can8(q,0,0,.009,.10,y=.016);T(q,'brass',[(.038,.004,0),(.062,.010,0),(.060,.028,0),(.036,.020,0)],.0028,k=4,n=7,C=GO7);m.merge(q,(-.07,.004,-.03));q=M();S(q,'oak',.026,(0,.010,-.07),(.74,.54,.32),n=20,sx=.80,sy=.35);T(q,'oak',[(0,.010,-.05),(0,.006,.09)],.0048,n=9,C=(.74,.54,.32));m.merge(q,(.03,.004,.0),ry=.3)
    q=M();T(q,'matte',[(0,.004,0),(.02,.005,-.18)],.0014,n=5,C=(1,.96,.86));u,v,F=grid(18,6);s=(u);w=.022*np.sin(pi*np.clip(.12+.86*s,0,1))**.6;_two(q,'petal',np.stack([.02*s+(v-.5)*2*w,.006+.004*np.abs(v-.5)*2,-.03-.17*s],1),F,np.stack([u,v],1),np.outer(1-.3*np.abs(np.sin(s*40)),(.93,.90,.84)),off=.0006);m.merge(q,(.085,.004,.06),ry=-.25);[S(m,'matte',.004,(-.01+.012*i,.006,.06+.006*(i%2)),(.76,.50,.24),n=7) for i in range(4)];return m
def jche8():
    m=M();L(m,'ceramic',[(0,0),(.060,0),(.058,.006),(.018,.018),(.016,.062),(.060,.070),(.150,.074),(.152,.079),(0,.079)],C=W_,n=44);u,v,F=grid(56,10);a0=.62;g=a0+u*(2*pi-a0);R=np.interp(v,[0,.15,.55,.62,1],[0,.125,.125,.120,0]);Y=np.interp(v,[0,.15,.55,.62,1],[0,0,.052,.056,.056]);C=np.where((v<.5)[:,None],np.array([(.70,.46,.22)]),np.array([(1.06,.96,.72)]));m.add('matte',np.stack([R*np.cos(g),.080+Y,R*np.sin(g)],1),F,np.stack([u,v],1),C)
    for a in(a0,0.):o=M();b0(o,'matte',.122,.054,.002,.061,.107,0,(1.08,.98,.76),r=.0006);b0(o,'matte',.122,.008,.0024,.061,.084,0,(.70,.46,.22),r=.0006);m.merge(o,(0,0,0),ry=-a)
    g=rnd(2);[S(m,'gloss',.013,(.095*np.cos(a),.146,.095*np.sin(a)),(.74,.05,.08),n=12,sy=1.15) for a in np.arange(a0+.25,6.1,.42)];[S(m,'gloss',.006,(.05*np.sqrt(r)*np.cos(b),.140,.05*np.sqrt(r)*np.sin(b)),(.14,.16,.42),n=8) for r,b in zip(g.rand(22),a0+.3+g.rand(22)*5.2)];return m
def jbli8():
    m=M();plate8(m,.15,LBL8,rim=W_)
    for i in range(4):q=M();b0(q,'matte',.115,.026,.040,0,.013,0,(.90,.62,.28),r=.012);[b0(q,'matte',.10,.0008,.004,0,.0262,z,(.62,.34,.12),r=.0002) for z in(-.010,.004)];m.merge(q,(-.006*i+.01,.008+(.025 if i==3 else 0),-.052+.048*i if i<3 else 0),ry=.06*i)
    S(m,'matte',.024,(0,.062,0),(1.08,1.06,1.02),n=18,sy=.55);[S(m,'gloss',.0075,(.03*np.cos(a)*(1+.6*(i%3)),.066-.004*(i%3)*2,.026*np.sin(a)),(.16,.14,.40),n=9) for i,a in enumerate(np.arange(9)*.7)];return m
def jbik8():
    m=M();u,v,F=grid(56,10);g=u*2*pi;R=.13+.055*v;_two(m,'rattan',np.stack([R*np.cos(g),.14*v+.004*np.sin(g*20+v*18),R*np.sin(g)],1),F[:,::-1],np.stack([u*3,v*.5],1),(.90,.72,.48),off=.004);L(m,'rattan',[(.13,.004),(0,.004)],C=(.8,.6,.4),n=30);[T(m,'rattan',[(.187*np.cos(a+k*.0),.142,.187*np.sin(a)) for a in np.linspace(0,2*pi,44)],.008,n=7,C=(.85,.66,.42)) for k in(0,)];L(m,'soil',[(.165,.10),(0,.115)],C=(.8,.62,.4),n=20)
    [pom8(m,x,.105,z,.036,ry=r) for x,z,r in((-.08,.05,1),(.0,.095,2))];[S(m,'plas',.034,(x,.140,z),(.95,.80,.18),n=18,sy=1.1) for x,z in((.075,.06),(.10,-.02))];[S(m,'gloss',.012,(-.09+.020*np.cos(j*2.4)*np.sqrt(j%7),.150+.006*(j%5),-.055+.020*np.sin(j*2.4)*np.sqrt(j%7)),(.34,.12,.34),n=8) for j in range(26)];[S(m,'matte',.017,(.02+.03*(j%3),.140,-.07+.02*(j//3)),(.40,.22,.36),n=12,sy=1.2) for j in range(5)]
    for i in range(16):a=i*.4;x=.03+.02*np.cos(a);z=-.11+.012*np.sin(a);t=(x+.11*np.cos(a)*(.5+.5*(i%3)/2),.36+.04*(i%3),z-.05+.07*np.sin(a));T(m,'matte',[(x,.10,z),t],.0013,n=4,C=(.90,.72,.36));[S(m,'matte',.0045,(t[0],t[1]+.010*k-.02,t[2]+.003*(-1)**k),(.94,.74,.34),n=6,sy=1.6) for k in range(5)]
    [leaf(m,(.17*np.cos(a),.14,.17*np.sin(a)),a,.35,.075,.045,(.24,.38,.10),.9,'heart',4,.2,ns=3) for a in np.arange(12)*.52];return m
def roses8(m,p,C,g,r=.020):
    for c in p:
        o=M()
        for j in range(3):[leaf(o,(0,.002*j,0),k*2*pi/(3+j)+j,1.35-.38*j,r*(.75+.25*j),r*(.9+.2*j),np.array(C)*(.80+.14*j),-.5+.5*j,'heart',3,.5,mat='petal',ns=3) for k in range(3+j)]
        m.merge(o,tuple(c),rx=float(g.randn()*.3)+.5,ry=float(g.rand()*6))
def jgrn8():   # greenery with roses, for the wall or a rail
    m=M();pts=swag8(1.8,.13,61,2);g=rnd(5);string8(m,pts,.002,(.3,.3,.15));[leaf(m,tuple(pts[i]+[0,0,.006]),a,el,.085,.036,G[k%4],.5,'lance',4,.25,ns=3) for k,(i,a,el) in enumerate(zip(g.randint(0,61,230),g.rand(230)*pi,g.randn(230)*.8-.3))];roses8(m,[pts[i]+[0,.0,.040] for i in range(4,60,8)],(1.05,.72,.76),g,.026);roses8(m,[pts[i]+[0,-.035,.040] for i in range(8,60,8)],(1.08,1.02,.94),g,.022);return m
FE={};RT=set()
def hol(fe,rows,sty='Classic',kind='f',g='Holidays',rt=False):
    for r in rows:
        r=list(r);k=r.pop() if len(r)>5 else kind
        add12(sty,g,[tuple(r)],k);FE[r[0]]=fe
        if rt:RT.add(r[0])
_j='jewish holiday ';GV=['#ffffff','#26374a','#2f6652','#7d3f4a']
hol('shab',[('hj_can','Shabbat candlesticks on a tray',_j+'candles friday night light silver brass',jcan8,None),('hj_cas','Silver Shabbat candlesticks on a tray',_j+'candles friday night light',lambda:jcan8('steel',SV8),None),('hj_ca2','Glazed Shabbat candlesticks',_j+'candles friday night modern pottery',lambda:jcan8('gloss',(.12,.36,.44),1),None),('hj_kid','Kiddush cup on a saucer',_j+'wine grape juice silver shabbat',jkid8,None),('hj_cha','Two challahs on a board with a cover',_j+'bread braided shabbat',jcha8,None),('hj_hav','Havdalah set with a braided candle and spice box',_j+'shabbat ends candle cup',jhav8,None),('hj_was','Two-handled washing cup, basin and towel',_j+'hands netilat yadayim silver',jwas8,None),('hj_tze','Tzedakah box with coins',_j+'charity giving coins',jtze8,None),('hj_mem','Memorial candle in a glass',_j+'yahrzeit yizkor remembrance yom hashoah yom kippur',jmem8,None)],g='Traditions',rt=True)
hol('shab',[('hj_mez','Mezuzah for a doorpost',_j+'door case scroll',jmez8,['#ffffff','#26374a','#2f6652','#7d3f4a','#b98f6a'],'w')],g='Traditions',rt=True)
hol('rosh',[('hj_sho','Shofar on a stand',_j+'rosh hashanah rams horn new year',jsho8,None)],rt=True)
hol('rosh',[('hj_hon','Apples and honey',_j+'rosh hashanah new year dish dipper',jhon8,None),('hj_rch','Round challah',_j+'rosh hashanah bread',jrch8,None),('hj_pom','Bowl of pomegranates',_j+'rosh hashanah fruit',jpom8,None)])
hol('kipp',[('hj_brk','Bagels, lox and juice to break the fast',_j+'yom kippur breakfast food',jbrk8,None)])
hol('sukk',[('hj_lul','Lulav and etrog in a silver box',_j+'sukkot palm myrtle willow citron four species',jlul8,None)],rt=True)
hol('sukk',[('hj_suk','Sukkah',_j+'sukkot booth hut yard garden schach branches',jsuk8,None),('hj_su2','Big sukkah for a crowd',_j+'sukkot booth hut yard garden schach branches',lambda:jsuk8(4.2,3.0),None),('hj_frt','Garland of fruit, gourds and leaves',_j+'sukkot sukkah decoration string',jfrt8,None,'w'),('hj_chn','Paper chain',_j+'sukkot sukkah decoration party',jchn8,None,'w')])
hol('simch',[('hj_flg','Children’s flags with apples on top',_j+'simchat torah dancing',jflg8,None)])
hol('hanuk',[('hj_ha1','Brass menorah with curved arms',_j+'hanukkah chanukah hanukiah candles',jha18,None),('hj_ha7','Silver menorah with curved arms',_j+'hanukkah chanukah hanukiah candles',lambda:jha18('steel',SV8),None),('hj_ha2','Menorah in a straight line',_j+'hanukkah chanukah hanukiah modern steel walnut candles',jha28,None),('hj_ha3','Jerusalem stone menorah',_j+'hanukkah chanukah hanukiah candles',jha38,None),('hj_ha4','Menorah made by a child',_j+'hanukkah chanukah hanukiah nuts and wood craft candles',jha48,None),('hj_ha5','Oil menorah with glass cups',_j+'hanukkah chanukah hanukiah olive oil silver',jha58,None),('hj_ha6','Electric menorah for the window',_j+'hanukkah chanukah hanukiah lights bulbs',jha68,None)],rt=True)
hol('hanuk',[('hj_dre','Dreidels and chocolate coins',_j+'hanukkah chanukah gelt game spinning top',jdre8,None),('hj_lat','Latkes with applesauce and sour cream',_j+'hanukkah chanukah potato pancakes food',jlat8,None),('hj_suf','Sufganiyot',_j+'hanukkah chanukah jelly doughnuts food',jsuf8,None),('hj_gar','Garland of stars and dreidels',_j+'hanukkah chanukah decoration string blue silver',jgar8,None,'w')])
hol('tubsh',[('hj_tub','Plate of dried fruit, wheat and nuts',_j+'tu bishvat seven species new year of trees',jtub8,None),('hj_alm','Almond branches in bloom',_j+'tu bishvat vase blossom flowers',jalm8,None)])
hol('purim',[('hj_gra','Wooden gragger and a tin rattle',_j+'purim noisemaker',jgra8,None),('hj_ham','Plate of hamantaschen',_j+'purim cookies poppy apricot food',jham8,None),('hj_mis','Basket of treats for friends',_j+'purim mishloach manot shalach manos gift',jmis8,None),('hj_mas','Paper crown and two masks',_j+'purim costume dress up party',jmas8,None)])
hol('pesach',[('hj_sed','Seder plate',_j+'passover pesach',jsed8,None),('hj_mat','Three matzot under a cover',_j+'passover pesach matzah bread',jmat8,None),('hj_eli','Elijah’s cup and Miriam’s cup',_j+'passover pesach seder wine water',jeli8,None),('hj_hag','Haggadahs for the seder',_j+'passover pesach books stack',jhag8,None),('hj_chz','Candle, feather and wooden spoon',_j+'passover pesach search for crumbs chametz',jchz8,None)],rt=True)
hol('shavu',[('hj_che','Cheesecake with berries',_j+'shavuot food dessert',jche8,None),('hj_bli','Blintzes with blueberries',_j+'shavuot food',jbli8,None),('hj_bik','Basket of first fruits',_j+'shavuot wheat grapes figs bikkurim',jbik8,None),('hj_grn','Greenery and roses to hang',_j+'shavuot garland flowers',jgrn8,None,'w')])
LAMP.update(hj_suk=(0,.9),hj_su2=(0,1.2),hj_ha6=(0,.45))
KIT2+=KIT12[K82:]
