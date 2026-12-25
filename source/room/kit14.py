"""Mediterranean and modern beach furniture, continued from kit13.py; closes the list"""
SHD=['#6b3f26','#2f2a27','#7d2f2a','#a9764a','#4a5a3a']
def frch(arm=False):   # friar chair: square posts, a sling of leather held by brass nails
    m=M();C=SPAN;w=.50 if not arm else .62;D=.44;[pst(m,s*(w/2-.025),D/2-.03,.47 if not arm else .68,.05,C) for s in(-1,1)];[beam(m,'oak',(s*(w/2-.025),0,-D/2+.02),(s*(w/2-.025),1.08,-D/2-.03),.05,.05,C) for s in(-1,1)];[L(m,'brass',[(0,0),(.016,0),(.024,.02),(.01,.045),(0,.055)],(s*(w/2-.025),1.08,-D/2-.03),n=12,sm=3) for s in(-1,1)]
    a=np.linspace(0,1,13);p=[(q,.10-.055*np.sin(q*pi)*0-.03*np.sin(q*5*pi)**2) for q in a];BW(m,'oak',w-.06,.11,.025,(0,.20,D/2-.03),C,r=.004);[scroll(m,'oak',(s*.10,.205,D/2-.012),.045,.006,tuple(np.array(C)*1.35),s=s) for s in(-1,1)];[BW(m,'oak',.025,.04,D-.06,(s*(w/2-.025),.12,0),C) for s in(-1,1)];BW(m,'oak',w-.06,.04,.025,(0,.30,-D/2+.02),C)
    cush(m,w-.02,.035,D+.02,(0,.475,0),'leather',puff=.004);cush(m,w-.02,.42,.026,(0,.84,-D/2+.012),'leather',puff=.004,rx=-.045);nails(m,[(x,.472,D/2+.015) for x in np.linspace(-w/2+.03,w/2-.03,13)]);nails(m,[(s*(w/2-.022),y,-D/2+.030-.045*(y-.84)) for s in(-1,1) for y in np.linspace(.66,1.02,9)])
    if arm:[(BW(m,'oak',.075,.03,D+.10,(s*(w/2-.02),.695,.01),C,r=.010),scroll(m,'oak',(s*(w/2-.02),.672,D/2+.05),.03,.014,C,ax='zy')) for s in(-1,1)]
    return m
def savon():   # folding X chair made of curved ribs
    m=M();C=SPAN
    for i in range(6):
        z=-.20+.08*i
        for s in(-1,1):T(m,'oak',[(s*.30,.0,z),(s*.22,.10,z),(s*.03,.27,z),(-s*.20,.40,z),(-s*.29,.55,z),(-s*.27,.66,z)],.017,8,C,k=6)
    [BW(m,'oak',.055,.035,.56,(s*.30,.018,0),C,r=.008) for s in(-1,1)];[BW(m,'oak',.065,.035,.54,(s*.275,.67,.01),C,r=.010) for s in(-1,1)];BW(m,'oak',.42,.02,.46,(0,.435,0),C);cush(m,.40,.07,.44,(0,.475,0),'leather');BW(m,'oak',.60,.26,.028,(0,.86,-.24),C,r=.02,rx=-.10);crest(m,'oak',.5,.07,.985,-.25,C,n=7);[BW(m,'oak',.04,.22,.03,(s*.27,.75,-.235),C) for s in(-1,1)];S(m,'oak',.07,(0,.86,-.222),tuple(np.array(C)*1.3),sx=1.4,n=16);return m
def medsofa(w=2.15):   # deep linen sofa on a carved wood base
    m=M();D=.98;C=SPAN;BW(m,'oak',w,.10,D-.04,(0,.17,0),C,r=.012,uvrot=True);[L(m,'oak',[(0,0),(.035,0),(.055,.04),(.05,.09),(.03,.12),(0,.12)],(sx*(w/2-.10),0,sz*(D/2-.12)),C,18,sm=3) for sx in(-1,1) for sz in(-1,1)]
    BW(m,'linen',w-.02,.20,D-.06,(0,.31,0),r=.03,seg=.12);BW(m,'linen',w-.02,.62,.20,(0,.56,-D/2+.13),r=.08,seg=.08,puff=.015,rs=4,rx=-.06)
    for s in(-1,1):T(m,'linen',[(s*(w/2-.10),.60,-D/2+.10),(s*(w/2-.10),.62,.10),(s*(w/2-.10),.60,D/2-.08)],.115,18,k=4);BW(m,'linen',.20,.34,D-.10,(s*(w/2-.11),.40,.0),r=.05,seg=.1,puff=.006);[S(m,'linen',.115,(s*(w/2-.10),.60,q),sx=1,n=18) for q in(D/2-.08,)]
    n=2;k=(w-.46)/n
    for i in range(n):x=(i-.5)*k;cush(m,k-.01,.17,.70,(x,.47,.08),puff=.03);cush(m,k-.03,.46,.19,(x,.74,-.22),rx=-.18,puff=.04)
    return m
def banco():   # carved bench for a hall
    m=M();C=SPAN;w=1.45;BW(m,'oak',w,.045,.42,(0,.45,0),C,r=.006,uvrot=True)
    for s in(-1,1):
        for z in(-.16,.16):pst(m,s*(w/2-.06),z,.43,.06,C)
        BW(m,'oak',.04,.05,.32,(s*(w/2-.06),.12,0),C);beam(m,'oak',(s*(w/2-.05),.45,-.18),(s*(w/2-.05),1.02,-.25),.055,.05,C);T(m,'oak',[(s*(w/2-.03),.76,-.21),(s*(w/2-.02),.74,0),(s*(w/2-.03),.66,.14),(s*(w/2-.05),.47,.17)],.022,8,C,k=6)
    BW(m,'oak',w-.14,.09,.03,(0,.36,.17),C);b=M();n=9
    x=np.linspace(-w/2+.06,w/2-.06,41);y=.50+.10*np.cos(x/(w/2)*pi)+.02*np.cos(x/(w/2)*3*pi);T(b,'oak',np.stack([x,y,0*x],1)[::2],.028,8,C);BW(b,'oak',w-.12,.05,.03,(0,.12,0),C);[turn(b,'oak',q,0,.14,.50+.10*np.cos(q/(w/2)*pi),.022,C,n=12) for q in np.linspace(-w/2+.14,w/2-.14,n)];m.merge(b,(0,.47,-.19),rx=-.12);return m
def refec():   # refectory table, splayed lyre ends, iron brace
    m=M();C=SPAN;w,D=2.2,.95;BW(m,'oak',w,.055,D,(0,.735,0),C,r=.008,uvrot=True);[BW(m,'oak',.06,.02,D-.10,(s*(w/2-.02),.70,0),C) for s in(-1,1)]
    for s in(-1,1):
        x=s*(w/2-.36);[BW(m,'oak',.09,.06,D*q,(x,y,0),C,r=.008) for y,q in((.03,.78),(.68,.80))]
        for q in(-1,1):T(m,'oak',[(x,.06,q*.27),(x,.16,q*.30),(x,.28,q*.17),(x,.40,q*.12),(x,.52,q*.24),(x,.62,q*.28),(x,.67,q*.26)],.034,10,C,k=6)
        BW(m,'oak',.05,.12,.24,(x,.36,0),C,r=.01)
        T(m,'black',[(x,.12,0),(x-s*.22,.22,0),(x-s*.42,.42,0),(x-s*.55,.66,0),(x-s*.60,.70,0)],.011,8,IRN,k=6);scroll(m,'black',(x-s*.30,.44,0),.07,.007,IRN,s=s)
    T(m,'black',[(-.42,.42,0),(0,.36,0),(.42,.42,0)],.010,8,IRN,k=8);return m
def medch():   # small drop-front trunk table? a carved coffer on feet
    m=M();C=SPAN;w,D=1.15,.48;X(m,'oak',w,.40,D,(0,.31,0),C);BW(m,'oak',w+.04,.06,D+.03,(0,.09,0),C,r=.01);u,v,F=grid(6,16);a=(v-.5)*pi*.86;P=np.stack([(u-.5)*(w+.03),.50+.13*(np.cos(a)-np.cos(.43*pi)),(D/2+.012)*np.sin(a)/np.sin(.43*pi)],1);N=np.stack([0*a,np.cos(a),np.sin(a)],1);F=F if np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])@N[F[0,0]]>0 else F[:,::-1];m.add('oak',P,F,P[:,[0,2]],C,N)
    for s in(-1,1):arch=[(s*(w+.03)/2,.50+.13*(np.cos(t)-np.cos(.43*pi)),(D/2+.012)*np.sin(t)/np.sin(.43*pi)) for t in np.linspace(-.43*pi,.43*pi,14)];A=np.array([(s*(w+.03)/2,.50,0)]+arch);m.add('oak',A,np.array([[0,i,i+1] if s>0 else [0,i+1,i] for i in range(1,14)])[:, ::-1] if 1 else 0,A[:,[2,1]],C,np.tile([s*1.,0,0],(len(A),1)))
    for x in(-.40,0,.40):[B(m,'black',.045,.42,.006,(x,.31,D/2+.004),IRN,r=.002)];nails(m,[(x,y,D/2+.008) for y in(.16,.28,.40)],(.3,.28,.26),.007);T(m,'black',[(x,.50+.13*(np.cos(t)-np.cos(.43*pi))+.004,(D/2+.014)*np.sin(t)/np.sin(.43*pi)) for t in np.linspace(-.43*pi,.43*pi,14)],.010,6,IRN)
    B(m,'black',.11,.13,.012,(0,.47,D/2+.012),IRN,r=.004);ring(m,'black',.03,.006,(0,.40,D/2+.022),IRN,n=18,rx=pi/2);[ring(m,'black',.05,.007,(s*(w/2+.012),.34,0),IRN,n=18) for s in(-1,1)];return m
def medsb():   # sideboard with raised square panels
    m=M();C=SPAN;w,D,h=1.75,.52,.96;X(m,'oak',w,h-.16,D,(0,.10+(h-.16)/2,0),C);BW(m,'oak',w+.08,.05,D+.06,(0,h-.02,0),C,r=.014,uvrot=True);BW(m,'oak',w+.05,.07,D+.04,(0,.10,0),C,r=.012);[L(m,'oak',[(0,0),(.03,0),(.05,.03),(.03,.065),(0,.065)],(a*(w/2-.07),0,b*(D/2-.07)),C,16,sm=3) for a in(-1,1) for b in(-1,1)];f=D/2;C2=tuple(np.array(C)*1.25)
    for i in range(4):
        x=(i-1.5)*(w-.10)/4;k=(w-.10)/4-.02;BW(m,'oak',k,.14,.018,(x,.82,f+.006),C,r=.004);S(m,'black',.015,(x,.82,f+.028),IRN,n=10);BW(m,'oak',k,.56,.02,(x,.44,f+.006),C,r=.004)
        for a in(-1,1):
            for b in range(3):Z=x+a*k*.225;Y=.255+b*.185;BW(m,'oak',k*.40,.155,.014,(Z,Y,f+.018),C2,r=.006,rs=1);BW(m,'oak',k*.22,.08,.014,(Z,Y,f+.027),C2,r=.006,rs=1)
        ring(m,'black',.022,.0045,(x+(k/2-.03)*(1 if i%2==0 else -1),.52,f+.028),IRN,n=16,rx=pi/2)
    return m
def medbk():   # arched bookcase like a niche
    m=M();C=SPAN;w,D,h=1.05,.36,2.15;t=.05;r=w/2-t;y0=h-t-r*.62;n=20
    for s in(-1,1):BW(m,'oak',t,h-.02,D,(s*(w/2-t/2),h/2,0),C,r=.004)
    BW(m,'oak',w,h,.014,(0,h/2,-D/2+.008),tuple(np.array(C)*.75));a=np.linspace(0,pi,n);z=D/2-.012
    for i in range(n-1):   # spandrel over the arch
        x0,x1=r*np.cos(a[i]),r*np.cos(a[i+1]);u,v=y0+r*.62*np.sin(a[i]),y0+r*.62*np.sin(a[i+1]);P=np.array([(x1,v,z),(x0,u,z),(x0,h,z),(x1,h,z),(x1,v,z-D+.03),(x0,u,z-D+.03)]);Q=np.concatenate([P[:4],P[[1,0,4,5]]]);nn=np.array([-np.cos((a[i]+a[i+1])/2)*.7,-np.sin((a[i]+a[i+1])/2),0]);nn/=np.linalg.norm(nn);m.add('oak',Q,np.array([[0,1,2],[0,2,3],[4,5,6],[4,6,7]]),Q[:,:2],C,np.array([[0,0,1.]]*4+[nn]*4))
    BW(m,'oak',w+.08,.06,D+.05,(0,h+.02,0),C,r=.014);BW(m,'oak',w+.05,.10,D+.03,(0,.05,0),C,r=.01);[BW(m,'oak',w-2*t,.03,D-.03,(0,y,0),C,r=.003,uvrot=True) for y in(.11,.52,.90,1.26,1.60)];T(m,'oak',[(r*np.cos(q),y0+r*.62*np.sin(q),z+.004) for q in a],.013,8,tuple(np.array(C)*1.3));return m
def medbed(w=1.62,l=2.05):   # iron scrolls between wooden posts
    m=M();C=SPAN
    for z,h in((-l/2-.03,1.30),(l/2+.03,.78)):
        [(turn(m,'oak',s*(w/2+.06),z,0,h,.045,C,n=16),S(m,'oak',.045,(s*(w/2+.06),h+.02,z),C,n=14)) for s in(-1,1)];b=.42 if z<0 else .32;x=np.linspace(-w/2-.02,w/2+.02,21);yy=h-.18+.20*np.cos(x/(w/2+.02)*pi/2)**1.2*(1 if z<0 else .45);T(m,'black',np.stack([x,yy,0*x+z],1),.014,8,IRN);bar7(m,'black',(-w/2-.02,b,z),(w/2+.02,b,z),.013,IRN)
        for q in np.linspace(-w/2+.12,w/2-.12,9):bar7(m,'black',(q,b,z),(q,np.interp(q,x,yy),z),.008,IRN);S(m,'black',.016,(q,b+(np.interp(q,x,yy)-b)*.5,z),IRN,n=8)
        H=(h-.18-b)*.24;[scroll(m,'black',(s*w*k,b+(h-.18-b)*.72,z+.012),H,.007,IRN,s=s) for s in(-1,1) for k in(.10,.30)];[scroll(m,'black',(s*w*k,b+(h-.18-b)*.28,z+.012),H,.007,IRN,s=-s,a0=pi) for s in(-1,1) for k in(.10,.30)]
    [BW(m,'oak',.035,.15,l,(s*(w/2+.03),.32,0),C,r=.006) for s in(-1,1)];b=K.bed(w-.02,l-.05);q=M()
    for mat,v in b.p.items():
        for P in v:
            if mat not in('oak','walnut') and P[0][:,1].min()>.2 and not(P[0][:,1].max()>.6 and np.ptp(P[0][:,2])<.22 and np.ptp(P[0][:,1])>.3):q.p.setdefault(mat,[]).append(P)
    return m.merge(q,(0,.02,0))
def mednt():
    m=M();C=SPAN;X(m,'oak',.46,.30,.38,(0,.50,0),C);BW(m,'oak',.52,.035,.44,(0,.665,0),C,r=.01);[turn(m,'oak',s*.19,q*.15,0,.36,.028,C,n=12) for s in(-1,1) for q in(-1,1)];BW(m,'oak',.42,.03,.34,(0,.13,0),C,r=.006);BW(m,'oak',.40,.24,.016,(0,.50,.195),C,r=.004);[BW(m,'oak',.15,.16,.014,(s*.095,.50,.207),tuple(np.array(C)*1.25),r=.006,rs=1) for s in(-1,1)];ring(m,'black',.02,.004,(0,.50,.222),IRN,n=16,rx=pi/2);return m
def cand(l,m,x,y,z,mat='black',C=IRN):cy(m,mat,.032,.008,(x,y,z),C,n=18);cy(m,'card',.013,.09,(x,y+.008,z),(1.1,1.05,.92),n=12);S(m,'glow',.0115,(x,y+.118,z),sy=1.9,n=9)
def ironch(R=.44,n=8,two=False):   # ring of candles hung on chain
    m=M();cy(m,'black',.07,.018,(0,-.018,0),IRN)
    for i in range(12):ring(m,'black',.017,.0035,(0,-.04-.027*i,0),IRN,n=12,rx=pi/2 if i%2 else 0)
    ys=[(-.92,R,n)]+([(-.62,R*.55,n//2)] if two else [])
    for y,r,k in ys:
        ring(m,'black',r,.013,(0,y,0),IRN,n=48);ring(m,'black',r,.007,(0,y-.05,0),IRN,n=48)
        for i in range(k):a=i*2*pi/k;x,z=r*np.cos(a),r*np.sin(a);bar7(m,'black',(x,y-.05,z),(x,y+.03,z),.006,IRN);cand(0,m,x,y+.03,z);o=M();scroll(o,'black',(0,-.10,0),.045,.005,IRN);m.merge(o,(x*.99,y,z*.99),ry=-a+pi/2)
    for i in range(4):a=i*pi/2+.4;T(m,'black',[(0,-.36,0),(.5*R*np.cos(a),-.55,.5*R*np.sin(a)),(R*np.cos(a),-.92,R*np.sin(a))],.007,7,IRN,k=6)
    return m
def ironsc():m=M();B(m,'black',.09,.26,.012,(0,0,.006),IRN,r=.005);T(m,'black',[(0,-.06,.01),(0,-.13,.07),(0,-.08,.14),(0,-.03,.14)],.008,8,IRN,k=6);scroll(m,'black',(0,.02,.055),.05,.006,IRN,ax='zy');cand(0,m,0,-.03,.14);return m
def ironln(w=.24,h=.40,y=-.72):   # hexagonal iron lantern
    m=M();cy(m,'black',.055,.016,(0,-.016,0),IRN);[ring(m,'black',.015,.003,(0,-.035-.025*i,0),IRN,n=12,rx=pi/2 if i%2 else 0) for i in range(12)];n=6;a=np.arange(7)*2*pi/n;f=lambda r,i,yy:(r*np.cos(a[i]),yy,r*np.sin(a[i]));t=y+h/2;b=y-h/2
    for i in range(6):
        bar7(m,'black',f(w/2,i,t),f(w*.38,i,b),.007,IRN);[bar7(m,'black',f(r,i,yy),f(r,i+1,yy),.008,IRN) for r,yy in((w/2,t),(w*.38,b))];bar7(m,'black',f(w/2+.015,i,t),f(.02,i,t+.12),.006,IRN);q=[np.array(z) for z in(f(w/2,i,t),f(w/2,i+1,t),f(w*.38,i+1,b),f(w*.38,i,b))];nn=np.cross(q[1]-q[0],q[3]-q[0]);nn/=np.linalg.norm(nn);m.add('shade',np.array(q+q),np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),np.zeros((8,2)),(1.05,.86,.56),np.array([nn]*4+[-nn]*4))
        q=[np.array(z) for z in(f(w/2+.015,i,t),f(w/2+.015,i+1,t),f(.02,i+1,t+.12),f(.02,i,t+.12))];nn=np.cross(q[1]-q[0],q[3]-q[0]);nn/=np.linalg.norm(nn);m.add('black',np.array(q+q),np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),np.zeros((8,2)),IRN,np.array([nn]*4+[-nn]*4))
    cy(m,'black',w*.38,.012,(0,b-.01,0),IRN,n=6);bulb(m,(0,y,0),.035);return m
def ironfl():   # standing candelabra
    m=M();[T(m,'black',[(0,.30,0),(.08*np.cos(a),.22,.08*np.sin(a)),(.15*np.cos(a),.04,.15*np.sin(a)),(.22*np.cos(a),.012,.22*np.sin(a))],.012,8,IRN,k=6) for a in np.arange(3)*2*pi/3];cy(m,'black',.013,1.15,(0,.22,0),IRN);[S(m,'black',.028,(0,y,0),IRN,n=12) for y in(.32,.78,1.18)]
    for i,x in enumerate((-.30,-.16,0,.16,.30)):
        y=(1.32,1.42,1.52,1.42,1.32)[i];T(m,'black',[(0,1.16,0),(x*.55,1.10,0),(x,1.2,0),(x,y,0)] if x else [(0,1.2,0),(0,1.4,0),(0,y,0)],.009,8,IRN,k=6);cand(0,m,x,y,0)
    return m
TILES=[(.10,.24,.46),(.85,.62,.16),(.80,.70,.50),(.16,.42,.36),(.62,.22,.12)]
def tiletab(R=.30,h=.52):   # iron table with a tile mosaic
    m=M();cy(m,'black',R+.012,.022,(0,h-.022,0),IRN,n=56);cy(m,'plas',R-.004,.004,(0,h-.002,0),(.75,.72,.65),n=56)
    def seg(r0,r1,a0,a1,C):
        a=np.linspace(a0,a1,5);p=[(r1*np.cos(t),r1*np.sin(t)) for t in a]+[(r0*np.cos(t),r0*np.sin(t)) for t in a[::-1]];gon(m,'gloss',p,h+.001,h+.005,C)
    k=16
    for r,(r0,r1,off) in enumerate(((.86,.98,0),(.62,.84,.5),(.36,.60,0),(.10,.34,.5))):
        nn=(24,16,8,8)[r]
        for i in range(nn):g=.05/((r0+r1)*nn*.16);seg(R*r0,R*r1,(i+off)*2*pi/nn+.012/r1,(i+1+off)*2*pi/nn-.012/r1,TILES[((0,2),(1,0,2,0),(3,2),(4,1))[r][i%len(((0,2),(1,0,2,0),(3,2),(4,1))[r])]])
    cy(m,'gloss',R*.085,.006,(0,h,0),TILES[1],n=18)
    for i in range(3):a=i*2*pi/3+.4;T(m,'black',[(R*.8*np.cos(a),h-.02,R*.8*np.sin(a)),(R*.35*np.cos(a),h*.62,R*.35*np.sin(a)),(R*.30*np.cos(a),h*.35,R*.30*np.sin(a)),(R*.85*np.cos(a),.02,R*.85*np.sin(a)),(R*.97*np.cos(a),.008,R*.97*np.sin(a))],.009,8,IRN,k=6)
    ring(m,'black',R*.33,.006,(0,h*.48,0),IRN,n=28);return m
def oljar(k=0):   # big terracotta oil jar
    m=M();s=(1,.62)[k];C=(.72,.38,.22);L(m,'matte',[(0,0),(.13,0),(.16,.03),(.25,.24),(.27,.42),(.22,.58),(.13,.67),(.115,.70),(.15,.73),(.15,.75),(.125,.75),(.10,.70),(0,.66)],C=C,n=52,sm=4,k=s);[ring(m,'matte',r*s,.008*s,(0,y*s,0),tuple(np.array(C)*1.12),n=52) for r,y in((.262,.50),(.268,.36))];[T(m,'matte',[(q*.13*s,.68*s,0),(q*.21*s,.70*s,0),(q*.245*s,.62*s,0),(q*.215*s,.56*s,0)],.017*s,10,C,k=6) for q in(-1,1)];return m
def plates3():   # painted plates for a wall
    m=M()
    for j,(x,y,r) in enumerate(((-.20,.12,.14),(.15,.17,.115),(.02,-.14,.15),(.31,-.08,.10),(-.29,-.13,.095))):
        L(m,'gloss',[(0,.006),(r*.55,.006),(r*.68,.016),(r,.024),(r,.019),(r*.6,.0),(0,0)],(x,y,0),(.93,.90,.82),44,rx=pi/2);c,d=TILES[(0,1,3,4,0)[j]],TILES[(1,0,1,0,4)[j]];n=(8,10,12,8,8)[j]
        for i in range(n):a=i*2*pi/n;S(m,'gloss',r*.12,(x+r*.82*np.cos(a),y+r*.82*np.sin(a),.022),c,n=9);S(m,'gloss',r*.075,(x+r*.36*np.cos(a),y+r*.36*np.sin(a),.007),d,sx=1.6,n=8,rz=a)
        S(m,'gloss',r*.15,(x,y,.008),c,n=12);o=M();ring(o,'gloss',r*.60,r*.018,(0,0,0),c,n=40,rx=pi/2);m.merge(o,(x,y,.011))
    return m
# ---------- modern beach: pale oak and teak, cane, woven cord, plaster and linen
def cane(m,w,h,c,rx=0,ry=0,n=None,C=(1.05,.86,.60),mat='rattan',k=.028):   # open woven panel
    o=M();nx,ny=max(3,int(w/k)),max(3,int(h/k));B(o,'card',w,h,.003,(0,0,0),(.92,.80,.60))
    for i in range(nx+1):bar7(o,mat,(-w/2+w*i/nx,-h/2,.003),(-w/2+w*i/nx,h/2,.003),.0028,C,5)
    for i in range(ny+1):bar7(o,mat,(-w/2,-h/2+h*i/ny,.004),(w/2,-h/2+h*i/ny,.004),.0028,C,5)
    return m.merge(o,c,rx=rx,ry=ry)
def teaks(w=2.3,n=3):   # low platform sofa
    m=M();C=TEAK;D=.90;BW(m,'oak',w+.30,.05,D,(0,.215,0),C,r=.008,uvrot=True);[BW(m,'oak',.05,.19,D-.24,(s*(w/2-.18),.095,0),C,r=.006) for s in(-1,1)]
    for i in range(n):x=(i-(n-1)/2)*w/n;cush(m,w/n-.012,.19,D-.12,(x,.33,.05),puff=.028);cush(m,w/n-.03,.40,.17,(x,.58,-.28),rx=-.14,puff=.035)
    BW(m,'oak',w-.05,.38,.03,(0,.44,-D/2+.035),C,r=.006,uvrot=True);return m
def cordch():   # lounge chair with a woven cord sling
    m=M();C=TEAK
    for s in(-1,1):T(m,'oak',[(s*.33,0,.32),(s*.335,.30,.30),(s*.34,.56,.24),(s*.345,.585,.10),(s*.345,.56,-.22),(s*.33,.50,-.36)],.019,10,C,k=7);T(m,'oak',[(s*.32,0,-.42),(s*.325,.26,-.30),(s*.33,.50,-.355),(s*.29,.86,-.50)],.019,10,C,k=6);bar7(m,'oak',(s*.33,.37,.30),(s*.31,.27,-.30),.016,C)
    [bar7(m,'oak',(-.33,y,z),(.33,y,z),.017,C) for y,z in((.37,.30),(.27,-.30),(.86,-.50))];n=34
    for i in range(n):x=-.285+.57*i/(n-1);bar7(m,'rattan',(x,.385,.30),(x,.29,-.29),.0065,(1.1,1.0,.82),6);bar7(m,'rattan',(x,.31,-.315),(x*.93,.855,-.485),.0065,(1.1,1.0,.82),6)
    B(m,'jute',.57,.005,.60,(0,.332,0),(1.1,1.0,.85),rx=-.157);B(m,'jute',.55,.56,.005,(0,.585,-.405),(1.1,1.0,.85),rx=-.30);return m
def wishb():   # dining chair, Y back, curved top rail, cord seat
    m=M();C=TEAK;[T(m,'oak',[(s*.21,0,.20),(s*.205,.25,.195),(s*.20,.45,.185)],.017,10,C,k=4) for s in(-1,1)];[T(m,'oak',[(s*.19,0,-.22),(s*.19,.30,-.20),(s*.21,.52,-.13),(s*.255,.70,.0)],.017,10,C,k=6) for s in(-1,1)];a=np.linspace(-.62*pi,.62*pi,27);T(m,'oak',[(.275*np.sin(t),.715,.03-.265*np.cos(t)) for t in a],.016,10,C)
    T(m,'oak',[(0,.42,-.19),(0,.54,-.215)],.015,8,C) if 0 else BW(m,'oak',.045,.14,.016,(0,.49,-.20),C,rx=-.10);[T(m,'oak',[(s*.012,.54,-.208),(s*.05,.62,-.222),(s*.085,.705,-.224)],.012,8,C,k=5) for s in(-1,1)];[bar7(m,'oak',p,q,.013,C) for p,q in(((-.2,.42,.185),(.2,.42,.185)),((-.19,.42,-.19),(.19,.42,-.19)),((-.2,.42,.185),(-.19,.42,-.19)),((.2,.42,.185),(.19,.42,-.19)),((-.205,.22,.19),(-.19,.22,-.205)),((.205,.22,.19),(.19,.22,-.205)))]
    BW(m,'jute',.41,.028,.39,(0,.432,0),(1.05,.95,.76),r=.012,seg=.1);[bar7(m,'rattan',(-.2+.4*i/22,.447,.19),(-.0+(-.2+.4*i/22)*.1,.449,0),.004,(1.1,1.0,.82),5) for i in range(23)];[bar7(m,'rattan',(-.2+.4*i/22,.447,-.19),((-.2+.4*i/22)*.1,.449,0),.004,(1.1,1.0,.82),5) for i in range(23)];return m
def ovalt():   # oval dining table on two fluted drums
    m=M();C=TEAK;p=oval(1.12,.52,56,p=2.3);gon(m,'oak',p,.715,.75,C);gon(m,'oak',p*.97,.70,.715,tuple(np.array(C)*.85))
    for x in(-.46,.46):cy(m,'oak',.19,.70,(x,0,0),C,n=40);[cy(m,'oak',.021,.69,(x+.19*np.cos(a),.004,.19*np.sin(a)),C,n=8) for a in np.arange(26)*2*pi/26]
    return m
def plcof():   # chunky plaster coffee table
    m=M();L(m,'matte',[(0,0),(.36,0),(.40,.02),(.41,.06),(.40,.24),(.42,.30),(.52,.34),(.535,.365),(.52,.39),(0,.392)],C=(.86,.83,.77),n=64,sm=3);return m
def canesb(w=1.7):
    m=M();C=TEAK;D=.44;h=.72;[BW(m,'oak',w,.03,D,(0,y,0),C,r=.004,uvrot=True) for y in(.19,h-.015)];[BW(m,'oak',.03,h-.18,D,(s*(w/2-.015),.18+(h-.18)/2,0),C,r=.004) for s in(-1,1)];BW(m,'oak',w-.04,h-.22,.01,(0,.45,-D/2+.01),C);[bar7(m,'oak',(sx*(w/2-.14),.18,sz*.14),(sx*(w/2-.10),0,sz*.18),.018,C) for sx in(-1,1) for sz in(-1,1)];X(m,'oak',w-.06,h-.22,.01,(0,.45,D/2-.05),tuple(np.array(C)*.45));k=(w-.07)/4
    for i in range(4):x=(i-1.5)*k;[BW(m,'oak',k-.006,.035,.02,(x,y,D/2-.012),C,r=.003) for y in(.224,h-.05)];[BW(m,'oak',.035,h-.22,.02,(x+s*(k/2-.021),.45,D/2-.012),C,r=.003) for s in(-1,1)];cane(m,k-.07,h-.28,(x,.45,D/2-.014),k=.024);cy(m,'brass',.010,.018,(x+(k/2-.02)*(1 if i%2==0 else -1),.47,D/2-.004),n=14,rx=pi/2)
    return m
def canebd(w=1.62,l=2.05):
    m=M();C=TEAK;BW(m,'oak',w+.30,.07,l+.16,(0,.20,.02),C,r=.010);[BW(m,'oak',.08,.17,.08,(sx*(w/2-.1),.085,sz*(l/2-.15)),C,r=.004) for sx in(-1,1) for sz in(-1,1)];z=-l/2-.045
    [BW(m,'oak',w+.30,.05,.04,(0,y,z),C,r=.008,uvrot=True) for y in(.42,1.02)];k=(w+.30)/3;[BW(m,'oak',.045,.82,.04,(-w/2-.15+.022+i*(w+.256)/3,.61,z),C,r=.008) for i in range(4)];[cane(m,k-.05,.55,((i-1)*(w+.256)/3,.72,z+.006),k=.030) for i in range(3)];b=K.bed(w-.02,l-.05);q=M()
    for mat,v in b.p.items():
        for P in v:
            if mat not in('oak','walnut') and P[0][:,1].min()>.2 and not(P[0][:,1].max()>.6 and np.ptp(P[0][:,2])<.22 and np.ptp(P[0][:,1])>.3):q.p.setdefault(mat,[]).append(P)
    return m.merge(q,(0,-.04,.02))
def cornt():m=M();C=TEAK;BW(m,'oak',.50,.03,.40,(0,.52,0),C,r=.012,uvrot=True);BW(m,'oak',.50,.03,.40,(0,.20,0),C,r=.012,uvrot=True);[BW(m,'oak',.03,.52,.36,(s*.20,.26,0),C,r=.010) for s in(-1,1)];BW(m,'oak',.36,.13,.02,(0,.44,.18),C,r=.004);cy(m,'brass',.010,.016,(0,.44,.19),n=14,rx=pi/2);return m
def bell(R=.34,h=.40,drop=.55):   # big woven bell pendant
    m=M();cy(m,'white',.055,.02,(0,-.02,0));cy(m,'black',.003,drop,(0,-drop,0));n=30;pr=curve([(.05,0),(.14,-.05),(R*.72,-h*.45),(R*.95,-h*.82),(R,-h)],7);
    for i in range(n):a=i*2*pi/n;[T(m,'rattan',[(r*np.cos(a+s*t*.9),y-drop,r*np.sin(a+s*t*.9)) for t,(r,y) in zip(np.linspace(0,1,len(pr)),pr)],.0042,5,(1.05,.84,.58)) for s in(-1,1)]
    [ring(m,'rattan',r,.0065,(0,y-drop,0),(1.0,.78,.52),n=44) for r,y in pr[::6]];ring(m,'rattan',R,.012,(0,-h-drop,0),(.95,.74,.5),n=48);bulb(m,(0,-drop-h*.45,0),.045);cy(m,'brass',.02,.06,(0,-drop-h*.32,0));return m
def plamp():   # plaster gourd lamp
    m=M();L(m,'matte',[(0,0),(.085,0),(.115,.03),(.125,.09),(.10,.16),(.055,.20),(.06,.23),(.085,.27),(.07,.32),(.025,.35),(0,.35)],C=(.88,.85,.79),n=44,sm=4);cy(m,'brass',.010,.10,(0,.34,0));K.shade(m,.17,.20,.24,.42);bulb(m,(0,.50,0),.035);return m
def driftl():   # floor lamp of driftwood
    m=M();g=rnd(3);T(m,'greypl' if 0 else 'matte',[(0,.02,0),(.06,.35,.03),(-.03,.75,-.02),(.05,1.10,.03),(0,1.36,0)],.038,12,(.62,.54,.44),k=9);[T(m,'matte',[(a,y,b),(a+dx,y+.12,b+dz),(a+dx*1.3,y+.22,b+dz*1.2)],.014,8,(.60,.52,.42),k=5) for a,y,b,dx,dz in((.05,.40,.03,.13,.05),(-.02,.80,-.02,-.12,.06),(.04,1.0,.02,.09,-.07))];L(m,'matte',[(0,0),(.17,0),(.17,.03),(.05,.05),(0,.05)],C=(.62,.54,.44),n=36);K.shade(m,.21,.24,.30,1.36);bulb(m,(0,1.48,0),.035);return m
def surfr():   # wall rack with two boards
    m=M();C=TEAK
    for x in(-.62,.62):BW(m,'oak',.07,.62,.022,(x,0,.011),C,r=.004);[(bar7(m,'oak',(x,y,.02),(x,y+.02,.20),.016,C),S(m,'oak',.02,(x,y+.022,.205),C,n=10)) for y in(-.20,.12)]
    for y,(A,E) in zip((-.09,.23),(((.93,.90,.82),(.20,.42,.50)),((.55,.72,.70),(.92,.88,.80)))):
        u,v,F=grid(140,64);X_=(u-.5)*2.1;wv=.245*np.sin(np.clip(u,0,1)**.86*pi)**.62;a=v*2*pi;P=np.stack([X_,y+.0+wv*np.cos(a),.115+.032*np.sin(a)*np.sin(u*pi)**.5+.05*(2*u-1)**4],1);N=smooth(P,F);k=(N[:,2]*np.sin(a)).sum()
        if k<0:F=F[:,::-1];N=-N
        m.add('gloss',P,F,np.stack([u*2,v],1),np.where((np.abs(np.cos(a))<.16)[:,None]|(np.abs(u-.3)<.03)[:,None],np.array(E),np.array(A)),N)
    return m
def dbeach():   # slung canvas deck chair for indoors
    m=M();C=TEAK
    for s in(-1,1):bar7(m,'oak',(s*.29,.02,.48),(s*.29,.92,-.42),.017,C);bar7(m,'oak',(s*.26,.02,-.46),(s*.26,.46,.40),.017,C);bar7(m,'oak',(s*.32,.02,-.62),(s*.32,.60,-.12),.013,C)
    [bar7(m,'oak',(-.30,y,z),(.30,y,z),.016,C) for y,z in((.92,-.42),(.46,.40),(.04,.46),(.04,-.45),(.03,-.61))];q=curve([(0,.90,-.42),(0,.56,-.24),(0,.32,-.02),(0,.32,.18),(0,.455,.40)],6);n=9;t=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))])
    for i in range(n):
        x0,x1=-.25+.5*i/n,-.25+.5*(i+1)/n;P=np.concatenate([np.stack([0*q[:,0]+x,q[:,1],q[:,2]],1) for x in(x0,x1)]);k=len(q);F=np.array([[j,j+1,k+j] for j in range(k-1)]+[[j+1,k+j+1,k+j] for j in range(k-1)]);N=smooth(P,F)
        if N[:,1].mean()<0:F=F[:,::-1];N=-N
        C2=(1,1,1) if i%2 else (.30,.42,.52);U=P[:,[0,2]];m.add('canvas',P,F,U,C2,N).add('canvas',P-N*.004,F[:,::-1],U,C2,-N)
    return m
BWC=['#ffffff','#d9c8ae','#8b8378','#5e4a38']
add12('Mediterranean','Seating',[('medso','Villa linen sofa','couch deep rolled arms carved wood living',medsofa,WHL),('medss','Villa loveseat','sofa couch rolled arms carved wood',O(medsofa,w=1.60),WHL),('frcha','Leather friar chair','dining chair brass nails spanish wood',frch,SHD),('frcar','Leather friar armchair','chair brass nails spanish wood',O(frch,arm=True),SHD),('savon','Savonarola chair','armchair curved ribs italian renaissance folding',savon,SHD),('banco','Carved hall bench','entry bench spanish wood spindles',banco,OILC)])
add12('Mediterranean','Tables',[('refec','Refectory table','dining table long farmhouse iron spanish',refec,OILC),('tilet','Mosaic tile table','side table round tiles iron moroccan spanish',tiletab),('tilec','Mosaic coffee table','coffee table round tiles iron spanish',O(tiletab,R=.52,h=.44)),('mednt','Villa night table','nightstand bedside bedroom carved',mednt,OILC)])
add12('Mediterranean','Storage',[('medsb','Paneled villa sideboard','buffet dining cabinet carved iron',medsb,OILC),('medbk','Arched bookcase','bookshelf niche shelves living office',medbk,OILC),('medch','Iron-bound coffer','chest trunk blanket storage spanish',medch,OILC)])
add12('Mediterranean','Beds',[('medbd','Iron scroll bed','queen bedroom sleep wood posts',medbed,FA)])
add12('Mediterranean','Lamps',[('ironc','Iron candle ring','chandelier light ceiling dining candles',ironch),('ironc2','Two-tier iron candle ring','chandelier light ceiling dining candles hall large',O(ironch,R=.60,n=12,two=True)),('ironl','Iron and amber lantern','light ceiling pendant hexagon hallway',ironln)],'c')
add12('Mediterranean','Lamps',[('irons','Iron candle sconce','light wall hallway',ironsc)],'w')
add12('Mediterranean','Lamps',[('ironf','Standing iron candelabra','light floor candles',ironfl)])
add12('Mediterranean','Little things',[('oljar','Large terracotta oil jar','urn amphora vase floor clay living',oljar),('oljas','Terracotta oil jar','urn amphora vase clay',O(oljar,k=1))])
add12('Mediterranean','Wall art',[('plat5','Painted wall plates','majolica ceramic blue yellow kitchen dining',plates3)],'w')
add12('Beach modern','Seating',[('teaks','Low platform sofa','couch teak linen coastal living',teaks,WHL),('teak2','Low platform loveseat','couch sofa teak linen coastal',O(teaks,w=1.55,n=2),WHL),('cordc','Woven cord lounge chair','armchair teak rope coastal living',cordch),('wishb','Wishbone dining chair','chair oak cord seat danish coastal',wishb,BWC),('dbech','Canvas sling chair','striped deck chair coastal',dbeach,['#ffffff','#e6c36a','#c8653f','#8f9a8b'])])
add12('Beach modern','Tables',[('ovalt','Oval fluted dining table','oak coastal pedestal',ovalt,BWC),('plcof','Plaster coffee table','round white sculptural coastal living',plcof,['#ffffff','#d8c7ae','#9aa39b']),('cornt','Curved night table','nightstand bedside oak bedroom coastal',cornt,BWC)])
add12('Beach modern','Storage',[('canes','Cane sideboard','tv stand credenza cabinet rattan oak coastal living dining',canesb,BWC)])
add12('Beach modern','Beds',[('caneb','Cane platform bed','queen bedroom sleep rattan oak coastal',canebd,FA)])
add12('Beach modern','Lamps',[('bellp','Woven bell pendant','light ceiling rattan large coastal dining',bell),('bell2','Large woven bell pendant','light ceiling rattan coastal living',O(bell,R=.52,h=.52,drop=.45))],'c')
add12('Beach modern','Lamps',[('plamp','Plaster gourd lamp','light table white coastal',plamp,EN),('drifl','Driftwood floor lamp','light standing coastal',driftl)])
add12('Beach modern','Wall art',[('surfr','Surfboard rack','surf boards wall sport coastal',surfr)],'w')
LAMP.update(mispn=(1,2.2),misc4=(1,2.8),missc=(2,.8),mistl=(2,1.0),misfl=(2,1.7),gasol=(0,2.8),gaswl=(0,.8),frtab=(2,.9),frflo=(2,1.6),gwtwl=(0,.9),ironc=(0,2.4),ironc2=(0,3.0),ironl=(2,1.9),irons=(0,.5),ironf=(0,1.3),bellp=(0,2.2),bell2=(0,2.5),plamp=(2,1.0),drifl=(2,1.6))
KIT12+=[(i+'_','','','f','Rugs',None) for i in()]
