"""For cellars, dens and games rooms (runs in kit2's namespace, after kit45): a pool table, foosball, gym gear, wine and casks, preserves, a chest freezer. All our own drawing, no maker's marks."""
WD6,DK6,IR6,ST6,BK6=(.50,.31,.18),(.30,.18,.11),(.07,.07,.075),(.72,.73,.75),(.035,.035,.04)
FELT=['#2f6b4a','#2b5580','#7d2a35','#5b5d63','#c2a978','#5a3c6e'];PNT6=['#ffffff','#b9c9cf','#8fa58d','#d9b45a','#a5433a','#3c4757'];ACC6=['#c23b34','#2f5f9e','#2f7d5b','#e0a72e','#3a3d42','#7a4a93'];WDT6=['#ffffff','#c9b08c','#8a6a52','#5c4a40']
BALLS=[(.86,.66,.10),(.10,.20,.55),(.70,.10,.10),(.27,.12,.40),(.85,.38,.08),(.05,.36,.18),(.40,.07,.10),(.04,.04,.045)]
def cue6(m,a,b):   # butt, shaft and tip of a cue, one long taper
    a,b=np.array(a,float),np.array(b,float);l=np.linalg.norm(b-a);d=(b-a)/l;u=np.cross(d,[.3,.2,.93]);u/=np.linalg.norm(u);v=np.cross(d,u);n=8;t=np.arange(n)*2*pi/n
    for p,q,r0,r1,mat,C in((0,.35,.0145,.0115,'oak',DK6),(.35,.985,.0114,.0068,'oak',(.86,.68,.45)),(.985,1,.0068,.0064,'ceramic',(.95,.94,.9))):
        R=np.cos(t)[:,None]*u+np.sin(t)[:,None]*v;P=np.r_[a+d*l*p+R*r0,a+d*l*q+R*r1,[a+d*l*p,a+d*l*q]];N=np.r_[R,R,[-d,d]];k=np.arange(n);e=(k+1)%n;F=np.r_[np.c_[k,e,e+n],np.c_[k,e+n,k+n],np.c_[np.full(n,2*n),e,k],np.c_[np.full(n,2*n+1),k+n,e+n]];m.add(mat,P,F,np.c_[np.r_[k,k,0,0]*.01,(P-a)@d],C,N)
def pool6():
    m=M();w,d,h=2.50,1.38,.80;rw=.135
    BW(m,'wool',w-2*rw+.05,.03,d-2*rw+.05,(0,h-.045,0),r=.001);BW(m,'oak',w-.16,.16,d-.16,(0,h-.15,0),WD6,r=.004,uvrot=False)
    for s in(-1,1):   # rails and cushions, broken at the pockets
        for e in(-1,1):BW(m,'oak',(w-2*rw)/2-.10,.055,rw-.02,(e*((w-2*rw)/4+.005),h-.028,s*(d/2-rw/2+.005)),WD6,r=.010,uvrot=False);BW(m,'wool',(w-2*rw)/2-.12,.030,.035,(e*((w-2*rw)/4+.005),h-.016,s*(d/2-rw-.004)),(.93,.93,.93),r=.008)
        BW(m,'oak',rw-.02,.055,d-2*rw-.12,(s*(w/2-rw/2+.005),h-.028,0),WD6,r=.010);BW(m,'wool',.035,.030,d-2*rw-.14,(s*(w/2-rw-.004),h-.016,0),(.93,.93,.93),r=.008)
        BW(m,'oak',w-.05,.10,.030,(0,h-.105,s*(d/2-.030)),DK6,r=.004,uvrot=False);BW(m,'oak',.030,.10,d-.05,(s*(w/2-.030),h-.105,0),DK6,r=.004,uvrot=False)
        for x in(-1,0,1):   # leather pockets
            c=(x*(w/2-.092),s*(d/2-(.092 if x else .066)));cy(m,'black',.060,.006,(c[0],h-.032,c[1]),(.02,.02,.02),n=22);ring(m,'leather',.066,.016,(c[0],h-.012,c[1]),DK6,n=22,q=7);L(m,'leather',[(.030,-.13),(.052,-.10),(.062,-.02)],(c[0],h-.02,c[1]),DK6,n=14)
        for x in(-.84,-.56,-.28,.28,.56,.84):S(m,'ceramic',.007,(x*w*.44,h+.0005,s*(d/2-.055)),(.95,.94,.9),n=8,sy=.3)
    for x in(-1,1):
        for z in(-1,1):L(m,'oak',[(0,0),(.055,0),(.060,.03),(.040,.06),(.046,.14),(.075,.30),(.082,.42),(.056,.52),(.070,.54),(.070,.60)],(x*(w/2-.24),0,z*(d/2-.20)),WD6,n=18);BW(m,'oak',.17,.05,.17,(x*(w/2-.24),.585,z*(d/2-.20)),DK6,r=.006)
    r=.0286;y=h-.030+r;k=0
    for i in range(5):
        for j in range(i+1):
            c=BALLS[k%8];S(m,'gloss',r,(.52+i*r*1.75,y,(j-i/2)*r*2.02),c,n=12);k+=1
    S(m,'gloss',r,(-.62,y,.04),(.96,.95,.92),n=14);cue6(m,(-1.10,h+.045,.42),(-.02,y-.005+.012,.16));cue6(m,(.30,h+.018,-.67),(-1.10,h+.012,-.60));BW(m,'matte',.022,.02,.022,(1.02,h+.010,.62),(.20,.40,.62),r=.002)
    return m
def foos6():
    m=M();w,d,h=1.40,.74,.90;W=1.40
    for s in(-1,1):BW(m,'oak',w,.30,.030,(0,h-.15,s*(d/2-.015)),WD6,r=.004,uvrot=False);BW(m,'oak',.030,.30,d-.06,(s*(w/2-.015),h-.15,0),WD6,r=.004,uvrot=False);BW(m,'black',.012,.10,.21,(s*(w/2-.034),h-.205,0),(.02,.02,.02),r=.002);BW(m,'enamel',w-.06,.012,.05,(0,h+.004,s*(d/2-.02)),(.93,.93,.93),r=.003)
    BW(m,'gloss',w-.06,.016,d-.06,(0,h-.255,0),(.10,.38,.20),r=.001);[BW(m,'gloss',.008,.002,d-.07,(x,h-.246,0),(.94,.94,.92),r=.0004) for x in(-.44,0,.44)];ring(m,'gloss',.10,.0035,(0,h-.2465,0),(.94,.94,.92),n=30,q=4)
    for x in(-1,1):
        for z in(-1,1):beam(m,'oak',(x*(w/2-.10),h-.29,z*(d/2-.07)),(x*(w/2-.06),0,z*(d/2-.02)),.075,.075,DK6)
        beam(m,'oak',(x*(w/2-.075),.22,-d/2+.05),(x*(w/2-.075),.22,d/2-.05),.04,.06,DK6)
    X=np.linspace(-w/2+.11,w/2-.11,8);T_=(0,0,1,0,1,0,1,1);N_=(1,2,3,5,5,3,2,1);CC=((.70,.12,.11),(.10,.24,.55));g=rnd(6)
    for x,t,n in zip(X,T_,N_):
        e=-1 if t else 1;sh=g.uniform(-.03,.03);cy(m,'steel',.0075,d+.36,(x,h-.075,-(d+.36)/2+e*.10+sh),n=8,rx=pi/2);cy(m,'black',.017,.11,(x,h-.075,e*(d/2+.20)+sh-.055+e*.02),BK6,n=12,rx=pi/2)
        a=g.uniform(-.25,.25)
        for i in range(n):z=(i-(n-1)/2)*(.60/max(n,2.2))+sh;o=M();BW(o,'gloss',.022,.075,.034,(0,-.030,0),CC[t],r=.008);S(o,'gloss',.0155,(0,.024,0),(.80,.60,.45),n=8);BW(o,'gloss',.018,.055,.022,(0,-.090,0),(.93,.93,.90),r=.005);BW(o,'gloss',.032,.022,.020,(0,-.122,0),(.05,.05,.05),r=.005);m.merge(o,(x,h-.075,z),rz=a)
        for s in(-1,1):cy(m,'black',.017,.012,(x,h-.075,s*(d/2+.006)-.006),BK6,n=10,rx=pi/2)
    S(m,'gloss',.017,(.06,h-.23,.08),(.95,.93,.88),n=10)
    for s in(-1,1):T(m,'steel',[(s*(w/2-.02),h+.09,-.17),(s*(w/2-.02),h+.09,.17)],.004,6);[(cy(m,'steel',.004,.09,(s*(w/2-.02),h,z),n=6)) for z in(-.17,.17)];[cy(m,'gloss',.012,.020,(s*(w/2-.02),h+.09,-.15+.026*i),CC[s>0],n=8,rx=pi/2) for i in range(7)]
    return m
def cuer6():
    m=M();BW(m,'oak',.62,.09,.022,(0,.42,.011),WD6,r=.004,uvrot=False);BW(m,'oak',.62,.10,.022,(0,-.62,.011),WD6,r=.004,uvrot=False);BW(m,'oak',.62,.022,.075,(0,-.66,.045),WD6,r=.004,uvrot=False);BW(m,'oak',.62,.022,.060,(0,.42,.040),WD6,r=.004,uvrot=False)
    for i in range(6):x=-.25+.10*i;cue6(m,(x,-.648,.058),(x,.80,.058)) if i!=3 else None;ring(m,'brass',.017,.003,(x,.434,.058),n=12,q=5)
    return m
def tmil6():
    m=M();BW(m,'plas',.74,.10,1.62,(0,.085,-.06),BK6,r=.03);BW(m,'rubber',.50,.010,1.50,(0,.139,-.06),(.10,.10,.105),r=.002);[BW(m,'matte',.095,.024,1.56,(s*.305,.146,-.06),(.22,.22,.23),r=.008) for s in(-1,1)];BW(m,'enamel',.74,.13,.36,(0,.17,-.72),r=.05);cy(m,'black',.030,.50,(-.25,.105,.735),BK6,rz=-pi/2,n=16)
    for s in(-1,1):limb(m,'enamel',[(s*.35,.14,-.62),(s*.35,.75,-.70),(s*.34,1.18,-.76)],[.034,.030,.030],n=12);limb(m,'black',[(s*.34,1.02,-.73),(s*.335,1.03,-.55),(s*.33,.99,-.22)],[.020,.021,.021],BK6,n=10,cap=1);[cy(m,'black',.035,.03,(s*.36-.015,.035,z),BK6,rz=-pi/2,n=14) for z in(-.80,.70)]
    o=M();BW(o,'plas',.78,.30,.05,(0,0,0),BK6,r=.03);BW(o,'gloss',.34,.17,.006,(0,.035,.027),(.05,.10,.14),r=.004);[BW(o,'glow',.05+.03*(i%3),.012,.003,(-.08+.03*(i%2),.085-.030*i,.0312),(.35,.75,.70),r=.001) for i in range(4)];[cy(o,'enamel',.022,.008,(x,-.095,.026),n=14,rx=pi/2) for x in(-.27,.27)];BW(o,'gloss',.09,.025,.008,(0,-.095,.028),(.75,.12,.10),r=.004);m.merge(o,(0,1.24,-.74),rx=-.45);T(m,'cord',[(0,1.10,-.66),(.03,.98,-.62),(.0,.90,-.64)],.003,5,(.75,.12,.10),k=4)
    return m
def bike6():
    m=M();[(BW(m,'black',.50,.045,.07,(0,.035,z),BK6,r=.018),[cy(m,'black',.034,.03,(s*.23-.015,.034,z),BK6,rz=-pi/2,n=14) for s in(-1,1)]) for z in(-.50,.48)];BW(m,'enamel',.07,.05,.96,(0,.09,0),r=.016)
    c=(0,.33,-.34);ring(m,'steel',.215,.026,c,(.62,.63,.65),n=44,q=10,rx=0) if 0 else None;o=M();ring(o,'steel',.205,.026,(0,0,0),(.62,.63,.65),n=44,q=10);cy(o,'steel',.20,.010,(0,-.005,0),(.40,.41,.43),n=40);cy(o,'black',.05,.05,(0,-.025,0),BK6,n=20);m.merge(o,c,rz=pi/2);[limb(m,'enamel',[(s*.045,.11,-.48),(s*.045,.33,-.34),(s*.045,.42,-.06),(s*.03,.36,.05)],[.018,.022,.022,.022],n=9) for s in(-1,1)]
    limb(m,'enamel',[(0,.10,.22),(0,.36,.05),(0,.44,-.10)],[.034,.040,.030],n=12);limb(m,'enamel',[(0,.30,.07),(0,.78,.26)],[.034,.028],n=12);limb(m,'steel',[(0,.74,.245),(0,.92,.31)],[.018,.018],n=10);limb(m,'enamel',[(0,.40,-.16),(0,.80,-.34)],[.034,.028],n=12);limb(m,'steel',[(0,.78,-.33),(0,1.00,-.42)],[.018,.018],n=10)
    P=[];u=np.linspace(0,1,9);y=lambda t:.0;Q=[(.070*np.cos(a)*(1 if np.sin(a)>-.2 else .55)+0,.13*np.sin(a)) for a in np.linspace(0,2*pi,24,endpoint=False)];slab(m,'leather',Q[::1],0,.045,BK6,r=.016) if 0 else BW(m,'leather',.15,.055,.15,(0,.955,.385),BK6,r=.026);BW(m,'leather',.065,.045,.17,(0,.952,.255),BK6,r=.021)
    limb(m,'black',[(-.20,1.12,-.36),(-.20,1.06,-.50),(-.08,1.01,-.42),(.08,1.01,-.42),(.20,1.06,-.50),(.20,1.12,-.36)],[.015]*6,BK6,n=9,cap=1);o=M();BW(o,'black',.15,.10,.020,(0,0,0),BK6,r=.008);BW(o,'gloss',.12,.07,.004,(0,0,.011),(.10,.18,.16),r=.002);m.merge(o,(0,1.10,-.47),rx=-.5)
    cy(m,'steel',.075,.010,(.040,.36,.05),(.5,.5,.52),rz=-pi/2,n=24)
    for s in(-1,1):e=(s*.105,.36+s*.12,.05+s*.12);limb(m,'steel',[(s*.075,.36,.05),(s*.080,e[1],e[2])],[.012,.010],n=8);BW(m,'black',.095,.022,.10,(s*.135,e[1],e[2]),BK6,r=.007)
    return m
def wbn6():
    m=M();[BW(m,'enamel',.05,.05,1.10 if 0 else .05,(0,.2,0)) for _ in()];BW(m,'enamel',.05,.06,1.12,(0,.30,.06),r=.008);[(BW(m,'enamel',.05,.30,.05,(0,.15,z),r=.008),BW(m,'enamel',.46,.05,.05,(0,.025,z),r=.008),[BW(m,'rubber',.03,.055,.055,(s*.235,.0275,z),BK6,r=.006) for s in(-1,1)]) for z in(-.34,.55)]
    B(m,'leather',.28,.07,1.16,(0,.40,.10),BK6,r=.030,seg=.06,puff=.008,rs=3)
    for s in(-1,1):BW(m,'enamel',.05,1.05,.05,(s*.47,.525,-.42),r=.008);BW(m,'enamel',.05,.05,.46,(s*.47,.025,-.38),r=.008);[limb(m,'steel',[(s*.47,y,-.395),(s*.47,y-.01,-.34),(s*.47,y+.04,-.325)],[.011]*3,n=8,cap=1) for y in(.98,.76)]
    BW(m,'enamel',.90,.05,.05,(0,.30,-.42),r=.008);BW(m,'enamel',.90,.05,.05,(0,.18,-.42),r=.008);y,z=1.004,-.362
    cy(m,'steel',.0125,1.62,(-.81,y,z),rz=-pi/2,n=12)
    for s in(-1,1):
        cy(m,'steel',.022,.24,(s*.69-.12,y,z),rz=-pi/2,n=14)
        for x,r,c in((.60,.175,BK6),(.645,.175,BK6),(.685,.125,(.16,.17,.18))):o=M();L(o,'matte',[(.022,-.018),(r*.35,-.018),(r*.42,-.009),(r*.80,-.009),(r*.86,-.018),(r,-.015),(r,.015),(r*.86,.018),(r*.80,.009),(r*.42,.009),(r*.35,.018),(.022,.018)],c=(0,0,0),C=c,n=32);m.merge(o,(s*x,y,z),rz=pi/2)
        cy(m,'steel',.034,.022,(s*.722-.011,y,z),rz=-pi/2,n=14)
    return m
def dbr6():
    m=M();[BW(m,'enamel',.045,.80,.05,(s*.55,.40,-.12),r=.006) for s in(-1,1)];[BW(m,'enamel',.045,.045,.46,(s*.55,.0225,0),r=.006) for s in(-1,1)]
    for j,(y,z) in enumerate(((.24,.06),(.50,-.01),(.76,-.08))):
        for q in(-.075,.075):o=M();BW(o,'enamel',1.10,.022,.050,(0,0,0),r=.004);m.merge(o,(0,y-q*.30,z+q),rx=.29)
        n=(5,6,7)[j];R=(.070,.056,.043)[j]
        for i in range(n):
            x=(i-(n-1)/2)*(1.02/n);o=M();cy(o,'steel',.014,.15,(0,0,-.075),rx=pi/2,n=10)
            for s in(-1,1):cy(o,'black',R,.065,(0,0,s*.105-.0325),(.06,.06,.065),rx=pi/2,n=8);cy(o,'alu',R*.45,.004,(0,0,s*.139-.002),rx=pi/2,n=12)
            m.merge(o,(x,y+.011+R*.93,z-.003),rx=.29)
    return m
def mat6():
    m=M();C=((1,1,1),(.93,.93,.93))
    for i in range(4):BW(m,'leather',.598,.045,1.80,(-.90+.60*i,.0225,0),C[i%2],r=.012,seg=.6)
    return m
def wine6():
    m=M();w,h,d=1.80,2.10,.32;g=rnd(11);n=7;e=(w-.08)/n
    for s in(-1,1):BW(m,'oak',.04,h,d,(s*(w/2-.02),h/2,0),WD6,r=.004)
    for y in(.05,.80,h-.02):BW(m,'oak',w-.08,.035,d,(0,y,0),WD6,r=.004,uvrot=False)
    BW(m,'oak',w-.08,.05,.02,(0,.025,d/2-.05),DK6,r=.003,uvrot=False);BW(m,'oak',w+.06,.045,d+.04,(0,h+.0225-.02,0),WD6,r=.010,uvrot=False)
    GL=((.06,.10,.05),(.05,.07,.045),(.10,.08,.03),(.13,.16,.07));CP=((.42,.06,.09),(.10,.09,.10),(.60,.46,.18),(.14,.22,.16),(.45,.08,.11))
    r=.0385
    for y0,y1 in((.0675,.7825),(.8175,h-.0375)):   # diamond lattice with bottles lying in it
        H_=y1-y0;W_=w-.08;q=W_/4;nx=4;ny=max(1,round(H_/q));q2=H_/ny
        for z in(d/2-.012,-d/2+.012):
            for i in range(-ny,nx+1):
                for s in(-1,1):
                    a=[-W_/2+i*q,y0];b=[a[0]+ny*q,y1]
                    if s<0:a[0],b[0]=-a[0],-b[0]
                    lo,hi=-W_/2,W_/2;t=[0,1];dx=b[0]-a[0]
                    for L_,sg in((lo,1),(hi,-1)):
                        for k in(0,1):
                            v=a[0]+dx*k
                            if sg*(v-L_)<-1e-6:tt=(L_-a[0])/dx;t[k]=max(t[k],tt) if k==0 else min(t[k],tt)
                    if t[1]-t[0]>.03:P=[(a[0]+dx*k,a[1]+(b[1]-a[1])*k,z+s*.004) for k in t];beam(m,'oak',P[0],P[1],.014,.016,WD6)
        for j in range(ny*2+1):   # the middles of the diamonds
            for i in range(nx*2+1):
                if (i+j)%2==0:continue
                cx=-W_/2+i*q/2;yb=y0+(j-1)*q2/2
                for row in range(4):
                    for k in range(row+1):
                        x=cx+(k-row/2)*2.06*r;y=yb+.062+row*r*1.80
                        if abs(x)>W_/2-r or y<y0+r*.96 or y>y1-r or abs(x-cx)>(min(y-yb,yb+q2-y))*q/q2-r*1.22:continue
                        if g.rand()<.13:continue
                        c=GL[g.randint(4)];f=g.rand()<.80;z=-.01+g.uniform(-.008,.008)
                        if f:L(m,'gloss',[(r*.92,-.11),(r*.92,.110),(r*.70,.114),(0,.106)],(x,y,z),c,n=8,rx=pi/2)
                        else:L(m,'gloss',[(r*.92,-.13),(r*.92,-.005),(.0135,.06)],(x,y,z),c,n=8,rx=pi/2);L(m,'gloss',[(.0145,.055),(.0145,.135),(0,.136)],(x,y,z),CP[g.randint(5)],n=6,rx=pi/2)
    return m
def cask_(m,at,R=.30,l=.86,n=26,tap=True):   # an oak barrel lying down, its axis along z
    o=M();t=np.linspace(-1,1,11);pr=[(R*(1-.17*v*v),v*l/2) for v in t];ns=18;P=[];
    for i in range(ns):   # staves
        a0,a1=2*pi*i/ns,2*pi*(i+1)/ns-.018;a=np.linspace(a0,a1,3);V=np.array([(r*np.cos(b),r*np.sin(b),z) for r,z in pr for b in a]);k=len(a);j=np.arange(10)[:,None]*k+np.arange(k-1);j=j.ravel();F=np.r_[np.c_[j,j+1,j+k+1],np.c_[j,j+k+1,j+k]];Nn=np.array([(np.cos(b),np.sin(b),.34*z/(l/2)) for r,z in pr for b in a]);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True);f=.86+.24*rnd(i+3).rand();o.add('oak',V,F,np.c_[np.tile(a,11)*R*1.2,V[:,2]],tuple(c*f for c in WD6),Nn)
    for s in(-1,1):
        for q in range(6):x=-R*.70+R*.28*q;hh=np.sqrt(max((R*.80)**2-max(abs(x),abs(x+R*.27))**2,.001))*2 if 0 else 0
        cy(o,'oak',R*.815,.016,(0,0,s*(l/2-.030)-.008),tuple(c*.95 for c in WD6),n=n,rx=pi/2);[BW(o,'oak',.003,2*np.sqrt((R*.80)**2-x*x),.002,(x,0,s*(l/2-.0215)),tuple(c*.4 for c in WD6),r=.0004) for x in np.linspace(-.6,.6,6)*R];ring(o,'oak',R*.830-.006,.011,(0,0,s*(l/2-.008)),tuple(c*.9 for c in WD6),n=n,q=6,rx=pi/2)
        for v,wd in((.93,.040),(.66,.034),(.33,.034)):
            r0,r1=[R*(1-.17*u*u)+.0022 for u in(v-wd/l,v+wd/l)];L(o,'steel',[(r0,-wd/2),(r1,wd/2)] if s>0 else [(r1,-wd/2),(r0,wd/2)],(0,0,s*v*l/2),(.20,.20,.21),n=n,rx=pi/2)
    cy(o,'oak',.026,.016,(0,R-.004,0),(.62,.45,.30),n=14)
    if tap:o_=(0,-R*.55,l/2-.02);cy(o,'brass',.014,.10,o_,n=10,rx=pi/2);T(o,'brass',[(0,o_[1],l/2+.06),(0,o_[1]-.02,l/2+.085),(0,o_[1]-.06,l/2+.085)],.010,8,k=4);BW(o,'brass',.055,.012,.012,(0,o_[1]+.030,l/2+.045),r=.004);cy(o,'brass',.006,.03,(0,o_[1],l/2+.045),n=8)
    m.merge(o,at)
def crad(m,xs,l,y=.14,R=.30):
    a,b=min(xs)-.36,max(xs)+.36
    for z in(-l*.30,l*.30):
        BW(m,'oak',b-a,y,.09,((a+b)/2,y/2,z),DK6,r=.008,uvrot=False)
        for x in xs:
            for s in(-1,1):o=M();upr(o,'oak',[(0,0),(.15,0),(.15,.10),(.10,.10)] if s>0 else [(0,0),(-.10,.10),(-.15,.10),(-.15,0)],-.045,.09,DK6,.003);m.merge(o,(x+s*.10,y-.004,z))
def cask6():m=M();crad(m,[0],.86);cask_(m,(0,.14+.315,0));return m
def casks6():
    m=M();xs=[-.65,0,.65];crad(m,xs,.86);[cask_(m,(x,.455,0),tap=x==0) for x in xs];[cask_(m,(x,.455+.545,0),tap=False) for x in(-.325,.325)];return m
def pres6():
    m=M();w,h,d=1.10,1.90,.30;g=rnd(21);[BW(m,'oak',.03,h,d,(s*(w/2-.015),h/2,0),WD6,r=.004) for s in(-1,1)];BW(m,'oak',w-.06,h-.10,.010,(0,h/2+.02,-d/2+.006),tuple(c*.8 for c in WD6),r=.001,uvrot=False)
    FR=[(.62,.08,.10),(.86,.42,.08),(.36,.46,.10),(.80,.66,.20),(.26,.05,.16),(.72,.18,.08),(.78,.72,.52)];Y=(.10,.44,.76,1.08,1.40,1.87)
    for j,y in enumerate(Y):
        BW(m,'oak',w-.06,.024,d-.01,(0,y,0),WD6,r=.003,uvrot=False)
        if j==5:break
        big=j<2;n=6 if big else 9;R=.060 if big else .042;H_=.20 if big else .135;e=(w-.08)/n;run=0;c=FR[g.randint(7)]
        for z in((-.02,) if big else(-.075,.045)):
            for i in range(n):
                if run<=0:c=FR[g.randint(7)];run=g.randint(2,5)
                run-=1
                if g.rand()<.06:continue
                x=-w/2+.04+e*(i+.5);b=y+.012;k=.9+.2*g.rand();L(m,'gloss',[(0,0),(R*.90,0),(R,.010),(R,H_*.78),(R*.80,H_*.90),(R*.80,H_*.92)],(x,b,z),tuple(v*k for v in c),n=12);L(m,'steel' if g.rand()<.6 else 'brass',[(R*.84,0),(R*.84,.018),(0,.019)],(x,b+H_*.90,z),n=12);BW(m,'paper',R*.95,H_*.30,.001,(x,b+H_*.42,z+R*1.005),(.95,.93,.86),r=.0003) if z>-.05 or big else None
    return m
def frz6():
    m=M();w,h,d=1.24,.80,.66;BW(m,'enamel',w,h-.05,d,(0,.05+(h-.05)/2,0),r=.022);BW(m,'black',w-.06,.06,d-.06,(0,.03,0),BK6,r=.004);BW(m,'black',w-.02,.012,d-.02,(0,h+.004,0),(.25,.25,.26),r=.003);BW(m,'enamel',w+.012,.075,d+.012,(0,h+.046,0),r=.024);BW(m,'steel',.22,.022,.028,(0,h+.025,d/2+.016),r=.008);[BW(m,'black',.24,.006,.004,(w/2-.20,.13+.022*i,d/2),BK6,r=.001) for i in range(5)];cy(m,'plas',.016,.012,(-w/2+.10,.16,d/2),(.85,.85,.85),n=14,rx=pi/2);S(m,'glow',.007,(-w/2+.16,.16,d/2+.002),(.25,.85,.35),n=8)
    return m
def popm6():
    m=M();R=(.72,.09,.09);w,d=.56,.44;[BW(m,'enamel',w,.045,d,(0,y,0),(1,1,1),r=.010) for y in(.80,1.60)];BW(m,'enamel',w-.02,.42,d-.02,(0,.56,0),(1,1,1),r=.012);[BW(m,'brass',.016,.76,.016,(x*(w/2-.02),1.20,z*(d/2-.02)),r=.003) for x in(-1,1) for z in(-1,1)]
    [BW(m,'clear',w-.05,.75,.004,(0,1.20,z*(d/2-.02))) for z in(-1,1)];[BW(m,'clear',.004,.75,d-.05,(x*(w/2-.02),1.20,0)) for x in(-1,1)];o=M();L(o,'steel',[(0,0),(.09,0),(.10,.02),(.10,.12),(.105,.125)],n=24);cy(o,'steel',.104,.008,(0,.126,0),n=24);cy(o,'steel',.008,.18,(0,.13,0),n=8);m.merge(o,(-.05,1.27,0))
    g=rnd(4)
    for i in range(130):
        x,z=g.uniform(-.23,.23),g.uniform(-.17,.17);hh=.13*(1-(x/.27)**2)*(.7+.5*g.rand());S(m,'matte',g.uniform(.013,.020),(x,.832+hh*g.uniform(.55,1) if i%4 else .835,z),((.97,.93,.80),(.98,.95,.88),(.95,.84,.55))[g.randint(3)],n=5)
    S(m,'matte',.20,(0,.79,0),(.96,.92,.80),n=14,sy=.62,sx=1.1);L(m,'enamel',[(0,.16),(.10,.13),(.26,.03),(.30,0)][::-1],(0,1.622,0),n=4) if 0 else BW(m,'enamel',w-.10,.06,d-.10,(0,1.65,0),r=.02);S(m,'glow',.028,(.14,1.55,.05),(1,.86,.55),n=12)
    for s in(-1,1):   # two big cart wheels and two legs
        q=M();ring(q,'black',.215,.013,(0,0,0),BK6,n=40,q=7);[bar7(q,'brass',(0,0,0),(.205*np.cos(a),0,.205*np.sin(a)),.0055,n=6) for a in np.arange(10)*pi/5];cy(q,'brass',.03,.03,(0,-.015,0),n=14);m.merge(q,(s*(w/2+.035),.23,-.08),rz=pi/2);BW(m,'black',.03,.36,.03,(s*(w/2-.05),.18,d/2-.05),BK6,r=.004)
    cy(m,'black',.012,w+.08,(-w/2-.04,.23,-.08),BK6,n=10,rz=-pi/2);limb(m,'brass',[(-.20,.62,d/2),(-.20,.66,d/2+.12),(.20,.66,d/2+.12),(.20,.62,d/2)],[.011]*4,n=9,cap=1);[BW(m,'enamel',w-.06,.012,.003,(0,.42+.07*i,d/2-.008),(.98,.90,.62),r=.001) for i in range(5)]
    return m
_k='basement cellar games room den'
add7('Play',[('gm_pool','Pool table',_k+' billiards cue balls felt snooker',pool6,FELT),('gm_foos','Foosball table',_k+' table soccer football',foos6,WDT6)])
add7('Play',[('gm_cues','Rack of pool cues',_k+' billiards wall',cuer6,WDT6)],kind='w')
add7('Kitchen',[('gm_popc','Popcorn cart',_k+' movie night snack machine',popm6,['#c23b34','#2f5f9e','#2f7d5b','#e0a72e','#f1ede2','#3a3d42']),('gm_frz','Chest freezer',_k+' garage kitchen frozen appliance',frz6,PNT6)])
add7('Play',[('gm_tmil','Treadmill',_k+' home gym exercise running fitness',tmil6,ACC6),('gm_bike','Exercise bike',_k+' home gym spinning cycling fitness',bike6,ACC6),('gm_bnch','Weight bench and barbell',_k+' home gym exercise lifting fitness',wbn6,ACC6),('gm_dumb','Dumbbell rack',_k+' home gym exercise weights fitness',dbr6,ACC6),('gm_mat','Folding gym mat',_k+' home gym tumbling exercise yoga',mat6,['#2f5f9e','#c23b34','#2f7d5b','#3a3d42','#7a4a93'])])
add7('Storage',[('gm_wine','Wall of wine',_k+' bottles rack storage lattice',wine6,WDT6),('gm_cask','Oak cask on a cradle',_k+' barrel wine tap',cask6,WDT6),('gm_csks','Five stacked casks',_k+' barrels wine',casks6,WDT6),('gm_jars','Shelves of preserves',_k+' jam pickles canning jars pantry',pres6,WDT6)])
KM46=dict(gm_pool='wool',gm_foos='oak',gm_cues='oak',gm_popc='enamel',gm_frz='enamel',gm_tmil='enamel',gm_bike='enamel',gm_bnch='enamel',gm_dumb='enamel',gm_mat='leather',gm_wine='oak',gm_cask='oak',gm_csks='oak',gm_jars='oak')
KIT2+=[k for k in KIT7 if k[0][:3]=='gm_'];LAMP.update(gm_popc=(0,.5))
