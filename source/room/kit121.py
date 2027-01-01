"""For the ring apartment building in Seoul: everyday things of a home there today, and what a building shares. Our own designs, no brands, no writing."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit119.py')).read();exec(_t[_t.index('_t=open'):_t.index('K119=')])   # surf, out, bx, spl, su
K121=len(KIT12);_k='korean korea seoul modern apartment '
O=(1.0,.93,.80);OD=(.62,.46,.30);W=(.93,.925,.90);GR=(.62,.63,.63);DK=(.13,.135,.14);SG=(.62,.70,.60);CL=(.80,.52,.38);TQ=(.36,.60,.62);YL=(.94,.72,.26);RD=(.78,.26,.20);BL=(.26,.40,.62);PK=(.93,.66,.64);JR=(.26,.145,.085)
def b_(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.006):   # small or sharp things get one bevel, big soft ones a round edge
    lo,hi=min(w,h,d),max(w,h,d);r=min(r,lo*.45)
    if lo<.012 or r<=.0015:
        X,Y,Z=w/2,h/2,d/2;P=[];F=[];N=[];U=[]
        for n,u,v,a,b,c in(((1,0,0),(0,0,-1),(0,1,0),Z,Y,X),((-1,0,0),(0,0,1),(0,1,0),Z,Y,X),((0,1,0),(1,0,0),(0,0,-1),X,Z,Y),((0,-1,0),(1,0,0),(0,0,1),X,Z,Y),((0,0,1),(1,0,0),(0,1,0),X,Y,Z),((0,0,-1),(-1,0,0),(0,1,0),X,Y,Z)):
            n,u,v=map(np.array,(n,u,v));k=len(P)
            for s,t in((-1,-1),(1,-1),(1,1),(-1,1)):P.append(u*a*s+v*b*t+n*c+(x,y,z));N.append(n);U.append((a*s,b*t))
            F+=[(k,k+1,k+2),(k,k+2,k+3)]
        m.add(mat,np.array(P,float),np.array(F),np.array(U,float),C,np.array(N,float))
    else:BW(m,mat,w,h,d,(x,y,z),C,r=r,rs=1 if r<.012 else 2,seg=.35)
_cy=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=28,rx=0,rz=0):   # a round bar or disc, c its middle
    if rx or rz:o=M();_cy(o,mat,r,h,(0,-h/2,0),C,n=n);m.merge(o,c,rx=rx,rz=rz)
    else:_cy(m,mat,r,h,(c[0],c[1]-h/2,c[2]),C,n=n)
def legs(m,w,d,h,r=.016,mat='oak',C=O,in_=.05,sp=0.):   # four round legs, a little splayed
    for x in(-1,1):
        for z in(-1,1):T(m,mat,[(x*(w/2-in_),h,z*(d/2-in_)),(x*(w/2-in_+sp),0,z*(d/2-in_+sp))],r,10,C)
def kim():   # a kimchi refrigerator: two deep chests over a drawer, each with a lid of its own
    m=M();b_(m,'gloss',1.06,.84,.72,0,.46,0,W,.018);b_(m,'matte',1.0,.05,.66,0,.02,0,DK,.004)
    for x in(-.265,.265):b_(m,'gloss',.515,.055,.70,x,.908,-.005,W,.016);b_(m,'steel',.20,.014,.018,x,.905,.352,(.9,.9,.9),.004)
    b_(m,'matte',1.052,.006,.004,0,.34,.360,DK,.001);b_(m,'steel',.72,.022,.022,0,.31,.366,(.9,.9,.9),.006);b_(m,'glass' if 0 else 'black',.20,.045,.006,0,.80,.361,(.3,.3,.3),.002)
    for i in range(4):b_(m,'glow',.010,.010,.004,-.055+.036*i,.80,.3655,(.5,.85,1),.001)
    return m
def jar1(m,x,y,z,r,h,C=JR,lid=True):   # a big-bellied jar for soy sauce and chili paste, glazed brown, two finger waves drawn round it
    L(m,'ceramic',[(0,0),(r*.60,0),(r*.66,h*.03),(r*.93,h*.38),(r,h*.56),(r*.93,h*.76),(r*.74,h*.90),(r*.72,h*.925),(r*.80,h*.945),(r*.80,h*.975),(r*.70,h*.98),(r*.66,h*.93),(0,h*.90)],(x,y,z),C,28,2)
    for k in(.60,.665):
        a=np.linspace(0,2*pi,49);f=.996 if k<.62 else .985;T(m,'ceramic',[(x+r*f*cos(t),y+h*(k+.008*sin(t*12)),z+r*f*sin(t)) for t in a],.0035,5,tuple(c*1.7 for c in C))
    if lid:L(m,'ceramic',[(0,h*1.075),(r*.10,h*1.075),(r*.12,h*1.045),(r*.55,h*1.03),(r*.86,h*.985),(r*.88,h*.965),(r*.80,h*.965)],(x,y,z),C,28)
def jarb():m=M();jar1(m,0,0,0,.27,.66);return m
def jars_():m=M();jar1(m,0,0,0,.15,.32);return m
def jart():   # the sauce jars of a whole family on a low stone platform
    m=M();b_(m,'stonef',2.1,.16,1.15,0,.08,0,(1,1,1),.02)
    for x,z,r,h in((-.72,-.24,.27,.66),(-.10,-.26,.25,.60),(.50,-.24,.27,.64),(-.86,.30,.17,.36),(-.44,.28,.20,.44),(.02,.32,.16,.32),(.40,.30,.19,.40),(.84,.24,.15,.30),(.89,-.27,.13,.30)):jar1(m,x,.16,z,r,h,tuple(c*(.86+.5*((x*7)%1)) for c in JR))
    return m
def sob():   # a small eight-sided tray table to eat from on the floor
    m=M();n=8;r=.27;a=[pi/8+i*pi/4 for i in range(8)];P=[(r*cos(t),r*sin(t)) for t in a];V=np.array([(x,.262,z) for x,z in P]+[(0,.262,0)]);F=np.array([[8,(i+1)%8,i] for i in range(8)]);m.add('oak',V,F,V[:,[0,2]]*2,OD,np.tile((0,1.,0),(9,1)))
    V=np.array([(x,.246,z) for x,z in P]+[(0,.246,0)]);m.add('oak',V,F[:,::-1],V[:,[0,2]]*2,OD,np.tile((0,-1.,0),(9,1)))
    for i in range(8):
        (x0,z0),(x1,z1)=P[i],P[(i+1)%8];beam(m,'oak',(x0,.268,z0),(x1,.268,z1),.014,.046,OD)
        if i%2==0:x,z=(x0+x1)/2*.80,(z0+z1)/2*.80;T(m,'oak',[(x*.98,.246,z*.98),(x*1.12,.17,z*1.12),(x*1.0,.05,z*1.0),(x*1.10,.008,z*1.10)],.013,8,OD,k=6)
    ring(m,'oak',.19,.010,(0,.035,0),OD,32);return m
def yo(w=1.0,C=(1,1,1),C2=SG):   # a mattress for the warm floor with a folded-back quilt and a pillow
    m=M();cush(m,w,.09,2.02,(0,.047,0),'cotton',puff=.012,C=(.97,.95,.90));cush(m,w+.10,.07,1.40,(0,.115,.33),'cotton',puff=.02,C=C);cush(m,w+.08,.05,.30,(0,.148,-.27),'cotton',puff=.012,C=C2)
    n=1 if w<1.2 else 2
    for i in range(n):cush(m,.52,.12,.34,((i-(n-1)/2)*.66,.150,-.80),'cotton',puff=.03,C=(.98,.97,.94))
    for z in(.10,.45,.80):   # strips of another color, as in quilts sewn from pieces
        for i in range(5):x=-w/2+.10+i*(w-.2)/4;b_(m,'cotton',(w-.2)/4-.05,.004,.30,min(x,w/2-.12),.158,z,(C2,YL,PK,TQ,CL)[(i+int(z*9))%5],.0015)
    return m
def roll():   # bedding folded away for the day
    m=M()
    for i,(C,h) in enumerate(((((.96,.94,.89)),.17),(SG,.15),((.92,.80,.62),.13),(PK,.10))):cush(m,.98-.02*i,h,.62-.01*i,(0,(.085,.245,.385,.500)[i],0),'cotton',puff=.03,C=C)
    cush(m,.46,.12,.30,(-.2,.605,0),'cotton',puff=.03,C=(.98,.97,.94));return m
def shoc():   # a shoe cupboard to the ceiling: smooth doors, a lit gap in the middle to put down keys
    m=M();w=1.20;d=.36
    for y0,y1 in((.16,.96),(1.30,2.28)):
        b_(m,'gloss',w,y1-y0,d-.02,0,(y0+y1)/2,-.01,W,.003)
        for i in range(3):b_(m,'gloss',w/3-.004,y1-y0-.004,.018,-w/3+i*w/3,(y0+y1)/2,d/2-.010,W,.003)
    b_(m,'oak',w,.34,.018,0,1.13,-d/2+.010,O,.001);b_(m,'oak',w,.016,d-.02,0,.968,-.01,O,.002)
    for x in(-w/2+.009,w/2-.009):b_(m,'oak',.018,.34,d-.02,x,1.13,-.01,O,.001)
    b_(m,'glow',w-.10,.008,.02,0,1.294,.06,(1,.86,.62),.001);b_(m,'gloss',w-.04,.16,d-.10,0,.08,-.05,W,.002);b_(m,'glow',w-.10,.008,.02,0,.153,.08,(1,.86,.62),.001);return m
def bench_():m=M();b_(m,'oak',1.10,.045,.36,0,.415,0,O,.012);[b_(m,'oak',.040,.39,.32,s*.50,.197,0,O,.008) for s in(-1,1)];b_(m,'oak',.96,.022,.28,0,.14,0,O,.004);[cush(m,.52,.05,.34,(x,.462,0),'linen',C=c) for x,c in((-.27,SG),(.27,(.90,.86,.78)))];return m
def acst():   # a tall air conditioner that stands in the corner of the living room
    m=M();L(m,'gloss',[(0,0),(.175,0),(.185,.02),(.185,.10),(.165,.13),(.165,1.76),(.150,1.82),(.0,1.83)],(0,0,0),W,32)
    for y in np.linspace(.30,.92,26):ring(m,'matte',.1665,.0035,(0,y,0),GR,32,q=4)
    for y in(1.18,1.40,1.62):
        o=M();ring(o,'steel',.072,.007,(0,0,0),(.9,.9,.9),28);cy(o,'black',.068,.014,(0,-.006,0),(.35,.35,.35),n=24);[beam(o,'matte',(0,.004,0),(.062*cos(a),.004,.062*sin(a)),.004,.014,GR) for a in np.linspace(0,2*pi,10)[:-1]];m.merge(o,(0,y,.158),rx=pi/2)
    b_(m,'glow',.04,.006,.004,0,1.02,.1665,(.5,.85,1),.001);return m
def kar():   # a machine to sing along with: a screen, two microphones, lights that turn
    m=M();b_(m,'black',1.15,.62,.46,0,.33,0,(.4,.4,.42),.02);b_(m,'matte',1.10,.02,.42,0,.65,0,(.50,.28,.55),.004)
    for x in(-.40,.40):
        for y,r in((.22,.13),(.48,.075)):o=M();cy(o,'black',r,.012,(0,0,0),(.6,.6,.6),n=28);ring(o,'steel',r,.008,(0,.004,0),(.9,.9,.9),28);S(o,'black',r*.38,(0,.004,0),(.9,.9,.9),sy=.5,n=12);m.merge(o,(x,y,.234),rx=pi/2)
    b_(m,'black',.24,.44,.012,0,.34,.232,(.6,.6,.6),.004)
    for i in range(3):
        for j in range(4):b_(m,'neon' if 0 else 'glow',.034,.022,.006,-.06+.06*i,.20+.06*j,.240,((1,.5,.7),(.5,.8,1),(1,.85,.4),(.6,1,.7))[(i+j)%4],.002)
    b_(m,'black',.06,.24,.05,0,.78,-.12,(.5,.5,.5),.006);b_(m,'black',1.16,.68,.05,0,1.24,-.12,(.5,.5,.5),.012);b_(m,'glow',1.10,.62,.004,0,1.24,-.0935,(.16,.20,.42),.001)
    for i in range(9):h=.05+.30*abs(sin(i*1.3+.4));b_(m,'glow',.066,h,.004,-.42+.105*i,1.0+h/2,-.0905,((1,.42,.62),(.45,.75,1),(1,.82,.35))[i%3],.001)
    for x,C in((-.28,(.85,.25,.35)),(.28,(.25,.45,.75))):T(m,'black',[(x,.665,.12),(x+.03,.80,.10)],.016,10,(.5,.5,.5));S(m,'steel',.032,(x+.034,.825,.095),(.85,.85,.85),n=14);ring(m,'matte',.020,.006,(x+.028,.785,.102),C,16,q=6)
    S(m,'mirror',.10,(.0,1.72,-.10),(1,1,1),n=16);b_(m,'black',.05,.08,.05,0,1.61,-.10,(.5,.5,.5),.004);return m
def tamb():
    m=M();ring(m,'oak',.10,.012,(0,.015,0),(.95,.45,.40),32)
    for i in range(8):a=i*pi/4;cy(m,'brass',.017,.003,(.10*cos(a),.018,.10*sin(a)),n=12)
    return m
def sofb():   # a low sofa in soft blocks
    m=M();C=(1,1,1);b_(m,'linen',2.70,.16,.98,0,.16,0,C,.04)
    for x in(-.88,0,.88):cush(m,.87,.20,.72,(x,.335,.12),'linen',puff=.03,C=C);cush(m,.86,.40,.24,(x,.60,-.34),'linen',puff=.04,C=C,rx=-.14)
    for s in(-1,1):cush(m,.20,.36,.96,(s*1.33,.40,.0),'linen',puff=.02,C=C)
    for x in(-1.2,1.2):[b_(m,'black',.05,.08,.05,x,.04,z,(.5,.5,.5),.004) for z in(-.4,.4)]
    cush(m,.44,.40,.13,(-.95,.62,-.10),'cotton',puff=.05,C=YL,rx=-.35);cush(m,.44,.40,.13,(.98,.62,-.10),'cotton',puff=.05,C=SG,rx=-.35);return m
def tvc():m=M();b_(m,'oak',2.20,.30,.38,0,.27,0,O,.008);[b_(m,'oak',.535,.27,.012,-.8175+.545*i,.27,.188,tuple(c*(.94+.05*(i%2)) for c in O),.003) for i in range(4)];b_(m,'black',2.0,.12,.30,0,.06,-.02,(.5,.5,.5),.004);return m
def dint():m=M();b_(m,'oak',1.60,.036,.84,0,.732,0,O,.017);[T(m,'oak',[(x*.62,.715,z*.30),(x*.68,0,z*.35)],.026,12,O) for x in(-1,1) for z in(-1,1)];b_(m,'oak',1.16,.05,.022,0,.685,.29,O,.004);b_(m,'oak',1.16,.05,.022,0,.685,-.29,O,.004);return m
def dinc():
    m=M();[T(m,'oak',[(x*.17,.44,.17),(x*.20,0,.20)],.016,10,O) for x in(-1,1)];[T(m,'oak',[(x*.195,0,-.22),(x*.17,.44,-.18),(x*.19,.76,-.25)],.016,10,O,k=5) for x in(-1,1)];cush(m,.45,.05,.44,(0,.462,0),'linen')
    a=np.linspace(-1,1,13);P=[(.21*t,.735,-.245-.045*(1-t*t)) for t in a]
    for p,q in zip(P,P[1:]):beam(m,'oak',p,q,.020,.105,O)
    return m
def carr():   # a place to study in peace: a desk between three screens, a shelf, a lamp
    m=M();w=1.05
    for s in(-1,1):b_(m,'oak',.03,1.42,.66,s*(w/2-.015),.71,0,O,.004)
    b_(m,'oak',w-.06,1.42,.025,0,.71,-.317,O,.002);b_(m,'gloss',w-.06,.028,.60,0,.735,.0,W,.004);b_(m,'oak',w-.06,.022,.24,0,1.18,-.19,O,.003);b_(m,'glow',w-.2,.010,.02,0,1.163,-.10,(1,.93,.80),.001)
    booksrow_=[(.03,.20,RD),(.025,.23,BL),(.035,.21,SG),(.03,.24,YL),(.028,.19,TQ),(.03,.22,PK)];x=-.44
    for t,h,C in booksrow_:b_(m,'matte',t,h,.15,x+t/2,1.191+h/2,-.21,C,.002);b_(m,'paper',t-.006,h-.008,.004,x+t/2,1.191+h/2,-.134,(1,1,1),.0005) if 0 else None;x+=t+.002
    b_(m,'black',.20,.10,.004,.30,1.0,-.303,(.35,.35,.35),.002);[b_(m,'paper',.08,.08,.002,-.30+.10*i,.98+.02*(i%2),-.3035,(YL,PK,TQ)[i],.0005) for i in range(3)]
    return m
def comi():   # rolling double shelves packed with comic books
    m=M();rnd=np.random.RandomState(5)
    for x0,x1,z,d in((-.90,.90,-.10,.20),(-.90,-.02,.115,.18)):
        c=(x0+x1)/2;w=x1-x0;b_(m,'oak',w,2.10,.012,c,1.05,z-d/2+.006,O,.001);[b_(m,'oak',.020,2.10,d,x,1.05,z,O,.002) for x in(x0+.01,x1-.01)]
        for y in np.linspace(.05,2.09,9):b_(m,'oak',w-.04,.018,d-.01,c,y,z,O,.001)
        for y in np.linspace(.05,2.09,9)[:-1]:
            x=x0+.025;C=(.9,.9,.9)
            while x<x1-.06:
                k=rnd.randint(3,9);C=((.92,.90,.84),RD,BL,YL,SG,PK,TQ,(.2,.2,.22),CL)[rnd.randint(9)];h=.17+.02*rnd.rand();u=min(k*.018,x1-.025-x)
                if (d<.19 or x>x0+.88) or d>.19 and x1>.5:
                    b_(m,'matte',u-.002,h,.115,x+u/2,y+.009+h/2,z+d/2-.075,C,.001);[b_(m,'matte',.0012,h-.01,.001,x+.018*i,y+.009+h/2,z+d/2-.0172,tuple(q*.55 for q in C),.0002) for i in range(1,k) if .018*i<u-.004];b_(m,'matte',u-.003,.022,.001,x+u/2,y+.05,z+d/2-.0170,tuple(min(1,q*.5+.5) for q in C),.0002)
                x+=u+.001
    b_(m,'steel',1.8,.014,.02,0,.012,.12,(.8,.8,.8),.002);return m
def parc():   # lockers where parcels wait, with a screen
    m=M();b_(m,'matte',2.30,2.0,.52,0,1.0,-.01,(.88,.88,.86),.006);r=[.30,.30,.42,.42,.52]
    for i in range(4):
        if i==1:
            b_(m,'matte',.55,1.94,.014,-.8625+.575*i,1.0,.252,(.30,.42,.48),.004);b_(m,'black',.34,.26,.010,-.2875,1.42,.262,(.5,.5,.5),.004);b_(m,'glow',.31,.23,.003,-.2875,1.42,.268,(.62,.86,.92),.001);b_(m,'black',.16,.05,.012,-.2875,1.16,.262,(.5,.5,.5),.003);continue
        y=.03
        for j,h in enumerate(r if i%2==0 else r[::-1]):
            b_(m,'matte',.565,h-.012,.014,-.8625+.575*i,y+h/2,.252,((.93,.93,.91),(.93,.93,.91),(.86,.74,.50))[(i*2+j)%3],.004);b_(m,'steel',.014,.07,.012,-.8625+.575*i+.24,y+h/2,.264,(.8,.8,.8),.003);y+=h-.012
    return m
def food():   # food scraps are weighed: a machine with a lid and a small screen
    m=M();b_(m,'steel',.56,1.02,.60,0,.53,0,(.85,.87,.87),.03);b_(m,'matte',.50,.04,.54,0,.02,0,DK,.004);cy(m,'black',.19,.03,(0,1.05,.04),(.5,.5,.5),n=32);cy(m,'steel',.17,.02,(0,1.075,.04),(.9,.9,.9),n=32);b_(m,'steel',.50,.42,.05,0,1.24,-.26,(.85,.87,.87),.012);b_(m,'glow',.20,.13,.004,-.08,1.30,-.233,(.62,.90,.70),.001);b_(m,'matte',.08,.08,.006,.14,1.30,-.232,YL,.003);b_(m,'leafm' if 0 else 'matte',.36,.24,.006,0,.60,.301,(.36,.58,.34),.004)
    for a in(-.35,.35):o=M();su(o,'matte',[[(-.05,0,.0),(0,.0,.045)],[(0,.0,-.045),(.05,0,0)]],(.93,.93,.88));m.merge(o,(a*.12,.60+abs(a)*.02,.3055),rx=pi/2,rz=a)
    return m
def recy():   # five bins: paper, glass, cans, plastic, bottles
    m=M()
    for i,C in enumerate((BL,(.36,.58,.34),GR,YL,CL)):x=-1.0+.5*i;b_(m,'matte',.46,.92,.50,x,.47,0,(.90,.90,.88),.02);b_(m,'matte',.47,.12,.51,x,.98,0,C,.02);[cy(m,'black',.085,.006,(x,1.041,.02),(.2,.2,.2),n=24) if i in(1,2,4) else b_(m,'black',.32,.006,.08 if i==0 else .16,x,1.040,.02,(.2,.2,.2),.002)];b_(m,'matte',.20,.20,.005,x,.62,.2515,C,.003)
    b_(m,'steel',2.5,.05,.03,0,1.50,-.24,(.8,.8,.8),.004)
    for s in(-1,1):T(m,'steel',[(s*1.22,0,-.24),(s*1.22,1.50,-.24)],.016,10,(.8,.8,.8))
    for i,C in enumerate((BL,(.36,.58,.34),GR,YL,CL)):b_(m,'matte',.44,.20,.012,-1.0+.5*i,1.38,-.235,C,.004)
    return m
def shph():   # a towel wound into two ram's horns, as people wear it in the sauna
    m=M();C=(.97,.95,.90)
    L(m,'terry',[(.075,0),(.092,.004),(.100,.03),(.094,.07),(.070,.092),(.0,.098)],(0,0,0),C,28,2)
    for s in(-1,1):
        o=M();P=[(r*cos(t),r*sin(t),0) for t,r in zip(np.linspace(0,5.2*pi,60),np.linspace(.040,.006,60))];T(o,'terry',P,.0115,8,C);m.merge(o,(s*.112,.045,0),ry=pi/2)
    return m
def shps():m=M();b_(m,'oak',.90,.035,.24,0,.017,0,O,.006);[m.merge(shph(),(x,.036,0),ry=a) for x,a in((-.27,.2),(0,-.15),(.28,.1))];return m
def sbed():   # a couch of warm salt blocks
    m=M();b_(m,'oak',.80,.10,1.95,0,.05,0,OD,.01);rnd=np.random.RandomState(2)
    for i in range(4):
        for j in range(10):k=.88+.14*rnd.rand();b_(m,'stonef',.188,.16,.186,-.291+.194*i,.18+.0,-.873+.194*j,(1.05*k,.66*k,.52*k),.012)
    cush(m,.44,.09,.26,(0,.305,-.78),'terry',puff=.02,C=(.96,.94,.88));return m
def vend():   # a cold drinks machine, no names on it
    m=M();b_(m,'gloss',1.0,1.86,.72,0,.95,0,(.30,.46,.56),.02);b_(m,'black',.62,1.28,.01,-.13,1.12,.358,(.35,.35,.35),.006)
    for j in range(5):
        y=.55+.25*j;b_(m,'alu',.58,.008,.10,-.13,y,.40-.055,(.9,.9,.9),.001)
        for i in range(7):C=(RD,YL,SG,BL,PK,TQ,CL)[(i//2+j*2)%7];cy(m,'gloss',.030,.13,(-.37+.08*i,y+.07,.345),C,n=16);cy(m,'steel',.028,.006,(-.37+.08*i,y+.137,.345),(.9,.9,.9),n=16)
    b_(m,'clear',.60,1.26,.006,-.13,1.12,.404,(1,1,1),.002);b_(m,'glow',.60,.02,.02,-.13,1.74,.39,(.9,.96,1),.002);b_(m,'black',.62,.18,.012,-.13,.26,.359,(.3,.3,.3),.01);b_(m,'steel',.20,.62,.010,.34,1.12,.360,(.8,.8,.8),.006);b_(m,'glow',.13,.10,.004,.34,1.32,.367,(.6,.9,.8),.001);[b_(m,'matte',.03,.03,.008,.30+.04*(i%3),1.16-.045*(i//3),.367,W,.003) for i in range(9)]
    return m
def catr():   # a cat tree with a cloud on top
    m=M();b_(m,'loop',.62,.05,.52,0,.025,0,(.92,.88,.80),.01)
    for x,z,h in((-.20,-.12,1.10),(.18,.10,.62),(.20,-.16,1.55)):cy(m,'jute',.045,h,(x,.05+h/2,z),(1,1,1),n=18)
    b_(m,'loop',.42,.05,.36,-.18,1.17,-.10,(.92,.88,.80),.02);b_(m,'loop',.40,.05,.36,.18,.69,.08,SG,.02);b_(m,'loop',.36,.30,.34,-.14,.24,.06,(.92,.88,.80),.03);cy(m,'black',.095,.004,(-.14,.24,.2315),(.2,.2,.2),n=24,rx=pi/2)
    for x,y,r in((.20,1.68,.15),(.06,1.65,.11),(.34,1.65,.11),(.20,1.64,.16)):S(m,'terry',r,(x,y+.02,-.14),(.98,.98,.98),sy=.62,n=16)
    T(m,'cord',[(-.32,1.145,.02),(-.32,.93,.02)],.003,5,(.6,.5,.4));S(m,'terry',.030,(-.32,.905,.02),YL,n=10);return m
def grit():   # a round table with a grill in its middle and a pipe to the ceiling that takes the smoke
    m=M();cy(m,'steel',.24,.05,(0,.025,0),(.7,.7,.7),n=32);cy(m,'steel',.055,.66,(0,.37,0),(.7,.7,.7),n=20);L(m,'oak',[(.165,.70),(.44,.70),(.455,.715),(.455,.735),(.44,.75),(.165,.75)],(0,0,0),O,40);ring(m,'steel',.165,.010,(0,.75,0),(.85,.85,.85),36);cy(m,'black',.158,.05,(0,.705,0),(.4,.4,.4),n=32)
    for i in range(9):x=-.13+.0325*i;l=(.15**2-x*x)**.5;b_(m,'steel',.006,.006,2*l,x,.742,0,(.7,.7,.7),.001)
    for x,z,a in((-.05,.03,.3),(.05,-.04,-.4),(.03,.07,.9)):o=M();b_(o,'matte',.085,.008,.040,0,0,0,(.62,.30,.20),.003);b_(o,'matte',.085,.0085,.010,0,0,.008,(.93,.80,.68),.002);m.merge(o,(x,.751,z),ry=a)
    for a,C in((.5,(.80,.34,.20)),(1.6,(.50,.64,.30)),(2.9,W),(4.1,(.86,.80,.60)),(5.3,(.36,.52,.26))):x,z=.31*cos(a),.31*sin(a);L(m,'ceramic',[(0,0),(.028,0),(.048,.022),(.052,.028),(.044,.024),(0,.012)],(x,.751,z),W,18);S(m,'matte',.036,(x,.768,z),C,sy=.35,n=12)
    L(m,'steel',[(.13,1.32),(.135,1.32),(.06,1.42),(.05,1.44),(.05,2.60),(.045,2.60)],(0,0,0),(.8,.8,.8),24);return m
def stlb():m=M();cush(m,.36,.07,.36,(0,.455,0),'leather',puff=.01);cy(m,'steel',.022,.38,(0,.23,0),(.7,.7,.7),n=14);cy(m,'steel',.17,.024,(0,.014,0),(.7,.7,.7),n=28);cy(m,'steel',.165,.014,(0,.415,0),(.7,.7,.7),n=28);return m
def moon():m=M();L(m,'ceramic',[(0,0),(.075,0),(.082,.018),(.150,.075),(.188,.165),(.186,.215),(.146,.305),(.086,.345),(.084,.365),(.076,.366),(.074,.345),(0,.30)],(0,0,0),(.96,.955,.925),40,3);return m
def lant(w=.42,h=.36):   # a square lamp of paper on a lattice of thin wood, on a cord
    m=M();b_(m,'shade',w-.02,h-.02,w-.02,0,0,0,(1,.96,.88),.004);y=0
    for s in(-1,1):
        for z in(-1,1):b_(m,'oak',.018,h,.018,s*(w-.018)/2,0,z*(w-.018)/2,OD,.002)
        for y in(-1,1):
            b_(m,'oak',w-.036,.018,.018,0,y*(h-.018)/2,s*(w-.018)/2,OD,.002);b_(m,'oak',.018,.018,w-.036,s*(w-.018)/2,y*(h-.018)/2,0,OD,.002)
        for q in(-.12,-.04,.04,.12):b_(m,'oak',.007,h-.03,.008,q*w/.42,0,s*(w-.012)/2,OD,.001);b_(m,'oak',.008,h-.03,.007,s*(w-.012)/2,0,q*w/.42,OD,.001)
        for q in(-.06,.06):b_(m,'oak',w-.03,.007,.008,0,q,s*(w-.012)/2,OD,.001);b_(m,'oak',.008,.007,w-.03,s*(w-.012)/2,q,0,OD,.001)
    T(m,'black',[(0,h/2,0),(0,h/2+.42,0)],.004,6,(.5,.5,.5));cy(m,'oak',.055,.024,(0,h/2+.43,0),OD,n=24);o=M();o.merge(m,(0,-(h/2+.442),0));return o
def cei():m=M();L(m,'shade',[(0,-.075),(.20,-.075),(.235,-.055),(.235,-.02),(0,-.02)],(0,0,0),(1,.97,.90),40);L(m,'oak',[(0,-.02),(.245,-.02),(.250,-.012),(.250,0),(0,0)],(0,0,0),O,40);return m
def crcl():   # a ring of light, like the building
    m=M();ring(m,'glow',.46,.013,(0,-.735,0),(1,.92,.78),60);ring(m,'black',.475,.010,(0,-.722,0),(.5,.5,.5),60)
    for a in(0,2*pi/3,4*pi/3):T(m,'black',[(0,-.02,0),(.475*cos(a),-.715,.475*sin(a))],.0015,4,(.5,.5,.5))
    cy(m,'black',.06,.022,(0,-.011,0),(.5,.5,.5),n=24);return m
def door():m=M();b_(m,'gloss',.26,.18,.018,0,0,.009,W,.008);b_(m,'glow',.20,.115,.002,-.012,.012,.0190,(.55,.70,.78),.001);[b_(m,'matte',.018,.018,.003,.112,.05-.034*i,.0190,GR,.002) for i in range(3)];return m
def tank():   # the building's drinking water: a tank of pressed steel plates on concrete feet
    m=M();[b_(m,'concr',.24,.30,1.62,x,.15,0,(1,1,1),.008) for x in(-1.0,0,1.0)];b_(m,'steel',2.40,1.80,1.60,0,1.20,0,(.80,.83,.85),.01)
    for i in range(3):
        for j in range(2):
            for s in(-1,1):b_(m,'steel',.70,.80,.03,-.80+.80*i,.75+.90*j,s*.812,(.88,.91,.93),.012);b_(m,'steel',.42,.50,.03,-.80+.80*i,.75+.90*j,s*.826,(.84,.87,.89),.012)
    for k in range(2):
        for j in range(2):[b_(m,'steel',.03,.80,.70,s*1.212,.75+.90*j,-.40+.80*k,(.88,.91,.93),.012) for s in(-1,1)]
    for x in(.80,1.04):T(m,'steel',[(x,.05,.90),(x,2.12,.90)],.014,8,(.75,.75,.75))
    for y in np.arange(.3,2.1,.29):T(m,'steel',[(.80,y,.90),(1.04,y,.90)],.011,8,(.75,.75,.75))
    cy(m,'steel',.24,.06,(.5,2.12,.2),(.75,.75,.75),n=28);T(m,'steel',[(-.9,.5,.84),(-.9,.5,.95),(-.9,2.35,.95)],.035,12,(.45,.60,.72),k=0);return m
def pump():   # three pumps on one frame bring the water up to every floor; if one stops the others carry on
    m=M();b_(m,'steel',1.70,.08,.80,0,.10,0,(.30,.42,.52),.006);[b_(m,'rubber',.10,.06,.10,x,.03,z,(.3,.3,.3),.004) for x in(-.75,.75) for z in(-.3,.3)]
    for x in(-.52,0,.52):
        cy(m,'steel',.115,.26,(x,.27,.02),(.80,.82,.84),n=28);cy(m,'steel',.085,.44,(x,.62,.02),(.80,.82,.84),n=28);cy(m,'matte',.10,.30,(x,.99,.02),(.24,.44,.36),n=28);[ring(m,'matte',.101,.005,(x,.87+.04*i,.02),(.20,.38,.31),24,q=4) for i in range(7)];b_(m,'matte',.12,.12,.08,x,1.0,.13,(.24,.44,.36),.01)
        for z in(-.30,.34):T(m,'steel',[(x,.22,.02),(x,.22,z)],.038,12,(.78,.80,.82));ring(m,'steel',.052,.010,(x,.22,z*.62),(.6,.6,.6),20,rx=pi/2)
        S(m,'matte',.034,(x,.28,.21),RD,sy=.4,n=12)
    for z,C in((-.30,(.40,.56,.70)),(.34,(.40,.56,.70))):T(m,'steel',[(-.80,.22,z),(.80,.22,z)],.055,16,C);[cy(m,'steel',.085,.02,(s*.80,.22,z),(.6,.6,.6),n=24,rz=pi/2) for s in(-1,1)]
    T(m,'steel',[(.74,.22,-.30),(.74,2.3,-.30)],.045,14,(.40,.56,.70));b_(m,'matte',.44,.50,.16,-.55,1.45,-.33,(.86,.87,.86),.008);b_(m,'steel',.04,1.30,.04,-.55,.75,-.33,(.5,.5,.5),.004);b_(m,'glow',.16,.10,.004,-.55,1.56,-.248,(.6,.9,.8),.001);[S(m,'glow',.011,(-.66+.055*i,1.42,-.247),((.4,1,.5),(.4,1,.5),(1,.8,.3))[i],n=8) for i in range(3)];return m
def f_(m,mat,w,h,d,x,y,z,C,r=0):   # a plain box, without rounded edges
    V=np.array([(a,b,c) for a in(-w/2,w/2) for b in(-h/2,h/2) for c in(-d/2,d/2)])+(x,y,z)
    for q,n in(((0,1,3,2),(-1,0,0)),((4,6,7,5),(1,0,0)),((0,4,5,1),(0,-1,0)),((2,3,7,6),(0,1,0)),((1,5,7,3),(0,0,1))):P=V[list(q)];m.add(mat,P,np.array([[0,1,2],[0,2,3]]),np.array([(0,0),(1,0),(1,1),(0,1.)]),C,np.tile(np.array(n,float),(4,1)))
def swit(o=0):   # the building's electric cupboards; o: open, with what is really behind such doors
    m=M();G=(.84,.85,.83);Cu=(.72,.38,.20)
    def front(d):   # one door, its middle at 0
        b_(d,'matte',.64,1.84,.012,0,1.06,0,(.88,.89,.87),.004);b_(d,'steel',.02,.14,.03,.27,1.06,.012,(.5,.5,.5),.004);b_(d,'black',.20,.12,.006,0,1.66,.008,(.4,.4,.4),.002);[S(d,'glow',.012,(-.10+.10*k,1.48,.007),((1,.3,.25),(.4,1,.5),(1,.8,.3))[k],n=8) for k in range(3)];[b_(d,'black',.40,.008,.004,0,.30+.03*k,.007,(.4,.4,.4),.001) for k in range(7)]
        t=M();V=np.array([(0,.075,0),(-.065,-.0375,0),(.065,-.0375,0)]);t.add('matte',V,np.array([[0,2,1],[0,1,2]])[:, [0,1,2]],V[:,:2],YL,np.tile((0,0,1.),(3,1)));d.merge(t,(0,1.24,.0085))
    for i in range(3):
        x=-.72+.72*i;d=M();front(d)
        if not o:b_(m,'matte',.71,2.0,.56,x,1.04,0,G,.006);m.merge(d,(x,0,.283));continue
        for s in(-1,1):b_(m,'matte',.02,2.0,.56,x+s*.345,1.04,0,G,.003)
        b_(m,'matte',.67,.06,.56,x,2.01,0,G,.003);b_(m,'matte',.67,.06,.56,x,.07,0,G,.003);b_(m,'matte',.67,1.88,.02,x,1.04,-.27,(.55,.57,.58),.002)
        h_=M();h_.merge(d,(.32,0,0));m.merge(h_,(x-.32,0,.283),ry=-1.75)
        b_(m,'matte',.62,1.78,.012,x,1.04,-.17,(.80,.79,.72),.002)   # the plate everything is fixed to
        if i==0:   # the supply comes in: three thick cables, the main breaker, copper bars
            for k in range(3):
                q=x-.14+.14*k;c=((.18,.12,.09),(.10,.10,.10),(.34,.34,.34))[k];T(m,'plas',[(q,.10,-.06),(q,.30,-.06),(q,.52,-.10),(q,.66,-.10)],.022,10,c);b_(m,'copper' if 0 else 'brass',.05,.62,.010,q,1.52,-.13,Cu,.001);b_(m,'brass',.05,.16,.010,q,.72,-.10,Cu,.001)
                for y in(1.28,1.52,1.76):cX(m,'steel',.012,.02,q,y,-.118,(.6,.6,.6),n=6)
            b_(m,'plas',.46,.40,.17,x,.98,-.08,(.10,.10,.11),.012);b_(m,'plas',.20,.16,.02,x,.98,.012,(.16,.16,.17),.006);b_(m,'plas',.045,.11,.05,x,1.0,.04,(.75,.10,.06),.008);[b_(m,'plas',.52,.03,.05,x,y,-.145,(.55,.16,.10),.004) for y in(1.40,1.64)]
        else:   # rows of breakers on rails, each with its lever and its label, cable ducts between them
            for r in range(5):
                y=1.72-.30*r;f_(m,'steel',.56,.035,.010,x,y,-.155,(.6,.6,.6),.001);f_(m,'plas',.58,.05,.055,x,y-.145,-.135,(.50,.52,.54),.003)
                big=i==2 and r>2;n=5 if big else 13;w=.52/n
                for k in range(n):
                    q=x-.26+w*(k+.5);off=(k*5+r*3+i)%17==0;f_(m,'plas',w-.004,.12 if big else .085,.07,q,y,-.115,(.12,.12,.13) if big else (.86,.86,.83),.003);f_(m,'plas',w*.45,.030,.022,q,y+(-.014 if off else .014),-.074,(.10,.10,.11) if not big else (.80,.45,.10),.003);f_(m,'card',w*.7,.012,.001,q,y-.034,-.0792,(.97,.97,.94),.0002)
                    if k%2==0:T(m,'plas',[(q,y-.04,-.13),(q,y-.09,-.118),(q,y-.125,-.125)],.0045,6,((.20,.28,.62),(.45,.25,.12),(.14,.14,.14))[k//2%3])
    b_(m,'matte',2.16,.08,.52,0,.04,0,DK,.004);return m
import opener;opener.OWN['ko_swi']=lambda:swit(1)
def mchr():   # a massage chair: a deep shell to lie back in
    m=M();C=(1,1,1);b_(m,'gloss',.78,.22,1.0,0,.13,0,DK,.05);cush(m,.50,.16,.62,(0,.42,.08),'leather',puff=.03,C=C);cush(m,.52,.18,.92,(0,.87,-.41),'leather',puff=.04,C=C,rx=-1.0);cush(m,.40,.12,.26,(0,1.205,-.49),'leather',puff=.03,C=C,rx=-1.0);cush(m,.46,.14,.52,(0,.30,.60),'leather',puff=.03,C=C,rx=.55)
    for s in(-1,1):b_(m,'gloss',.13,.42,.86,s*.345,.44,.04,W,.06);cush(m,.12,.08,.62,(s*.345,.68,.06),'leather',puff=.02,C=C);b_(m,'glow',.006,.02,.40,s*.4115,.40,.04,(.5,.8,1),.002)
    return m
def bedk():   # a low bed with a padded back and a shelf beside the pillow
    m=M();b_(m,'oak',1.72,.20,2.12,0,.14,.03,O,.012);b_(m,'oak',1.56,.05,1.90,0,.02,.03,OD,.004);cush(m,1.62,.24,2.02,(0,.35,.03),'cotton',puff=.02,C=(.97,.96,.93));cush(m,1.80,.10,1.36,(0,.475,.42),'cotton',puff=.04);cush(m,1.76,.06,.30,(0,.535,-.20),'cotton',puff=.02,C=(.96,.94,.90))
    for x in(-.40,.40):cush(m,.66,.16,.42,(x,.56,-.74),'cotton',puff=.05,C=(.98,.97,.95),rx=-.25)
    for i in range(4):cush(m,.43,.62,.09,(-.645+.43*i,.75,-1.055),'linen',puff=.02,C=(.80,.76,.68))
    return m
def bedc():   # a child's bed with a rail, and drawers underneath
    m=M();b_(m,'oak',1.04,.34,2.06,0,.19,0,O,.012);[b_(m,'gloss',.018,.26,.98,.523,.20,z,W,.004) for z in(-.51,.51)];cush(m,.94,.18,1.96,(0,.45,0),'cotton',puff=.02,C=(.97,.96,.93));cush(m,1.0,.09,1.24,(0,.56,.34),'cotton',puff=.04);cush(m,.56,.13,.36,(0,.60,-.74),'cotton',puff=.05,C=(.98,.97,.95))
    b_(m,'oak',1.04,.62,.030,0,.66,-1.03,O,.02);b_(m,'oak',.030,.24,1.1,-.505,.60,-.48,O,.012);S(m,'terry',.10,(.26,.70,-.55),(.80,.62,.44),n=14);S(m,'terry',.072,(.26,.83,-.55),(.80,.62,.44),n=14);[S(m,'terry',.026,(.26+s*.055,.89,-.55),(.80,.62,.44),n=8) for s in(-1,1)];return m
def desk_():   # a desk with shelves on top, for homework
    m=M();b_(m,'oak',1.20,.03,.60,0,.735,0,O,.006);[b_(m,'gloss',.03,.72,.56,s*.575,.36,0,W,.004) for s in(-1,1)];b_(m,'gloss',.36,.52,.52,.37,.46,0,W,.004);[b_(m,'gloss',.35,.165,.014,.37,.29+.172*i,.266,(YL,W,SG)[i],.004) for i in range(3)]
    for s in(-1,1):b_(m,'oak',.022,.72,.24,s*.589,1.11,-.175,O,.003)
    for y in(1.10,1.46):b_(m,'oak',1.156,.022,.24,0,y,-.175,O,.003)
    b_(m,'glow',.9,.008,.02,0,1.086,-.08,(1,.93,.80),.001);x=-.55
    for i,(t,h) in enumerate(((.03,.22),(.04,.24),(.025,.20),(.035,.23),(.03,.21),(.03,.24),(.04,.22))):b_(m,'matte',t,h,.16,x+t/2,1.111+h/2,-.19,(RD,BL,SG,YL,TQ,PK,CL)[i],.002);x+=t+.002
    return m
def waist():   # turn on the plate, hold the ring: a machine for the waist, out of doors
    m=M();T(m,'steel',[(0,0,-.05),(0,1.28,-.05)],.045,16,(.30,.52,.42));ring(m,'steel',.34,.018,(0,1.20,-.05),(.92,.72,.26),36);[T(m,'steel',[(.04*cos(a),1.20,-.05+.04*sin(a)),(.34*cos(a),1.20,-.05+.34*sin(a))],.014,8,(.92,.72,.26)) for a in(pi/6,5*pi/6,3*pi/2)]
    for a in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3):x,z=.52*cos(a),-.05+.52*sin(a);T(m,'steel',[(0,.10,-.05),(x,.10,z)],.030,10,(.30,.52,.42));cy(m,'steel',.17,.03,(x,.145,z),(.62,.64,.64),n=28);ring(m,'rubber',.17,.010,(x,.158,z),(.3,.3,.3),28)
    cy(m,'steel',.11,.02,(0,.01,-.05),(.5,.5,.5),n=24);S(m,'steel',.048,(0,1.29,-.05),(.92,.72,.26),n=14);return m
def stride():   # two footboards that swing past each other, like walking on air
    m=M();C=(.30,.52,.42);Y=(.92,.72,.26)
    for s in(-1,1):T(m,'steel',[(s*.42,0,0),(s*.42,1.22,0)],.045,16,C);cy(m,'steel',.10,.02,(s*.42,.01,0),(.5,.5,.5),n=24)
    T(m,'steel',[(-.42,1.18,0),(.42,1.18,0)],.036,14,C)
    for s,z in((-1,.30),(1,-.28)):T(m,'steel',[(s*.20,1.18,0),(s*.20,.20,z)],.022,10,Y);b_(m,'steel',.15,.03,.36,s*.20,.19,z,(.62,.64,.64),.008);[b_(m,'rubber',.13,.006,.02,s*.20,.208,z-.14+.056*i,(.3,.3,.3),.002) for i in range(6)]
    T(m,'steel',[(-.42,1.22,0),(-.36,1.38,.16),(.36,1.38,.16),(.42,1.22,0)],.020,10,Y,k=5);return m
def hoopb():   # a round bench with a pine in the middle
    m=M();L(m,'oak',[(.62,.40),(1.02,.40),(1.03,.41),(1.03,.45),(1.02,.46),(.62,.46)],(0,0,0),O,48);L(m,'gloss',[(.60,0),(.86,0),(.90,.05),(.90,.30),(.98,.40),(.60,.40)],(0,0,0),W,48);cy(m,'soil',.60,.02,(0,.36,0),(1,1,1),n=40);T(m,'bark',[(0,.35,0),(.06,.70,.02),(-.05,1.05,.03),(.08,1.42,0),(.02,1.72,-.02)],.045,9,(1,1,1),k=6);rnd=np.random.RandomState(3)
    for x,y,z,r in((.34,1.10,.10,.30),(-.36,1.32,-.06,.32),(.30,1.56,-.12,.28),(-.04,1.84,.0,.34)):
        T(m,'bark',[(0,y-.10,0),(x*.8,y-.02,z)],.014,6)
        for i in range(300):
            u=rnd.normal(size=3);u/=np.linalg.norm(u);p=np.array([x,y,z])+u*np.array([r,r*.36,r])*rnd.uniform(.6,1);k=.7+.5*rnd.rand();d=np.array([u[0]*.5,.8,u[2]*.5]);d/=np.linalg.norm(d);s=np.cross(d,(rnd.rand(),.1,rnd.rand()));s/=np.linalg.norm(s);V=np.array([p-s*.013,p+s*.013,p+d*.075+s*.003]);m.add('leafm',V,np.array([[0,1,2],[2,1,0]]),V[:,:2],(.075*k,.17*k,.085*k),np.tile(d*.6+u*.4,(3,1)))
    return m
def shoe():   # slippers for guests in a basket
    m=M();b_(m,'jute' if 0 else 'rattan',.42,.20,.30,0,.10,0,(1,1,1),.02)
    for i,C in enumerate((SG,PK,YL,BL)):o=M();cush(o,.09,.022,.25,(0,0,0),'terry',C=C);S(o,'terry',.050,(0,.018,.07),C,sy=.7,n=12);m.merge(o,(-.14+.093*i,.245,0),rx=1.25)
    return m
_n='Seoul modern';_S=['#ffffff','#c9d3c4','#e9dcc3','#e2b9ae','#8fa6b8','#5a6670'];_O=['#ffffff','#e9d2ac','#b98f62','#7d5b3e','#4a3628'];_F=['#cfcac0','#8f9a93','#b9a58a','#5e6a74','#e6dfd0','#b06a4d'];_1=['#ffffff']
add12(_n,'Kitchen',[('ko_kim','Kimchi refrigerator','fridge cold chest ferment two lids '+_k,kim,_1),('ko_jar','Big sauce jar','onggi crock ferment soy chili paste glazed '+_k,jarb,_1),('ko_jas','Small sauce jar','onggi crock ferment glazed '+_k,jars_,_1),('ko_gri','Round table with a grill and smoke pipe','barbecue dining vent '+_k,grit,_O)])
add12(_n,'Outdoors',[('ko_jrs','Sauce jars on a stone platform','onggi terrace jangdokdae ferment '+_k,jart,_1),('ko_pin','Round bench with a pine','planter seat garden '+_k,hoopb,_1)]);add12(_n,'Outdoor sports',[('ko_wai','Waist turner for three','outdoor gym park exercise '+_k,waist,_1),('ko_str','Air walker','outdoor gym park exercise stride '+_k,stride,_1)])
add12(_n,'Tables',[('ko_sob','Small eight-sided tray table','soban floor low dining '+_k,sob,_O),('ko_din','Dining table with rounded edges','four six oak '+_k,dint,_O),('ko_dsk','Homework desk with shelves','child study school '+_k,desk_,_O),('ko_car','Study desk between screens','library reading room carrel lamp '+_k,carr,_O)])
add12(_n,'Beds',[('ko_mat','Floor mattress with a patchwork quilt','bedding yo futon warm floor '+_k,yo,_S),('ko_ma2','Wide floor mattress with a patchwork quilt','bedding yo futon warm floor two '+_k,lambda:yo(1.55),_S),('ko_rol','Bedding folded for the day','quilts pillows stack '+_k,roll,_1),('ko_bed','Low bed with a padded back','queen double '+_k,bedk,_S),('ko_bdc','Child’s bed with drawers','single kids teddy '+_k,bedc,_S)])
add12(_n,'Storage',[('ko_sho','Shoe cupboard with a lit gap','entry hall closet tall '+_k,shoc,_1),('ko_tvc','Long low television bench','media console '+_k,tvc,_O),('ko_com','Rolling shelves full of comic books','bookcase manhwa library '+_k,comi,_O),('ko_par','Parcel lockers','delivery mail lobby '+_k,parc,_1)])
add12(_n,'Seating',[('ko_ben','Entry bench with two cushions','shoes hall seat '+_k,bench_,_O),('ko_sof','Low sofa in soft blocks','couch three '+_k,sofb,_F),('ko_chr','Dining chair with a curved back','oak '+_k,dinc,_F),('ko_sto','Round-base stool','grill bar low '+_k,stlb,['#5b4636','#2f3233','#a3472f','#c9b48f']),('ko_mas','Massage chair','recliner shell relax '+_k,mchr,['#4a3a30','#2f3233','#c8b79a','#7a3b32'])])
add12(_n,'Heating and cooling',[('ko_air','Tall standing air conditioner','cooling tower '+_k,acst,_1),('ko_tan','Water tank of steel plates','building plant drinking water '+_k,tank,_1),('ko_pum','Three water pumps on a frame','building plant booster '+_k,pump,_1),('ko_swi','Electric cupboards for a building','switchgear power plant '+_k,swit,_1)])
add12(_n,'Music',[('ko_kar','Singing machine','karaoke noraebang microphones screen party '+_k,kar,_1),('ko_tam','Tambourine','noraebang jingles party '+_k,tamb,_1)])
add12(_n,'Little things',[('ko_moo','Round white porcelain jar','moon jar vase '+_k,moon,_1),('ko_shp','Three towels wound into ram’s horns','sauna jjimjilbang hat '+_k,shps,_1),('ko_sli','Basket of guest slippers','shoes entry '+_k,shoe,_1)])
add12(_n,'Workshop',[('ko_foo','Machine for food scraps','compost waste recycling weigh '+_k,food,_1),('ko_rec','Five recycling bins under a rail','waste paper glass cans plastic '+_k,recy,_1)]);add12(_n,'Play',[('ko_cat','Cat tree with a cloud on top','scratching post pet '+_k,catr,_1),('ko_ven','Cold drinks machine','vending cans '+_k,vend,['#ffffff','#e2b9ae','#e9dcc3'])])
add12(_n,'Bathroom',[('ko_sal','Couch of warm salt blocks','sauna spa lie '+_k,sbed,_1)])
add12(_n,'Lamps',[('ko_lan','Paper lamp on a wooden lattice','pendant hanji '+_k,lant,_O),('ko_cei','Flat round ceiling lamp','flush close '+_k,cei,_O),('ko_rin','Hanging ring of light','pendant circle '+_k,crcl,_1)],'c');add12(_n,'Electronics',[('ko_doo','Door screen','intercom video entry '+_k,door,_1)],'w')
LAMP.update(ko_lan=(2,1.7),ko_cei=(2,1.9),ko_rin=(2,2.0))
KIT2+=KIT12[K121:]
