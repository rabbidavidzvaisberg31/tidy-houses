"""For the Colombian coffee farmhouse: painted wood, cowhide, cane, coffee tools (kit2's namespace, after kit56). Our own designs of everyday things of the coffee hills."""
K57=len(KIT12);RD,YL,GR,BU,OR,CRM=(.55,.07,.05),(.80,.50,.06),(.05,.25,.13),(.05,.16,.38),(.72,.24,.04),(.88,.84,.74);NW=(.62,.44,.29);HID=(.66,.47,.32);JUT=(.72,.58,.40);BRY=(.60,.04,.03);BEAN=(.17,.09,.055)
def sheet7(m,mat,P,C,th=.004):   # a cloth or hide from a grid of points [i][j][xyz], both sides
    P=np.array(P,float);a,b=P.shape[:2];du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1);N=np.cross(dv,du);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9;I=np.arange(a*b).reshape(a,b);F=[]
    for i in range(a-1):
        for j in range(b-1):F+=[[I[i,j],I[i,j+1],I[i+1,j+1]],[I[i,j],I[i+1,j+1],I[i+1,j]]]
    F=np.array(F);l=np.linalg.norm;u=np.concatenate([[0],np.cumsum(l(np.diff(P[:,b//2],axis=0),axis=1))]);v=np.concatenate([[0],np.cumsum(l(np.diff(P[a//2],axis=0),axis=1))]);UV=np.stack(np.meshgrid(u,v,indexing='ij'),-1).reshape(-1,2)
    c=np.array(C,float);c=c.reshape(-1,3) if c.ndim==3 else c
    for s in(1,-1):
        Q=(P+N*th*s/2).reshape(-1,3);f=F if np.cross(Q[F[0][1]]-Q[F[0][0]],Q[F[0][2]]-Q[F[0][0]])@(N.reshape(-1,3)[F[0][0]]*s)>0 else F[:,::-1];m.add(mat,Q,f,UV,c,(N*s).reshape(-1,3))
def bean7(m,x,y,z,C,s=.006,ry=0.,seed=0):S(m,'matte',s,(x,y,z),C,sy=.7,n=6,sx=1.3)
def heap7(m,x,y,z,w,d,h,C,n,s=.009,seed=1,round_=True):   # a loose heap: a soft mound with single berries or beans on it
    R=np.random.default_rng(seed);g=9;a=np.linspace(-1,1,g);H=lambda u,v:h*max(0,1-(u*u+v*v))**.6 if round_ else h*(1-.18*(u*u+v*v)/2);V=[[(x+u*w/2*(np.sqrt(1-v*v/2) if round_ else 1),y+H(u*(np.sqrt(1-v*v/2) if round_ else 1),v*(np.sqrt(1-u*u/2) if round_ else 1)),z+v*d/2*(np.sqrt(1-u*u/2) if round_ else 1)) for v in a] for u in a];sheet7(m,'matte',V,[c*.8 for c in C])
    for i in range(n):
        u,v=R.uniform(-.92,.92,2)
        if round_ and u*u+v*v>.85:continue
        k=R.uniform(.75,1.25);S(m,'gloss' if C is BRY else 'matte',s,(x+u*w/2,y+H(u,v)+s*.35,z+v*d/2),[c*k for c in C],sy=.8,n=6,sx=1.2)
def cf_tab():   # the leaning cowhide chair of the coffee hills
    m=M();o=M();W=.44
    for x in(-1,1):
        limb(o,'pine',[(x*W/2,0,.19),(x*W/2,.47,.19)],[.044,.044],None,NW,k=0,sq=8);limb(o,'pine',[(x*W/2,0,-.19),(x*W/2,.45,-.19),(x*W/2,.94,-.23)],[.044,.044,.036],None,NW,k=0,sq=8);[b0(o,'pine',.028,.028,.36,x*W/2,y,0,NW,r=.01) for y in(.14,.27)];b0(o,'pine',.036,.036,.38,x*W/2,.425,0,NW,r=.012)
    for z in(-.19,.19):b0(o,'pine',W,.036,.036,0,.425,z,NW,r=.012);b0(o,'pine',W,.028,.028,0,.20,z,NW,r=.01)
    [b0(o,'pine',W+.03,.045,.032,0,y,z,NW,r=.012) for y,z in((.90,-.226),(.60,-.204))]
    U=np.linspace(-1,1,13);V=np.linspace(-1,1,11);col=lambda i,j:(np.array(HID) if np.sin(i*1.1+1.3)*np.cos(j*.9+.4)+.35*np.sin(i*2.3+j*1.7)<.32 else np.array([.90,.86,.78]))
    sheet7(o,'suede' if 0 else 'leather',[[(u*(W/2+.028),.452-.030*(1-u*u)*(1-v*v)-(.028 if abs(u)>.95 or abs(v)>.95 else 0),v*.215) for v in V] for u in U],[[col(i,j) for j in range(11)] for i in range(13)],.006)
    sheet7(o,'leather',[[(u*(W/2+.026),.75+.165*v,-.193-(v*.5+.5)*.028-.022*(1-u*u)*-1*(-1)+(-.03 if abs(u)>.95 else 0)+.022) for v in V] for u in U],[[col(i+4,j+3) for j in range(11)] for i in range(13)],.006)
    for u in np.linspace(-.8,.8,7):
        for y in(.905,.595):S(o,'brass',.007,(u*W/2,y,-.225+.03 if y>.8 else -.20+.03),(1,1,1),n=8)
    m.merge(o,(0,0,0));return m
def cf_ham():   # a hammock with a knotted fringe, hung between two hooks on their own posts
    m=M();L_=2.9;U=np.linspace(-1,1,33);V=np.linspace(-1,1,17);st=[RD,YL,CRM,GR,YL,OR,CRM,BU,CRM,OR,YL,GR,CRM,YL,RD]
    P=[];C_=[]
    for u in U:
        w=.16+.50*(1-abs(u)**2.6);y0=.52+.66*abs(u)**1.9;P.append([(u*1.12,y0+.30*(1-u*u)*v*v+.05*abs(v),v*w) for v in V])
    cc=[[st[min(14,int((v+1)/2*15))] for v in V] for u in U];sheet7(m,'cotton',P,cc,.008)
    for s in(-1,1):
        for v in np.linspace(-.95,.95,11):
            w=.16;T(m,'rope' if 0 else 'cotton',[(s*1.12,.52+.66+.05*abs(v),v*w),(s*1.30,1.40,v*.05),(s*1.40,1.52,0)],.006,5,CRM,k=3)
        T(m,'cotton',[(s*1.39,1.50,0),(s*1.46,1.62,0)],.013,6,CRM);T(m,'black',[(s*1.44,1.60,0),(s*1.47,1.66,0),(s*1.53,1.66,0)],.007,6,(.1,.1,.1));cY(m,'pine',.055,1.80,s*1.57,.05,0,NW,n=16);b0(m,'pine',.62,.07,.10,s*1.42,.035,0,NW,r=.012);b0(m,'pine',.10,.07,.86,s*1.57,.035,0,NW,r=.012);[limb(m,'pine',[(s*1.57,.62,0),(s*1.57,.06,q*.38)],[.045,.045],None,NW,k=0,sq=4) for q in(-1,1)]
    for q in(-1,1):   # netted fringe along both edges
        e=[np.array(P[i][0 if q<0 else -1]) for i in range(3,30)]
        for i in range(0,26,1):
            a,b=e[i],e[i+1];d=.10;p=(a+b)/2+np.array([0,-d,q*.012]);T(m,'cotton',[a,p],.0035,4,YL if i%2 else CRM);T(m,'cotton',[b,p],.0035,4,YL if i%2 else CRM);T(m,'cotton',[p,p-np.array([0,.09,0])],.006,5,YL if i%2 else CRM)
    b0(m,'pine',3.0,.06,.06,0,.03,0,NW,r=.012);return m
def cf_plp():   # hand-cranked machine that takes the skin off coffee cherries
    m=M();[limb(m,'oak',[(x*.20,.62,z*.12),(x*.27,0,z*.19)],[.06,.06],None,NW,k=0,sq=4) for x in(-1,1) for z in(-1,1)];[b0(m,'oak',.50,.05,.035,0,.24,z*.17,NW,r=.006) for z in(-1,1)];b0(m,'oak',.56,.06,.38,0,.64,0,NW,r=.008)
    [b0(m,'enamel',.035,.30,.28,x*.15,.82,0,GR,r=.02) for x in(-1,1)];cX(m,'brass',.095,.26,0,.82,0,(1,1,1),n=28);[cX(m,'brass',.099,.010,x,.82,0,(1,1,1),n=28) for x in np.linspace(-.11,.11,7)]
    H=[(-.17,-.14,1.22),(.17,-.14,1.22),(.17,.14,1.22),(-.17,.14,1.22)];h=[(-.13,-.05,.93),(.13,-.05,.93),(.13,.05,.93),(-.13,.05,.93)]
    for i in range(4):
        a,b,c,d=[np.array([q[0],q[2],q[1]]) for q in(H[i],H[(i+1)%4],h[(i+1)%4],h[i])];sheet7(m,'enamel',[[a+(b-a)*t for t in(0,.5,1)],[d+(c-d)*t for t in(0,.5,1)]],GR,.006)
    heap7(m,0,1.13,0,.30,.22,.07,BRY,110,.010,3,False);o=M();cX(o,'black',.012,.12,0,0,0,(.1,.1,.1),n=12);ring(o,'enamel',.20,.014,(0,0,0),GR,n=36,rx=pi/2);[o.merge(b0q7(.36),(0,0,0),rz=a) for a in(0,pi/3,2*pi/3)];cZ(o,'pine',.016,.10,.17,.03,.06,NW,n=12);m.merge(o,(.235,.82,0),ry=pi/2)
    sheet7(m,'enamel',[[(x,.72-.10*t,.10+.20*t) for x in np.linspace(-.12,.12,4)] for t in(0,.5,1)],GR,.005);b0(m,'enamel',.24,.03,.006,0,.755-.0,.09,YL,r=.002);cY(m,'steel',.13,.17,0,0,.34,(.8,.8,.78),n=28);heap7(m,0,.165,.34,.22,.22,.03,(.80,.72,.52),40,.009,5);return m
def b0q7(l):
    q=M();b0(q,'enamel',l,.018,.012,0,0,0,GR,r=.003);return q
def cf_sak():   # two sacks of green coffee, one open with a scoop
    m=M()
    def sack(x,z,h,ry,s,op):
        o=M();Y=np.linspace(0,1,15);A=np.linspace(0,2*pi,29);P=[[((.21+.030*np.sin(pi*y))*(1-.10*(y>.9))*np.sign(np.cos(a))*abs(np.cos(a))**.8*(1+.02*np.sin(a*5+y*9+s)),h*y,(.15+.030*np.sin(pi*y))*np.sign(np.sin(a))*abs(np.sin(a))**.8*(1+.02*np.sin(a*4+y*7+s))) for a in A] for y in Y];sheet7(o,'linen',P,JUT,.006)
        [T(o,'linen',[(P[i][k][0]*1.012,P[i][k][1],P[i][k][2]*1.012) for i in range(15)],.0035,4,c) for k,c in((5,GR),(6,GR),(8,RD),(9,RD))]
        if op:T(o,'linen',[(.212*np.sign(np.cos(a))*abs(np.cos(a))**.8,h,.155*np.sign(np.sin(a))*abs(np.sin(a))**.8) for a in np.linspace(0,2*pi,30)],.018,7,JUT);heap7(o,0,h-.06,0,.38,.27,.055,(.50,.50,.36),150,.0075,7)
        else:BW(o,'linen',.36,.09,.26,(0,h+.01,0),JUT,r=.04,puff=.02,seg=.05,seed=3);[T(o,'cotton',[(x_,h+.05,-.03),(x_+.02,h+.062,.03)],.003,4,CRM) for x_ in np.linspace(-.15,.13,9)]
        m.merge(o,(x,0,z),ry=ry)
    sack(-.24,0,.56,.2,1,True);sack(.24,-.05,.66,-.15,2,False);o=M();L(o,'steel',[(0,0),(.03,.004),(.042,.02),(.045,.06),(.041,.06),(.036,.02),(0,.010)],(0,0,0),(1,1,1),n=18,sm=2);cY(o,'pine',.010,.11,.0,-.10,0,NW,n=10);m.merge(o,(-.24,.60,.04),rz=1.9,ry=.5);return m
def cf_bas():   # picker's basket, full of ripe berries, with its waist strap
    m=M();L(m,'rattan',[(0,.0),(.13,.0),(.17,.05),(.20,.16),(.215,.28),(.200,.28),(.185,.16),(.155,.05),(0,.03)],(0,0,0),(1,.92,.8),n=36);[ring(m,'rattan',r,.010,(0,y,0),(.8,.6,.4),n=36,q=6) for r,y in((.21,.28),(.172,.055))];heap7(m,0,.235,0,.38,.38,.075,BRY,190,.0105,9);[leaf7(m,(.10*np.cos(a),.30,.10*np.sin(a)),a) for a in(.4,2.7,4.4)];T(m,'cotton',[(-.20,.24,.05),(-.26,.10,.12),(-.18,.012,.26),(.05,.010,.31),(.22,.012,.24),(.26,.12,.12),(.20,.24,.05)],.010,5,RD,k=8);return m
def leaf7(m,o,a,s=.075):sheet7(m,'matte',[[(o[0]+np.cos(a)*s*(t-.5)*2-np.sin(a)*s*.42*w*np.sin(pi*min(.98,max(.02,t))),o[1]+.02*np.sin(pi*t),o[2]+np.sin(a)*s*(t-.5)*2+np.cos(a)*s*.42*w*np.sin(pi*min(.98,max(.02,t)))) for w in(-1,0,1)] for t in np.linspace(0,1,7)],(.07,.24,.08),.001)
def cf_tos():   # a drum for roasting coffee over a small gas flame, with a tray for the beans to cool
    m=M();[limb(m,'black',[(x*.24,.86,z*.16),(x*.27,0,z*.22)],[.03,.03],None,(.12,.12,.12),k=0) for x in(-1,1) for z in(-1,1)];b0(m,'black',.62,.03,.44,0,.86,0,(.12,.12,.12),r=.006);b0(m,'black',.56,.02,.38,0,.30,0,(.12,.12,.12),r=.006)
    [b0(m,'black',.03,.40,.30,x*.24,1.06,0,(.12,.12,.12),r=.01) for x in(-1,1)];cX(m,'copper' if 0 else 'brass',.165,.42,0,1.10,0,(.95,.62,.42),n=36);[cX(m,'brass',.169,.014,x,1.10,0,(1,1,1),n=36) for x in(-.19,.19)];cX(m,'black',.012,.66,.04,1.10,0,(.1,.1,.1),n=10);b0(m,'black',.012,.17,.022,.36,1.02,0,(.1,.1,.1));cX(m,'pine',.016,.10,.42,.95,0,NW,n=12);L(m,'brass',[(.03,0),(.03,.06),(.10,.16),(.095,.16),(.02,.06)],(-.05,1.25,0),(.95,.62,.42),n=24);T(m,'steel',[(-.26,1.12,-.06),(-.36,1.2,-.06),(-.36,1.75,-.06)],.035,10,(.75,.75,.75),k=6);T(m,'black',[(-.12,.90,0),(.12,.90,0)],.014,6,(.12,.12,.12));[S(m,'glow',.010,(x,.925,0),(.25,.45,1.),sy=1.8,n=8) for x in np.linspace(-.11,.11,6)]
    L(m,'steel',[(0,0),(.20,0),(.22,.02),(.225,.075),(.217,.075),(.21,.025),(0,.015)],(0,.31,0),(.85,.85,.84),n=36);heap7(m,0,.33,0,.38,.38,.028,BEAN,130,.009,4);sheet7(m,'steel',[[(x,.985-.12*t,.17+.13*t) for x in(-.09,0,.09)] for t in(0,.5,1)],(.85,.85,.84),.005);return m
def cf_try():   # beans drying in a shallow wooden bed on legs, with a rake
    m=M();[b0(m,'pine',1.60,.12,.03,0,.72,z*.42,NW,r=.006) for z in(-1,1)];[b0(m,'pine',.03,.12,.84,x*.785,.72,0,NW,r=.006) for x in(-1,1)];b0(m,'linen',1.55,.008,.82,0,.685,0,CRM);[limb(m,'pine',[(x*.70,.70,z*.36),(x*.70,0,z*.36)],[.05,.05],None,NW,k=0) for x in(-1,1) for z in(-1,1)];[b0(m,'pine',1.38,.04,.03,0,.25,z*.36,NW,r=.006) for z in(-1,1)]
    R=np.random.default_rng(3);U=np.linspace(-.76,.76,25);V=np.linspace(-.395,.395,22);sheet7(m,'matte',[[(u,.700+.012*np.sin(v*50),v) for v in V] for u in U],(.62,.55,.38),.003)
    for i in range(150):u,v=R.uniform(-.75,.75),R.uniform(-.39,.39);k=R.uniform(.8,1.25);S(m,'matte',.0085,(u,.703+.012*np.sin(v*50),v),(.72*k,.64*k,.44*k),sy=.7,n=6,sx=1.3)
    o=M();cX(o,'pine',.012,1.0,.5,0,0,NW,n=10);b0(o,'pine',.03,.05,.30,0,-.01,0,NW,r=.006);[b0(o,'pine',.02,.05,.018,0,-.045,z,NW,r=.004) for z in np.linspace(-.13,.13,7)];m.merge(o,(-.15,.78,0),rz=.10,ry=.5);return m
def cf_cup():   # painted cupboard: open shelves with painted plates above, two doors below
    m=M();W,D=1.10,.44;B7,E7=BU,OR;b0(m,'paint' if 0 else 'matte',W,.80,D,0,.46,0,B7,r=.008);b0(m,'matte',W+.06,.04,D+.05,0,.88,.0,E7,r=.010);b0(m,'matte',W+.02,.07,D+.02,0,.035,0,E7,r=.008)
    for s in(-1,1):
        b0(m,'matte',W/2-.05,.64,.018,s*W/4,.47,D/2+.009,E7,r=.006);b0(m,'matte',W/2-.15,.52,.010,s*W/4,.47,D/2+.020,B7,r=.006);b0(m,'matte',.17,.17,.010,s*W/4,.47,D/2+.028,YL,r=.003,rz=pi/4);b0(m,'matte',.10,.10,.010,s*W/4,.47,D/2+.034,CRM,r=.003,rz=pi/4);S(m,'brass',.014,(s*.045,.52,D/2+.030),(1,1,1),n=12);b0(m,'matte',.035,1.12,.28,s*(W/2-.018),1.46,-.07,B7,r=.006)
    b0(m,'matte',W,1.12,.02,0,1.46,-.20,CRM);[b0(m,'matte',W-.04,.028,.27,0,y,-.07,B7,r=.005) for y in(1.24,1.60)];[b0(m,'matte',W-.07,.012,.012,0,y+.06,.045,E7,r=.004) for y in(1.24,1.60)];b0(m,'matte',W+.08,.05,.34,0,2.03,-.06,E7,r=.012);upr(m,'matte',[(-W/2,2.05),(W/2,2.05),(W/2,2.10),(.34,2.12),(.20,2.20),(0,2.24),(-.20,2.20),(-.34,2.12),(-W/2,2.10)],.07,.022,B7,r=.004);b0(m,'matte',.07,.07,.01,0,2.14,.085,YL,r=.002,rz=pi/4)
    for y in(1.254,1.614):
        for i,x in enumerate((-.36,-.02,.32)):o=M();plate7(o,.115,(i+(y>1.5)*2)%4);m.merge(o,(x,y+.115,-.135),rx=-.22)
    [L(m,'gloss',[(0,0),(.030,0),(.038,.03),(.040,.075),(.036,.075),(.033,.03),(0,.008)],(x,.90,.02),c,n=18,sm=2) for x,c in((-.40,CRM),(-.29,CRM),(-.345,CRM))];L(m,'gloss',[(0,0),(.055,0),(.085,.06),(.080,.13),(.045,.18),(.050,.21),(.043,.21),(.036,.17),(0,.16)],(.34,.90,-.02),CRM,n=26,sm=2);[ring(m,'gloss',.0845,.005,(.34,.90+y,-.02),c,n=26,q=5) for y,c in((.065,GR),(.10,YL))];return m
def plate7(o,r,k):   # a painted plate standing up, facing +z
    q=M();L(q,'gloss',[(0,.004),(r*.62,.004),(r*.70,.014),(r,.020),(r*.995,.013),(r*.70,.004),(r*.62,-.004),(0,-.004)][::-1],(0,0,0),CRM,n=30);o.merge(q,(0,0,0),rx=pi/2);a,b,c=((BU,YL,GR),(RD,YL,GR),(GR,OR,BU),(OR,BU,GR))[k]
    for i in range(14):t=i*2*pi/14;disc5(o,'gloss',r*.86*np.cos(t),r*.86*np.sin(t),.0185,r*.055,a if i%2 else b,n=8)
    flower5(o,0,0,.0060,r*.34,a);[disc5(o,'gloss',r*.50*np.cos(t),r*.50*np.sin(t),.0065,r*.10,c,n=8) for t in np.arange(6)*pi/3+.5]
def cf_pls():   # five painted plates for the wall
    m=M()
    for i,(x,y,r) in enumerate(((0,0,.17),(-.30,.13,.12),(.30,.13,.12),(-.28,-.17,.125),(.28,-.17,.125))):o=M();plate7(o,r,i%4);m.merge(o,(x,y,.010))
    return m
def cf_fog():   # raised hearth for cooking with wood: brick and cement, an iron plate with rings, a warm clay pot and a kettle
    m=M();W,D=1.30,.70;b0(m,'matte',W,.72,D,0,.36,0,(.86,.80,.68),r=.02);b0(m,'terra',W+.05,.07,D+.05,0,.75,0,(.62,.30,.18),r=.012);b0(m,'black',.80,.02,.46,-.16,.795,.03,(.12,.11,.10),r=.004);[ring(m,'black',r,.006,(x,.806,.03),(.2,.2,.2),n=30,q=6) for x in(-.36,.04) for r in(.13,.085)]
    b0(m,'black',.34,.24,.02,-.30,.52,D/2+.004,(.12,.11,.10),r=.012);b0(m,'glow',.24,.035,.008,-.30,.44,D/2+.015,(1.,.42,.10),r=.004);S(m,'brass',.014,(-.17,.54,D/2+.025),(1,1,1),n=10);b0(m,'black',.34,.40,.02,.30,.32,D/2+.004,(.09,.08,.07),r=.012)
    [cZ(m,'walnut',r,.22,x,y,D/2-.02,(.45,.34,.25),n=12) for x,y,r in((.20,.16,.045),(.30,.16,.05),(.40,.16,.042),(.25,.24,.045),(.35,.24,.046),(.30,.32,.04))];cY(m,'steel',.07,1.55,.52,.78,-.20,(.35,.33,.32),n=20);cY(m,'steel',.078,.03,.52,1.2,-.20,(.35,.33,.32),n=20)
    L(m,'terra',[(0,0),(.09,0),(.135,.05),(.145,.11),(.12,.17),(.128,.19),(.115,.19),(.105,.165),(0,.15)],(-.36,.81,.03),(.52,.25,.15),n=30,sm=2);L(m,'terra',[(.125,0),(.09,.03),(.02,.045),(.018,.065),(0,.07)],(-.36,1.0,.03),(.52,.25,.15),n=30,sm=2);[T(m,'terra',[(-.36+s*.135,.95,.03),(-.36+s*.185,.95,.03),(-.36+s*.185,.90,.03),(-.36+s*.14,.89,.03)],.012,7,(.52,.25,.15),k=5) for s in(-1,1)]
    L(m,'enamel',[(0,0),(.095,0),(.10,.02),(.085,.12),(.055,.17),(.06,.18),(0,.20)],(.05,.81,.03),RD,n=30,sm=2);S(m,'enamel',.016,(.05,1.02,.03),RD,n=10);T(m,'enamel',[(.05+.09,.87,.03),(.05+.15,.95,.03),(.05+.17,.99,.03)],.014,8,RD,k=5);T(m,'enamel',[(.05-.07,.96,.03),(.05-.15,.96,.03),(.05-.14,.87,.03),(.05-.095,.85,.03)],.009,7,RD,k=5)
    for i in range(9):S(m,'orange' if 0 else 'matte',.028,(.38+.05*(i%3),.81+.02*(i//6),.10+.05*(i//3)),((.80,.50,.06),(.36,.50,.10),(.80,.50,.06))[i%3],n=10,sy=.9) if i<6 else None
    return m
def cf_hat():   # two straw hats and a woven shoulder bag on a painted peg board
    m=M();b0(m,'matte',.90,.13,.022,0,0,.011,GR,r=.006);b0(m,'matte',.84,.02,.006,0,.045,.024,YL,r=.002);[T(m,'pine',[(x,-.02,.02),(x,.0,.09)],.011,8,NW) for x in(-.30,0,.30)]
    for x,y,c in((-.30,-.06,BEAN),(0,-.04,(.07,.07,.08))):
        o=M();L(o,'rattan',[(.165,.012),(.150,.0),(.090,.006),(.082,.075),(.070,.105),(.035,.112),(0,.098)],(0,0,0),(1.2,1.05,.75),n=30,sm=2);L(o,'rattan',[(0,.092),(.034,.106),(.064,.100),(.076,.072),(.086,.0),(.150,-.004),(.165,.009)],(0,0,0),(1.1,.95,.68),n=30,sm=2);L(o,'matte',[(.0905,.008),(.0905,.030)],(0,0,0),c,n=30);L(o,'matte',[(.092,.008),(.090,.030)],(0,0,0),c,n=30);m.merge(o,(x,y-.05,.045),rx=pi/2-.12)
    P=[];n=17
    for i,v in enumerate(np.linspace(0,1,9)):P.append([((.13+.02*np.sin(pi*v))*np.sign(np.cos(a))*abs(np.cos(a))**.7+.30,-.24-.24*v,.055+.035*np.sin(a)*(1-.5*v)) for a in np.linspace(0,2*pi,25)])
    sheet7(m,'wool',P,[[(CRM,RD,CRM,BU,YL,BU,CRM,RD,CRM)[i]]*25 for i in range(9)],.005);[T(m,'wool',[(.30+s*.12,-.25,.055),(.30+s*.05,-.08,.06),(.30,.0,.075)],.010,6,RD,k=5) for s in(-1,1)];return m
def cf_col():   # coffee dripping through a cloth filter into an enamel jug, two small cups
    m=M();b0(m,'pine',.30,.022,.17,0,.011,0,NW,r=.006);cY(m,'pine',.011,.37,-.12,.012,-.04,NW,n=12);T(m,'pine',[(-.12,.36,-.04),(.0,.36,.0)],.009,8,NW);ring(m,'steel',.052,.004,(.03,.36,.02),(1,1,1),n=26);L(m,'cotton',[(.052,.0),(.046,-.05),(.026,-.12),(0,-.145),(.022,-.115),(.041,-.05),(.047,.0)][::-1] if 0 else [(0,-.145),(.026,-.12),(.046,-.05),(.052,.0),(.047,.0),(.041,-.05),(.0,-.02)],(.03,.36,.02),(.80,.66,.48),n=24);L(m,'enamel',[(0,0),(.055,0),(.058,.01),(.050,.10),(.052,.13),(.047,.13),(.044,.10),(0,.09)],(.03,.022,.02),CRM,n=26,sm=2);ring(m,'enamel',.052,.004,(.03,.152,.02),BU,n=26);T(m,'enamel',[(.075,.13,.02),(.115,.13,.02),(.11,.07,.02),(.082,.05,.02)],.006,6,BU,k=6)
    for x,z in((-.055,.05),(.115,.065)):L(m,'enamel',[(0,0),(.020,0),(.026,.02),(.028,.045),(.025,.045),(.022,.02),(0,.006)],(x,.022,z),CRM,n=20);ring(m,'enamel',.0268,.002,(x,.067,z),BU,n=20);cY(m,'gloss',.024,.002,x,.057,z,(.10,.045,.025),n=18)
    return m
def cf_bed(w=1.50):   # painted bed: turned spindles in two colors
    m=M();l=2.06
    for z,h in((-1,1.12),(1,.74)):
        Z=z*(l/2-.03)
        for x in(-1,1):L(m,'matte',[(0,0),(.030,0),(.040,.06),(.032,.12),(.044,.16),(.044,.34),(.032,.38),(.040,.44),(.030,h-.12),(.044,h-.08),(.036,h-.03),(.046,h+.01),(.030,h+.05),(0,h+.06)],(x*(w/2+.035),0,Z),BU,n=16,sm=1)
        b0(m,'matte',w+.02,.075,.045,0,h-.10,Z,BU,r=.014);b0(m,'matte',w+.02,.06,.04,0,.50,Z,BU,r=.012);k=11
        for i in range(k):x=(i-(k-1)/2)*w/k;H=h-.13-.53;L(m,'matte',[(.010,0),(.014,H*.1),(.022,H*.30),(.012,H*.42),(.020,H*.5),(.012,H*.58),(.022,H*.70),(.014,H*.9),(.010,H)],(x,.53,Z),(YL,OR)[i%2],n=10,sm=1)
        if z<0:upr(m,'matte',[(-w/2+.05,h-.07),(w/2-.05,h-.07),(w/2-.22,h+.02),(.24,h+.06),(0,h+.14),(-.24,h+.06),(-w/2+.22,h+.02)],Z,.030,OR,r=.006);flower5(m,0,h+.03,Z+.017,.045,CRM);[flower5(m,s*.22,h-.01,Z+.017,.030,YL) for s in(-1,1)]
    [b0(m,'matte',.035,.14,l-.10,x*(w/2+.02),.36,0,BU,r=.008) for x in(-1,1)];b0(m,'oak',w,.03,l-.12,0,.31,0,NW);BW(m,'cotton',w-.03,.20,l-.13,(0,.43,0),CRM,r=.07,puff=.012,seg=.10)
    q=[YL,CRM,RD,GR,CRM,OR,BU,CRM]
    for i in range(8):BW(m,'cotton',w+.02,.05,(l*.66)/8+.004,(0,.545,-.40+(i+.5)*(l*.66)/8),q[i],r=.02,puff=.006,seg=.10,seed=i)
    for x in(-w/4,w/4):BW(m,'cotton',w/2-.06,.16,.42,(x,.585,-l/2+.30),(1,1,1),r=.075,puff=.05,seg=.07,seed=7)
    return m
def cf_tip():   # a small twelve-string guitar on the wall
    m=M();o=M();A=np.linspace(0,2*pi,41)[:-1];pr=lambda t:(np.sin(t)*(.145 if np.cos(t)<0 else .112)*(1-.20*np.exp(-((np.cos(t)-.12)/.28)**2)),np.cos(t)*(.215));Q=[pr(t) for t in A][::-1];upr(o,'oak',Q,.008,.075,(.62,.36,.20),r=.006);upr(o,'oak',[(x*.955,y*.965) for x,y in Q],.0815,.004,(.95,.72,.46),r=.001);disc5(o,'matte',0,.045,.0868,.040,(.05,.03,.02),n=26);ring(o,'matte',.046,.004,(0,.045,.0868),BEAN,n=30,rx=pi/2);b0(o,'walnut',.12,.018,.010,0,-.11,.091,(.4,.25,.16),r=.003);b0(o,'walnut',.048,.36,.022,0,.36,.083,(.35,.22,.14),r=.006);b0(o,'oak',.066,.15,.018,0,.60,.072,(.62,.36,.20),r=.006,rx=-.18)
    [b0(o,'brass',.046,.0022,.002,0,.20+.030*i*(1-.012*i),.0945,(1,1,1),r=.0004) for i in range(11)];[T(o,'steel',[(x,-.11,.0975),(x,.53,.0965),(x*1.3,.62,.085)],.0007,3,(1,1,1)) for x in np.linspace(-.019,.019,8)];[S(o,'brass',.007,(s*.040,.55+.025*i,.072),(1,1,1),n=8) for s in(-1,1) for i in range(5)];b0(m,'pine',.10,.14,.02,0,.42,.010,NW,r=.006);[T(m,'pine',[(s*.040,.42,.02),(s*.040,.43,.115)],.008,7,NW) for s in(-1,1)];m.merge(o,(0,-.12,.0));return m
_k='colombian coffee farm south america'
add12('Coffee farm','Seating',[('cf_tab','Leaning cowhide chair','wood dining porch '+_k,cf_tab),('cf_ham','Striped hammock with a knotted fringe','porch garden lounge '+_k,cf_ham,['#ffffff','#e8b84a','#7fa9b8','#b85a45','#86a386'])])
add12('Coffee farm','Kitchen',[('cf_plp','Hand-cranked coffee pulper','machine cherries '+_k,cf_plp),('cf_tos','Coffee roaster with a drum','machine beans '+_k,cf_tos),('cf_try','Coffee beans drying in a raised bed','tray rake '+_k,cf_try),('cf_fog','Wood-burning kitchen hearth','cook stove fire pot kettle '+_k,cf_fog),('cf_col','Coffee dripping through a cloth filter','cups jug '+_k,cf_col)])
add12('Coffee farm','Storage',[('cf_cup','Painted cupboard with plates','hutch dresser dishes '+_k,cf_cup)])
add12('Coffee farm','Little things',[('cf_sak','Two sacks of green coffee','burlap beans '+_k,cf_sak),('cf_bas','Picking basket of ripe coffee cherries','berries harvest '+_k,cf_bas)])
add12('Coffee farm','Beds',[('cf_bed','Painted bed with turned spindles','double queen bright '+_k,cf_bed,['#ffffff','#e8b84a','#7fa9b8','#b85a45','#86a386']),('cf_bd2','Narrow painted bed with turned spindles','single twin bright '+_k,lambda:cf_bed(.95),['#ffffff','#e8b84a','#7fa9b8','#b85a45','#86a386'])])
add12('Coffee farm','Wall art',[('cf_pls','Five painted plates','wall flowers '+_k,cf_pls),('cf_hat','Straw hats and a woven bag on pegs','rack hooks '+_k,cf_hat)],'w')
add12('Coffee farm','Music',[('cf_tip','Small twelve-string guitar on a wall hook','folk instrument tiple '+_k,cf_tip)],'w')
LAMP.update(cf_fog=(0,.4));KM57={'cf_bed':'cotton','cf_bd2':'cotton','cf_ham':'cotton'};KIT2+=KIT12[K57:]
