"""Building machines and what stands about a building site (runs in kit2's namespace, after kit47). Vehicles look along +z. Our own shapes: no make, no marks."""
YEL8=(1,1,1);DK8=(.09,.09,.10);MACH8=['#e9a820','#d8672a','#c23b34','#2f7d5b','#2f5f9e','#e9e6df','#3a3d42'];PNT8=['#d8672a','#e9a820','#c23b34','#2f7d5b','#2f5f9e','#ffffff']
def hx8(m,mat,w,h,d,c,C=(1,1,1),**k):   # a plain box, twelve triangles
    k.pop('r',0);k.pop('uvrot',0);P=[];F=[]
    for ax in range(3):
        for s in(-1,1):
            i=len(P);u,v=[(1,2),(2,0),(0,1)][ax]
            for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):p=[0,0,0];p[ax]=s;p[u]=a;p[v]=b;P.append((p[0]*w/2,p[1]*h/2,p[2]*d/2))
            F+=[[i,i+1,i+2],[i,i+2,i+3]] if s>0 else [[i,i+2,i+1],[i,i+3,i+2]]
    P=np.array(P);F=np.array(F);return m.merge(M().add(mat,P,F,P[:,:2]+P[:,2:],C,flat(P,F)),c,**k)
def tyre8(m,c,r=.48,w=.34,hub='enamel',C=YEL8):   # a wheel, its axle along x
    q=M();L(q,'tyre',[(r*.56,-w*.40),(r*.60,-w/2),(r*.90,-w/2),(r*.985,-w*.36),(r,-w*.2),(r,w*.2),(r*.985,w*.36),(r*.90,w/2),(r*.60,w/2),(r*.56,w*.40)],n=26);n=16
    for i in range(n):
        for s in(-1,1):a=(i+.5*(s>0))*2*pi/n;hx8(q,'tyre',r*.09,w*.42,r*.05,(np.sin(a)*r*1.0,s*w*.25,np.cos(a)*r*1.0),(.9,.9,.9),r=.004,ry=a)
    L(q,hub,[(0,-w*.24),(r*.18,-w*.24),(r*.22,-w*.16),(r*.50,-w*.10),(r*.57,-w*.38),(r*.60,-w*.38),(r*.60,w*.38),(r*.57,w*.38),(r*.50,w*.10),(r*.22,w*.16),(r*.18,w*.24),(0,w*.24)],C=C,n=28);[cy(q,'steel',r*.03,w*.36,(np.sin(a)*r*.33,-w*.18,np.cos(a)*r*.33),n=6) for a in np.arange(6)*pi/3];m.merge(q,c,rz=pi/2)
def cab8(m,w,h,d,c,C=YEL8,mat='enamel'):   # posts, glass and a roof; c: middle of its floor
    x,y,z=c;[BW(m,mat,.07,h,.07,(x+s*(w/2-.035),y+h/2,z+t*(d/2-.035)),C,r=.012) for s in(-1,1) for t in(-1,1)];BW(m,mat,w+.10,.09,d+.16,(x,y+h+.03,z),C,r=.03);BW(m,mat,w,h*.36,d,(x,y+h*.18,z),C,r=.02)
    [BW(m,'clear',w-.12,h*.60,.012,(x,y+h*.67,z+t*(d/2-.03))) for t in(-1,1)];[BW(m,'clear',.012,h*.60,d-.12,(x+s*(w/2-.03),y+h*.67,z)) for s in(-1,1)];BW(m,'black',w*.42,.10,w*.42,(x,y+h*.40,z-.05),BK6,r=.03);BW(m,'black',w*.42,h*.34,.09,(x,y+h*.58,z-.05-w*.2),BK6,r=.03);ring(m,'black',.15,.013,(x,y+h*.60,z+d*.26),BK6,n=22,rx=.55,q=6);cy(m,'glow',.055,.09,(x+w*.3,y+h+.07,z-d*.3),(1,.55,.10),n=14)
def lamp8(m,x,y,z,r=.055):q=M();cy(q,'steel',r*1.15,.035,(0,0,0),n=16);cy(q,'glow',r,.006,(0,.034,0),(1,.95,.8),n=16);m.merge(q,(x,y,z),rx=pi/2)
def roll8():
    m=M();q=M();L(q,'steel',[(0,-.92),(.52,-.92),(.56,-.89),(.56,.89),(.52,.92),(0,.92)],n=54);[cy(q,'black',.14,.03,(0,s*.915-.015,0),BK6,n=20) for s in(-1,1)];m.merge(q,(0,.56,1.42),rz=pi/2)
    for s in(-1,1):BW(m,'enamel',.09,.24,1.36,(s*1.01,.60,1.28),YEL8,r=.02);tyre8(m,(s*.72,.62,-1.05),.62,.46)
    BW(m,'enamel',2.10,.26,.16,(0,.64,.60),YEL8,r=.03);BW(m,'enamel',2.10,.20,.10,(0,.72,2.08),YEL8,r=.03);BW(m,'enamel',.62,.40,.60,(0,.86,.34),(.9,.9,.9),r=.04)
    BW(m,'enamel',1.24,.62,1.42,(0,1.16,-1.22),YEL8,r=.10);BW(m,'enamel',1.40,.22,1.70,(0,.84,-.78),YEL8,r=.04);[hx8(m,'black',.95,.022,.012,(0,1.02+.055*i,-1.935),DK8,r=.003) for i in range(8)];[BW(m,'black',.010,.30,.60,(s*.622,1.18,-1.25),DK8,r=.003) for s in(-1,1)];cab8(m,1.16,1.42,1.02,(0,.95,-.10));cy(m,'steel',.035,.50,(-.42,1.45,-1.35),n=14);[lamp8(m,s*.46,2.46,.50) for s in(-1,1)];[lamp8(m,s*.72,.86,2.13,.06) for s in(-1,1)]
    for s in(-1,1):[BW(m,'steel',.24,.025,.30,(s*.80,y,-.12),r=.004) for y in(.52,.80)]
    return m
def trk8():
    m=M();[BW(m,'black',.12,.20,5.2,(s*.42,.72,-.35),DK8,r=.012) for s in(-1,1)]
    for z in(1.72,-1.10,-2.12):
        for s in(-1,1):tyre8(m,(s*(1.0 if z>0 else .94),.50,z),.50,.30 if z>0 else .46,'steel',(.8,.8,.8))
    BW(m,'enamel',2.12,.95,1.02,(0,1.15,2.10),YEL8,r=.09);BW(m,'black',1.30,.50,.05,(0,1.12,2.62),DK8,r=.02);[hx8(m,'steel',1.26,.022,.03,(0,.95+.085*i,2.645),r=.006) for i in range(5)];BW(m,'steel',2.20,.22,.20,(0,.60,2.62),r=.04);[lamp8(m,s*.86,.98,2.60,.085) for s in(-1,1)];cab8(m,2.06,1.62,1.20,(0,.98,1.02));[BW(m,'black',.05,.30,.16,(s*1.20,2.15,1.55),DK8,r=.015) for s in(-1,1)];[T(m,'black',[(s*1.02,2.30,1.45),(s*1.20,2.30,1.55)],.012,n=6) for s in(-1,1)]
    [BW(m,'enamel',.36,.05,1.10,(s*1.02,1.08,1.72),YEL8,r=.02) for s in(-1,1)];BW(m,'steel',.34,.34,.70,(-.84,.66,.30),r=.06);cy(m,'steel',.06,1.75,(1.02,.90,.28),n=16)
    w,d,y0,y1=2.34,3.50,1.02,2.05;BW(m,'enamel',w,.09,d,(0,y0,-1.45),YEL8,r=.015);[BW(m,'enamel',.08,y1-y0,d,(s*(w/2-.04),(y0+y1)/2,-1.45),YEL8,r=.015) for s in(-1,1)];BW(m,'enamel',w,y1-y0+.22,.09,(0,(y0+y1)/2+.11,.28),YEL8,r=.015);BW(m,'enamel',w,y1-y0-.10,.09,(0,(y0+y1)/2-.05,-3.18),YEL8,r=.015);BW(m,'enamel',w,.07,1.05,(0,y1+.24,.62),YEL8,r=.02)
    [hx8(m,'enamel',.10,y1-y0-.1,.10,(s*(w/2+.03),(y0+y1)/2,-1.45+z),YEL8,r=.012) for s in(-1,1) for z in(-1.4,-.7,0,.7,1.4)];g=rnd(3);u,v,F=grid(18,18);X=(u-.5)*(w-.18);Z=(v-.5)*(d-.2);Y=y1-.20+.34*np.cos(np.clip(np.hypot(X/1.3,Z/1.9),0,1)*pi/2)+.05*g.rand(len(X));P=np.stack([X,Y,Z-1.45],1);m.add('matte',P,F[:,::-1],P[:,[0,2]],np.array([.23,.17,.12])*(.7+.6*g.rand(len(X)))[:,None],smooth(P,F[:,::-1]))
    [BW(m,'black',.46,.40,.02,(s*.94,.42,-2.72),DK8,r=.005) for s in(-1,1)];[S(m,'glow',.05,(s*.92,.86,-3.20),(1,.12,.06),n=8,sy=.8) for s in(-1,1)];return m
def dig8():
    m=M()
    for s in(-1,1):   # tracks
        ht=.68;ln=2.55;pr=[(z,y) for z,y in [(ln/2*np.cos(a)+np.sign(np.cos(a))*.0,0) for a in ()]];r=ht/2;a0=np.linspace(-pi/2,pi/2,9);O_=[(ln/2-r+r*np.cos(a),r+r*np.sin(a)) for a in a0]+[(-(ln/2-r)-r*np.cos(a),r-r*np.sin(a)) for a in a0];n=len(O_);P=np.array([(s*.95+dx,y,z) for dx in(-.24,.24) for z,y in O_]);F=[]
        for i in range(n):j=(i+1)%n;F+=[[i,j,j+n],[i,j+n,i+n]]
        for i in range(1,n-1):F+=[[0,i+1,i],[n,n+i,n+i+1]]
        F=np.array(F);X=P[F];c=P.mean(0);v=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]);F=np.where((((X.mean(1)-c)*v).sum(1)<0)[:,None],F[:,::-1],F);m.add('tyre',P,F,P[:,[0,2]],(.9,.9,.9),flat(P,F))
        for i in range(-5,6):
            for y in(.0,ht):hx8(m,'steel',.52,.035,.12,(s*.95,y+(.012 if y==0 else 0),i*.19),(.45,.44,.42),r=.006)
        for z in(-.90,.90):q=M();cy(q,'enamel',.23,.52,(0,-.26,0),(.25,.25,.26),n=22);m.merge(q,(s*.95,ht/2,z),rz=pi/2)
        for z in(-.5,-.17,.17,.5):q=M();cy(q,'steel',.11,.51,(0,-.255,0),(.5,.5,.5),n=14);m.merge(q,(s*.95,.16,z),rz=pi/2)
    BW(m,'black',1.5,.22,1.1,(0,.52,0),DK8,r=.03);cy(m,'black',.50,.22,(0,.62,0),DK8,n=30);BW(m,'enamel',2.02,.24,2.25,(0,.95,-.25),YEL8,r=.05);BW(m,'enamel',1.94,.62,1.05,(0,1.34,-.95),YEL8,r=.12);[hx8(m,'black',.012,.022,.62,(s*.972,1.22+.055*i,-.95),DK8,r=.003) for s in(-1,1) for i in range(6)];cy(m,'steel',.04,.34,(.55,1.62,-.90),n=12);cab8(m,.84,1.42,1.12,(-.55,1.06,.28))
    bm=[(.28,1.35,.55),(.28,2.35,1.35),(.28,2.75,2.05),(.28,2.45,2.95)];limb(m,'enamel',bm,[.17,.19,.17,.13],n=4,cap=1,C=YEL8);st=[(.28,2.72,2.62),(.28,2.42,2.98),(.28,1.05,3.30)];limb(m,'enamel',st,[.12,.15,.10],n=4,cap=1,C=YEL8)
    T(m,'steel',[(.28,1.25,1.05),(.28,2.22,1.55)],.045,n=12);T(m,'black',[(.28,1.25,1.05),(.28,1.78,1.32)],.07,n=12,C=BK6);T(m,'steel',[(.28,2.95,1.95),(.28,2.78,2.65)],.04,n=12);T(m,'black',[(.28,2.95,1.9),(.28,2.88,2.28)],.06,n=12,C=BK6);T(m,'steel',[(.28,2.35,3.10),(.28,1.28,3.52)],.035,n=10);T(m,'steel',[(.28,1.28,3.52),(.28,.98,3.30)],.035,n=10)
    q=M();a=np.linspace(-.3,pi*.95,11);pr=np.array([(.40*np.cos(t)*.9,.38*np.sin(t)) for t in a]);w=.72;P=np.array([(x,y,z) for x in(-w/2,w/2) for z,y in pr]);n=len(pr);F=[];[F.extend([[i,i+1,i+1+n],[i,i+1+n,i+n]]) for i in range(n-1)];F=np.array(F);P2=np.r_[P,P*[1,.94,.94]];F2=np.r_[F,F[:,::-1]+len(P)];q.add('steel',P2,F2,P2[:,[0,1]],(.55,.52,.48),flat(P2,F2))
    for s in(-1,1):Q=np.array([(s*w/2,y,z) for z,y in pr]);F=np.array([[0,i,i+1] for i in range(1,n-1)]);q.add('steel',np.r_[Q,Q],np.r_[F,F[:,::-1]+n],np.r_[Q,Q][:,[1,2]],(.55,.52,.48),flat(np.r_[Q,Q],np.r_[F,F[:,::-1]+n]))
    [hx8(q,'steel',.07,.05,.16,(x,pr[0][1]-.03,pr[0][0]+.04),(.7,.69,.66),r=.01) for x in np.linspace(-w/2+.05,w/2-.05,5)];m.merge(q,(.28,.80,3.20),rx=.9);[lamp8(m,x,2.62,.90) for x in(-.85,-.25)];return m
def crn8(h=17.5,j=12.5):   # a tower crane: lattice mast, jib with a trolley and hook, counterweight
    m=M();s=.42;BW(m,'concr',3.0,.42,3.0,(0,.21,0),(1,1,1),r=.03)
    def lat(p,q,u,v,n,r=.036,rr=.020):   # four chords from p to q with zigzag webs; u,v: half sizes as vectors
        p,q,u,v=map(lambda a:np.array(a,float),(p,q,u,v));K=[u+v,u-v,-u-v,-u+v];[T(m,'enamel',[p+k,q+k],r,n=6,C=YEL8) for k in K]
        for i in range(n):
            a,b=p+(q-p)*i/n,p+(q-p)*(i+1)/n
            for z in range(4):k0,k1=K[z],K[(z+1)%4];T(m,'enamel',[a+(k0 if i%2 else k1),b+(k1 if i%2 else k0)],rr,n=4,C=YEL8);i%3==0 and T(m,'enamel',[a+k0,a+k1],rr,n=4,C=YEL8)
    lat((0,.4,0),(0,h,0),(s,0,0),(0,0,s),18);cy(m,'steel',.62,.34,(0,h,0),(.5,.5,.5),n=26);lat((0,h+.34,0),(0,h+3.1,0),(s*.8,0,0),(0,0,s*.8),3)
    lat((0,h+.75,s),(0,h+.75,j),(s*.7,0,0),(0,.30,0),14,.030,.017);lat((0,h+.75,-s),(0,h+.75,-4.6),(s*.7,0,0),(0,.24,0),5,.030,.017);[BW(m,'concr',1.0,1.35,.42,(0,h+.35,-4.35+i*.46),(1,1,1),r=.02) for i in range(3)];[T(m,'steel',[(0,h+3.1,0),(0,h+1.05,z)],.018,n=5) for z in(j*.45,j*.85,-4.4)];cab8(m,.95,1.25,1.05,(.95,h-.35,.30))
    z=j*.62;BW(m,'steel',.62,.10,.62,(0,h+.38,z),(.4,.4,.4),r=.01);[T(m,'black',[(x,h+.36,z),(x*.4,7.2,z)],.010,n=4,C=BK6) for x in(-.16,.16)];BW(m,'enamel',.24,.34,.18,(0,7.08,z),YEL8,r=.03);T(m,'steel',[(0,6.92,z),(0,6.78,z),(.10,6.68,z),(.08,6.55,z),(-.04,6.55,z),(-.09,6.63,z)],.024,n=8,k=4);S(m,'glow',.09,(0,h+3.2,0),(1,.15,.08),n=10);return m
def mix8():   # a small cement mixer on two wheels
    m=M();[T(m,'enamel',[(s*.34,.05,.48),(s*.34,.62,.10),(s*.34,.62,-.12),(s*.34,.20,-.50)],.022,n=8,C=(.30,.32,.35),k=3) for s in(-1,1)];[T(m,'enamel',[(-.34,y,z),(.34,y,z)],.02,n=8,C=(.30,.32,.35)) for y,z in((.08,.46),(.62,0))];[tyre8(m,(s*.40,.18,-.48),.18,.09,'steel') for s in(-1,1)];q=M();L(q,'enamel',[(0,-.36),(.17,-.35),(.31,-.16),(.33,.0),(.31,.10),(.20,.38),(.20,.41),(.185,.41),(.185,.37),(.28,.08),(0,.02)],C=YEL8,n=36);ring(q,'steel',.335,.012,(0,0,0),n=40);m.merge(q,(0,.88,.04),rx=.62);BW(m,'enamel',.20,.30,.30,(.47,.72,-.02),YEL8,r=.03);ring(m,'black',.17,.012,(-.44,.80,.0),BK6,n=26,rx=0) if 0 else None;return m
def cone8():
    m=M();BW(m,'rubber',.36,.03,.36,(0,.015,0),(.06,.06,.065),r=.01);L(m,'plas',[(.135,.03),(.128,.05),(.034,.66),(.030,.70),(.022,.70),(.022,.66),(.10,.06)],C=(.92,.24,.05),n=30);[L(m,'plas',[(.135-.158*(y-.03)+.0025,y),(.135-.158*(y+h-.03)+.0025,y+h)],C=(.95,.95,.94),n=30) for y,h in((.26,.10),(.45,.07))];return m
def cones8():
    m=M()
    for i in range(5):q=M();q.merge(cone8(),(0,.085*i,0),ry=i*.3);m.merge(q)
    return m
def barr8():
    m=M();w=1.25
    for z,a in((.22,-.24),(-.22,.24)):
        for s in(-1,1):q=M();BW(q,'steel',.035,1.06,.035,(s*(w/2-.09),.53,0),r=.004);m.merge(q,(0,0,z),rx=a)
        for y in(.82,.50):
            n=8
            for i in range(n):x0=-w/2+w*i/n;x1=x0+w/n;zz=z*(1-y/1.05)*1.0;P=np.array([(x0+.09,y+.10,0),(x1+.09,y+.10,0),(x1-.09,y-.10,0),(x0-.09,y-.10,0)]);P[:,0]=np.clip(P[:,0],-w/2,w/2);C=((.93,.30,.06),(.95,.95,.94))[i%2];d=.012*np.sign(z);Q=np.r_[P+[0,0,zz+d],P+[0,0,zz-d]];F=np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7]]);m.add('plas',np.r_[Q],F if z>0 else F[:,::-1],Q[:,:2],C,flat(Q,F if z>0 else F[:,::-1]))
    [cy(m,'glow',.055,.05,(s*(w/2-.09),1.03,0),(1,.55,.08),n=16) for s in(-1,1)];return m
def scaf8():
    m=M();w,d,h=2.4,.95,4.1
    for x in(-w/2,w/2):
        for z in(-d/2,d/2):cy(m,'steel',.024,h,(x,.02,z),n=10);BW(m,'steel',.14,.02,.14,(x,.01,z),r=.003)
        for y in(.35,1.95,3.0,3.5,4.0):T(m,'steel',[(x,y,-d/2),(x,y,d/2)],.02,n=8)
    for z in(-d/2,d/2):
        for y in((1.95,3.0,3.5,4.0) if z>0 else (1.95,3.95)):T(m,'steel',[(-w/2,y,z),(w/2,y,z)],.02,n=8)
        T(m,'steel',[(-w/2,.2,z),(w/2,1.9,z)],.016,n=6);T(m,'steel',[(w/2,.2,z),(-w/2,1.9,z)],.016,n=6)
    g=rnd(2);[BW(m,'pine',w+.12,.036,.215,(g.uniform(-.02,.02),1.99,-d/2+.12+i*.232),(.95-.1*g.rand(),)*3,r=.004,uvrot=True) for i in range(4)];[T(m,'steel',[(s*.18+w/2-.32,.0,d/2+.42),(s*.18+w/2-.32,2.7,d/2+.02)],.018,n=8) for s in(-1,1)];[T(m,'steel',[(w/2-.50,.28+.28*i,d/2+.42-.4*(.28+.28*i)/2.7),(w/2-.14,.28+.28*i,d/2+.42-.4*(.28+.28*i)/2.7)],.013,n=6) for i in range(8)];return m
def lumb8():
    m=M();g=rnd(6);[hx8(m,'pine',.10,.09,.9,(x,.045,0),(.7,.66,.6),r=.004) for x in(-1.1,0,1.1)]
    for j in range(5):
        for i in range(7-(j==4)*3):hx8(m,'pine',3.0+g.uniform(-.06,.06),.055,.115,(g.uniform(-.04,.04),.12+.058*j,-.39+.128*i+(j==4)*.2),(1-.18*g.rand(),)*3,r=.004)
    [hx8(m,'black',.02,.30,.92,(x,.235,-.005),DK8,r=.002) for x in(-.7,.7)];return m
def loo8():   # a site toilet
    m=M();w,h,d=1.10,2.18,1.14;BW(m,'plas',w+.06,.12,d+.06,(0,.06,0),(.35,.36,.38),r=.02);[BW(m,'enamel',.06,h-.14,.06,(s*(w/2-.03),.12+(h-.14)/2,t*(d/2-.03)),YEL8,r=.012) for s in(-1,1) for t in(-1,1)];BW(m,'enamel',w-.02,h-.16,.04,(0,.12+(h-.16)/2,-d/2+.03),YEL8,r=.01);[BW(m,'enamel',.04,h-.16,d-.02,(s*(w/2-.03),.12+(h-.16)/2,0),YEL8,r=.01) for s in(-1,1)];BW(m,'enamel',w-.18,h-.32,.045,(0,.18+(h-.32)/2,d/2-.02),(.93,.93,.93),r=.014);[hx8(m,'enamel',.05,h-.62,.02,(x,.30+(h-.62)/2,d/2+.006),(.84,.84,.84),r=.006) for x in(-.28,-.09,.10,.29)];BW(m,'steel',.05,.16,.05,(.36,1.12,d/2+.02),r=.01);cy(m,'glow',.022,.006,(.36,1.28,d/2+.006),(.2,.75,.3),n=12,rx=pi/2);q=M();u,v,F=grid(10,10);X=(u-.5)*(w+.10);Z=(v-.5)*(d+.10);Y=.16*np.cos((u-.5)*pi)*np.cos((v-.5)*pi)**.6;P=np.stack([X,Y,Z],1);m.merge(M().add('plas',P,F[:,::-1],P[:,[0,2]],(.95,.95,.94),smooth(P,F[:,::-1])),(0,h,0));BW(m,'plas',w+.10,.05,d+.10,(0,h-.01,0),(.95,.95,.94),r=.015);cy(m,'plas',.05,.35,(-.38,h+.02,-.40),(.35,.36,.38),n=14);[BW(m,'black',.004,.16,.50,(s*(w/2-.008),1.95,0),DK8,r=.001) for s in(-1,1)];return m
_b='building construction site builder '
add7('Outdoors',[('rd_roll','Road roller',_b+'steamroller asphalt vehicle machine',roll8,MACH8),('rd_truck','Dump truck',_b+'tipper lorry vehicle dirt',trk8,MACH8),('rd_dig','Digger',_b+'excavator vehicle machine tracks bucket',dig8,MACH8),('rd_crane','Tower crane',_b+'tall machine lift',crn8,MACH8),('rd_mix','Cement mixer',_b+'concrete drum',mix8,PNT8),('rd_cone','Traffic cone',_b+'road safety',cone8,None),('rd_cones','Stack of traffic cones',_b+'road safety',cones8,None),('rd_barr','Road barrier',_b+'safety sign stripes lights',barr8,None),('rd_scaf','Scaffolding',_b+'platform ladder painter',scaf8,None),('rd_lumb','Stack of lumber',_b+'wood planks boards timber',lumb8,None),('rd_loo','Site toilet',_b+'portable bathroom outhouse',loo8,['#2f5f9e','#2f7d5b','#d8672a','#8c5fa8','#5d6166'])])
KM48=dict(rd_roll='enamel',rd_truck='enamel',rd_dig='enamel',rd_crane='enamel',rd_mix='enamel',rd_loo='enamel')
KIT2+=[k for k in KIT7 if k[0][:3]=='rd_'];LAMP.update(rd_barr=(1.05,.35))
