"""Made for the treehouse (runs in kit2's namespace, after kit40): forked branches tied with rope, painted planks, canvas, leaves, lanterns, things for looking far. All our own drawing; no weapons, no writing."""
BKA=(.46,.33,.235);BK2=(.36,.255,.18);PL1=(1.0,.80,.56);PL2=(.86,.66,.45);RP1=(.86,.74,.54);LF1=(.20,.36,.12);LF2=(.30,.46,.16);LF3=(.14,.28,.10);IR1=(.075,.07,.068);BR1=(.72,.52,.24)
WT1=['#ffffff','#c9a27a','#8a6a4c','#a9b8a0','#8fb0b5'];FT1=['#4f7a5a','#c98a3a','#3f6f86','#b5563f','#e2d6b8','#6a5a86','#5a6a4a'];PT1=['#5f8f72','#e0b04a','#4f8aa3','#c9654a','#efe6cf','#7d6f9c','#8aa05a'];BKT=['#ffffff','#b98f6a','#7a6656','#d8c2a2']
def br1(m,p,r,C=BKA,k=5,n=9,mat='oak'):   # a branch; r: one radius or a list
    p=np.array(p,float);d=np.abs(p[-1]-p[0]);u=(0,0,1) if d[2]<max(d[0],d[1])*1.2 else (1,0,0);w=[2*q for q in np.atleast_1d(r)];return limb(m,mat,[tuple(q) for q in p],w if len(w)>1 else w[0],None,C,up=u,k=k if len(p)>2 else 0,n=n,sq=2.05)
def knob1(m,p,r,C=PL1):S(m,'oak',r,p,C,sy=.6,n=8)
def lash1(m,p,q,r,n=4,t=.0055,C=RP1):   # rope wound round a pole at p, the pole running along q
    p,q=np.array(p,float),np.array(q,float);q/=np.linalg.norm(q);u=np.cross(q,(0,1,0) if abs(q[1])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(q,u);a=np.linspace(0,2*pi*n,n*9+1);T(m,'cord',[tuple(p+q*((x/(2*pi*n)-.5)*n*t*2.0)+(u*np.cos(x)+v*np.sin(x))*(r+t*.6)) for x in a],t,5,C)
def rope1(m,a,b,r=.009,sag=.0,C=RP1,n=6):a,b=np.array(a,float),np.array(b,float);T(m,'cord',[a,b] if sag==0 else [tuple(a+(b-a)*t-np.array([0,sag*4*t*(1-t),0])) for t in np.linspace(0,1,9)],r,n,C)
def lv1(m,p,a,l=.09,C=LF1,e=.5,w=None,sh='oval'):leaf(m,p,a,e,l,w or l*.55,C,.8,sh,4,.2,ns=2)
def plk1(m,w,h,d,c,C=PL1,n=5,ax='x',mat='oak',g=.004):   # a board made of planks side by side
    for i in range(n):
        s=(i-(n-1)/2)/n;C_=tuple(q*(1+.07*((i*5)%3-1)) for q in C);b=(w/n-g,h,d) if ax=='x' else (w,h/n-g,d) if ax=='y' else (w,h,d/n-g);o=(c[0]+(s*w if ax=='x' else 0),c[1]+(s*h if ax=='y' else 0),c[2]+(s*d if ax=='z' else 0));BW(m,mat,*b,o,C_,r=.003,uvrot=(ax=='x' and h>max(w/n,d)))
LP1=[(0,-.5),(.16,-.38),(.27,-.16),(.27,.08),(.17,.30),(0,.52),(-.17,.30),(-.27,.08),(-.27,-.16),(-.16,-.38)]
def cut1(m,x,y,z,s,C=(.05,.04,.03),rz=0):o=M();fan8(o,'oak',(0,0,0),[(q[0]*s,q[1]*s) for q in curve([(p,v,0) for p,v in LP1+[LP1[0]]],3)[:-1]],C);pbx(o,'oak',.006,s*.8,.001,(0,0,.001),tuple(q*3 for q in C));m.merge(o,(x,y,z),rz=rz)   # a leaf cut through a board
def mush1(m,x,z,h,R,C=(.72,.17,.12),y=0,dots=True,mat='gloss',st=(.93,.88,.76)):
    L(m,'ceramic' if mat!='velvet' else 'linen',[(0,0),(R*.42,0),(R*.50,h*.06),(R*.36,h*.30),(R*.30,h*.66),(R*.34,h*.74),(0,h*.74)],(x,y,z),st,n=16,sm=3);L(m,mat,[(0,h*.70),(R*.80,h*.68),(R,h*.72),(R*.97,h*.80),(R*.74,h*.93),(R*.36,h*.99),(0,h)],(x,y,z),C,n=24,sm=3)
    if dots:
        for i in range(8):a=i*2.4;q=.25+.62*((i+.5)/8)**.6;S(m,mat,R*.085*(1.2-.4*q),(x+R*q*np.cos(a),y+h*(1.-.21*q**2.4),z+R*q*np.sin(a)),(.95,.92,.84),sy=.45,n=8)
# ---------- seats
def thsof(w=1.95,n=3):
    m=M();d=.84
    for s in(-1,1):
        x=s*(w/2-.05);br1(m,[(x,0,d/2-.08),(x+s*.02,.30,d/2-.10),(x-s*.01,.62,d/2-.06)],[.034,.030,.026]);br1(m,[(x,0,-d/2+.12),(x+s*.015,.40,-d/2+.10),(x-s*.02,.98,-d/2+.0)],[.036,.031,.022]);br1(m,[(x+s*.012,.34,-d/2+.10),(x+s*.06,.60,-d/2+.16),(x+s*.02,.62,.05),(x-s*.0,.60,d/2+.03)],[.018,.022,.025,.022])
        for y,z in((.30,d/2-.10),(.30,-d/2+.11),(.60,d/2-.07)):lash1(m,(x+s*.008,y,z),(0,1,0),.031)
        br1(m,[(x,.27,-d/2+.05),(x,.28,d/2-.04)],.028);br1(m,[(x-s*.02,.90,-d/2+.02),(x-s*.10,1.05,-d/2-.02),(x-s*.09,1.16,-d/2-.03)],[.015,.011,.006]);[lv1(m,(x-s*.09,1.12+.02*k,-d/2-.03),k*2.1,.10,(LF1,LF2,LF3)[k%3]) for k in range(3)]
    for z,y in((d/2-.08,.27),(-d/2+.11,.27),(-d/2+.03,.90)):br1(m,[(-w/2-.05,y,z),(0,y+.012,z+.01),(w/2+.05,y,z)],[.026,.030,.026])
    [rope1(m,(x,.29,-d/2+.10),(x,.29,d/2-.08),.007) for x in np.arange(-w/2+.12,w/2-.08,.09)];[rope1(m,(x,.30,-d/2+.10),(x,.90,-d/2+.035),.007) for x in np.arange(-w/2+.12,w/2-.08,.12)]
    q=(w-.16)/n
    for i in range(n):x=(i-(n-1)/2)*q;cush(m,q-.012,.15,d-.16,(x,.375,.02),'canvas',puff=.035);cush(m,q-.03,.42,.14,(x,.64,-d/2+.165),'canvas',puff=.05,rx=-.14)
    for s,C in((-1,(.86,.62,.25)),(1,(.35,.50,.38))) if n>1 else ():
        o=M();upr(o,'linen',[(a*.46,b*.42) for a,b in LP1],-.045,.09,C,.04);T(o,'cord',[(0,-.18,.047),(0,.18,.047)],.004,5,tuple(c*.6 for c in C));m.merge(o,(s*(w/2-.28),.63,.02),rx=-.25,ry=-s*.45,rz=s*.35)
    return m
def thchr():
    m=M();w,d=.50,.48
    for s in(-1,1):br1(m,[(s*.22,0,.21),(s*.215,.24,.20),(s*.22,.46,.20)],[.023,.020,.018]);br1(m,[(s*.21,0,-.22),(s*.205,.45,-.20),(s*.185,.96,-.29)],[.024,.021,.015]);br1(m,[(s*.215,.20,.20),(s*.21,.21,-.21)],.013);br1(m,[(s*.22,.44,.23),(s*.205,.44,-.22)],.018);lash1(m,(s*.22,.44,.20),(0,1,0),.020,3);lash1(m,(s*.205,.44,-.20),(0,1,0),.022,3)
    for z,y in((.20,.44),(-.20,.44),(.20,.22),(-.22,.60),(-.275,.90)):br1(m,[(-.24,y,z),(0,y+.012,z),(.24,y,z)],[.013,.016,.013])
    [rope1(m,(x,.455,-.20),(x,.455,.20),.0075) for x in np.linspace(-.18,.18,16)];[rope1(m,(-.20,.462,z),(.20,.462,z),.0075) for z in np.linspace(-.17,.17,14)]
    br1(m,[(0,.61,-.225),(.01,.75,-.25),(0,.90,-.275)],[.013,.011,.009]);[br1(m,[(0,.68+.0*s,-.24),(s*.06,.78,-.25),(s*.11,.90,-.275)],[.009,.008,.007]) for s in(-1,1)];return m
def thstu(R=.20,h=.44):m=M();mush1(m,0,0,h,R*1.02,(1,1,1),mat='velvet');return m
def thbch(w=1.35):   # a thick plank with a wavy edge on two forked trunks
    m=M();a=np.linspace(0,2*pi,40)[:-1];slab(m,'oak',[(w/2*np.sign(np.cos(t))*abs(np.cos(t))**.35,.17*np.sign(np.sin(t))*abs(np.sin(t))**.5*(1+.10*np.sin(3*t+1))) for t in a],.40,.055,PL1,.014)
    for s in(-1,1):
        for z in(-1,1):br1(m,[(s*(w/2-.18),0,z*.15),(s*(w/2-.21),.20,z*.06),(s*(w/2-.24),.41,z*.09)],[.036,.030,.024])
        br1(m,[(s*(w/2-.20),.16,-.10),(s*(w/2-.20),.17,.10)],.020)
    br1(m,[(-w/2+.20,.165,0),(0,.19,.02),(w/2-.20,.165,0)],[.020,.024,.020]);return m
def thleaf(drop=2.25):   # a seat shaped like a curled leaf, hung from the ceiling
    m=M();cy(m,'black',.05,.012,(0,-.012,0),IR1);ring(m,'black',.022,.005,(0,-.034,0),IR1,rx=pi/2);nu,nv=22,16;top=-drop+1.45;P=[];N0=[]
    rope1(m,(0,-.05,0),(0,top+.10,-.30*0),.012)
    for i in range(nu+1):
        t=i/nu;y=top-t*1.45;sp=np.array([0,y+(.0),-.36*np.sin(t*pi*.92)-.0]);z=(-.42*np.sin(pi*min(1,t*1.25))+(.95*max(0,t-.62)**1.15*2.2));yy=top-1.32*np.sin(min(1,t*1.18)*pi/2)+(.05*max(0,t-.8)*2);W=.46*np.sin(pi*(t*.86+.07))**.75
        for j in range(nv+1):s=j/nv*2-1;P.append((s*W*(1-.10*s*s),yy+.13*s*s*W/.46,z+.30*abs(s)**1.8*W/.46*(1-t*.55)))
    P=np.array(P);i,j=np.meshgrid(np.arange(nu),np.arange(nv),indexing='ij');a=(i*(nv+1)+j).ravel();F=np.r_[np.c_[a,a+1,a+nv+2],np.c_[a,a+nv+2,a+nv+1]];N=smooth(P,F);U=np.c_[P[:,0],P[:,1]+P[:,2]]*1.
    if N[(nu//3)*(nv+1)+nv//2][2]<0:F=F[:,::-1];N=-N
    m.add('linen',np.r_[P+N*.006,P-N*.006],np.r_[F,F[:,::-1]+len(P)],np.r_[U,U],(1,1,1),np.r_[N,-N]);E=lambda j:[tuple(P[k*(nv+1)+j]) for k in range(0,nu+1)]
    for e in(0,nv):T(m,'rattan',E(e),.013,7,(.95,.78,.55))
    T(m,'rattan',[tuple(P[k*(nv+1)+nv//2]-N[k*(nv+1)+nv//2]*.012) for k in range(nu+1)],.012,7,(.95,.78,.55))
    for k in range(3,nu-2,3):
        for e in(-1,1):T(m,'cord',[tuple(P[(k+(q+1)//2 if 0 else k)*(nv+1)+nv//2+e*q]-N[k*(nv+1)+nv//2+e*q]*.010) for q in range(nv//2+1)],.005,5,(.95,.80,.58))
    q=P[0*(nv+1)+nv//2];rope1(m,(0,top+.10,0),tuple(q),.010);[rope1(m,(0,top+.10,0),tuple(P[7*(nv+1)+e]),.007) for e in(0,nv)];c=P[14*(nv+1)+nv//2];cush(m,.46,.10,.40,(0,c[1]+.10,c[2]+.14),'canvas',C=(.90,.80,.58),puff=.04,rx=.10);return m
def thswi(drop=2.10):
    m=M();[(cy(m,'black',.035,.010,(s*.22,-.010,0),IR1,n=16),ring(m,'black',.017,.004,(s*.22,-.026,0),IR1,rx=pi/2,n=18),rope1(m,(s*.22,-.03,0),(s*.21,-drop+.02,0),.011),S(m,'cord',.021,(s*.21,-drop-.025,0),RP1,n=10)) for s in(-1,1)];BW(m,'oak',.54,.032,.21,(0,-drop+.016,0),PL1,r=.012);return m
def thham():   # a hammock on a frame of two bent trunks
    m=M();X=1.32
    for s in(-1,1):br1(m,[(s*.10,.055,0),(s*.75,.07,0),(s*1.25,.50,0),(s*(X+.06),1.16,0)],[.045,.050,.045,.030]);br1(m,[(s*.62,.045,-.46),(s*.62,.06,0),(s*.62,.045,.46)],[.034,.040,.034]);lash1(m,(s*.62,.10,0),(1,0,0),.045,3)
    lash1(m,(0,.055,0),(1,0,0),.050,8);nu,nv=26,10;P=[]
    for i in range(nu+1):
        s=i/nu*2-1;x=s*.95;y=.42+.42*s*s;W=.40*(1-.30*s**4)
        for j in range(nv+1):t=j/nv*2-1;P.append((x,y+.14*t*t*(1-.3*s*s),t*W))
    P=np.array(P);i,j=np.meshgrid(np.arange(nu),np.arange(nv),indexing='ij');a=(i*(nv+1)+j).ravel();F=np.r_[np.c_[a,a+1,a+nv+2],np.c_[a,a+nv+2,a+nv+1]];N=smooth(P,F)
    if N[len(N)//2][1]<0:F=F[:,::-1];N=-N
    m.add('canvas',np.r_[P+N*.004,P-N*.004],np.r_[F,F[:,::-1]+len(P)],np.r_[P[:,[0,2]],P[:,[0,2]]],(1,1,1),np.r_[N,-N])
    for s,k in((-1,0),(1,nu)):
        e=P[k*(nv+1):k*(nv+1)+nv+1];T(m,'oak',[tuple(q) for q in e],.013,7,PL1);[rope1(m,tuple(e[q]),(s*(X-.06),1.03,0),.0055,.01) for q in range(0,nv+1,1)];rope1(m,(s*(X-.06),1.03,0),(s*(X+.01),1.06,0),.012);lash1(m,(s*(X+.022),1.06,0),(s*.12,1,0),.034,3)
    cush(m,.36,.13,.48,(-.66,.68,0),'linen',C=(.92,.84,.64),puff=.05,rz=-.45);return m
def thbag():m=M();slab(m,'canvas',[(a*1.55,b*1.35) for a,b in curve([(*q,) for q in LP1+[LP1[0]]],4)[:-1]],0,.17,(1,1,1),.075);T(m,'cord',[(0,.172,-.55),(0,.176,0),(0,.172,.55)],.006,5,RP1);[T(m,'cord',[(0,.175,z),(s*.17,.174,z+.13)],.004,5,RP1) for z in(-.40,-.15,.10,.32) for s in(-1,1)];return m
# ---------- tables
def trunk1(m,h,R,n=4,s=1.,seed=1):   # a forked trunk that spreads up and down to carry a top
    g=rnd(seed);br1(m,[(0,h*.06,0),(.012*s,h*.35,.01),(0,h*.60,0)],[.085*s,.062*s,.070*s],n=12)
    for i in range(n):a=i*2*pi/n+.5;c,q=np.cos(a),np.sin(a);br1(m,[(.0,h*.30,0),(c*R*.35,h*.10,q*R*.35),(c*R*.80,.012,q*R*.80)],[.050*s,.036*s,.020*s]);br1(m,[(c*.01,h*.45,q*.01),(c*R*.38,h*.72,q*R*.38),(c*R*.92,h-.01,q*R*.92)],[.050*s,.036*s,.022*s])
def thtab(w=1.9,d=.94):
    m=M();h=.735;[(lambda o,s:(trunk1(o,h-.045,.36,4,1.05,2+s),m.merge(o,(s*(w/2-.46),0,0),ry=.3*s)))(M(),s) for s in(-1,1)];br1(m,[(-w/2+.48,.30,0),(0,.33,.03),(w/2-.48,.30,0)],[.032,.036,.032]);plk1(m,w,.042,d,(0,h-.021,0),PL1,6,'z');[BW(m,'oak',.07,.03,d-.10,(s*(w/2-.22),h-.057,0),PL2,r=.004) for s in(-1,1)];return m
def thcof():
    m=M();t=np.linspace(0,2*pi,49)[:-1];rr=.43*(1+.035*np.sin(3*t+.4)+.022*np.sin(5*t));slab(m,'oak',np.c_[rr*np.cos(t),rr*.92*np.sin(t)],.355,.055,BKA,.010);slab(m,'oak',np.c_[rr*.955*np.cos(t),rr*.955*.92*np.sin(t)],.40,.0125,(1.16,.95,.68),.004)
    for q in(.18,.34,.52,.68,.84):T(m,'oak',[(rr[i]*q*np.cos(t[i]),.4128,rr[i]*q*.92*np.sin(t[i])) for i in range(48)]+[(rr[0]*q,.4128,0)],.0014,4,(.62,.44,.27))
    trunk1(m,.36,.28,3,.75,5);return m
def thsid():
    m=M();trunk1(m,.52,.17,3,.52,7);t=np.linspace(0,2*pi,31)[:-1];slab(m,'oak',np.c_[.215*np.cos(t)*(1+.03*np.sin(4*t)),.215*np.sin(t)],.515,.034,PL1,.010);lash1(m,(0,.26,0),(0,1,0),.034,5);return m
def thdsk():   # a plank desk with branch legs, a map pinned under the edge of a shelf
    m=M();w,d=1.15,.58
    for s in(-1,1):br1(m,[(s*(w/2-.07),0,d/2-.07),(s*(w/2-.10),.36,d/2-.10),(s*(w/2-.07),.72,d/2-.08)],[.030,.025,.022]);br1(m,[(s*(w/2-.07),0,-d/2+.06),(s*(w/2-.08),.5,-d/2+.05),(s*(w/2-.06),1.16,-d/2+.05)],[.030,.024,.018]);br1(m,[(s*(w/2-.09),.20,d/2-.09),(s*(w/2-.08),.21,-d/2+.05)],.017);lash1(m,(s*(w/2-.07),.70,-d/2+.05),(0,1,0),.025)
    br1(m,[(-w/2+.08,.205,-d/2+.06),(0,.22,-d/2+.06),(w/2-.08,.205,-d/2+.06)],.018);plk1(m,w,.034,d,(0,.735,0),PL1,4,'z');BW(m,'oak',.46,.095,d-.16,(.24,.668,.02),PL2,r=.004);pn0(m,.45,.09,.24,.622,d/2-.055,PL2,None,False,.012,'oak');br1(m,[(.18,.667,d/2-.03),(.24,.672,d/2-.015),(.30,.667,d/2-.03)],.008)
    BW(m,'oak',w-.06,.022,.16,(0,1.10,-d/2+.09),PL1,r=.004);[pbx(m,'oak',.010,.12,.14,(x,1.17,-d/2+.09),PL2) for x in(-.18,.12)];[pbx(m,('paper','linen','paper','leather')[i%4],.024,.125-.012*(i%3),.10,(-.47+.028*i,1.172-.006*(i%3),-d/2+.085),[(.42,.52,.36),(.70,.34,.22),(.80,.68,.40),(.28,.40,.50)][i%4]) for i in range(9)];[cy(m,'paper',.013,.20,(.20+.03*i,1.125+.0*i,-d/2+.09),(.86,.78,.60),n=10,rz=.12*(i-1)) for i in range(4)]
    S(m,'brass',.030,(.42,1.14,-d/2+.09),BR1,n=12);return m
# ---------- storage
def thshl(w=.95,h=1.95):   # shelves strung between two ladders of branches
    m=M();d=.32
    for s in(-1,1):
        [br1(m,[(s*(w/2),0,z*d/2),(s*(w/2-.012),h*.5,z*d/2+.008),(s*(w/2),h,z*d/2)],[.024,.021,.017]) for z in(-1,1)];[br1(m,[(s*w/2,y,-d/2-.03),(s*w/2,y+.006,d/2+.03)],.013) for y in np.linspace(.15,h-.12,6)]
    for y in np.linspace(.15,h-.12,6)[:]:plk1(m,w+.07,.022,d-.02,(0,y+.024,0),PL1,3,'z');[lash1(m,(s*w/2,y,z*d/2),(0,1,0),.022,2,.0045) for s in(-1,1) for z in(-1,1)]
    br1(m,[(-w/2,.30,-d/2-.014),(0,h*.5,-d/2-.02),(w/2,h-.25,-d/2-.014)],.011);[lv1(m,(-w/2+.02,h-.02,-d/2),k*1.7,.10,(LF1,LF2)[k%2]) for k in range(4)];return m
def thtre():   # a bookcase shaped like a tree
    m=M();h=1.95;BW(m,'oak',.62,.05,.30,(0,.025,0),BKA,r=.01);br1(m,[(0,.03,-.05),(.02,.6,-.05),(-.015,1.25,-.05),(.0,h,-.05)],[.075,.060,.048,.026],n=12)
    for i,(s,y,l) in enumerate([(-1,.40,.44),(1,.62,.48),(-1,.86,.50),(1,1.10,.46),(-1,1.34,.42),(1,1.55,.36)]):
        br1(m,[(0,y-.20,-.05),(s*l*.40,y-.10,-.03),(s*(l+.05),y-.018,.0)],[.034,.026,.014]);BW(m,'oak',l,.026,.25,(s*(l/2+.03),y,.02),PL1,r=.006);pbx(m,'oak',.018,.17,.22,(s*(l+.02),y+.095,.02),PL2)
        x=s*.075
        for k in range(5):q=(k*7+i*3)%5;e=.026+.006*(q%3);b=.15-.014*(q%4);pbx(m,('paper','leather','linen')[(k+i)%3],e,b,.15,(x+s*e/2,y+.013+b/2,.03),[(.35,.48,.36),(.74,.40,.24),(.82,.69,.40),(.27,.40,.50),(.55,.24,.22)][(q+i)%5]);x+=s*(e+.003)
    g=rnd(4)
    for i in range(34):a=i*2.4;r=.30*np.sqrt((i+.5)/34);lv1(m,(r*np.cos(a),h-.02+.16*(1-(r/.3)**2)-.05,-.05+r*.5*np.sin(a)),a,.13,(LF1,LF2,LF3)[i%3],.5-.3*r/.3+.3*g.rand())
    return m
def thcrt(w=.46,d=.34,h=.28):   # open crate with rope handles
    m=M();BW(m,'oak',w-.02,.012,d-.02,(0,.012,0),PL2);[[BW(m,'oak',w,h/3-.012,.012,(0,h/3*(i+.5),z*(d/2-.006)),PL1,r=.003) for z in(-1,1)] for i in range(3)];[[BW(m,'oak',.012,h/3-.012,d-.026,(s*(w/2-.006),h/3*(i+.5),0),PL1,r=.003) for s in(-1,1)] for i in range(3)];[pbx(m,'oak',.024,h-.01,.024,(s*(w/2-.025),h/2,z*(d/2-.025)),PL2) for s in(-1,1) for z in(-1,1)]
    for s in(-1,1):T(m,'cord',[(s*(w/2+.002),h*.80,-.06),(s*(w/2+.030),h*.74,-.05),(s*(w/2+.036),h*.68,0),(s*(w/2+.030),h*.74,.05),(s*(w/2+.002),h*.80,.06)],.0075,6,RP1,k=4)
    return m
def thcub():   # crates stacked into cubbies
    m=M();c=[(-.36,0),(.12,0),(.60-.0,0),(-.12,.42),(.36,.42),(.12,.84)]
    for i,(x,y) in enumerate(c):
        w,h,d=.46,.40,.34;x-=.12;[plk1(m,w,.014,d,(x,y+q,0),PL1,3,'z') for q in(.009,h-.009)];[plk1(m,.014,h-.03,d,(x+s*(w/2-.007),y+h/2,0),PL1,3,'z') for s in(-1,1)];plk1(m,w-.03,h-.03,.010,(x,y+h/2,-d/2+.008),PL2,3,'y')
    lv1(m,(0,1.24,.02),.4,.0001);return m
def thche():   # an explorer's trunk: canvas, leather corners, straps
    m=M();w,h,d=.92,.46,.50;BW(m,'canvas',w,h*.62,d,(0,h*.33,0),r=.012);BW(m,'canvas',w,h*.36,d,(0,h*.83,0),r=.03);[BW(m,'leather',.055,h+.012,d+.014,(s*w*.28,h/2+.012,0),(.55,.33,.19),r=.012) for s in(-1,1)];[BW(m,'leather',w+.010,.020,d+.010,(0,y,0),(.48,.28,.16),r=.006) for y in(.018,h*.645,h*.60)]
    [S(m,'leather',.045,(a*(w/2-.022),y,b*(d/2-.022)),(.48,.28,.16),n=10) for a in(-1,1) for b in(-1,1) for y in(.040,h-.030)];[(pbx(m,'brass',.05,.06,.008,(s*w*.28,h*.56,d/2+.011),BR1),ring(m,'brass',.024,.004,(s*w*.28,h*.50,d/2+.016),BR1,rx=pi/2,n=16,q=5)) for s in(-1,1)];pbx(m,'brass',.075,.075,.010,(0,h*.62,d/2+.006),BR1)
    [T(m,'leather',[(s*(w/2+.004),h*.52,-.08),(s*(w/2+.035),h*.46,-.05),(s*(w/2+.035),h*.46,.05),(s*(w/2+.004),h*.52,.08)],.010,7,(.48,.28,.16),k=4) for s in(-1,1)];return m
def thdrs(w=1.10,h=.86):   # a dresser: branch frame, drawers painted, branch pulls
    m=M();d=.46;[br1(m,[(a*(w/2),0,b*(d/2)),(a*(w/2-.006),h*.5,b*(d/2)),(a*w/2,h-.03,b*d/2)],[.030,.027,.025]) for a in(-1,1) for b in(-1,1)];BW(m,'oak',w-.03,h-.12,d-.03,(0,h/2+.045,0),PL2);plk1(m,w+.10,.036,d+.08,(0,h-.018,0),PL1,3,'z')
    for r in range(3):
        y=.115+.232*r
        for s in((-1,1) if r<2 else (-1,0,1)):q=(w-.08)/(2 if r<2 else 3);x=s*q*(.5 if r<2 else 1);BW(m,'gloss',q-.012,.218,.022,(x,y+.109,d/2-.006),tuple([(1,1,1),(.88,.93,.86),(1.05,1.02,.90),(.80,.88,.84)][(r*2+s+1)%4]),r=.005);br1(m,[(x-.075,y+.105,d/2+.004),(x-.04,y+.115,d/2+.030),(x+.04,y+.108,d/2+.030),(x+.078,y+.112,d/2+.004)],[.007,.008,.008,.006],n=7)
    return m
def thwar(w=1.05,h=1.95):   # wardrobe with leaves cut through its painted doors
    m=M();d=.56;[br1(m,[(a*w/2,0,b*d/2),(a*(w/2-.006),h*.5,b*d/2),(a*w/2,h,b*d/2)],[.034,.030,.026]) for a in(-1,1) for b in(-1,1)];BW(m,'oak',w-.03,h-.17,d-.03,(0,h/2+.02,0),PL2);plk1(m,w+.10,.036,d+.08,(0,h-.03,0),PL1,3,'z')
    for s in(-1,1):
        x=s*(w/4-.012);plk1(m,w/2-.055,h-.26,.022,(x,h/2+.02,d/2-.004),(1,1,1),4,'x','gloss');[BW(m,'gloss',w/2-.06,.06,.012,(x,y,d/2+.012),(.86,.86,.86),r=.003) for y in(.30,h-.30)];cut1(m,x,h*.66,d/2+.0085,.24,rz=s*.35);br1(m,[(s*.035,h*.44,d/2+.006),(s*.045,h*.48,d/2+.040),(s*.040,h*.54,d/2+.040),(s*.035,h*.57,d/2+.006)],[.008,.009,.009,.007],n=7)
    br1(m,[(-w/2,h-.02,d/2),(0,h+.07,d/2),(w/2,h-.02,d/2)],[.018,.024,.018]);[lv1(m,(x,h+.05,d/2),1.57+.8*np.sign(x or 1),.09,(LF1,LF2)[i%2]) for i,x in enumerate((-.22,-.08,.08,.22))];return m
def thnst():   # a stump with a little drawer
    m=M();t=np.linspace(0,2*pi,41)[:-1];L(m,'oak',[(0,0),(.225,0),(.212,.05),(.198,.25),(.202,.47),(0,.47)],(0,0,0),BKA,n=22);slab(m,'oak',np.c_[.20*np.cos(t),.20*np.sin(t)],.465,.016,(1.16,.95,.68),.004);[ring(m,'oak',r,.0013,(0,.4815,0),(.62,.44,.27),n=30,q=4) for r in(.04,.08,.12,.165)];BW(m,'oak',.24,.13,.05,(0,.30,.185),PL1,r=.006);pbx(m,'oak',.222,.112,.002,(0,.30,.2105),PL2);br1(m,[(-.03,.30,.21),(0,.304,.232),(.03,.30,.21)],.007,n=7)
    [br1(m,[(.19*np.cos(a),.06,.19*np.sin(a)),(.24*np.cos(a),.03,.24*np.sin(a)),(.285*np.cos(a),.008,.285*np.sin(a))],[.035,.026,.010]) for a in np.arange(5)*1.257+.2];return m
def thpeg(w=.95):   # a branch on the wall, its twigs the hooks
    m=M();br1(m,[(-w/2,0,.040),(-w*.2,.022,.045),(w*.18,-.006,.042),(w/2,.03,.040)],[.020,.026,.024,.013]);[(BW(m,'oak',.05,.09,.02,(x,0,.010),PL1,r=.005),lash1(m,(x,.006,.042),(1,0,0),.026,3)) for x in(-w*.38,w*.36)]
    for i,x in enumerate(np.linspace(-w*.40,w*.40,6)):br1(m,[(x,-.004,.055),(x+.012*(-1)**i,-.030,.092),(x+.018*(-1)**i,.018,.118)],[.011,.009,.006],n=7);S(m,'oak',.0075,(x+.018*(-1)**i,.019,.118),PL1,n=7)
    [lv1(m,(w/2-.02,.03,.04),a,.085,(LF1,LF2)[i%2]) for i,a in enumerate((-.6,.5,1.4))];return m
def thshw(w=.92,n=2):   # planks slung on ropes from a branch
    m=M();H=.62;br1(m,[(-w/2-.05,H/2-.03,.10),(0,H/2-.018,.105),(w/2+.05,H/2-.03,.10)],[.017,.020,.017]);[BW(m,'oak',.045,.07,.09,(s*w*.33,H/2-.03,.045),PL1,r=.005) for s in(-1,1)]
    for i in range(n):y=H/2-.30*(i+1)+.02;plk1(m,w,.022,.21,(0,y,.110),PL1,2,'z')
    for s in(-1,1):
        x=s*(w/2-.05);lash1(m,(x,H/2-.030,.10),(1,0,0),.017,3)
        for z in(.018,.200):T(m,'cord',[(x,H/2-.04,.10),(x,H/2-.12,.5*(.10+z)),(x,H/2-.27,z),(x,H/2-.30*n-.0,z)],.0065,6,RP1,k=4);[S(m,'cord',.013,(x,H/2-.30*(i+1)-.003,z),RP1,n=8) for i in range(n)]
    return m
def thpkt():   # canvas pockets on a branch
    m=M();w,h=.62,.86;br1(m,[(-w/2-.05,h/2,.025),(0,h/2+.008,.028),(w/2+.05,h/2,.025)],.014);BW(m,'canvas',w,h-.02,.008,(0,-.01,.010),r=.003);[pbx(m,'leather',.03,.05,.003,(x,h/2-.03,.016),(.5,.3,.18)) for x in(-.22,0,.22)]
    for r in range(3):
        for c in range(2 if r else 3):
            q=w/(2 if r else 3);x=-w/2+q*(c+.5);y=h/2-.20-.27*r;BW(m,'canvas',q-.03,.18,.040,(x,y-.05,.030),(.86,.88,.84) if (r+c)%2 else (1,1,1),r=.014);pbx(m,'leather',q-.032,.012,.002,(x,y+.034,.0505),(.5,.3,.18))
            if (r,c) in((0,0),(0,2)):[cy(m,'oak',.0045,.16,(x-.03+.022*k,y-.02,.026),[(.9,.7,.2),(.3,.55,.4),(.8,.35,.25)][k],n=6) for k in range(3)]
            if (r,c)==(1,1):[T(m,'cord',[(x-.06+.014*k,y+.03,.03),(x-.05+.014*k,y+.10,.03),(x+.05-.014*k,y+.10,.03),(x+.06-.014*k,y+.03,.03)],.006,5,RP1,k=4) for k in(0,1)]
    return m
def thnet(w=1.15):   # a little net slung across, for soft toys
    m=M();[(cy(m,'brass',.013,.012,(s*w/2,.13,.006),BR1,rx=pi/2,n=12),ring(m,'brass',.014,.003,(s*w/2,.122,.018),BR1,n=14,q=5)) for s in(-1,1)];n=15;A=[];B_=[]
    for i in range(n):s=i/(n-1)*2-1;W=.17*(1-abs(s)**3);y=.12-.30*(1-s*s);A.append((s*w/2,y+.06*(1-s*s),.02));B_.append((s*w/2,y+.075*(1-s*s),.02+2.0*W))
    T(m,'cord',A,.0045,5,RP1);T(m,'cord',B_,.0055,5,RP1)
    for i in range(n-1):
        for a,b in((i,i+1),(i+1,i)):p,q=np.array(A[a]),np.array(B_[b]);T(m,'cord',[tuple(p+(q-p)*t-np.array([0,.10*4*t*(1-t)*(1-(((i+.5)/(n-1))*2-1)**2),0])) for t in np.linspace(0,1,6)],.0026,4,RP1)
    return m
# ---------- beds
def bd1(m,w,l,y,Q='cotton',C=(1,1,1),z0=0,th=.18):   # mattress, pillows, a quilt sewn with leaves
    BW(m,'linen',w,th,l,(0,y+th/2,z0),(.96,.94,.88),r=.045,seg=.3);BW(m,Q,w+.045,th*.86,l*.70,(0,y+th*.60,z0+l*.155),C,r=.045,seg=.3);BW(m,'linen',w+.05,.035,.20,(0,y+th+.012,z0-l*.20),(.96,.94,.88),r=.014,seg=.2);n=2 if w>1.2 else 1;[cush(m,w/n-.10,.13,.40,((i-(n-1)/2)*w/n,y+th+.05,z0-l/2+.24),'linen',C=(1.05,1.03,.97),puff=.04,rx=.18) for i in range(n)]
    k=0
    for z in np.arange(z0-l*.08,z0+l*.46,.29):
        for i in range(max(2,round(w/.32))):q=max(2,round(w/.32));x=(i-(q-1)/2)*(w-.10)/q;o=M();fan8(o,Q,(0,0,0),[(a*.20,b*.20) for a,b in LP1],[(.80,.88,.62),(1.12,.92,.55),(.62,.78,.62)][k%3],'y');m.merge(o,(x,y+th*1.03+.012,z),ry=.6*(-1)**k+.2*k);k+=1
def thbed(w=1.60,l=2.05):   # four trunks that meet in a leafy roof
    m=M();X,Z=w/2+.07,l/2+.06;H=1.95
    for a in(-1,1):
        for b in(-1,1):br1(m,[(a*X,0,b*Z),(a*(X+.012),.8,b*Z),(a*(X-.02),1.45,b*(Z-.01)),(a*(X-.10),H,b*(Z-.05))],[.048,.040,.034,.022],n=10);br1(m,[(a*X,1.30,b*Z),(a*(X-.16),1.62,b*(Z-.02)),(a*(X-.34),1.86,b*(Z-.04))],[.022,.016,.010]);[br1(m,[(a*X,.05,b*Z),(a*X+.10*np.cos(t),.018,b*Z+.10*np.sin(t))],.018) for t in(.4,2.5,4.6)]
        br1(m,[(a*X,.30,-Z),(a*X,.31,0),(a*X,.30,Z)],.032);br1(m,[(a*(X-.08),H-.05,-Z),(a*(X-.06),H+.01,0),(a*(X-.08),H-.05,Z)],[.018,.022,.018])
    for b,ys in((-1,(.32,.62,1.12)),(1,(.32,.58))):
        for y in ys:br1(m,[(-X,y,b*Z),(0,y+.02+(.05 if y>1 else 0),b*Z),(X,y,b*Z)],[.026,.031,.026])
    [br1(m,[(x,.60,-Z),(x*1.05,.85,-Z),(x*.96,1.14+.03*(1-abs(x)/X),-Z)],[.015,.013,.012]) for x in np.linspace(-X+.16,X-.16,7)];[br1(m,[(-X+.06,H-.03,b*(Z-.05)),(0,H+.05,b*(Z-.05)),(X-.06,H-.03,b*(Z-.05))],[.018,.022,.018]) for b in(-1,0,1)]
    g=rnd(8)
    for i in range(230):
        e=g.randint(5);t=g.uniform(-1,1);p=(t*(X-.10),H+.02+.05*(1-t*t),(-1,0,1)[e]*(Z-.05)) if e<3 else ((-1,1)[e-3]*(X-.07),H-.02,t*(Z-.05));lv1(m,p,g.uniform(0,6.28),g.uniform(.10,.16),(LF1,LF2,LF3)[i%3],g.uniform(-.5,.6))
    BW(m,'oak',w,.03,l,(0,.325,0),PL2);bd1(m,w,l,.34);return m
def thbnk(w=.95,l=1.95):   # two bunks built like a cabin wall, with round portholes and a ladder
    m=M();H=1.72;X,Z=w/2+.05,l/2+.05;y1,y2=.24,1.06
    for a in(-1,1):
        for b in(-1,1):br1(m,[(a*X,0,b*Z),(a*X,H*.5,b*Z),(a*X,H,b*Z)],[.040,.037,.034],n=10)
    for y in(y1,y2):BW(m,'oak',w,.03,l,(0,y+.02,0),PL2);[BW(m,'oak',.030,.15,l+.06,(s*(w/2+.025),y+.05,0),PL1,r=.006) for s in(-1,1)];[BW(m,'oak',w+.02,.15,.030,(0,y+.05,s*(l/2+.02)),PL1,r=.006) for s in(-1,1)];(lambda o:(bd1(o,w-.03,l-.03,y+.035,th=.15),m.merge(o,(0,0,0))))(M())
    for s in(-1,1):   # painted ends with a round hole each
        for y0,h in((y1+.13,.62),(y2+.13,.50)):
            r=.15;cyy=y0+h*.52;n=24;a=np.linspace(0,2*pi,n+1);[pbx(m,'gloss',(w-.02-2*r)/2,h,.020,(q*(r+(w-.02-2*r)/4),y0+h/2,s*Z),(1,1,1)) for q in(-1,1)]
            for q in(-1,1):   # above and below the hole
                P=[(r*np.cos(t),q*r*np.sin(t)) for t in np.linspace(0,pi,13)];T_=y0+h if q>0 else y0
                for i in range(12):
                    (x0,v0),(x1,v1)=P[i],P[i+1];o=M()
                    for z,f in((s*Z+.010,1),(s*Z-.010,-1)):V=np.array([(x0,cyy+v0,z),(x1,cyy+v1,z),(x1,T_,z),(x0,T_,z)]);F=np.array([[0,1,2],[0,2,3]]);nn=np.cross(V[1]-V[0],V[2]-V[0])[2]*f;m.add('gloss',V,F if nn>0 else F[:,::-1],V[:,:2],(1,1,1),np.tile((0,0,float(f)),(4,1)))
            ring(m,'cord',r,.013,(0,cyy,s*Z),RP1,rx=pi/2,n=30)
    for a in(-1,1):br1(m,[(a*X,H-.04,-Z),(a*X,H-.03,0 if a<0 else -.1),(a*X,H-.04,Z if a<0 else .30)],.020)
    br1(m,[(X,y2+.10,.30),(X,H-.03,.30)],.020);[rope1(m,(a*X,y,-Z),(a*X,y,Z if a<0 else .30),.010,.02) for a in(-1,1) for y in(1.36,1.52)]
    for z in(.42,.80):br1(m,[(X+.26,0,z),(X+.15,.7,z),(X+.035,1.40,z)],[.024,.021,.017])
    for i in range(5):y=.20+.225*i;x=X+.255-.22*y/1.40;br1(m,[(x,y,.38),(x,y+.005,.84)],.017);[lash1(m,(x,y,z),(0,1,0),.021,2,.004) for z in(.42,.80)]
    return m
def thhbd(w=1.0,l=1.95):   # a low bed slung on ropes inside a frame of trunks
    m=M();X,Z=w/2+.20,l/2+.02;H=1.70
    for b in(-1,1):
        for a in(-1,1):br1(m,[(a*(X+.10),0,b*Z),(a*(X+.03),.8,b*Z),(a*(X-.12),H,b*Z)],[.042,.037,.028],n=10)
        br1(m,[(-X-.02,H-.07,b*Z),(0,H-.02,b*Z),(X+.02,H-.07,b*Z)],[.026,.031,.026]);br1(m,[(-X-.08,.09,b*Z),(X+.08,.09,b*Z)],.026);[lash1(m,(a*(X-.11),H-.06,b*Z),(0,1,0),.030,4) for a in(-1,1)]
        for a in(-1,1):rope1(m,(a*(w/2-.02),H-.06,b*Z),(a*(w/2+.0),.36,b*(l/2-.06)),.013);lash1(m,(a*(w/2-.02),H-.045,b*Z),(1,0,0),.029,3)
    br1(m,[(0,H-.02,-Z),(0,H+.02,0),(0,H-.02,Z)],.027);plk1(m,w+.05,.05,l,(0,.345,0),PL1,6,'z');[BW(m,'oak',.035,.14,l,(s*(w/2+.03),.36,0),PL1,r=.008) for s in(-1,1)];bd1(m,w-.02,l-.05,.37);return m
# ---------- lamps
def jar1(m,x,y,z,s=1.,lit=True,g=None):   # a jar with little lights in it; y is the foot
    L(m,'clear',[(0,0),(.045*s,0),(.050*s,.008*s),(.050*s,.095*s),(.036*s,.115*s),(.036*s,.128*s)],(x,y,z),(1,1,1),n=16);cy(m,'brass',.039*s,.018*s,(x,y+.124*s,z),BR1,n=16);g=g or rnd(int(abs(x*97+z*31)*10)+1)
    for i in range(7 if lit else 0):a=g.uniform(0,6.28);r=g.uniform(.0,.032)*s;S(m,'glow',.0052*s,(x+r*np.cos(a),y+(.015+.013*i)*s,z+r*np.sin(a)),(1.,.86,.42),n=6)
def thjrs(drop=.80):   # lit jars hung at different heights from a branch
    m=M();[(cy(m,'black',.032,.010,(s*.32,-.010,0),IR1,n=14),rope1(m,(s*.32,-.01,0),(s*.32,-.20,0),.007),lash1(m,(s*.32,-.205,0),(1,0,0),.017,3)) for s in(-1,1)];br1(m,[(-.52,-.20,0),(-.1,-.215,.02),(.2,-.20,-.01),(.52,-.225,0)],[.012,.019,.018,.010]);[lv1(m,(x,-.20,0),a,.08,(LF1,LF2)[k%2]) for k,(x,a) in enumerate(((-.5,3.1),(-.46,2.2),(.5,.2),(.46,1.),(.1,1.5)))]
    for i,(x,z,d) in enumerate(((-.42,.03,.26),(-.24,-.04,.44),(-.06,.04,.32),(.10,-.03,.54),(.26,.03,.36),(.42,-.01,.48))):rope1(m,(x,-.21,z*.2),(x,-.21-d+.10,z),.0032,n=5);jar1(m,x,-.21-d-.05,z,1.05,g=rnd(i+3))
    return m
def thchd(R=.40,drop=.62):   # a ring of twigs with six bulbs
    m=M();cy(m,'black',.05,.014,(0,-.014,0),IR1);[rope1(m,(0,-.02,0),(R*.86*np.cos(a),-drop+.02,R*.86*np.sin(a)),.0055) for a in np.arange(3)*2.0944];g=rnd(6)
    for k in range(4):T(m,'oak',[((R+.022*np.sin(3*a+k*1.6))*np.cos(a),-drop+.024*np.cos(4*a+k*1.9),(R+.022*np.sin(3*a+k*1.6))*np.sin(a)) for a in np.linspace(0,2*pi,37)],.010-.0012*k,6,(BKA,BK2)[k%2])
    for i in range(12):a=i*pi/6+.2;b=a+g.uniform(-.5,.5);br1(m,[(R*np.cos(a),-drop,R*np.sin(a)),((R+.09)*np.cos(b),-drop+.05*(-1)**i,(R+.09)*np.sin(b))],.006,n=5);i%2==0 and lv1(m,((R+.08)*np.cos(b),-drop+.05,(R+.08)*np.sin(b)),b,.08,(LF1,LF2,LF3)[i%3])
    for i in range(6):a=i*pi/3;p=(R*np.cos(a),-drop-.02,R*np.sin(a));cy(m,'brass',.015,.035,(p[0],p[1]-.03,p[2]),BR1,n=12);L(m,'glow',[(0,0),(.018,.006),(.026,.028),(.014,.056),(.010,.064),(0,.064)],(p[0],p[1]-.092,p[2]),(1,.82,.5),n=12,sm=1)
    return m
def thcei():   # a flat woven nest under the ceiling
    m=M();cy(m,'oak',.10,.020,(0,-.020,0),PL2);[T(m,'rattan',[((.045+.155*np.sin(t))*np.cos(a+.9*t),-.022-.125*(1-np.cos(t))*.5,(.045+.155*np.sin(t))*np.sin(a+.9*t)) for t in np.linspace(.35,2.6,9)],.0045,5,(.92,.74,.50)) for a in np.arange(18)*pi/9];[T(m,'rattan',[((.045+.155*np.sin(t))*np.cos(a-.9*t),-.022-.125*(1-np.cos(t))*.5,(.045+.155*np.sin(t))*np.sin(a-.9*t)) for t in np.linspace(.35,2.6,9)],.0045,5,(.80,.62,.40)) for a in np.arange(18)*pi/9];bulb(m,(0,-.075,0),.038);return m
def lan1(m,x,y,z,s=1.):   # a small barn lantern; y is the foot
    L(m,'gloss',[(0,0),(.062*s,0),(.066*s,.010*s),(.060*s,.040*s),(.034*s,.052*s),(0,.052*s)],(x,y,z),(1,1,1),n=20);L(m,'clear',[(.034*s,.052*s),(.048*s,.085*s),(.048*s,.115*s),(.032*s,.150*s)],(x,y,z),(1,1,1),n=18);L(m,'glow',[(0,0),(.010*s,.010*s),(.012*s,.024*s),(.005*s,.045*s),(0,.056*s)],(x,y+.058*s,z),(1.,.74,.36),n=10,sm=1);L(m,'gloss',[(0,.150*s),(.040*s,.150*s),(.036*s,.166*s),(.022*s,.180*s),(.022*s,.196*s),(0,.202*s)],(x,y,z),(1,1,1),n=18)
    [T(m,'gloss',[(x+q*.058*s,y+.020*s,z),(x+q*.068*s,y+.09*s,z),(x+q*.058*s,y+.160*s,z),(x+q*.024*s,y+.176*s,z)],.0045*s,6,(1,1,1),k=4) for q in(-1,1)];T(m,'black',[(x-.062*s,y+.13*s,z),(x-.045*s,y+.22*s,z),(x,y+.255*s,z),(x+.045*s,y+.22*s,z),(x+.062*s,y+.13*s,z)],.0025*s,5,IR1,k=5)
def thlnt():m=M();lan1(m,0,0,0,1.15);return m
def thscn():m=M();BW(m,'oak',.09,.24,.022,(0,.02,.011),PL1,r=.008);br1(m,[(0,.06,.02),(0,.12,.08),(0,.135,.15),(0,.115,.185)],[.013,.011,.009,.006],n=7);lan1(m,0,-.155,.150,.95);return m
def thmsh():m=M();[mush1(m,x,z,h,R,(1,1,1),y=.018,mat='gloss') for x,z,h,R in((0,0,.30,.125),)];L(m,'glow',[(0,0),(.10,.0),(.112,.006),(0,.007)],(0,.222,0),(1.,.84,.56),n=20);[mush1(m,x,z,h,R,(1,1,1),y=.018,dots=False) for x,z,h,R in((.115,.05,.13,.050),(-.095,.075,.10,.040))];t=np.linspace(0,2*pi,25)[:-1];slab(m,'oak',np.c_[.175*np.cos(t)*(1+.04*np.sin(3*t)),.145*np.sin(t)],0,.022,BKA,.007);return m
def thflo():   # three branches tied near the top, a canvas shade
    m=M()
    for i in range(3):a=i*2.0944+.5;c,s=np.cos(a),np.sin(a);br1(m,[(c*.30,0,s*.30),(c*.13,.62,s*.13),(-c*.035,1.28,-s*.035)],[.020,.017,.012])
    lash1(m,(0,1.13,0),(0,1,0),.040,6);cy(m,'brass',.010,.13,(0,1.20,0),BR1,n=10);bulb(m,(0,1.40,0),.036);L(m,'shade',[(.235,1.26),(.235,1.262),(.165,1.53),(.163,1.53),(.232,1.262)],(0,0,0),(1.,.94,.80),n=28);[T(m,'cord',[((.236-.07*q)*np.cos(a),1.262+.268*q,(.236-.07*q)*np.sin(a)) for a in np.linspace(0,2*pi,33)],.0045,5,RP1) for q in(0,1)];return m
def thjar():m=M();jar1(m,0,0,0,1.5,g=rnd(5));T(m,'cord',[(.056*np.cos(a),.180,.056*np.sin(a)) for a in np.linspace(0,2*pi,21)],.004,5,RP1);return m
def thstr(w=1.9):   # bulbs on a cord, pinned at both ends
    m=M();f=lambda t:(t*w-w/2,.12-.24*4*t*(1-t),.035);T(m,'black',[f(t) for t in np.linspace(0,1,25)],.004,5,(.10,.13,.10));[(cy(m,'brass',.010,.035,(s*w/2,.12,0),BR1,rx=pi/2,n=10)) for s in(-1,1)]
    for i in range(9):x,y,z=f((i+.5)/9);cy(m,'black',.011,.026,(x,y-.028,z),(.08,.10,.08),n=10);L(m,'glow',[(0,0),(.012,.005),(.019,.022),(.009,.044),(0,.046)],(x,y-.070,z),(1.,.80,.46),n=10,sm=1)
    return m
# ---------- fire
def thstv(H=2.60):   # a small round stove on a stone pad, its pipe going up to the ceiling
    m=M();t=np.linspace(0,2*pi,33)[:-1];slab(m,'stonef',np.c_[.46*np.cos(t)*(1+.03*np.sin(5*t)),.44*np.sin(t)*(1+.03*np.cos(4*t))],0,.05,(.86,.84,.80),.012);[T(m,'black',[(.13*np.cos(a),.24,.13*np.sin(a)),(.21*np.cos(a),.15,.21*np.sin(a)),(.20*np.cos(a),.05,.20*np.sin(a))],.014,7,IR1,k=4) for a in(.8,2.35,3.93,5.5)]
    L(m,'gloss',[(0,.22),(.13,.22),(.20,.28),(.245,.40),(.25,.52),(.215,.66),(.15,.74),(.15,.76),(0,.76)],(0,0,0),(1,1,1),n=30,sm=2);[ring(m,'black',r,.010,(0,y,0),IR1,n=36) for r,y in((.205,.285),(.222,.645))];cy(m,'black',.19,.018,(0,.755,0),IR1,n=28);o=M();n=22;fan8(o,'black',(0,0,0),[(.125*np.cos(a),.125*np.sin(a)) for a in np.arange(n)*2*pi/n],(.02,.015,.012));ring(o,'black',.125,.014,(0,0,.004),IR1,rx=pi/2,n=30);[S(o,'glow',.018,(x,-.066,.006),(1.,.42,.10),n=7) for x in(-.05,-.015,.022,.058)];flames0(o,0,-.070,-.004,.17);ring(o,'brass',.016,.004,(.150,0,.018),BR1,n=14,q=5);m.merge(o,(0,.46,.252),rx=-.02)
    cy(m,'black',.062,H-.78,(0,.775,-.05),IR1,n=20);[cy(m,'black',.068,.028,(0,y,-.05),(.11,.10,.10),n=20) for y in(1.18,1.78)];cy(m,'black',.115,.018,(0,H-.022,-.05),IR1,n=24);T(m,'black',[(.10,.775,.06),(.10,.80,.06)],.004);return m
def thlog():   # a canvas sling of firewood on two forked sticks
    m=M();[br1(m,[(s*.25,0,z*.17),(s*.235,.24,z*.155),(s*.25,.47,z*.17)],[.018,.016,.012]) for s in(-1,1) for z in(-1,1)];[br1(m,[(s*.24,.40,-.21),(s*.24,.40,.21)],.014) for s in(-1,1)];[br1(m,[(-.25,.06,z*.17),(.25,.06,z*.17)],.012) for z in(-1,1)];n=14;P=[]
    for i in range(n+1):a=pi*i/n;P+=[(-.235*np.cos(a),.40-.29*np.sin(a)**.8,z) for z in(-.145,.145)]
    P=np.array(P);F=[]
    for i in range(n):F+=[[2*i,2*i+1,2*i+3],[2*i,2*i+3,2*i+2]]
    F=np.array(F);N=smooth(P,F);U=np.c_[P[:,2],np.repeat(np.linspace(0,.8,n+1),2)];m.add('canvas',np.r_[P+N*.003,P-N*.003],np.r_[F,F[:,::-1]+len(P)],np.r_[U,U],(1,1,1),np.r_[N,-N])
    for i,(x,y) in enumerate(((0,.165),(-.085,.20),(.088,.20),(-.045,.265),(.045,.27),(-.13,.285),(.132,.285),(0,.345),(-.09,.35),(.09,.35))):r=.042+.004*(i%3);lgk1=br1(m,[(x,y,-.19+.01*(i%3)),(x,y,.19-.012*(i%2))],r,(BKA,BK2)[i%2],n=9);[cy(m,'oak',r*.86,.004,(x,y,q),(1.12,.90,.62),rx=pi/2,n=10) for q in(.19-.012*(i%2),)]
    return m
# ---------- kitchen
def thbas(k='door',w=.60):   # painted plank cabinet with a leaf cut in the door
    m=M();d,h=.60,.90;BW(m,'oak',w,h-.14,d-.03,(0,h/2+.03,-.012),PL2);BW(m,'black',w-.04,.09,d-.10,(0,.05,-.02),(.10,.08,.06));plk1(m,w+.0,.04,d+.03,(0,h-.02,.012),PL1,4,'z');z=d/2-.022
    if k=='door':plk1(m,w-.02,h-.16,.020,(0,h/2+.025,z),(1,1,1),4,'x','gloss');[BW(m,'gloss',w-.03,.055,.010,(0,y,z+.015),(.86,.86,.86),r=.003) for y in(.19,h-.15)];cut1(m,0,h*.52,z+.0115,.20,rz=.35);br1(m,[(w/2-.07,.60,z+.01),(w/2-.065,.64,z+.040),(w/2-.07,.70,z+.040),(w/2-.07,.73,z+.01)],.008,n=7)
    else:
        for i,hh in enumerate((.29,.25,.18)):y=.115+sum((.29,.25,.18)[:i])+hh/2;BW(m,'gloss',w-.02,hh-.012,.022,(0,y,z),[(1,1,1),(.88,.93,.86),(1.05,1.02,.90)][i],r=.005);br1(m,[(-.09,y,z+.01),(-.05,y+.01,z+.036),(.05,y+.004,z+.036),(.09,y+.006,z+.01)],[.007,.009,.009,.006],n=7)
    return m
def thsnk():
    m=thbas('door',.80);cy(m,'terra',.19,.006,(0,.901,.02),(.30,.15,.08),n=28);L(m,'brass',[(.165,.902),(.19,.902),(.205,.912),(.205,.918),(.185,.918),(.170,.907),(.0,.904)],(0,0,.02),(.80,.44,.27),n=30);T(m,'brass',[(0,.90,-.22),(0,1.14,-.22),(0,1.20,-.17),(0,1.20,-.08),(0,1.15,-.05)],.013,9,(.80,.44,.27),k=6);[(cy(m,'brass',.012,.045,(s*.11,.90,-.22),(.80,.44,.27),n=10),T(m,'oak',[(s*.11-.03,.955,-.22),(s*.11+.03,.955,-.22)],.010,7,PL1)) for s in(-1,1)];cy(m,'brass',.012,.045,(0,.90,-.22),(.8,.44,.27),r2=.02,n=12);return m
def thrng():   # a small range with two burners
    m=M();w,d,h=.56,.56,.88;[cy(m,'black',.018,.10,(a*(w/2-.05),0,b*(d/2-.05)),IR1,n=10) for a in(-1,1) for b in(-1,1)];BW(m,'gloss',w,h-.12,d,(0,h/2+.045,0),r=.035);BW(m,'black',w-.02,.012,d-.02,(0,h,0),IR1,r=.005);[(ring(m,'black',r,.007,(x,h+.012,z),(.12,.11,.11),n=26,q=6),cy(m,'black',.035,.012,(x,h+.004,z),(.12,.11,.11),n=16),[pbx(m,'black',.20,.008,.010,(x,h+.020,z),(.12,.11,.11)) if q else pbx(m,'black',.010,.008,.20,(x,h+.020,z),(.12,.11,.11)) for q in(0,1)]) for x,z,r in((-.13,-.10,.085),(.13,.09,.085))]
    BW(m,'gloss',w,.17,.03,(0,h+.08,-d/2+.016),r=.012);z=d/2;BW(m,'gloss',w-.07,.40,.022,(0,.40,z),(.96,.96,.96),r=.016);BW(m,'black',.27,.15,.010,(0,.43,z+.010),(.03,.03,.03),r=.02);T(m,'brass',[(-.19,.57,z+.010),(-.18,.575,z+.045),(.18,.575,z+.045),(.19,.57,z+.010)],.008,7,BR1,k=3);[(cy(m,'oak',.023,.024,(x,.745,z+.012),PL1,rx=pi/2,n=16),pbx(m,'black',.004,.018,.002,(x,.750,z+.026),IR1)) for x in(-.18,-.06,.06,.18)];return m
def thfrg(h=1.42):   # a small round-shouldered refrigerator
    m=M();w,d=.60,.60;[cy(m,'black',.020,.05,(a*(w/2-.07),0,b*(d/2-.08)),IR1,n=10) for a in(-1,1) for b in(-1,1)];BW(m,'gloss',w,h-.05,d-.06,(0,h/2+.025,-.03),r=.075);BW(m,'gloss',w-.012,h-.085,.065,(0,h/2+.025,d/2-.035),r=.030);BW(m,'black',w-.02,.004,.066,(0,h*.70,d/2-.034),(.08,.08,.08),r=.001);[br1(m,[(-w/2+.065,y0,z0),(-w/2+.058,y0+.03,z0+.045),(-w/2+.062,y1-.03,z0+.045),(-w/2+.065,y1,z0)],.012,PL1,n=8) for y0,y1,z0 in((h*.40,h*.64,d/2-.005),(h*.75,h*.89,d/2-.005))];o=M();fan8(o,'brass',(0,0,0),[(a*.09,b*.09) for a,b in LP1],BR1);m.merge(o,(w/2-.11,h*.80,d/2-.0012),rz=-.5);return m
def thupr(w=.80,h=.62):   # an open wall cupboard with a little roof line and hooks
    m=M();d=.30;plk1(m,w-.03,h-.03,.012,(0,0,.008),(1,1,1),5,'x','gloss');[BW(m,'oak',.022,h,d,(s*(w/2-.011),0,d/2),PL1,r=.005) for s in(-1,1)];[BW(m,'oak',w-.04,.022,d-.01,(0,y,d/2),PL1,r=.004) for y in(-h/2+.011,.0,h/2-.011)];br1(m,[(-w/2+.02,-h/2+.075,d-.02),(0,-h/2+.085,d-.012),(w/2-.02,-h/2+.075,d-.02)],.008,n=7);br1(m,[(-w/2+.02,.065,d-.02),(0,.075,d-.012),(w/2-.02,.065,d-.02)],.008,n=7);[T(m,'brass',[(x,-h/2,d-.06),(x,-h/2-.028,d-.06),(x,-h/2-.040,d-.045),(x,-h/2-.028,d-.032)],.0028,5,BR1,k=3) for x in np.linspace(-w/2+.10,w/2-.10,5)];return m
def thpot():   # pans on a branch hung from the ceiling
    m=M();[(cy(m,'black',.030,.010,(s*.36,-.010,0),IR1,n=14),rope1(m,(s*.36,-.01,0),(s*.36,-.38,0),.008),lash1(m,(s*.36,-.385,0),(1,0,0),.021,4)) for s in(-1,1)];br1(m,[(-.52,-.38,0),(0,-.39,.01),(.52,-.375,0)],[.018,.022,.015])
    for i,(x,r) in enumerate(((-.27,.10),(-.05,.08),(.15,.115),(.40,.065))):
        C=[(.80,.44,.27),(.10,.10,.10),(.80,.44,.27),(.42,.58,.50)][i];mt=('brass','black','brass','gloss')[i];T(m,'black',[(x,-.36,0),(x+.0,-.42,.022),(x,-.45,0)],.0035,5,IR1,k=3);BW(m,'black' if mt=='gloss' else mt,.022,.17,.006,(x,-.53,0),tuple(c*.7 for c in C) if mt!='gloss' else IR1,r=.002);o=M();L(o,mt,[(0,0),(r*.86,0),(r,.045),(r*.97,.045),(r*.83,.005),(0,.005)],(0,0,0),C,n=24);m.merge(o,(x,-.61-r,-.018),rx=pi/2)
    return m
def thhrb():   # herbs in tins along a hanging plank
    m=M();w=.66;BW(m,'oak',w,.022,.13,(0,-.10,.068),PL1,r=.005);[(T(m,'cord',[(s*(w/2-.05),.17,.012),(s*(w/2-.05),-.09,.012)],.005,5,RP1),T(m,'cord',[(s*(w/2-.05),.17,.012),(s*(w/2-.05),-.09,.122)],.005,5,RP1),cy(m,'brass',.009,.02,(s*(w/2-.05),.17,0),BR1,rx=pi/2,n=8)) for s in(-1,1)];g=rnd(9)
    for i,x in enumerate((-.21,0,.21)):
        cy(m,'gloss',.048,.095,(x,-.089,.068),[(.95,.80,.42),(.55,.72,.66),(.88,.48,.36)][i],n=20);cy(m,'soil',.044,.004,(x,.004,.068),n=14)
        for k in range(26):a=k*2.4;leaf(m,(x+.02*np.cos(a),.0,.068+.02*np.sin(a)),a,.7+.7*g.rand(),(.10,.13,.09)[i]*g.uniform(.7,1.2),(.035,.012,.045)[i],(LF2,(.28,.40,.26),LF1)[i],.7,('oval','blade','oval')[i],3,ns=2)
    return m
# ---------- bath
def thtub():   # a round tub made like a half barrel
    m=M();R=.56;h=.62;n=26;L(m,'oak',[(0,.05),(R-.045,.05),(R-.040,.055),(R-.005,h-.04),(R-.0,h-.035),(0,h-.08)][:4]+[(R-.045,h-.03)],(0,0,0),PL2,n=48)
    for i in range(n):a=2*pi*i/n;o=M();BW(o,'oak',2*pi*R/n-.004,h,.040,(0,h/2,0),tuple(c*(1+.08*((i*5)%3-1)) for c in PL1),r=.006,uvrot=True);m.merge(o,((R-.012)*np.sin(a),0,(R-.012)*np.cos(a)),ry=a,rx=.0)
    [ring(m,'brass',R+.010,.011,(0,y,0),(.70,.40,.24),n=56) for y in(.12,h-.14)];cy(m,'water',R-.045,.004,(0,h-.13,0),(.72,.90,.92),n=44);T(m,'brass',[(-.22,h-.02,-R+.02),(-.22,h+.20,-R-.0),(-.16,h+.24,-R+.04),(-.10,h+.20,-R+.14)],.013,8,(.80,.44,.27),k=5)
    BW(m,'oak',.34,.030,.26,(R+.15,.24,0),PL1,r=.008);[br1(m,[(R+.15+a*.13,0,b*.09),(R+.15+a*.11,.23,b*.08)],.016) for a in(-1,1) for b in(-1,1)];BW(m,'oak',2*R-.02,.022,.15,(0,h+.010,.10),PL1,r=.006);BW(m,'ceramic',.075,.028,.05,(.18,h+.035,.10),(.90,.86,.70),r=.012);mush1(m,-.16,.10,.06,.030,y=h+.021);return m
def thvan():
    m=M();w,d=.70,.48;[br1(m,[(a*(w/2-.06),0,b*(d/2-.07)),(a*(w/2-.09),.38,b*(d/2-.09)),(a*(w/2-.06),.78,b*(d/2-.07))],[.030,.025,.024]) for a in(-1,1) for b in(-1,1)];plk1(m,w-.08,.022,d-.10,(0,.22,0),PL1,3,'z');plk1(m,w,.040,d,(0,.80,0),PL1,3,'z');L(m,'ceramic',[(0,.822),(.09,.822),(.165,.875),(.200,.945),(.192,.945),(.155,.885),(.08,.835),(0,.832)],(0,0,.02),(1,1,1),n=34,sm=2);T(m,'brass',[(0,.82,-.19),(0,1.05,-.19),(0,1.10,-.15),(0,1.09,-.07)],.012,8,(.80,.44,.27),k=5);cy(m,'oak',.011,.05,(.06,.82,-.19),PL1,n=8)
    [(cyl(m,'terry',.055,.32,(-.15+.115*i,.29,0),None,16,[(.92,.86,.70),(.45,.62,.55),(.85,.60,.35)][i],.01,rx=pi/2) if 0 else cy(m,'terry',.052,.30,(-.15+.115*i,.285,-.15),[(.92,.86,.70),(.45,.62,.55),(.85,.60,.35)][i],rx=pi/2,n=16)) for i in range(3)];return m
def thtoi():
    m=M();L(m,'ceramic',[(0,0),(.115,0),(.120,.03),(.098,.12),(.112,.24),(.175,.36),(.190,.395),(0,.395)],(0,0,.06),(1,1,1),n=28,sm=2,sz=1.) if 0 else L(m,'ceramic',[(0,0),(.115,0),(.120,.03),(.098,.12),(.112,.24),(.175,.36),(.190,.395),(0,.395)],(0,0,.06),(1,1,1),n=28,sm=2);BW(m,'ceramic',.20,.34,.22,(0,.17,-.13),r=.04);t=np.linspace(0,2*pi,41)[:-1];slab(m,'oak',np.c_[.195*np.cos(t),.055+.225*np.sin(t)],.395,.030,PL1,.010);BW(m,'oak',.42,.36,.17,(0,.62,-.245),PL2,r=.008);plk1(m,.43,.35,.012,(0,.62,-.156),(1,1,1),4,'x','gloss');BW(m,'oak',.47,.026,.21,(0,.812,-.24),PL1,r=.006);BW(m,'ceramic',.18,.12,.10,(0,.42,-.20),r=.03);cut1(m,0,.63,-.1495,.13,rz=.4);rope1(m,(.17,.80,-.150),(.17,.60,-.142),.005);S(m,'oak',.017,(.17,.585,-.142),PL1,n=10);return m
def thmir(R=.27):   # round glass in a wreath of twigs
    m=M();a=np.arange(40)*2*pi/40;flatg(m,[(R*np.cos(t),R*np.sin(t)) for t in a],.020);cy(m,'oak',R+.03,.012,(0,0,.0),PL2,rx=pi/2,n=36);g=rnd(3)
    for k in range(5):T(m,'oak',[((R+.018+.016*np.sin(3*t+k*1.3))*np.cos(t),(R+.018+.016*np.sin(3*t+k*1.3))*np.sin(t),.026+.012*np.cos(4*t+k*2.1)) for t in np.linspace(0,2*pi,41)],.0085-.0008*k,6,(BKA,BK2,PL2)[k%3])
    for i in range(16):t=(2.4+.17*i) if i<8 else (5.2+.17*(i-8));p=((R+.03)*np.cos(t),(R+.03)*np.sin(t),.04);o=M();lv1(o,(0,0,0),0,.085,(LF1,LF2,LF3)[i%3],.15);m.merge(o,p,rx=pi/2*.8,rz=t+(.8 if i%2 else -.6))
    return m
def thtow():   # a leaning ladder for towels
    m=M();[br1(m,[(s*.24,0,.14),(s*.225,.75,.00),(s*.20,1.50,-.14)],[.021,.018,.014]) for s in(-1,1)]
    for i,y in enumerate((.32,.66,1.0,1.32)):z=.14-.28*y/1.5;br1(m,[(-.28,y,z),(.28,y,z)],.014);[lash1(m,(s*(.24-.026*y),y,z),(0,1,0),.018,2,.0045) for s in(-1,1)]
    for y,C in((.66,(.45,.62,.55)),(1.0,(.92,.86,.70)),(1.32,(.85,.60,.35))):z=.14-.28*y/1.5;BW(m,'terry',.33,.24,.012,(.0,y-.105,z+.024),C,r=.005);BW(m,'terry',.33,.20,.012,(0,y-.085,z-.024),C,r=.005);BW(m,'terry',.33,.016,.058,(0,y+.018,z),C,r=.007)
    return m
# ---------- walls
def frm1(m,w,h,C=PL2,z=.022):[br1(m,[(-w/2-.03,s*h/2,z),(0,s*h/2+.004,z),(w/2+.03,s*h/2,z)],.012,C,n=7) for s in(-1,1)];[br1(m,[(s*w/2,-h/2-.03,z),(s*w/2,h/2+.03,z)],.012,C,n=7) for s in(-1,1)];[lash1(m,(a*w/2,b*h/2,z+.002),(1,0,0),.014,2,.004) for a in(-1,1) for b in(-1,1)]
def pl1(m,mat,P,z,C):   # a flat patch of any simple shape, by its middle
    fan8(m,mat,(np.mean([p[0] for p in P]),np.mean([p[1] for p in P]),z),[(p[0]-np.mean([p_[0] for p_ in P]),p[1]-np.mean([p_[1] for p_ in P])) for p in P],C)
def thmap(w=.95,h=.66):   # a painted map of woods, a river and a dotted trail
    m=M();pbx(m,'paper',w,h,.004,(0,0,.010),(.90,.81,.62));[pbx(m,'paper',w-.05-2*i*.006,.003,.0008,(0,s*(h/2-.03),.0126),(.45,.33,.20)) for s in(-1,1) for i in(0,)];[pbx(m,'paper',.003,h-.06,.0008,(s*(w/2-.026),0,.0126),(.45,.33,.20)) for s in(-1,1)];g=rnd(12);z=.0128
    R_=[(-.42+.84*t,.10*np.sin(t*7+.4)+.12-.26*t) for t in np.linspace(0,1,30)]
    for i in range(29):(a,b),(c,d)=R_[i],R_[i+1];q=.016+.012*i/29;pl1(m,'paper',[(a,b-q),(c+.002,d-q),(c+.002,d+q),(a,b+q)],z,(.45,.62,.66))
    e=np.arange(18)*2*pi/18;pl1(m,'paper',[(.31+.075*np.cos(t)*(1+.12*np.sin(3*t)),-.17+.055*np.sin(t)) for t in e],z+.0002,(.45,.62,.66))
    for x,y,s in((-.33,.20,.07),(-.26,.215,.055),(-.38,.19,.05),(.30,.20,.065),(.36,.19,.05)):pl1(m,'paper',[(x-s,y-s*.5),(x+s,y-s*.5),(x,y+s*.7)],z+.0004+.0001*s,(.62,.54,.44));pl1(m,'paper',[(x-s*.30,y+s*.34),(x-.1*s,y+.22*s),(x+.1*s,y+.32*s),(x+s*.30,y+s*.34),(x,y+s*.7)],z+.0008,(.96,.94,.88))
    k=0
    while k<46:
        x,y=g.uniform(-.42,.42),g.uniform(-.27,.16)
        if min(np.hypot(x-a,y-b) for a,b in R_)<.055 or np.hypot(x-.31,(y+.17)*1.3)<.10 or np.hypot(x+.10,y+.17)<.075:continue
        s=.020;pl1(m,'paper',[(x-s,y),(x+s,y),(x,y+s*2.1)],z+.0009+.00002*k,[(.30,.44,.26),(.38,.50,.28),(.24,.37,.24)][k%3]);pbx(m,'paper',.004,.010,.0006,(x,y-.005,z+.0008),(.40,.28,.18));k+=1
    [pbx(m,'paper',.014,.005,.0008,(x_,y_,z+.002),(.66,.20,.14)) for x_,y_ in [(-.36+.028*i,-.24+.05*np.sin(i*.55)+.006*i) for i in range(20)]];[pbx(m,'paper',.040,.007,.0008,(.215,-.095,z+.0024),(.66,.20,.14)) if 0 else None];o=M();[pbx(o,'paper',.045,.009,.0009,(0,0,.0002*q),(.70,.18,.12)) if q==0 else pbx(o,'paper',.009,.045,.0009,(0,0,.0002),(.70,.18,.12)) for q in(0,1)];m.merge(o,(.21,-.12,z+.0022),rz=.785)
    pl1(m,'paper',[(-.12,-.185),(-.08,-.185),(-.08,-.155),(-.12,-.155)],z+.0022,(.55,.36,.22));pl1(m,'paper',[(-.13,-.155),(-.07,-.155),(-.10,-.125)],z+.0024,(.40,.24,.15));[pl1(m,'paper',[(-.36,-.20),(-.352,-.17+.0),(-.36,-.12),(-.368,-.17)] if q==0 else [(-.40,-.16),(-.36,-.152),(-.32,-.16),(-.36,-.168)],z+.003+.0002*q,(.30,.22,.16)) for q in(0,1)];frm1(m,w+.02,h+.02);return m
def thlvs(w=.46,h=.60):   # six pressed leaves behind glass
    m=M();pbx(m,'paper',w,h,.006,(0,0,.010),(.93,.90,.82))
    for i in range(6):
        x,y=(-.11,.11)[i%2],(.19,0,-.19)[i//2];C=[(.36,.44,.20),(.72,.40,.16),(.62,.24,.14),(.42,.50,.26),(.80,.60,.22),(.34,.38,.20)][i];o=M()
        if i in(1,4):   # a hand-shaped leaf
            P=[]
            for k in range(5):a=pi/2+(k-2)*.72;l=(.062,.078,.086,.078,.062)[k];P+=[(.028*np.cos(a-.36),.028*np.sin(a-.36)),(l*np.cos(a),l*np.sin(a))]
            P+=[(.028*np.cos(pi/2+2.5*.72),.028*np.sin(pi/2+2.5*.72)),(0,-.015)];fan8(o,'paper',(0,0,0),P,C)
        elif i in(2,5):   # a lobed oak leaf
            t=np.linspace(0,1,15);W=[.034*np.sin(pi*q**.9)*(1+.45*np.cos(q*21)) for q in t];fan8(o,'paper',(0,0,0),[(a,-.075+.16*q) for a,q in zip(W,t)]+[(-a,-.075+.16*q) for a,q in list(zip(W,t))[::-1][1:-1]],C)
        else:fan8(o,'paper',(0,0,0),[(a*.14,b*.15) for a,b in curve(LP1+[LP1[0]],3)[:-1]],C)
        pbx(o,'paper',.0022,.17,.0006,(0,-.018,.0008),tuple(c*.6 for c in C));m.merge(o,(x,y,.0136),rz=.18*(-1)**i)
    pbx(m,'clear',w,h,.002,(0,0,.018),(1,1,1));frm1(m,w+.01,h+.01);return m
def thbir():   # five wooden birds flying up the wall
    m=M()
    for i,(x,y,s) in enumerate(((-.40,-.20,.9),(-.20,-.02,1.05),(.02,-.10,.85),(.20,.13,1.),(.42,.24,.8))):o=M();limb(o,'gloss',[(-.105,0,.03),(-.05,.0,.03),(.02,.008,.035),(.075,.018,.034),(.10,.016,.032)],[.012,.030,.046,.036,.006],[.008,.020,.030,.026,.005],(1,1,1),k=4,n=9);upr(o,'gloss',[(.040,.0),(.055,.045),(.040,.105),(.0,.165),(-.022,.120),(-.036,.060),(-.040,.0)],0,.008,(.84,.88,.86),.003,c=(0,.006,.034));upr(o,'gloss',[(.030,.0),(.075,.060),(.082,.110),(.070,.150),(.035,.110),(.0,.055),(-.020,.0)],0,.006,(.70,.76,.74),.003,c=(.012,.006,.016));upr(o,'gloss',[(-.09,.0),(-.155,.032),(-.135,0),(-.155,-.032)],0,.006,(.80,.84,.82),.002,c=(0,0,.027));S(o,'black',.004,(.072,.024,.049),IR1,n=6);T(o,'brass',[(-.01,0,0),(-.01,0,.03)],.003,5,BR1);m.merge(o,(x,y,0),k=1,rz=.45+.1*(-1)**i) if 0 else m.merge(o,(x,y,0),rz=.40+.12*(-1)**i)
    return m
def thknt(w=.66,h=.46):   # sailor's knots tied on a board
    m=M();plk1(m,w,h,.018,(0,0,.009),(1,1,1),4,'y');k=lambda P,o,s=1.,C=RP1:T(m,'cord',[(o[0]+a*s,o[1]+b*s,.024+c*s) for a,b,c in P],.0075,7,C,k=5);t=np.linspace(0,2*pi,17)
    k([(.050*np.sin(q),.055*np.sin(2*q),.010*np.cos(3*q)) for q in t],(-.20,.10));k([(-.08,0,0),(-.02,.03,.008),(.03,.03,0),(.03,-.03,.010),(-.02,-.03,0),(-.03,.02,.012),(.08,0,0)],(.02,.11));k([(0,-.08,0),(.02,-.02,.008),(.05,.04,0),(0,.08,.004),(-.05,.04,.008),(-.01,-.02,.012),(.03,-.05,.004)],(.22,.09),1.,(.75,.35,.24))
    k([(-.09,.012,0),(-.02,.016,.0),(.035,.02,.008),(.035,-.02,.008),(-.02,-.016,.0),(-.09,-.012,0)],(-.20,-.11),1.,(.40,.55,.50));k([(.09,.012,.008),(.02,.016,.010),(-.035,.02,0),(-.035,-.02,0),(.02,-.016,.010),(.09,-.012,.008)],(-.17,-.11));k([(.045*np.cos(3*q)*(1.2+.4*np.cos(2*q)),.045*np.sin(3*q)*(1.2+.4*np.cos(2*q)),.009*np.sin(5*q)) for q in np.linspace(0,2*pi,40)],(.03,-.11),.9);[T(m,'cord',[(.16,-.09-.017*i,.024),(.28,-.09-.017*i,.024)],.0070,6,RP1) for i in range(4)];T(m,'cord',[(.22,-.075,.030),(.22,-.16,.030)],.010,7,(.75,.35,.24));[S(m,'brass',.007,(a*(w/2-.03),b*(h/2-.03),.019),BR1,n=7) for a in(-1,1) for b in(-1,1)];return m
def thflg(w=1.8,n=9):   # triangles of cloth on a string
    m=M();f=lambda t:(t*w-w/2,.12-.16*4*t*(1-t),.012);T(m,'cord',[f(t) for t in np.linspace(0,1,21)],.004,5,RP1);Q=[(.42,.60,.48),(.90,.68,.30),(.32,.50,.60),(.78,.40,.28),(.92,.88,.76)]
    for i in range(n):(a,b,_),(c,d,_)=f((i+.08)/n),f((i+.92)/n);V=np.array([(a,b,.012),(c,d,.012),((a+c)/2,(b+d)/2-.20,.018)]);N=np.tile((0,0,1.),(3,1));m.add('cotton',np.r_[V,V-(0,0,.001)],np.array([[0,2,1],[3,4,5]]),np.r_[V[:,:2],V[:,:2]],Q[i%5],np.r_[N,-N])
    [cy(m,'brass',.009,.014,(s*w/2,.12,0),BR1,rx=pi/2,n=8) for s in(-1,1)];return m
# ---------- little things
def thtel():   # a brass telescope on a wooden tripod
    m=M();[(limb(m,'oak',[(.30*np.cos(a),.0,.30*np.sin(a)),(.03*np.cos(a),1.02,.03*np.sin(a))],[.020,.032],None,PL2,k=0,n=8),cy(m,'brass',.012,.04,(.297*np.cos(a),0,.297*np.sin(a)),BR1,n=10),T(m,'brass',[(.18*np.cos(a),.42,.18*np.sin(a)),(0,.46,0)],.004,5,BR1)) for a in(.52,2.62,4.71)];cy(m,'brass',.045,.05,(0,1.01,0),BR1,n=20);cy(m,'brass',.016,.09,(0,1.05,0),BR1,n=12);o=M()
    for z,l,r in((-.42,.10,.022),(-.33,.22,.028),(-.12,.26,.035),(.13,.36,.043)):cy(o,'brass' if r!=.035 else 'leather',r,l,(0,0,z),BR1 if r!=.035 else (.42,.24,.14),rx=pi/2,n=22);cy(o,'brass',r+.005,.016,(0,0,z+l-.012),BR1,rx=pi/2,n=22)
    cy(o,'brass',.054,.05,(0,0,.46),BR1,rx=pi/2,n=24);cy(o,'clear',.046,.004,(0,0,.500),rx=pi/2,n=20) if 0 else cy(o,'black',.047,.003,(0,0,.508),(.03,.05,.08),rx=pi/2,n=20);cy(o,'black',.026,.03,(0,0,-.445),IR1,rx=pi/2,n=18);m.merge(o,(0,1.17,0),rx=-.42);S(m,'brass',.022,(.05,1.12,0),BR1,n=10);return m
def thbin():   # field glasses with a strap
    m=M()
    for s in(-1,1):o=M();L(o,'black',[(0,0),(.028,0),(.028,.05),(.020,.075),(.018,.115),(.021,.118),(.021,.135),(0,.135)],(0,0,0),(.09,.10,.09),n=18);cy(o,'brass',.029,.006,(0,.0,0),BR1,n=18);cy(o,'black',.024,.001,(0,-.0008,0),(.10,.06,.16),n=16);m.merge(o,(s*.036,.030,.065),rx=-pi/2)
    BW(m,'black',.03,.020,.045,(0,.034,.0),(.09,.10,.09),r=.006);cy(m,'brass',.009,.02,(0,.04,-.02),BR1,n=10);T(m,'leather',[(-.062,.035,-.02),(-.11,.010,.02),(-.09,.006,.12),(.02,.006,.15),(.12,.006,.09),(.10,.010,.0),(.062,.035,-.02)],.0045,6,(.45,.27,.16),k=6);return m
def thnbk():   # an open sketchbook of birds and leaves, with pencils
    m=M();[BW(m,'paper',.135,.012,.19,(s*.069,.010,0),(.95,.91,.80),r=.003) for s in(-1,1)];BW(m,'leather',.285,.005,.20,(0,.0025,0),(.42,.26,.16),r=.002);o=M();fan8(o,'paper',(0,0,0),[(a*.085,b*.10) for a,b in LP1],(.45,.56,.30),'y');m.merge(o,(-.07,.0165,-.02),ry=.4);[pbx(m,'paper',.075,.0004,.0016,(-.07,.0166,.050+.010*i),(.55,.50,.42)) for i in range(3)]
    o=M();fan8(o,'paper',(0,0,0),[(-.040,.004),(-.012,.018),(.014,.020),(.026,.030),(.040,.022),(.030,.012),(.020,-.008),(-.008,-.014),(-.030,-.006)],(.36,.50,.60),'y');m.merge(o,(.07,.0165,-.02));[pbx(m,'paper',.075,.0004,.0016,(.07,.0166,.030+.010*i),(.55,.50,.42)) for i in range(4)];[cy(m,'oak',.0036,.14,(.155+.012*i,.004,-.06),[(.90,.70,.2),(.28,.48,.40),(.78,.32,.22)][i],rx=pi/2,n=7) for i in range(3)];return m
def thnes():
    m=M();g=rnd(2)
    for k in range(26):r=.055+.022*g.rand();y=.012+.040*g.rand();a0=g.uniform(0,6.28);T(m,'oak',[(r*np.cos(a),y+.007*np.sin(3*a+k),r*np.sin(a)) for a in np.linspace(a0,a0+g.uniform(2.4,5.5),12)],.0028,4,[BKA,BK2,PL2,(.75,.60,.38)][k%4])
    cy(m,'jute',.055,.012,(0,.002,0),(.75,.62,.42),n=20);[S(m,'ceramic',.016,(.024*np.cos(a),.032,.024*np.sin(a)),(.50,.72,.74),sy=1.3,n=12,rx=.5*np.cos(a),rz=.6*np.sin(a)) for a in(.3,2.4,4.5)];return m
def thacn():   # a bowl of acorns and pine cones
    m=M();L(m,'oak',[(0,0),(.055,0),(.11,.035),(.135,.075),(.128,.075),(.10,.040),(.05,.012),(0,.010)],(0,0,0),PL2,n=30,sm=2);g=rnd(7)
    for i in range(9):a=i*2.4;r=.080*np.sqrt((i+.3)/9);o=M();L(o,'oak',[(0,-.022),(.006,-.018),(.012,-.004),(.011,.004),(0,.004)],(0,0,0),(.78,.52,.26),n=10,sm=1);L(o,'oak',[(.0125,.002),(.0145,.006),(.010,.014),(.002,.017),(.002,.025),(0,.025)],(0,0,0),BK2,n=10);m.merge(o,(r*np.cos(a),.060+.018*(1-r/.08),r*np.sin(a)),rx=g.uniform(-1.4,1.4),rz=g.uniform(-1.4,1.4))
    for x,z,q in((-.04,.03,.5),(.045,-.03,-.7),(.02,.055,1.1)):
        o=M();[ [S(o,'oak',.0085*(1.25-abs(l-2.0)*.22),(.0165*(1.2-abs(l-2)*.24)*np.cos(a+l*.4),.011*l,.0165*(1.2-abs(l-2)*.24)*np.sin(a+l*.4)),BKA,sy=.5,n=6) for a in np.arange(7)*.898] for l in range(6)];m.merge(o,(x,.072,z),rx=1.3,ry=q*2)
    return m
def thcmp():m=M();cy(m,'brass',.040,.014,(0,0,0),BR1,n=30);cy(m,'paper',.034,.0008,(0,.0142,0),(.95,.92,.82),n=28);ring(m,'brass',.037,.003,(0,.016,0),BR1,n=30,q=6);[pbx(m,'black',.0014,.0004,.006 if i%3 else .010,(.029*np.sin(a),.0153,.029*np.cos(a)),IR1) if i%6 in(0,3) and 0 else S(m,'black',.0012 if i%3 else .0022,(.029*np.sin(a),.0152,.029*np.cos(a)),IR1,n=5) for i,a in enumerate(np.arange(12)*pi/6)];[(lambda o:(fan8(o,'gloss',(0,0,0),[(0,.025*s),(-.0045,0),(.0045,0)],C,'y'),m.merge(o,(0,.0162,0),ry=.5)))(M()) for s,C in((1,(.75,.14,.10)),(-1,(.15,.16,.20)))];S(m,'brass',.003,(0,.0165,0),BR1,n=7);ring(m,'brass',.011,.0022,(0,.008,-.051),BR1,n=16,q=5);return m
def thtin():   # two tins and a string
    m=M()
    for s in(-1,1):L(m,'steel',[(0,.004),(.034,.004),(.036,.0),(.037,.004),(.0355,.03),(.0365,.034),(.0355,.05),(.0365,.054),(.0355,.09),(.037,.094),(.035,.094),(.033,.012),(0,.012)],(s*.16,0,.02*s),(.92,.92,.92),n=26);cy(m,'gloss',.0368,.050,(s*.16,.022,.02*s),[(.80,.36,.24),(.32,.52,.58)][s>0],n=26)
    T(m,'cord',[(-.16,.012,-.02),(-.10,.10,-.03),(-.08,.012,.06),(0,.004,.09),(.06,.004,.02),(-.02,.004,-.06),(.05,.004,-.10),(.10,.03,-.02),(.16,.012,.02)],.0022,5,RP1,k=7);return m
def thwlk():   # a pair of two-way radios
    m=M();[(lambda o:(BW(o,'gloss',.056,.105,.028,(0,.0525,0),(1,1,1),r=.010),BW(o,'black',.042,.030,.004,(0,.083,.0145),(.10,.14,.12),r=.003),[pbx(o,'black',.034,.0022,.002,(0,.030+.006*i,.0142),(.06,.06,.06)) for i in range(5)],cy(o,'black',.0055,.085,(-.017,.103,0),(.07,.07,.07),r2=.004,n=9),cy(o,'black',.007,.012,(.015,.104,0),(.07,.07,.07),n=10),BW(o,'black',.006,.034,.014,(-.029,.062,0),(.85,.45,.15),r=.002),m.merge(o,(x,0,z),ry=r)))(M()) for x,z,r in((-.045,0,.25),(.045,.01,-.2))];return m
def thsqu():   # a squirrel carved from wood, holding an acorn
    m=M();C=(.92,.62,.40);limb(m,'oak',[(0,.012,-.005),(0,.05,-.012),(0,.095,.0),(0,.125,.012)],[.060,.072,.052,.036],[.050,.066,.046,.036],C,up=(1,0,0),k=5,n=12);S(m,'oak',.026,(0,.140,.022),C,sy=.95,n=14);S(m,'oak',.013,(0,.134,.046),C,n=9);[S(m,'oak',.009,(s*.015,.166,.014),C,sy=1.7,n=8) for s in(-1,1)];[S(m,'black',.0036,(s*.017,.146,.040),IR1,n=7) for s in(-1,1)];S(m,'black',.0035,(0,.137,.058),IR1,n=6);limb(m,'oak',[(0,.018,-.035),(0,.05,-.075),(0,.12,-.085),(0,.170,-.062),(0,.168,-.030)],[.020,.046,.062,.050,.018],[.018,.036,.044,.038,.016],tuple(c*.9 for c in C),up=(1,0,0),k=6,n=12)
    [(limb(m,'oak',[(s*.026,.100,.006),(s*.030,.082,.030),(s*.010,.085,.046)],[.015,.013,.010],None,C,k=4,n=7),S(m,'oak',.019,(s*.028,.026,.014),C,sy=1.1,n=10),S(m,'oak',.012,(s*.026,.009,.034),C,sy=.6,sx=.9,n=8)) for s in(-1,1)];L(m,'oak',[(0,-.012),(.007,-.004),(.008,.004),(0,.005)],(0,.082,.054),(.80,.55,.28),n=10,sm=1);L(m,'oak',[(.0085,.003),(.0095,.007),(.004,.013),(0,.016)],(0,.082,.054),BK2,n=10);cy(m,'oak',.055,.012,(0,0,0),BKA,n=24);return m
def thlun():   # a kite of two colors to hang or lean
    m=M();Q=[(0,.44),(.29,.12),(0,-.44),(-.29,.12)]
    for i in range(4):V=np.array([(0,.12,.024),(*Q[i],.006),(*Q[(i+1)%4],.006)]);n=np.cross(V[1]-V[0],V[2]-V[0]);n/=np.linalg.norm(n);F=np.array([[0,1,2]]) if n[2]>0 else np.array([[0,2,1]]);n=n*np.sign(n[2]);m.add('cotton',np.r_[V,V-n*.001],np.r_[F,F[:,::-1]+3],np.r_[V[:,:2],V[:,:2]],[(1,1,1),(.95,.84,.52),(1,1,1),(.95,.84,.52)][i],np.r_[np.tile(n,(3,1)),np.tile(-n,(3,1))])
    beam(m,'oak',(0,.44,.004),(0,-.44,.004),.010,.006,PL1);beam(m,'oak',(-.29,.12,.004),(.29,.12,.004),.010,.006,PL1);P=curve([(0,-.44,.010),(.05,-.56,.014),(-.04,-.68,.012),(.04,-.80,.014)],6);T(m,'cord',P,.0025,5,RP1);[(upr(m,'cotton',[(x,y),(x+.045,y+.022),(x+.045,y-.022)],0,.003,C,.001,c=(0,0,z)),upr(m,'cotton',[(x,y),(x-.045,y-.022),(x-.045,y+.022)],0,.003,C,.001,c=(0,0,z))) for (x,y,z),C in((P[5],(.86,.42,.28)),(P[10],(.92,.74,.34)),(P[15],(.36,.54,.60)))];return m
# ---------- dishes, food, music
def thmug():   # speckled camp pot and two mugs
    m=M();L(m,'gloss',[(0,0),(.070,0),(.076,.010),(.066,.105),(.052,.135),(.052,.140),(0,.142)],(-.05,0,-.02),(1,1,1),n=30,sm=1);L(m,'gloss',[(0,.140),(.050,.140),(.030,.158),(.010,.164),(.010,.172),(0,.180)],(-.05,0,-.02),(1,1,1),n=22);T(m,'gloss',[(-.115,.11,-.02),(-.160,.115,-.02),(-.160,.050,-.02),(-.122,.035,-.02)],.006,7,(1,1,1),k=5);T(m,'gloss',[(.018,.045,-.02),(.045,.075,-.02),(.062,.115,-.02)],[.012,.011,.007] if 0 else .010,8,(1,1,1),k=4);g=rnd(5)
    for x,z in((.105,.05),(.035,.115)):L(m,'gloss',[(0,0),(.034,0),(.038,.006),(.038,.066),(.040,.069),(.036,.068),(.035,.008),(0,.006)],(x,0,z),(1,1,1),n=22);ring(m,'black',.039,.0016,(x,.069,z),(.10,.12,.20),n=24,q=5);T(m,'gloss',[(x+.036,.055,z),(x+.060,.052,z),(x+.060,.022,z),(x+.037,.016,z)],.004,6,(1,1,1),k=4);cy(m,'coffee' if 0 else 'soil',.034,.002,(x,.052,z),(.55,.32,.20),n=18)
    for i in range(46):a=g.uniform(0,6.28);y=g.uniform(.01,.10);r=.0755-.10*y*.95;S(m,'ceramic',.0022,(-.05+r*np.cos(a),y,-.02+r*np.sin(a)),(.95,.94,.90),n=5)
    return m
def thgor():   # a jar of trail mix
    m=M();L(m,'clear',[(0,0),(.062,0),(.066,.006),(.066,.130),(.054,.150),(.054,.162)],(0,0,0),(1,1,1),n=24);cy(m,'oak',.058,.020,(0,.160,0),PL1,n=22);g=rnd(11);Q=[(.62,.36,.16),(.80,.58,.32),(.30,.16,.10),(.50,.14,.10),(.88,.76,.52),(.30,.45,.22),(.80,.28,.12)]
    for i in range(170):a=g.uniform(0,6.28);r=.058*np.sqrt(g.uniform(.45,1));y=.010+.118*i/170;S(m,'gloss' if i%5==0 else 'matte',.0085*g.uniform(.8,1.2),(r*np.cos(a),y,r*np.sin(a)),Q[g.randint(7)],sy=g.uniform(.6,1),n=6)
    return m
def thsmo():   # toasted marshmallow and chocolate between crackers
    m=M();slab(m,'oak',np.c_[.17*np.cos(np.arange(24)*pi/12),.125*np.sin(np.arange(24)*pi/12)],0,.014,PL2,.005)
    for x,z,r in((-.075,.02,.2),(.03,-.035,-.3),(.075,.045,.5)):o=M();[BW(o,'bake',.062,.007,.062,(0,y,0),(.86,.60,.34),r=.002) for y in(.004,.036)];BW(o,'gloss',.054,.007,.052,(0,.0115,0),(.24,.12,.07),r=.002);cush(o,.056,.017,.054,(0,.0235,0),'matte',C=(.97,.93,.86),puff=.006);[S(o,'bake',.0016,(a*.018,.040,b*.018),(.55,.34,.18),n=5) for a in(-1,0,1) for b in(-1,0,1)];m.merge(o,(x,.014,z),ry=r)
    for z in(-.085,.10):T(m,'oak',[(-.10,.020,z),(.24,.024,z*.8)],.0035,5,BKA);cush(m,.036,.030,.030,(-.095,.030,z),'matte',C=(.90,.76,.56),puff=.006)
    return m
def thuke():   # a ukulele on a stand of twigs
    m=M();o=M();a=np.linspace(0,2*pi,49)[:-1];Q=[]
    for t in a:y=-np.cos(t);r=(.077-.011*np.tanh((y-.2)/.25))*(1-.20*np.exp(-((y-.20)/.30)**2));Q.append((r*np.sign(np.sin(t))*abs(np.sin(t))**.72,.108*y))
    upr(o,'oak',Q,-.030,.060,(.95,.62,.34),.005);fan8(o,'oak',(0,0,.0302),[(q*.955,w*.96) for q,w in Q],(1.14,.86,.54));cy(o,'black',.022,.0006,(0,.018,.0306),(.03,.02,.02),rx=pi/2,n=22);ring(o,'oak',.025,.0016,(0,.018,.0312),BK2,rx=pi/2,n=26,q=4);BW(o,'oak',.060,.010,.008,(0,-.055,.034),BK2,r=.002);BW(o,'oak',.032,.215,.018,(0,.200,.022),(.80,.52,.30),r=.006);pbx(o,'oak',.030,.225,.004,(0,.190,.0335),BK2);[pbx(o,'brass',.030,.0015,.001,(0,.105+.018*i,.0360),BR1) for i in range(11)];BW(o,'oak',.046,.070,.012,(0,.338,.020),(.80,.52,.30),r=.004);[T(o,'linen',[((i-1.5)*.0085,-.055,.0395),((i-1.5)*.0065,.33,.0385)],.0007,4,(.95,.95,.92)) for i in range(4)];[(cy(o,'ceramic',.006,.010,(s*.028,y,.016),(.95,.92,.84),n=8,rz=-s*pi/2) if 0 else S(o,'ceramic',.0065,(s*.030,y,.020),(.95,.92,.84),n=7)) for s in(-1,1) for y in(.322,.352)]
    m.merge(o,(0,.175,.0),rx=-.24);[br1(m,[(s*.075,0,.085),(s*.055,.075,.035),(s*.030,.30,-.055)],[.009,.008,.006],n=7) for s in(-1,1)];br1(m,[(0,0,-.13),(0,.30,-.055)],.008,n=7);br1(m,[(-.075,.066,.045),(.075,.066,.045)],.007,n=7);[br1(m,[(s*.060,.066,.044),(s*.062,.075,.088)],.006,n=6) for s in(-1,1)];lash1(m,(0,.295,-.054),(0,1,0),.034,3,.004) if 0 else lash1(m,(0,.298,-.056),(1,0,0),.010,6,.004);return m
def thwnd(drop=.72):   # chimes of driftwood and shells
    m=M();T(m,'cord',[(0,0,0),(0,-.10,0)],.003,5,RP1);[T(m,'cord',[(0,-.10,0),(s*.13,-.20,0)],.0025,5,RP1) for s in(-1,1)];br1(m,[(-.19,-.20,0),(0,-.212,.01),(.19,-.195,0)],[.010,.015,.009],PL2);g=rnd(4)
    for i,x in enumerate(np.linspace(-.15,.15,6)):
        l=.30+.12*np.sin(i*1.9+.5)+.05*(i%2);T(m,'cord',[(x,-.20,0),(x,-.20-l-.10,0)],.0016,4,RP1);cy(m,'brass',.0085,l,(x,-.24-l,0),(.86,.70,.42) if i%2 else (.80,.44,.27),n=12);S(m,'ceramic',.013,(x,-.225,0),[(.42,.62,.56),(.92,.80,.60),(.80,.46,.34)][i%3],sy=.7,n=9)
    o=M();fan8(o,'oak',(0,0,0),[(a*.10,b*.10) for a,b in LP1],PL1);fan8(o,'oak',(0,0,-.002),[(-a*.10,b*.10) for a,b in LP1],PL1);m.merge(o,(0,-drop+.02,.0));T(m,'cord',[(0,-.21,0),(0,-drop+.06,0)],.0016,4,RP1);return m
# ---------- yard
def thbfd():   # a feeder with a mossy roof on a forked post
    m=M();br1(m,[(0,0,0),(.02,.6,.01),(0,1.30,0)],[.050,.042,.036],n=10);[br1(m,[(0,1.05,0),(s*.09,1.20,.0),(s*.15,1.36,0)],[.022,.018,.013]) for s in(-1,1)];plk1(m,.40,.018,.30,(0,1.36,0),PL1,3,'z');[BW(m,'oak',.40,.035,.012,(0,1.385,s*.15),PL2,r=.003) for s in(-1,1)];[br1(m,[(a*.16,1.36,b*.11),(a*.16,1.58,b*.11)],.010,n=6) for a in(-1,1) for b in(-1,1)];[(lambda o:(BW(o,'oak',.46,.016,.24,(0,0,0),(.50,.62,.36),r=.004),m.merge(o,(0,1.625,s*.095),rx=s*.62)))(M()) for s in(-1,1)];g=rnd(6);[S(m,'matte',.006,(g.uniform(-.17,.17),1.374,g.uniform(-.12,.12)),[(.80,.62,.32),(.25,.18,.12),(.88,.78,.55)][i%3],sy=.6,n=5) for i in range(70)]
    for x,z,C,r in((-.09,.02,(.30,.46,.62),.6),(.13,.13,(.72,.34,.22),2.4)):o=M();limb(o,'matte',[(0,.030,-.045),(0,.034,-.01),(0,.044,.022),(0,.052,.036)],[.014,.038,.034,.020],None,C,up=(1,0,0),k=4,n=9);S(o,'matte',.017,(0,.058,.036),C,n=10);L(o,'black',[(0,0),(.004,0),(0,.013)],(0,.057,.050),(.20,.17,.12),n=6,rx=pi/2);BW(o,'matte',.014,.004,.055,(0,.030,-.065),tuple(c*.7 for c in C),r=.001);[S(o,'black',.0024,(s*.011,.063,.047),IR1,n=5) for s in(-1,1)];[T(o,'black',[(s*.008,.02,0),(s*.008,0,.006)],.0016,4,IR1) for s in(-1,1)];m.merge(o,(x,1.37 if z<.1 else 1.402,z),ry=r)
    return m
def thbhs():   # painted nest boxes all the way up a pole
    m=M();br1(m,[(0,0,0),(-.02,1.2,.01),(.01,2.35,0)],[.055,.046,.034],n=10)
    for i,(y,a,C) in enumerate(((.95,.3,(.85,.50,.34)),(1.30,2.4,(.45,.62,.58)),(1.62,4.4,(.92,.78,.42)),(1.94,.9,(.55,.66,.42)),(2.32,0,(.92,.88,.78)))):
        o=M();h=.20;[pbx(o,'gloss',.15,h,.012,(0,h/2,s*.069),C) for s in(1,-1)];[pbx(o,'gloss',.012,h,.15,(s*.069,h/2,0),C) for s in(-1,1)];upr(o,'gloss',[(-.075,h),(.075,h),(0,h+.075)],-.075,.150,C,.002);[(lambda q:(BW(q,'oak',.125,.012,.21,(0,0,0),BKA,r=.003),o.merge(q,(s*.046,h+.047,.012),rz=-s*.785)))(M()) for s in(-1,1)];cy(o,'black',.021,.002,(0,.125,.0755),(.03,.02,.02),rx=pi/2,n=16);T(o,'oak',[(0,.075,.07),(0,.075,.115)],.005,6,PL1);r=.0 if i==4 else .118;m.merge(o,(r*np.sin(a),y-(.0 if i<4 else .0),r*np.cos(a)),ry=a)
    return m
def thcmp2():   # a ring of stones, a fire, four log seats
    m=M();g=rnd(3);[S(m,'stonef',.095*g.uniform(.85,1.2),(.42*np.cos(a),.045,.42*np.sin(a)),tuple(np.array((.80,.78,.74))*g.uniform(.75,1.1)),sy=.75,sx=1.15,n=9,ry=g.uniform(0,3)) for a in np.arange(14)*2*pi/14];cy(m,'soil',.36,.02,(0,0,0),(.45,.42,.40),n=24);[br1(m,[(.26*np.cos(a),.035,.26*np.sin(a)),(-.02*np.cos(a),.27,-.02*np.sin(a))],[.034,.026],BK2) for a in np.arange(5)*1.2566+.3];[S(m,'glow',.020,(.09*np.cos(a),.035,.09*np.sin(a)),(1.,.40,.10),n=7) for a in np.arange(7)*.9];[(lambda o:(flames0(o,0,0,0,.30),m.merge(o,(0,.05,0),ry=q)))(M()) for q in(0,1.57)]
    for a in np.arange(4)*pi/2+.785:c,s=np.cos(a),np.sin(a);R=1.12;br1(m,[(c*R-s*.42,.17,s*R+c*.42),(c*R,.175,s*R),(c*R+s*.42,.17,s*R-c*.42)],[.155,.165,.155],BKA,n=14);[cy(m,'oak',.135,.004,(c*R+q*s*.445,.17,s*R-q*c*.445),(1.10,.88,.60),rx=pi/2,ry=0,n=16) for q in()]
    return m
def thtnt():   # a small ridge tent, flaps tied back
    m=M();w,l,h=1.5,2.0,1.15
    for s in(-1,1):   # two slopes, sagging a little
        nu,nv=8,8;P=np.array([(s*(w/2*v)+0,h*(1-v)-.035*np.sin(pi*v)*np.sin(pi*u)-.03*np.sin(pi*u)*(1-v)+.02,(u-.5)*l) for u in np.linspace(0,1,nu+1) for v in np.linspace(0,1,nv+1)]);i,j=np.meshgrid(np.arange(nu),np.arange(nv),indexing='ij');a=(i*(nv+1)+j).ravel();F=np.r_[np.c_[a,a+1,a+nv+2],np.c_[a,a+nv+2,a+nv+1]];N=smooth(P,F)
        if N[len(N)//2][1]<0:F=F[:,::-1];N=-N
        m.add('canvas',np.r_[P+N*.003,P-N*.003],np.r_[F,F[:,::-1]+len(P)],np.r_[P[:,[2,1]],P[:,[2,1]]],(1,1,1),np.r_[N,-N]);[T(m,'cord',[(s*w/2,.03,z),(s*(w/2+.22),.0,z)],.005,5,RP1) for z in(-l/2+.1,0,l/2-.1)];[beam(m,'oak',(s*(w/2+.20),.06,z),(s*(w/2+.25),-.02,z),.02,.02,PL2) for z in(-l/2+.1,0,l/2-.1)]
    for z in(-l/2,):V=np.array([(-w/2,.02,z),(w/2,.02,z),(0,h+.0,z)]);N=np.tile((0,0,-1.),(3,1));m.add('canvas',np.r_[V,V+(0,0,.004)],np.array([[0,2,1],[3,4,5]]),np.r_[V[:,:2],V[:,:2]],(.92,.92,.92),np.r_[N,-N])
    for s in(-1,1):V=np.array([(s*w/2,.02,l/2),(s*.40,.02,l/2+.10),(s*.20,.62,l/2+.05),(0,h,l/2)]);c=np.cross(V[1]-V[0],V[3]-V[0]);F=np.array([[0,1,2],[0,2,3]]) if c[2]>0 else np.array([[0,2,1],[0,3,2]]);N=smooth(V,F);m.add('canvas',np.r_[V,V-N*.004],np.r_[F,F[:,::-1]+4],np.r_[V[:,:2],V[:,:2]],(.94,.94,.94),np.r_[N,-N]);T(m,'cord',[(s*.21,.60,l/2+.06),(s*.30,.56,l/2+.06)],.007,5,RP1)
    [br1(m,[(0,0,z),(0,h+.14,z)],.020,PL2) for z in(-l/2-.012,l/2-.03)];br1(m,[(0,h+.03,-l/2-.10),(0,h+.0,0),(0,h+.03,l/2+.10)],.018,PL2);[rope1(m,(0,h+.10,s*l/2),(0,0,s*(l/2+.62)),.006) for s in(-1,1)];BW(m,'canvas',w-.10,.012,l-.10,(0,.012,0),(.62,.66,.60));cush(m,.44,.10,.30,(-.28,.07,-.72),'linen',C=(.92,.84,.64),puff=.03);BW(m,'canvas',.62,.07,1.55,(-.30,.05,-.05),(.82,.46,.30),r=.03);return m
def thcli():   # a climbing net and a swing bar between tall posts
    m=M();W,H=1.8,2.2;[br1(m,[(s*W/2,0,z*.42),(s*(W/2-.0),H*.5,z*.22),(s*W/2,H,z*.03)],[.060,.054,.046],n=10) for s in(-1,1) for z in(-1,1)];br1(m,[(-W/2-.18,H-.03,0),(0,H-.02,0),(W/2+.18,H-.03,0)],.060,n=10);[lash1(m,(s*W/2,H-.03,0),(1,0,0),.064,5,.010) for s in(-1,1)];x0,x1=-W/2+.14,-.02
    [rope1(m,(x,H-.08,0),(x,.10,0),.011) for x in np.linspace(x0,x1,4)];[rope1(m,(x0,y,0),(x1,y,0),.011,.012) for y in np.linspace(.15,H-.35,7)];[[S(m,'cord',.020,(x,y,0),RP1,n=7) for x in np.linspace(x0,x1,4)] for y in np.linspace(.15,H-.35,7)];br1(m,[(x0-.05,.09,0),(x1+.05,.09,0)],.028)
    [rope1(m,(x,H-.08,0),(x,1.42,0),.011) for x in(.30,.72)];br1(m,[(.25,1.42,0),(.77,1.42,0)],.020,PL1);[lash1(m,(x,1.42,0),(1,0,0),.020,3,.008) for x in(.30,.72)];return m
def thbal():   # a balance log on two forked rests, with stump steps
    m=M();br1(m,[(-1.1,.36,0),(0,.37,.03),(1.1,.35,0)],[.115,.125,.105],n=14);[br1(m,[(s*.75,0,z*.22),(s*.75,.18,z*.10),(s*.75,.32,z*.13)],[.045,.042,.036]) for s in(-1,1) for z in(-1,1)];[lash1(m,(s*.75,.36,.0),(1,0,0),.120,4,.011) for s in(-1,1)];[(cy(m,'oak',r,h,(x,0,z),BKA,n=18),cy(m,'oak',r*.90,.004,(x,h,z),(1.12,.90,.62),n=18)) for x,z,r,h in((-1.42,.05,.15,.22),(-1.80,-.10,.14,.12),(1.45,-.04,.15,.24),(1.82,.12,.14,.14))];return m
def thpln():   # an old boot of flowers? no: a hollow log planted with ferns and flowers
    m=M();n=22;o=M();L(o,'oak',[(.16,-.42),(.175,-.40),(.17,0),(.18,.40),(.165,.42),(.135,.40),(.130,-.40),(.16,-.42)],(0,0,0),BKA,n=22);m.merge(o,(0,.165,0),rz=pi/2);BW(m,'soil',.74,.05,.20,(0,.315,0),r=.02);g=rnd(5);[leaf(m,(g.uniform(-.34,.34),.33,g.uniform(-.06,.06)),g.uniform(0,6.28),1.1-.6*g.rand(),g.uniform(.14,.30),.055,(LF1,LF2,LF3)[i%3],1.3,'lance',5,.2,ns=2) for i in range(70)]
    for i in range(16):x,z,h=g.uniform(-.33,.33),g.uniform(-.09,.09),g.uniform(.42,.56);T(m,'leafm',[(x,.33,z),(x+.01,h,z)],.0022,4,LF1);C=[(.95,.90,.84),(.92,.66,.24),(.66,.44,.72)][i%3];[S(m,'petal',.011,(x+.01+.014*np.cos(a),h,z+.014*np.sin(a)),C,sy=.35,n=6) for a in np.arange(5)*1.257];S(m,'matte',.006,(x+.01,h+.004,z),(.90,.70,.20),n=5)
    return m
def thfen(w=1.8,h=.95):   # posts with bark on, two swags of rope
    m=M();[(br1(m,[(x,0,0),(x+.01,h*.5,.005),(x,h,0)],[.052,.047,.044],n=10),cy(m,'oak',.040,.004,(x,h-.002,0),(1.12,.90,.62),n=14)) for x in(-w/2,0,w/2)]
    for y in(h-.14,h*.48):[(rope1(m,(x,y,0),(x+w/2,y,0),.016,.10,n=7),lash1(m,(x,y,0),(0,1,0),.047,3,.012)) for x in(-w/2,0)];lash1(m,(w/2,y,0),(0,1,0),.047,3,.012)
    return m
# ---------- doors
def lvdoor(n,op,build):   # n: 0 one leaf, 1 two, 2 four (folding); build(o,s,g,c,H) draws a leaf from x=0
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M()
        if n==2 and op:s=1 if i<2 else -1;x=s*(-W/2+(.0,.060)[i%2])
        build(o,s,w-.005,s*w/2,H);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
def _pl(o,s,g,c,H):   # planks with a leaf cut out, a branch for a handle
    k=max(3,round(g/.15));plk1(o,g,H,.034,(c,H/2,0),(1,1,1),k,'x','gloss')
    for z in(1,-1):
        [BW(o,'gloss',g-.05,.11,.016,(c,y,z*.024),(.84,.84,.84),r=.004) for y in(.32,H-.32)];d=np.array([g-.16,H-.80]);l=np.hypot(*d);q=M();BW(q,'gloss',.10,l,.014,(0,0,0),(.84,.84,.84),r=.004,uvrot=True) if g>.6 else None;g>.6 and o.merge(q,(c,H*.5-.18*0,z*.0235),rz=-s*np.arctan2(d[0],d[1]))
        q=M();cut1(q,0,H*.70 if g<=.6 else H*.70,.018 if g<=.6 else .0315,.20,rz=.35);o.merge(q,(c,0,0),ry=0 if z>0 else pi);X=c+s*(g/2-.075);br1(o,[(X,.86,z*.018),(X+s*.008,.93,z*.060),(X-s*.004,1.10,z*.060),(X,1.18,z*.018)],[.013,.015,.014,.011],BKA,n=8)
def _gl(o,s,g,c,H):   # glass held by crossing branches
    f=.080;[BW(o,'gloss',f,H,.040,(c+e*(g/2-f/2),H/2,0),(1,1,1),r=.004,uvrot=True) for e in(-1,1)];[BW(o,'gloss',g-2*f,h_,.038,(c,y,0),(1,1,1),r=.004) for y,h_ in((.10,.20),(H-.05,.10))];y0,y1=.20,H-.10;W=g-2*f;pbx(o,'clear',W,y1-y0,.006,(c,(y0+y1)/2,0),(1,1,1));x=lambda t:c+s*(t-.5)*W;Y=lambda t:y0+(y1-y0)*t
    br1(o,[(x(.30),Y(0),0),(x(.42),Y(.30),0),(x(.34),Y(.62),0),(x(.55),Y(1),0)],[.022,.018,.014,.010]);br1(o,[(x(.41),Y(.28),0),(x(.70),Y(.44),0),(x(1),Y(.52),0)],[.014,.012,.009]);br1(o,[(x(.35),Y(.58),0),(x(.16),Y(.72),0),(x(0),Y(.78),0)],[.012,.010,.008]);br1(o,[(x(.68),Y(.43),0),(x(.80),Y(.68),0),(x(1),Y(.84),0)],[.010,.009,.007]);br1(o,[(x(.36),Y(.14),0),(x(.18),Y(.24),0),(x(0),Y(.27),0)],[.012,.010,.008])
    for z in(1,-1):X=c+s*(g/2-.040);br1(o,[(X,.95,z*.018),(X,.98,z*.056),(X,1.08,z*.056),(X,1.12,z*.018)],.010,BKA,n=8)
KM41={};DN='Treehouse'
add12(DN,'Seating',[('th_sof','Branch sofa tied with rope','couch canvas twig cushions treehouse cabin',thsof,FT1),('th_lov','Branch loveseat tied with rope','couch canvas small twig treehouse cabin',lambda:thsof(1.38,2),FT1),('th_arm','Branch armchair','canvas twig rope reading treehouse cabin',lambda:thsof(.80,1),FT1),('th_chr','Branch chair with a rope seat','dining twig woven treehouse cabin',thchr,BKT),('th_stu','Toadstool stool','mushroom seat kids low treehouse',thstu,PT1),('th_bch','Plank bench on forked legs','seat wood entry dining treehouse cabin',thbch,WT1),('th_ham','Hammock on bent trunks','swing bed stand canvas nap treehouse',thham,FT1),('th_bag','Leaf floor cushion','pillow reading lounge kids treehouse',thbag,FT1)])
add12(DN,'Seating',[('th_lea','Hanging leaf chair','swing pod nest ceiling reading treehouse',thleaf,FT1),('th_swi','Rope swing for indoors','plank seat ceiling kids play treehouse',thswi,WT1)],'c')
add12(DN,'Tables',[('th_tab','Long table on two forked trunks','dining plank tree treehouse cabin',thtab,WT1),('th_cof','Tree-slice coffee table','round rings trunk treehouse cabin',thcof,BKT),('th_sid','Little forked side table','end lamp branch treehouse cabin',thsid,BKT),('th_dsk','Plank desk with branch legs','writing study shelf maps treehouse',thdsk,WT1)])
add12(DN,'Storage',[('th_shl','Shelves between two ladders','bookcase branch rope treehouse',thshl,WT1),('th_tre','Bookcase shaped like a tree','books branches leaves kids treehouse',thtre,WT1),('th_crt','Crate with rope handles','box bin open toys organizer treehouse',thcrt,WT1),('th_cub','Six stacked crates','cubbies cube shelf toys shoes organizer treehouse',thcub,WT1),('th_che',"Explorer's trunk",'chest canvas leather straps blanket toys treehouse',thche,FT1),('th_drs','Dresser with branch pulls','chest of drawers painted treehouse',thdrs,PT1),('th_war','Wardrobe with cut-out leaves','armoire closet painted planks treehouse',thwar,PT1),('th_nst','Stump nightstand','bedside drawer log treehouse',thnst,BKT)])
add12(DN,'Storage',[('th_peg','Branch of coat hooks','pegs hat entry hall twig treehouse',thpeg,BKT),('th_shw','Plank shelves on ropes','floating hanging wall treehouse',thshw,WT1),('th_pkt','Canvas wall pockets','organizer hanging pencils treehouse',thpkt,FT1),('th_net','Net for soft toys','hammock stuffed animals organizer kids treehouse',thnet)],'w')
add12(DN,'Beds',[('th_bed','Bed under a leafy roof','queen canopy branch trunks treehouse',thbed,FT1),('th_bnk','Bunk bed with portholes','twin ladder kids rope cabin treehouse',thbnk,PT1),('th_hbd','Bed slung on ropes','single twin hanging swing trunks treehouse',thhbd,FT1)])
add12(DN,'Lamps',[('th_jrs','Jars of tiny lights on a branch','pendant fireflies hanging ceiling treehouse',thjrs),('th_chd','Ring of twigs with six bulbs','chandelier ceiling branch treehouse',thchd),('th_cei','Woven nest ceiling lamp','flush round rattan hall treehouse',thcei)],'c')
add12(DN,'Lamps',[('th_scn','Lantern on a branch hook','sconce wall barn treehouse',thscn,PT1),('th_str','String of bulbs','fairy lights garland wall treehouse',thstr)],'w')
add12(DN,'Lamps',[('th_msh','Toadstool lamp','table bedside mushroom night light kids treehouse',thmsh,PT1),('th_flo','Three-branch floor lamp','tripod canvas shade reading treehouse',thflo),('th_lnt','Little barn lantern','table camping treehouse',thlnt,PT1),('th_jar','Jar of fireflies','night light table glow treehouse',thjar)])
add12(DN,'Heating and cooling',[('th_stv','Round-bellied little stove','wood burning fire hearth pipe treehouse cabin',thstv,PT1),('th_log','Canvas sling of firewood','logs holder treehouse cabin',thlog,FT1)])
add12(DN,'Kitchen',[('th_bas','Plank cabinet with a leaf cut-out','base cupboard counter painted treehouse',thbas,PT1),('th_bs2','Three painted drawers','base cabinet counter treehouse',lambda:thbas('dr'),PT1),('th_snk','Sink cabinet with a copper bowl','kitchen faucet counter treehouse',thsnk,PT1),('th_rng','Two-burner range','stove oven small cooker treehouse cabin',thrng,PT1),('th_frg','Small round-shouldered refrigerator','fridge retro treehouse cabin',thfrg,PT1)])
add12(DN,'Kitchen',[('th_upr','Open plank wall cupboard','upper shelf hooks cups treehouse',thupr,PT1),('th_hrb','Three herbs on a hanging plank','plants tins window treehouse',thhrb)],'w')
add12(DN,'Kitchen',[('th_pot','Pans on a hanging branch','pot rack ceiling copper treehouse',thpot)],'c')
add12(DN,'Bathroom',[('th_tub','Barrel tub with a step','bath round wood soak treehouse',thtub),('th_van','Washstand on branch legs','sink vanity bowl towels treehouse',thvan,WT1),('th_toi','Toilet with a plank tank','water closet rope pull treehouse',thtoi,PT1),('th_tow','Towel ladder of branches','rack leaning treehouse',thtow,BKT)])
add12(DN,'Bathroom',[('th_mir','Round mirror in a wreath of twigs','looking glass leaves treehouse',thmir)],'w')
add12(DN,'Wall art',[('th_map','Painted trail map','woods river mountains picture explorer treehouse',thmap),('th_lvs','Six pressed leaves','nature frame picture autumn treehouse',thlvs),('th_bir','Five wooden birds in flight','carved painted flock treehouse',thbir,PT1),('th_knt',"Board of sailor's knots",'rope display treehouse',thknt,WT1),('th_flg','String of cloth flags','bunting pennants garland treehouse',thflg),('th_kit','Diamond kite','toy cloth tail kids treehouse',thlun,PT1)],'w')
add12(DN,'Little things',[('th_tel','Brass telescope on a tripod','stars moon looking astronomy treehouse',thtel),('th_bin','Field glasses','binoculars bird watching treehouse',thbin),('th_nbk','Nature sketchbook','drawing pencils open book treehouse',thnbk),('th_nes','Nest with three blue eggs','bird nature treehouse',thnes),('th_acn','Bowl of acorns and pine cones','nature fall treehouse',thacn),('th_cmp','Brass compass','explorer north treehouse',thcmp),('th_tin','Tin-can telephone','toy string kids treehouse',thtin),('th_wlk','Pair of walkie-talkies','two way radio toy kids treehouse',thwlk,PT1),('th_squ','Carved squirrel with an acorn','wood animal figure treehouse',thsqu)])
add12(DN,'Dishes',[('th_mug','Speckled camp pot and mugs','enamel coffee cocoa treehouse',thmug,['#2f4a6b','#3f6b55','#a33f30','#e6dcc0'])])
add12(DN,'Food',[('th_gor','Jar of trail mix','nuts raisins snack treehouse',thgor),('th_smo','Toasted marshmallow sandwiches','dessert chocolate crackers campfire treehouse',thsmo)])
add12(DN,'Music',[('th_uke','Ukulele on a twig stand','guitar small strings treehouse',thuke)])
add12(DN,'Music',[('th_wnd','Copper and driftwood chimes','wind porch hanging treehouse',thwnd)],'c')
add12(DN,'Garden',[('th_bfd','Bird feeder on a forked post','birds seed yard treehouse',thbfd),('th_bhs','Pole of painted birdhouses','nest boxes yard treehouse',thbhs),('th_cfr','Campfire with four log seats','fire pit stones yard treehouse',thcmp2),('th_tnt','Little canvas tent','camping yard kids treehouse',thtnt,FT1),('th_cli','Climbing net and swing bar','play frame ropes kids yard treehouse',thcli),('th_bal','Balance log with stump steps','play kids yard treehouse',thbal),('th_pln','Hollow log of ferns and flowers','planter yard treehouse',thpln)])
add12(DN,'Fences',[('th_fen','Rope fence on bark posts','yard railing treehouse',thfen)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drtre'+x_+('_o' if o_ else ''),'Painted plank door with a leaf cut-out' if not(j_ or o_) else '','treehouse cabin doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),_pl),PT1));KIT2.append(('drbrn'+x_+('_o' if o_ else ''),'Glass door with branches across it' if not(j_ or o_) else '','treehouse cabin garden doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),_gl),PT1))
_h=[('canvas','sof lov arm ham bag che pkt log tnt'),('linen','lea'),('cotton','bed hbd kit'),('velvet','stu'),('oak','chr bch swi tab cof sid dsk shl tre crt cub nst peg shw van tow knt'),('gloss','drs war bnk scn msh lnt stv bas bs2 snk rng frg upr toi bir wlk mug')]
for _m,_l in _h:KM41.update({'th_'+i:_m for i in _l.split()})
KM41.update({d_+x_+o_:'gloss' for d_ in('drtre','drbrn') for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(th_jrs=(0,1.7),th_chd=(0,2.0),th_cei=(0,1.5),th_scn=(0,.7),th_str=(0,.8),th_msh=(0,.6),th_flo=(0,1.1),th_lnt=(0,.5),th_jar=(0,.35),th_stv=(0,.8),th_cfr=(0,1.2))
