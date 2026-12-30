"""For the brick colonial: what a family of 1926 furnished such a house with. Good copies of the 1700s (a sofa with a humped back, a highboy, a table whose top tips up), wicker and a horn loudspeaker, a model railroad under the roof. Our own designs."""
from math import pi,sin,cos
K118=len(KIT12);_k='brick colonial revival georgian traditional '
WH=(1.,.985,.95);MAH=(.70,.38,.27);MAD=(.50,.26,.18);BRS=(.78,.56,.28);IRO=(.07,.07,.075);RSH=(.86,.72,.50);LEA=(.30,.46,.27)
def surf(m,mat,G,C,flip=False):   # a smooth sheet through a grid of points [i][j]
    G=np.asarray(G,float);a,b=G.shape[:2];P=G.reshape(-1,3);k=(np.arange(a-1)[:,None]*b+np.arange(b-1)).ravel();F=np.concatenate([np.stack([k,k+1,k+b],1),np.stack([k+1,k+b+1,k+b],1)]);F=F[:,::-1] if flip else F
    v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,j],v) for j in range(3)]
    if np.allclose(G[:,0],G[:,-1]):Q=N.reshape(a,b,3);s=Q[:,0]+Q[:,-1];Q[:,0]=s;Q[:,-1]=s
    if np.allclose(G[0],G[-1]):Q=N.reshape(a,b,3);s=Q[0]+Q[-1];Q[0]=s;Q[-1]=s
    for i in(0,a-1):
        if np.ptp(G[i],axis=0).max()<1e-9:N.reshape(a,b,3)[i]=N.reshape(a,b,3)[i].sum(0)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=0),axis=2).max(1))];w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=1),axis=2).max(0))]
    m.add(mat,P,F,np.stack([np.repeat(u,b),np.tile(w,a)],1),C,N);return m
def out(m,mat,G,C):   # the same, with its good side turned away from the middle of each ring
    G=np.asarray(G,float);v=np.cross(G[1:,:-1]-G[:-1,:-1],G[:-1,1:]-G[:-1,:-1]);c=G[:,:-1].mean(1)[:-1,None];return surf(m,mat,G,C,((v*(G[:-1,:-1]-c)).sum()>0))
def bx(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):return BW(m,mat,w,h,d,(x,y,z),C,r=min(r,w*.4,h*.4,d*.4),**k)
bx_=bx
def spl(p,n):   # a smooth line through a few points
    p=np.asarray(p,float);t=np.linspace(0,len(p)-1,n);from scipy.interpolate import PchipInterpolator as I;return I(np.arange(len(p)),p)(t)
def cabr(m,x,z,h,C=MAH,k=1.,mat='walnut',n=15,kn=.040):   # a leg like an S: a full knee, a slim ankle, a round pad for a foot
    a,b=np.sign(x)*.7071,np.sign(z)*.7071;Q=spl([(0,-.004,.030),(.06,.016,.034),(.20,.026,.031),(.50,.006,.0195),(.80,-.012,.0125),(.92,.006,.0165),(.965,.020,.027),(.99,.022,.029),(1.,.022,.024)],n+8);e=np.linspace(0,2*pi,13)
    G=[[(x+a*o*k+r*k*cos(t),h*(1-v),z+b*o*k+r*k*sin(t)) for t in e] for v,o,r in Q];out(m,mat,G,C);v=Q[0];f=np.array([(x+a*Q[-1][1]*k,.0005,z+b*Q[-1][1]*k)]);L(m,mat,[(0,0),(.022*k,0),(.022*k,.004)],(f[0][0],0,f[0][2]),C,12)
def pull(m,x,y,z,w=.075,s=1.):   # a brass plate with a swinging handle
    upr(m,'brass',[(x-w*.62,y-.004),(x-w*.40,y-.022),(x,y-.030),(x+w*.40,y-.022),(x+w*.62,y-.004),(x+w*.40,y+.020),(x,y+.027),(x-w*.40,y+.020)],z,.0025,BRS,.0008);T(m,'brass',[(x-w*.40,y+.004,z+.004),(x-w*.40,y+.004,z+.014),(x-w*.34,y-.016,z+.016),(x,y-.024,z+.017),(x+w*.34,y-.016,z+.016),(x+w*.40,y+.004,z+.014),(x+w*.40,y+.004,z+.004)],.0028,5,BRS,k=4)
def fan(m,x,y,z,r,C,n=13,mat='walnut'):   # a carved shell of rays
    for i in range(n):a=pi*(i+.5)/n;T(m,mat,[(x+r*.16*cos(a),y+r*.16*sin(a),z),(x+r*.94*cos(a),y+r*.94*sin(a),z+.001)],.0092*r/.10,5,C)
    S(m,mat,r*.17,(x,y,z),C,sy=1,n=10)
def drw(m,w,h,x,y,z,C=MAH,p=2,pw=.075):   # a drawer front with a small bead round it
    bx(m,'walnut',w,h,.016,x,y,z,C,.005);bx(m,'walnut',w+.012,h+.012,.006,x,y,z-.007,MAD,.002)
    [pull(m,x+e*w*.29 if p>1 else x,y,z+.009,pw) for e in((-1,1) if p>1 else(1,))]
# ---------- seats
def cnsof(w=2.04):   # a sofa whose back rises in the middle like a camel's, with rolled arms and square legs
    m=M();D=.80;X=w/2;F='linen';y0=.27
    for x in(-X+.10,-X/3+.02,X/3-.02,X-.10):
        for z in(D/2-.09,-D/2+.09):bx(m,'walnut',.045,.27,.045,x,.135,z,MAH,.004)
    for z in(D/2-.09,-D/2+.09):bx(m,'walnut',w-.22,.026,.020,0,.085,z,MAH,.003)
    for x in(-X+.10,X-.10):bx(m,'walnut',.020,.026,D-.20,x,.085,0,MAH,.003)
    bx(m,F,w-.18,.155,D-.12,0,y0+.075,.01,r=.03);n=41;xs=np.linspace(-X+.045,X-.045,n);top=lambda x:.775+.165*np.exp(-(x/.46)**2)+.030*np.exp(-((abs(x)-X+.03)/.16)**2);G=[]
    for x in xs:   # the back, a cushion of one piece
        T_=top(x);zf=lambda y:-.205-.17*(y-.30)/.6;a=np.linspace(0,pi,9);r=.058;ring=[(x,.27,zf(.27)+.012),(x,.42,zf(.42)+.016),(x,.58,zf(.58)+.018),(x,T_-r-.05,zf(T_-r-.05)+.012)]+[(x,T_-r+r*sin(t),zf(T_)-r+r*cos(t)) for t in a]+[(x,.55,zf(.55)-.125),(x,.27,zf(.27)-.115)];G.append(ring+[ring[0]])
    c0,c1=[[tuple(np.mean(q,0))]*len(q) for q in(G[0],G[-1])];out(m,F,G,(1,1,1));[surf(m,F,[a,b],(1,1,1),fl) for a,b,fl in((c0,G[0],False),(G[-1],c1,False))]
    T(m,F,[(x,top(x)+.002,-.205-.17*(top(x)-.30)/.6-.058) for x in xs],.0055,6,(.90,.89,.86))
    for s in(-1,1):   # an arm that rolls outward, its round front edged with a cord
        xc,yc,r=X-.075,.605,.085;a=np.linspace(pi*1.02,-pi*.40,15);prof=[(X-.165,.27),(X-.163,.45)]+[(xc+r*cos(t),yc+r*sin(t)) for t in a]+[(X-.075,.49),(X-.080,.27)];zs=[-.335,-.33,-.10,.12,.285,.300];R=[]
        for i,z in enumerate(zs):
            k=.92 if i in(0,5) else 1;c=np.mean(prof,0);sag=.0 if z>-.1 else .10*(-.1-z)/.235;q=[(s*(c[0]+(px-c[0])*k),c[1]+(py-c[1])*k+sag*(py-.27)/.4,z) for px,py in prof];R.append(q+[q[0]])
        out(m,F,R,(1,1,1));upr(m,F,[(s*(np.mean(prof,0)[0]+(px-np.mean(prof,0)[0])*.93),np.mean(prof,0)[1]+(py-np.mean(prof,0)[1])*.93) for px,py in prof][::s],.296,.006,(1,1,1),.001);T(m,F,[(s*px,py,.292) for px,py in prof],.0058,6,(.90,.89,.86))
    cush(m,w-.36,.115,D-.235,(0,.468,.065),puff=.022)
    for s,c1 in((-1,(.86,.80,.66)),(1,(.86,.80,.66))):
        o=M();cush(o,.40,.12,.40,(0,0,0),C=c1,puff=.045);t=M();t.merge(o,(0,0,0),rx=pi/2-.28,ry=0);u=M();u.merge(t,(0,0,0),ry=-s*.42);m.merge(u,(s*(X-.36),.715,-.10))
    return m
def cnchr(arm=False):   # a chair with a back like a vase, bowed knees and a slip seat
    m=M();C=MAH;W,D,h=.52,.46,.43
    for s in(-1,1):cabr(m,s*(W/2-.045),D/2-.04,h-.02,C)
    for s in(-1,1):   # the back legs run on up into the back
        P=[(s*.185,0,-.265),(s*.190,.20,-.215),(s*.195,.42,-.19),(s*.205,.62,-.205),(s*.198,.82,-.245),(s*.165,.965,-.275),(s*.10,1.012,-.287),(0,.995,-.285)];T(m,'walnut',P,.0165,8,C,k=6)
    bx(m,'walnut',W-.09,.055,.024,0,h-.035,D/2-.03,C,.006);bx(m,'walnut',.40,.055,.022,0,h-.035,-.185,C,.004)
    for s in(-1,1):o=M();bx(o,'walnut',.022,.055,D-.06,0,0,0,C,.004);m.merge(o,(s*(W/2-.056),h-.035,.018),ry=-s*.10)
    a=[(0,.425),(.058,.425),(.045,.47),(.030,.53),(.040,.60),(.066,.68),(.074,.745),(.062,.80),(.044,.845),(.052,.90),(.078,.955),(.082,.995),(0,.998)];Q=spl(a[1:-1],25);pol=[(x,y) for x,y in Q]+[(-x,y) for x,y in Q[::-1]];zz=lambda y:-.190-.16*max(0,(y-.42)/.58)**1.3
    G=[[(x,y,zz(y)+.006) for x in np.linspace(-w_,w_,7)] for w_,y in Q];surf(m,'walnut',G,C);surf(m,'walnut',np.array(G)-[0,0,.012],C,True)
    for s in(-1,1):T(m,'walnut',[(s*x,y,zz(y)) for x,y in Q],.0065,6,C)
    fan(m,0,.955,zz(.955)+.008,.040,C,9);o=M();cush(o,.45,.055,.42,(0,0,0),mat='velvet',puff=.022);m.merge(o,(0,h+.012,.012))
    if arm:
        for s in(-1,1):T(m,'walnut',[(s*.20,.68,-.205),(s*.27,.675,-.05),(s*.285,.655,.10),(s*.262,.640,.135)],.0165,8,C,k=5);T(m,'walnut',[(s*.268,.64,.105),(s*.262,.55,.07),(s*.235,.42,.09)],.013,8,C,k=5)
    return m
def cnwks(w=1.62):   # wicker for the sunroom: braided rim, woven sides, a cushion
    m=M();D=.74;X=w/2;C=RSH;R=np.linspace(-pi*.98,-pi*.02,53)   # the shell: a plan like a U, higher behind
    pl=lambda u:(X*np.sign(cos(u))*abs(cos(u))**.55,-D/2+.04+(D-.10)*(1-abs(sin(u))**.62));P=[pl(u) for u in R];hi=lambda x,z:.60+.27*max(0,min(1,(.16-z)/.42))**1.4+.03*cos(pi*x/w)*(z<0)
    for x,z in((-X+.05,D/2-.10),(X-.05,D/2-.10),(-X+.10,-D/2+.09),(X-.10,-D/2+.09)):L(m,'rattan',[(0,0),(.019,0),(.022,.02),(.021,.36),(0,.36)],(x,0,z),C,12);[T(m,'rattan',[(x+.026*cos(t),.05+k*.012,z+.026*sin(t)) for t in np.linspace(0,2*pi,9)],.0065,5,C) for k in range(3)]
    for y0 in np.arange(.235,.36,.0255):T(m,'rattan',[(X-.055,y0,D/2-.09),(0,y0-.012,D/2-.085),(.055-X,y0,D/2-.09)],.0100,5,(np.array(C)*(.86+.10*((y0*40)%2>1))).tolist(),k=4);T(m,'rattan',[(x*.985,y0,z) for x,z in P[::3]],.0115,5,(np.array(C)*(.86+.10*((y0*40)%2>1))).tolist())
    for j in range(12):
        v=(j+.5)/12;T(m,'rattan',[(x*(1+.018*(-1)**(i+j)),.36+(hi(x,z)-.36)*v,z) for i,(x,z) in enumerate(P[::2])],.0105,5,(np.array(C)*(.84+.12*(j%2))).tolist())
    for i in range(0,53,2):x,z=P[i];T(m,'rattan',[(x,.225,z),(x,hi(x,z),z)],.0075,5,(np.array(C)*.80).tolist())
    for k in range(3):T(m,'rattan',[(x+.012*cos(i*1.05+k*2.09),hi(x,z)+.012+.012*sin(i*1.05+k*2.09),z) for i,(x,z) in enumerate(P)],.0145,6,C)
    bx(m,'rattan',w-.08,.05,.03,0,.335,D/2-.085,C,.012);bx(m,'rattan',w-.10,.028,D-.13,0,.335,0,(.78,.64,.44),.004)
    n=max(1,round(w/.62));q=(w-.16)/n
    for i in range(n):cush(m,q-.012,.105,D-.19,(-w/2+.08+q*(i+.5),.405,.02),mat='canvas',puff=.020)
    for i in range(n):o=M();cush(o,q-.05,.40,.11,(0,0,0),mat='canvas',puff=.035);m.merge(o,(-w/2+.08+q*(i+.5),.625,-D/2+.155),rx=-.20)
    return m
# ---------- case pieces
def cnhib():   # a chest on a stand with bowed legs, a broken scroll pediment with three flames
    m=M();C=MAH;W,D=.98,.52
    for sx in(-1,1):
        for sz in(-1,1):cabr(m,sx*(W/2-.05),sz*(D/2-.05),.40,C,1.25)
    bx(m,'walnut',W,.40,D,0,.575,0,MAD,.004);ap=[(-W/2+.09,.40)]+[(x,y) for x,y in spl([(-W/2+.09,.40),(-.27,.352),(-.16,.385),(-.10,.345),(0,.325),(.10,.345),(.16,.385),(.27,.352),(W/2-.09,.40)],33)];upr(m,'walnut',ap[::-1],D/2-.012,.020,C,.002)
    drw(m,W-.07,.115,0,.700,D/2+.002);[drw(m,.265,.185,s*.316,.522,D/2+.002,p=1) for s in(-1,1)];drw(m,.285,.185,0,.522,D/2+.002,p=1,pw=.0001);fan(m,0,.450,D/2+.012,.115,C)
    bx(m,'walnut',W+.045,.022,D+.035,0,.785,.006,C,.009);w,d=W-.055,D-.035;H0,H1=.796,1.80;bx(m,'walnut',w,H1-H0,d,0,(H0+H1)/2,-.010,MAD,.003);z=d/2-.010+.002
    y=H0+.014
    for h in(.215,.195,.175,.155):drw(m,w-.055,h-.014,0,y+h/2,z);y+=h
    q=(w-.055)/3
    for i in(-1,0,1):drw(m,q-.012,.185,i*q,y+.100,z,p=1,pw=.062 if i else .0001)
    fan(m,0,y+.042,z+.011,.095,C,11)
    for s in(-1,1):L(m,'walnut',[(0,H0),(.018,H0),(.018,H1-.02),(0,H1-.02)],(s*(w/2-.004),0,d/2-.018),C,10);[T(m,'walnut',[(s*(w/2-.004)+.0185*cos(a),H0+.06,d/2-.018+.0185*sin(a)),(s*(w/2-.004)+.0185*cos(a),H1-.07,d/2-.018+.0185*sin(a))],.0032,4,MAD) for a in np.linspace(.2,pi-.2,5)]
    for e,k,yy in((0,.022,H1+.010),(.022,.022,H1+.031),(.045,.020,H1+.051)):bx(m,'walnut',w+.02+e*2,k,d+.02+e,0,yy,e/2-.010,C,.008)
    yb=H1+.060   # the scrolls
    for s in(-1,1):
        cu=spl([(w/2+.03,yb),(w/2-.10,yb+.030),(w/2-.24,yb+.125),(w/2-.33,yb+.185),(.105,yb+.205)],25);pol=[(s*x,y) for x,y in cu]+[(s*.105,yb+.02),(s*(w/2-.02),yb-.002)];upr(m,'walnut',pol[::s],d/2-.045,.030,C,.002)
        for o,r in((.0,.016),(.018,.010)):T(m,'walnut',[(s*x,y+.004-o*.3,d/2-.010-o*.2) for x,y in cu],r,7,C)
        surf(m,'walnut',[[(s*x,y,zz) for zz in(d/2-.03,-d/2)] for x,y in cu],MAD,s<0);
        o=M();L(o,'walnut',[(0,0),(.043,0),(.043,.030),(.030,.036),(.012,.040),(0,.040)],(0,0,0),C,20);m.merge(o,(s*.118,yb+.180,d/2-.040),rx=pi/2)
    def fl(x,y0,k):L(m,'walnut',[(0,0),(.030*k,0),(.030*k,.03),(.018*k,.036),(.026*k,.055),(.034*k,.080),(.026*k,.105),(.012*k,.118),(.017*k,.126),(.022*k,.150),(.016*k,.185),(.006*k,.215),(0,.225)],(x,y0,d/2-.05),C,16)
    bx(m,'walnut',.10,.12,.05,0,yb+.06,d/2-.045,C,.004);fl(0,yb+.12,1.);[fl(s*(w/2-.02),yb+.004,.85) for s in(-1,1)]
    return m
def cnlow():   # the low sister of the highboy, as a dressing table
    m=M();C=MAH;W,D,H=.84,.50,.76
    for sx in(-1,1):
        for sz in(-1,1):cabr(m,sx*(W/2-.045),sz*(D/2-.045),.42,C,1.2)
    bx(m,'walnut',W,.32,D,0,.575,0,MAD,.004);ap=spl([(-W/2+.08,.42),(-.22,.375),(-.14,.405),(0,.350),(.14,.405),(.22,.375),(W/2-.08,.42)],27);upr(m,'walnut',[tuple(q) for q in ap][::-1],D/2-.012,.020,C,.002)
    drw(m,W-.07,.105,0,.668,D/2+.002);[drw(m,.225,.165,s*.265,.512,D/2+.002,p=1) for s in(-1,1)];drw(m,.255,.165,0,.512,D/2+.002,p=1,pw=.0001);fan(m,0,.445,D/2+.012,.100,C);bx(m,'walnut',W+.075,.024,D+.055,0,H-.012,.010,C,.010);return m
def cntlt():   # a tea table on three feet; its edge is carved like a pie crust, and the top tips up to stand against the wall
    m=M();C=MAH;H=.738;R=.40
    for i in range(3):
        a=i*2*pi/3+pi/2;d=np.array((cos(a),sin(a)));Q=spl([(.030,.245,.026),(.085,.250,.030),(.160,.165,.023),(.245,.055,.017),(.292,.022,.021),(.320,.020,.024),(.336,.018,.012)],19);e=np.linspace(0,2*pi,11);t=np.gradient(Q[:,:2],axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);G=[]
        for (r,y,w),(tr,ty) in zip(Q,t):G.append([(d[0]*(r-ty*w*sin(q))-d[1]*w*cos(q)*.9,max(.001,y+tr*w*sin(q)),d[1]*(r-ty*w*sin(q))+d[0]*w*cos(q)*.9) for q in e])
        out(m,'walnut',G,C);S(m,'walnut',.0155,(d[0]*.334,.0165,d[1]*.334),C,n=10)
    L(m,'walnut',[(0,.165),(.022,.165),(.036,.185),(.042,.22),(.040,.28),(.030,.295),(.040,.31),(.058,.35),(.062,.385),(.045,.43),(.028,.45),(.034,.465),(.026,.48),(.022,.56),(.028,.625),(.036,.635),(0,.635)],(0,0,0),C,24)
    for y in(.645,.690):bx(m,'walnut',.24,.014,.24,0,y,0,MAD,.003)
    for x in(-1,1):
        for z in(-1,1):L(m,'walnut',[(0,.65),(.010,.65),(.013,.668),(.010,.685),(0,.685)],(x*.095,0,z*.095),C,10)
    n=121;t=np.linspace(0,2*pi,n);f=lambda t:1+.055*(np.abs(np.cos(t*5))-.6);r=R*f(t)*.965;prof=[(0.0001,.004),(.90,.004),(.935,.006),(.950,.022),(.975,.026),(1.,.016),(.995,.0),(.90,-.012),(0.0001,-.012)]
    G=[[(r[i]*k*cos(t[i]),H-.026+y,r[i]*k*sin(t[i])) for i in range(n)] for k,y in prof];surf(m,'walnut',G,C,False)
    q=m.p['walnut'][-1];P_=np.asarray(q[0]);F_=np.asarray(q[1]);nn=np.cross(P_[F_[:,1]]-P_[F_[:,0]],P_[F_[:,2]]-P_[F_[:,0]]);top=np.abs(P_[F_].mean(1)[:,1]-(H-.022))<.003
    if nn[top,1].sum()<0:m.p['walnut'].pop();surf(m,'walnut',G,C,True)
    return m
def bowl(m,mat,a,b,z,y,dp,C):   # a sink one can look down into: rounded corners, walls that lean in a little, a floor that falls to the drain
    n=40;K=[(1.,0,1.),(.985,-.012,.96),(.965,-dp*.5,.80),(.945,-dp*.86,.66),(.90,-dp*.97,.58),(.80,-dp,.56),(.45,-dp-.004,.60),(.085,-dp-.008,.62)];P=[];O=[]
    for k,h,o in K:
        for i in range(n):
            t=2*pi*i/n;e=(.05 if k>.99 else .14)+.5*max(0,1-k*1.4);cu,su=cos(t),sin(t);P.append((a*k*np.sign(cu)*abs(cu)**e,y+h,z+b*k*np.sign(su)*abs(su)**e));O.append(o)
    F=[f for r in range(len(K)-1) for i in range(n) for f in((r*n+i,r*n+(i+1)%n,(r+1)*n+i),(r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i))];P=np.array(P);F=np.array(F);t=P[F];N=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
    if (N@np.array([0,1,0])).sum()<0:F=F[:,::-1];N=-N
    V=np.zeros_like(P);[np.add.at(V,F[:,q],N) for q in range(3)];V/=np.linalg.norm(V,axis=1,keepdims=True)+1e-9;O=np.array(O)[:,None]
    m.add(mat,P,F,P[:,[0,2]],np.array(C)*O,V);L(m,'black',[(.034,0),(.030,.002),(0,.002)],(0,y-dp-.007,z),(.16,.16,.15),14);L(m,mat,[(.046,-.002),(.046,.002),(.034,.002),(.032,-.002)],(0,y-dp-.006,z),tuple(np.array(C)*.9),16)
def cnpan():   # the cupboards of a butler's pantry: glass doors above, a sink of nickel silver, drawers for the table linen
    m=M();bx=lambda *a:bx_(*a,seg=.30);W,D=1.84,.56;H=2.40;C=WH;mt='white';z0=-D/2
    bx(m,mt,W,.64,D-.04,0,.41,-.02,C,.003);bx(m,mt,W,.17,.02,0,.805,.23,C,.002);[bx(m,mt,W/2-.35,.17,D-.06,q_*(W/4+.175),.805,-.03,C,.002) for q_ in(-1,1)]   # room for the basin in the middle
    bx(m,mt,W-.04,.09,D-.12,0,.045,-.04,(.82,.80,.76),.002);[bx(m,'walnut',w,.035,d_,x,.908,z,(.62,.40,.28),.004) for w,d_,x,z in((W+.02,.128,0,-.218),(W+.02,.070,0,.250),(W/2+.01-.34,.372,-(W/2+.01+.34)/2,.031),(W/2+.01-.34,.372,(W/2+.01+.34)/2,.031))]
    q=W/4
    for i in range(4):
        x=-W/2+q*(i+.5);zf=D/2-.036
        if i in(1,2):
            bx(m,mt,q-.03,.70,.018,x,.485,zf,C,.004);bx(m,mt,q-.14,.58,.010,x,.485,zf+.010,C,.006);S(m,'brass',.013,(x+(q/2-.055)*(1 if i==1 else -1),.60,zf+.020),BRS,n=12)
        else:
            y=.13
            for h in(.26,.22,.22):bx(m,mt,q-.03,h-.014,.018,x,y+h/2,zf,C,.004);bx(m,mt,q-.13,h-.085,.008,x,y+h/2,zf+.010,C,.004);[S(m,'brass',.012,(x+e*.12,y+h/2,zf+.020),BRS,n=12) for e in(-1,1)];y+=h
    for a,b,w,d in((0,.245,.70,.014),(0,-.115,.70,.014),(-.343,.065,.014,.36),(.343,.065,.014,.36)):bx(m,'gloss',w,.012,d,a,.930,b-.03,(.66,.655,.62),.003)
    bowl(m,'gloss',.336,.178,.035,.932,.155,(.64,.635,.60))   # the basin
    for s in(-1,1):T(m,'gloss',[(s*.09,.93,-.165),(s*.09,.985,-.165)],.010,8,(.68,.675,.64));[T(m,'gloss',[(s*.09-.028*cos(a),.99,-.165-.028*sin(a)),(s*.09+.028*cos(a),.99,-.165+.028*sin(a))],.0045,5,(.68,.675,.64)) for a in(0,pi/2)]
    T(m,'gloss',[(-.09,.955,-.165),(.09,.955,-.165)],.008,8,(.68,.675,.64));T(m,'gloss',[(0,.955,-.165),(0,1.15,-.165),(0,1.20,-.13),(0,1.19,-.05),(0,1.12,-.03)],.010,8,(.68,.675,.64),k=5)
    yb,yt=1.36,H-.12;d=.33;zb=z0+d/2;zf=z0+d   # above
    bx(m,mt,W,.022,d,0,yb+.011,zb,C,.003);bx(m,mt,W,.022,d,0,yt,zb,C,.003);bx(m,mt,W,yt-yb,.012,0,(yb+yt)/2,z0+.006,(.95,.93,.88),.001);bx(m,mt,W,.44,.010,0,1.14,z0+.005,C,.001)
    for i in range(5):bx(m,mt,.024,yt-yb,d,-W/2+.012+(W-.024)*i/4,(yb+yt)/2,zb,C,.002)
    for y in(1.66,1.97):bx(m,mt,W-.03,.016,d-.05,0,y,zb-.012,C,.002)
    for i in range(4):
        x=-W/2+q*(i+.5);w=q-.028;h=yt-yb-.05;y=(yb+yt)/2
        for s in(-1,1):bx(m,mt,.048,h,.020,x+s*(w/2-.024),y,zf+.010,C,.003);bx(m,mt,w-.09,.052,.020,x,y+s*(h/2-.026),zf+.010,C,.003)
        bx(m,'clear',w-.09,h-.10,.003,x,y,zf+.008,(.93,.96,.96),.0005)
        for k in(1,2):pb9(m,mt,w-.09,.013,.012,x,y-h/2+.05+(h-.10)*k/3,zf+.010,C)
        for s in(-1,1):pb9(m,mt,.013,h-.10,.012,x+s*(w-.09)/6,y,zf+.010,C)
        S(m,'brass',.012,(x+(w/2-.024)*(1 if i%2==0 else -1),y-h/2+.16,zf+.026),BRS,n=12)
    for e,k,y in((0,.05,H-.095),(.025,.03,H-.055),(.055,.040,H-.020)):bx(m,mt,W+e*2,k,d+.02+e,0,y,zb+.01+e/2,C,.008)
    r_=np.random.default_rng(5)   # the good china: plates stood on edge, cups, glasses, a tureen
    for i in range(4):
        x=-W/2+q*(i+.5)
        if i in(0,3):
            for j in range(3):
                for y in(yb+.024,1.668):o=M();L(o,'ceramic',[(0,0),(.075,0),(.115,.012),(.118,.016),(.075,.006),(0,.006)],(0,0,0),(.96,.96,.94),16);L(o,'ceramic',[(.100,.0098),(.113,.0155)],(0,0,0),(.20,.32,.55),16);m.merge(o,(x+(j-1)*.155*.98,y+.118,z0+.045),rx=pi/2-.16)
            for j in range(4):L(m,'ceramic',[(0,0),(.018,0),(.034,.012),(.040,.045),(.038,.045),(.030,.012),(0,.006)],(x+(j-1.5)*.105,1.978,zb),(.96,.96,.94),12)
        else:
            L(m,'ceramic',[(0,0),(.05,0),(.045,.014),(.085,.045),(.098,.085),(.100,.095),(.060,.125),(.018,.135),(.022,.150),(.012,.162),(0,.164)],(x-.04,yb+.022,zb),(.96,.96,.94),28,2);ring(m,'ceramic',.099,.0035,(x-.04,yb+.112,zb),(.20,.32,.55),28)
            for y,h in((1.668,.12),(1.978,.10)):[L(m,'clear',[(0,.003),(.026,.003),(.026,.005),(.005,.010),(.005,h*.45),(.028,h*.60),(.031,h),(.029,h),(.026,h*.62),(0,h*.50)],(x+(j-1.5)*.092,y,zb+.03*(-1)**j),(.95,.97,.97),10) for j in range(4)]
    return m
# ---------- things of the twenties
def cnhrn():   # a radio of three dials and a loudspeaker like a gooseneck horn
    m=M();C=MAH;bx(m,'walnut',.72,.21,.28,0,.115,-.02,C,.006);bx(m,'walnut',.76,.018,.32,0,.229,-.02,MAD,.006);bx(m,'walnut',.76,.020,.32,0,.010,-.02,MAD,.006);bx(m,'black',.66,.165,.008,0,.116,.122,(.13,.11,.10),.003)
    for i in(-1,0,1):
        o=M();L(o,'black',[(0,0),(.050,0),(.050,.006),(.030,.010),(.018,.030),(.012,.032),(0,.032)],(0,0,0),(.07,.06,.06),22);L(o,'brass',[(.044,.0062),(.0485,.0062),(.0485,.0075),(.044,.0075)],(0,0,0),BRS,22);m.merge(o,(i*.20,.135,.126),rx=pi/2);T(m,'white',[(i*.20,.158,.160),(i*.20,.166,.158)],.0014,4)
        S(m,'brass',.010,(i*.20,.055,.130),BRS,n=10)
    for i in(-1,1):o=M();L(o,'black',[(0,0),(.018,0),(.015,.018),(0,.018)],(0,0,0),(.07,.06,.06),14);m.merge(o,(i*.10,.060,.126),rx=pi/2)
    x=.20;L(m,'black',[(0,.238),(.085,.238),(.088,.250),(.060,.268),(.030,.280),(.026,.30),(0,.30)],(x,0,-.02),IRO,26)   # the horn
    P=spl([(x,.29,-.02),(x+.005,.40,-.05),(x-.01,.51,-.045),(x-.05,.595,.0),(x-.09,.625,.075)],25);R=spl([.015,.019,.026,.040,.062],25);T_=np.gradient(P,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)
    P2=[P[-1]+T_[-1]*q for q in(.035,.062,.080,.086)];R2=[.088,.125,.162,.170];P=np.vstack([P,P2]);R=np.r_[R,R2];T_=np.vstack([T_,[T_[-1]]*4]);u=np.cross(T_,[1,0,0]);u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(T_,u);e=np.linspace(0,2*pi,33);k=lambda i:np.maximum(0,(i-20)/9)*.045
    G=[[P[i]+(u[i]*cos(t)+v[i]*sin(t))*R[i]*(1+k(i)*cos(8*t)) for t in e] for i in range(len(P))];surf(m,'gloss',G,(.10,.085,.075),False);surf(m,'gloss',np.array(G)-T_[:,None]*.002,(.34,.20,.12),True);return m
def cntel():   # a telephone in two parts, on a small shelf stand
    m=M();C=(.075,.07,.07);L(m,'gloss',[(0,0),(.062,0),(.064,.010),(.050,.026),(.024,.036),(.015,.050),(.013,.215),(.018,.235),(.020,.262),(.012,.272),(0,.272)],(0,0,0),C,28,2);o=M();L(o,'gloss',[(0,-.022),(.026,-.022),(.028,.0),(.020,.012),(.014,.022),(.022,.045),(.034,.066),(.035,.070),(.030,.068),(.012,.030),(0,.028)],(0,0,0),C,24);m.merge(o,(0,.262,.008),rx=pi/2-.18)
    T(m,'gloss',[(0,.185,0),(-.050,.185,.0),(-.062,.196,0)],.0045,6,C);[T(m,'gloss',[(-.048,.185,0),(-.062,.188,s*.016),(-.080,.193,s*.018)],.0035,5,C) for s in(-1,1)]
    o=M();L(o,'gloss',[(0,-.075),(.013,-.075),(.015,-.055),(.013,-.03),(.017,.04),(.021,.052),(.030,.064),(.031,.076),(.022,.078),(0,.070)],(0,0,0),C,20);m.merge(o,(-.072,.175,0),rz=.05);L(m,'brass',[(.0135,.05),(.0155,.05),(.0155,.056),(.0135,.056)],(0,0,0),BRS,16)
    T(m,'cord',[(-.075,.10,0),(-.082,.05,.02),(-.066,.012,.05),(-.02,.006,.085),(.05,.006,.07),(.058,.012,.03)],.0030,5,(.28,.20,.12),k=6);return m
def cngrl():   # a tea wagon for the sunroom: a glass tray on two big wheels
    m=M();C=MAH;W,D=.76,.44
    for y,w in((.70,W),(.27,W-.06)):
        bx(m,'walnut',w,.018,D,0,y,0,C,.006)
        for s in(-1,1):bx(m,'walnut',w,.035,.012,0,y+.020,s*(D/2-.006),C,.004)
    for s in(-1,1):
        for q in(-1,1):L(m,'walnut',[(0,.05 if s<0 else .16),(.014,.05 if s<0 else .16),(.018,.20),(.013,.26),(.017,.30),(.012,.36),(.018,.48),(.013,.58),(.018,.63),(.018,.70),(0,.70)],(s*(W/2-.055),0,q*(D/2-.045)),C,14,2)
    for q in(-1,1):   # two big wheels, two little ones
        z=q*(D/2+.022);o=M();ring(o,'black',.150,.0085,(0,0,0),IRO,36,rx=pi/2);ring(o,'walnut',.140,.010,(0,0,0),C,36,rx=pi/2);[T(o,'walnut',[(.018*cos(a),.018*sin(a),0),(.135*cos(a),.135*sin(a),0)],.0062,6,C) for a in np.arange(10)*pi/5];S(o,'walnut',.024,(0,0,0),C,n=12);m.merge(o,(W/2-.055,.160,z));o=M();ring(o,'black',.026,.008,(0,0,0),IRO,18,rx=pi/2);S(o,'brass',.012,(0,0,0),BRS,n=8);m.merge(o,(-W/2+.055,.034,q*(D/2-.045)))
    T(m,'walnut',[(W/2-.055,.160,-D/2-.02),(W/2-.055,.160,D/2+.02)],.009,8,C);[T(m,'walnut',[(-W/2+.01,.70,q*(D/2-.04)),(-W/2-.09,.745,q*(D/2-.04)),(-W/2-.12,.765,q*(D/2-.06))],.011,8,C,k=5) for q in(-1,1)];T(m,'walnut',[(-W/2-.12,.765,-D/2+.05),(-W/2-.12,.765,D/2-.05)],.013,8,C)
    bx(m,'clear',W-.06,.005,D-.05,0,.7120,0,(.92,.96,.96),.001);return m
def loco(c=(.11,.13,.12)):   # a small steam engine and its tender; +x is forward
    m=M();o=M();L(o,'gloss',[(0,0),(.0125,0),(.013,.004),(.012,.006),(.012,.066),(.0128,.067),(.0128,.071),(.008,.073),(0,.073)],(0,0,0),c,14);m.merge(o,(-.020,.030,0),rz=-pi/2)
    bx(m,'gloss',.115,.005,.026,.000,.0165,0,c,.001);bx(m,'gloss',.034,.032,.028,-.036,.034,0,c,.002);bx(m,'gloss',.042,.0035,.033,-.036,.0515,0,(.40,.10,.08),.001);[pb9(m,'paper',.012,.011,.0290,-.036+e*.008,.041,0,(.95,.85,.55)) for e in(-1,1)]
    L(m,'gloss',[(0,0),(.0042,0),(.0038,.014),(.0058,.019),(.0058,.021),(0,.021)],(.042,.040,0),c,10);S(m,'brass',.0055,(.018,.0425,0),BRS,n=8);S(m,'gloss',.0055,(.000,.0425,0),c,n=8);S(m,'glow',.0045,(.0545,.0415,0),(1,.92,.7),n=8)
    for s in(-1,1):
        for x in(-.026,-.004,.018):o=M();ring(o,'steel',.0095,.0016,(0,0,0),(.50,.12,.10),14,rx=pi/2,q=4);[T(o,'steel',[(-.009*cos(a),-.009*sin(a),0),(.009*cos(a),.009*sin(a),0)],.0010,4,(.50,.12,.10)) for a in np.arange(3)*pi/3];m.merge(o,(x,.0110,s*.0125))
        o=M();ring(o,'steel',.0052,.0015,(0,0,0),(.5,.12,.10),10,rx=pi/2,q=4);m.merge(o,(.043,.0066,s*.0125));T(m,'steel',[(-.026,.0085,s*.0148),(.018,.0085,s*.0148),(.036,.0125,s*.0148)],.0011,4);bx(m,'gloss',.013,.009,.006,.038,.0145,s*.0135,c,.001)
    upr(m,'gloss',[(.056,.006),(.070,.005),(.058,.018)],-.012,.024,c,.0008)
    return m
def wagn(c,kind=0):   # a carriage or a wagon, 0 = with windows
    m=M();bx(m,'gloss',.104,.004,.024,0,.0155,0,(.12,.11,.10),.001)
    if kind==0:bx(m,'gloss',.102,.030,.028,0,.0325,0,c,.002);bx(m,'gloss',.106,.005,.031,0,.0495,0,(.22,.22,.22),.002);[pb9(m,'paper',.0095,.010,.0290,-.039+i*.0156,.037,0,(.96,.86,.58)) for i in range(6)]
    elif kind==1:bx(m,'gloss',.096,.030,.028,0,.0325,0,c,.001);bx(m,'gloss',.100,.004,.030,0,.0490,0,tuple(np.array(c)*.6),.001);[bx(m,'gloss',.022,.024,.0295,0,.0325,0,tuple(np.array(c)*.75),.0005)]
    else:bx(m,'gloss',.096,.016,.028,0,.0250,0,c,.001);[S(m,'matte',.009,(-.036+i*.0145,.0335,.004*(-1)**i),(.10,.10,.11),n=6) for i in range(6)]
    for s in(-1,1):
        for x in(-.036,-.024,.024,.036):o=M();ring(o,'steel',.0052,.0014,(0,0,0),(.35,.35,.36),9,rx=pi/2,q=4);m.merge(o,(x,.0066,s*.0115))
    return m
def hous7(w,h,d,c,r=(.45,.20,.15),st=0):   # a small house for the layout
    m=M();bx(m,'smooth',w,h,d,0,h/2,0,c,.001);y=h;q=d/2+.007;R_=d*.42
    for s in(-1,1):P=np.array([(-w/2-.006,y-.004,s*q),(w/2+.006,y-.004,s*q),(w/2+.006,y+R_,0),(-w/2-.006,y+R_,0)],float);surf(m,'matte',[[P[0],P[3]],[P[1],P[2]]],r,s>0)
    for s in(-1,1):V=np.array([(s*w/2,y,-d/2),(s*w/2,y,d/2),(s*w/2,y+R_-.004,0)]);F=np.array([[0,1,2]]) if s<0 else np.array([[0,2,1]]);m.add('smooth',V,F,V[:,[2,1]],c,np.tile([s,0,0.],(3,1)))
    n=max(2,int(w/.022))
    for s in(-1,1):[pb9(m,'paper',.008,.011,.001,-w/2+w*(i+.5)/n,h*.58,s*d/2,(1.,.88,.55)) for i in range(n)]
    bx(m,'smooth',.010,.020,.001,w*.05,.010,d/2+.0004,(.35,.20,.14),.0002);bx(m,'smooth',.008,.020,.008,w*.25,y+R_*.9,-d*.12,(.55,.28,.22),.0005)
    if st:bx(m,'smooth',w*1.35,.004,.030,0,h*.62,d/2+.014,r,.001);[T(m,'smooth',[(x,0,d/2+.026),(x,h*.62,d/2+.026)],.0016,5,(.9,.88,.82)) for x in(-w*.55,0,w*.55)]
    return m
def cntrn():   # a whole railroad on a table: hills with a tunnel, a river with a bridge, a town with a station
    m=M();W,D,H=2.60,1.24,.76;GR=(.23,.36,.13);rg=np.random.default_rng(12)
    for s in(-1,1):
        for q in(-1,1):bx(m,'pine',.070,H-.10,.070,s*(W/2-.12),(H-.10)/2,q*(D/2-.12),PN_,.005)
        bx(m,'pine',.022,.08,D-.24,s*(W/2-.12),.20,0,PN_,.004);bx(m,'pine',.024,.13,D,s*(W/2-.012),H-.035,0,PN_,.004)
    for q in(-1,1):bx(m,'pine',W,.13,.024,0,H-.035,q*(D/2-.012),PN_,.004)
    bx(m,'pine',W-.24,.016,D-.24,0,.25,0,PN_,.003)
    a,b=W/2-.16,D/2-.16;n=96
    def loop(t,sx=1.,sz=1.):   # the big loop: straight sides, round ends
        c,s_=cos(t),sin(t);return (a*sx*np.sign(c)*abs(c)**.62,b*sz*np.sign(s_)*abs(s_)**.62)
    rv=lambda z:.44+.09*sin(z*4.6);nx,nz=66,34;X=np.linspace(-W/2+.024,W/2-.024,nx);Z=np.linspace(-D/2+.024,D/2-.024,nz);Lp=np.array([loop(t) for t in np.linspace(0,2*pi,240)]);Li=np.array([(-.40+.44*cos(t),.02+.236*sin(t)) for t in np.linspace(0,2*pi,120)])
    tun=lambda x,z:max(0,1-((x+.96)/.40)**2-((z+.40)/.30)**2)
    def hgt(x,z):
        h=.004*sin(x*9)*cos(z*11);h+=.34*tun(x,z)**.75
        d=min(np.hypot(Lp[:,0]-x,Lp[:,1]-z).min(),np.hypot(Li[:,0]-x,Li[:,1]-z).min());k=min(1,max(0,(d-.035)/.05));h*=k if tun(x,z)<=.0 else 1;r=abs(x-rv(z));h=h if r>.085 else -.055+max(0,r-.045)*1.2
        return H+.002+h
    HG=np.array([[hgt(x,z) for z in Z] for x in X]);G=np.array([[(x,HG[i,j],z) for j,z in enumerate(Z)] for i,x in enumerate(X)]);surf(m,'wool',G,GR,True);q=m.p['wool'][-1]
    if np.asarray(q[4])[:,1].mean()<0:m.p['wool'].pop();surf(m,'wool',G,GR,False)
    surf(m,'gloss',[[(rv(z)-.075,H-.034,z),(rv(z)+.075,H-.034,z)] for z in Z],(.28,.46,.56),False);q=m.p['gloss'][-1]
    if np.asarray(q[4])[:,1].mean()<0:m.p['gloss'].pop();surf(m,'gloss',[[(rv(z)-.075,H-.034,z),(rv(z)+.075,H-.034,z)] for z in Z],(.28,.46,.56),True)
    yb=H+.012
    def track(P,skip=lambda x,z:False):   # stone bed, ties, two rails
        P=np.array(P);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);n_=np.c_[-t[:,1],t[:,0]]
        up=lambda A:np.asarray(m.p['matte'][-1][4])[:,1].mean()<0
        G=[[(p[0]+q[0]*o,yb+y,p[1]+q[1]*o) for o,y in((-.034,-.012),(-.022,0),(.022,0),(.034,-.012))] for p,q in zip(P,n_)];surf(m,'matte',G,(.46,.43,.39),False)
        if up(0):m.p['matte'].pop();surf(m,'matte',G,(.46,.43,.39),True)
        for s in(-1,1):T(m,'steel',[(p[0]+q[0]*.0115*s,yb+.0050,p[1]+q[1]*.0115*s) for p,q in zip(P,n_)],.0017,4,(.72,.70,.66))
        L_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        for u in np.arange(.01,L_[-1],.021):x,z=np.interp(u,L_,P[:,0]),np.interp(u,L_,P[:,1]);i=min(len(P)-1,np.searchsorted(L_,u));bx7(m,x,yb+.0015,z,.034,.003,.0075,-np.arctan2(n_[i][1],n_[i][0]),(.30,.20,.13))
        return P,t
    def bx7(m,x,y,z,w,h,d,ry,C):
        c,s=cos(ry),sin(ry);f=lambda u,v:(x+u*c+v*s,-u*s+v*c+z);Q=[f(-w/2,-d/2),f(w/2,-d/2),f(w/2,d/2),f(-w/2,d/2)];V=np.array([(p[0],y+h/2,p[1]) for p in Q]);F=np.array([[0,2,1],[0,3,2]]);nn=np.cross(V[2]-V[0],V[1]-V[0]);F=F if nn[1]>0 else F[:,::-1];m.add('matte',V,F,V[:,[0,2]],C,np.tile([0,1.,0],(4,1)))
    P,t=track([loop(t) for t in np.linspace(0,2*pi,n+1)]);Q,t2=track(np.vstack([Li,Li[:1]])[::1])
    for zc in(b,-b):   # a red bridge of iron over the river, front and back
        xc=rv(zc);
        for s in(-1,1):
            z=zc+s*.034;T(m,'gloss',[(xc-.13,yb-.004,z),(xc+.13,yb-.004,z)],.0035,5,(.60,.16,.12));ar=[(xc+u*.13,yb+.052*(1-u*u),z) for u in np.linspace(-1,1,13)];T(m,'gloss',ar,.0032,5,(.60,.16,.12));[T(m,'gloss',[(p[0],yb-.004,z),p],.0018,4,(.60,.16,.12)) for p in ar[1:-1]]
        for e in(-1,1):bx(m,'stone',.028,.075,.085,xc+e*.095,yb-.044,zc,(.72,.70,.66),.002)
    def onto(o,P,t,u,k=1):   # a vehicle on the rails at distance u
        L_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=u%L_[-1];x,z=np.interp(u,L_,P[:,0]),np.interp(u,L_,P[:,1]);i=min(len(P)-1,np.searchsorted(L_,u));m.merge(o,(x,yb+.0045,z),ry=np.arctan2(-t[i][1],t[i][0]))
    tot=np.hypot(*np.diff(P,axis=0).T).sum();u0=tot*.33
    for i,o in enumerate((loco(),wagn((.11,.13,.12),2),wagn((.42,.13,.10)),wagn((.42,.13,.10)),wagn((.42,.13,.10)))):onto(o,P,t,u0-.121*i)
    for i,o in enumerate((loco((.12,.22,.34)),wagn((.55,.38,.16),1),wagn((.26,.34,.24),1),wagn((.32,.30,.28),2),wagn((.55,.16,.12),1))):onto(o,Q,t2,.55-.121*i)
    # tunnel mouths of stone
    d_=[tun(x,z) for x,z in P];ins=[i for i,v in enumerate(d_) if v>.06];
    if ins:
        for i in(ins[0],ins[-1]):
            o=M();e=np.linspace(0,pi,13);
            for a0,a1 in zip(e[:-1],e[1:]):upr(o,'stone',[(.036*cos(a0),.034+.036*sin(a0)),(.056*cos(a0),.034+.056*sin(a0)),(.056*cos(a1),.034+.056*sin(a1)),(.036*cos(a1),.034+.036*sin(a1))],0,.022,(.70,.67,.62),.0008)
            [bx(o,'stone',.020,.036,.022,s*.046,.017,.011,(.70,.67,.62),.001) for s in(-1,1)];upr(o,'black',[(.036,0)]+[(.036*cos(q),.034+.036*sin(q)) for q in e]+[(-.036,0)],.006,.002,(.02,.02,.02),.0003);tt=t[i]*(1 if i==ins[-1] else -1);m.merge(o,(P[i][0]+tt[0]*.012,yb-.004,P[i][1]+tt[1]*.012),ry=np.arctan2(tt[0],tt[1]))
    gy=lambda x,z:hgt(x,z)
    for x,z,ry,a_ in((-.40,.02,0,(.15,.040,.052,(.72,.38,.28),(.24,.27,.30),1)),(-.62,.03,.5,(.052,.036,.044,(.92,.90,.84),(.42,.20,.16))),(-.20,.05,-.4,(.056,.050,.046,(.66,.34,.26),(.28,.30,.32))),(.72,.12,.2,(.070,.050,.052,(.93,.91,.86),(.30,.33,.36))),(.86,-.02,-.3,(.058,.042,.046,(.70,.38,.30),(.27,.29,.31))),(.70,-.14,.1,(.054,.040,.044,(.84,.74,.50),(.46,.22,.16))),(1.00,.16,1.3,(.058,.044,.044,(.62,.70,.66),(.36,.24,.18))),(.92,-.22,.4,(.050,.036,.042,(.93,.91,.86),(.45,.21,.16)))):m.merge(hous7(*a_),(x,gy(x,z)-.002,z),ry=ry)
    o=M();bx(o,'smooth',.040,.040,.056,0,.020,0,(.95,.94,.90),.001);bx(o,'smooth',.024,.066,.024,0,.033,.036,(.95,.94,.90),.001);L(o,'matte',[(.017,.066),(.0,.128)],(0,0,.036),(.24,.27,.30),4);[surf(o,'matte',[[(s*.024,.038,-.030),(0,.062,-.030)],[(s*.024,.038,.026),(0,.062,.026)]],(.24,.27,.30),s<0) for s in(-1,1)]
    m.merge(hous7(.10,.055,.07,(.64,.16,.13),(.25,.26,.28)),(1.03,gy(1.03,-.36)-.002,-.36),ry=.5);L(m,'smooth',[(0,0),(.020,0),(.020,.075),(.014,.090),(0,.095)],(1.10,gy(1.1,-.30)-.002,-.30),(.80,.79,.76),14)
    for _ in range(150):   # trees: firs on the hill, round ones by the water and the houses
        x,z=rg.uniform(-W/2+.05,W/2-.05),rg.uniform(-D/2+.05,D/2-.05)
        if min(np.hypot(Lp[:,0]-x,Lp[:,1]-z).min(),np.hypot(Li[:,0]-x,Li[:,1]-z).min())<(.060 if tun(x,z)<.18 else 0) or abs(x-rv(z))<.105:continue
        if any(np.hypot(x-u,z-v)<r for u,v,r in((-.40,.04,.13),(-.62,.03,.055),(-.20,.05,.055),(.72,.12,.06),(.86,-.02,.055),(.70,-.14,.055),(1.0,.16,.055),(.92,-.22,.05),(1.03,-.36,.08),(1.1,-.3,.04))):continue
        y=gy(x,z)-.003;k=rg.uniform(.75,1.35)
        if tun(x,z)>.02 or rg.random()<.3:L(m,'wool',[(.020*k,.010*k),(.012*k,.030*k),(.015*k,.030*k),(.007*k,.052*k),(.010*k,.052*k),(0,.082*k)],(x,y,z),tuple(np.array((.13,.27,.15))*rg.uniform(.8,1.2)),7);pb9(m,'oak',.004,.014*k,.004,x,y+.007*k,z,(.3,.2,.13))
        else:S(m,'wool',.019*k,(x,y+.040*k,z),tuple(np.array((.30,.44,.17))*rg.uniform(.8,1.25)),n=7);pb9(m,'oak',.004,.026*k,.004,x,y+.013*k,z,(.35,.24,.16))
    x=W/2-.33;o=M();bx(o,'black',.17,.055,.115,0,.0275,0,(.13,.12,.12),.004);[o.merge(cyl(M(),'brass',.014,.012,(0,0,0),C=BRS,n=14),(s*.045,.055,-.012)) for s in(-1,1)];[T(o,'gloss',[(s*.045,.066,-.012),(s*.045+.020,.070,.012)],.004,6,(.62,.12,.10)) for s in(-1,1)];m.merge(o,(x,.258,.10),ry=.2)
    return m
PN_=(.80,.58,.36)
def cnbld():   # a wall clock shaped like a banjo: round face, slim neck, painted box
    m=M();C=MAH;L_=.86;o=M();L(o,'walnut',[(0,0),(.105,0),(.108,.03),(.098,.045),(0,.045)],(0,0,0),C,32);L(o,'brass',[(.086,.046),(.100,.046),(.098,.056),(.088,.056)],(0,0,0),BRS,32);L(o,'paper',[(.087,.0465),(.083,.0466),(.070,.0467),(.045,.0468),(.020,.0469),(0,.047)],(0,0,0),(.96,.95,.90),32);m.merge(o,(0,.68,0),rx=pi/2)
    for i in range(12):a=i*pi/6;bx(m,'black',.004,.011 if i%3 else .017,.0008,.074*sin(a),.68+.074*cos(a),.0478,(.06,.06,.06),.0002) if i%3==0 and i%6==0 else S(m,'black',.0038 if i%3 else .0055,(.074*sin(a),.68+.074*cos(a),.0474),(.06,.06,.06),sy=1,n=6)
    for a,l,w in((-.95,.040,.0036),(1.05,.062,.0028)):T(m,'black',[(0,.68,.050),(l*sin(a),.68+l*cos(a),.050)],w*.6,5,(.06,.06,.06))
    upr(m,'walnut',[(-.030,.60),(-.0535,.262),(.0535,.262),(.030,.60)],0,.040,C,.003);upr(m,'gloss',[(-.020,.585),(-.041,.280),(.041,.280),(.020,.585)],.040,.003,(.12,.20,.30),.0008);[T(m,'brass',[(s*.024,.59,.043),(s*.046,.274,.043)],.0026,5,BRS) for s in(-1,1)]
    for y in np.linspace(.33,.55,6):S(m,'brass',.0045,(0,y,.0435),BRS,n=6)
    bx(m,'walnut',.24,.20,.055,0,.165,.0275,C,.004);bx(m,'gloss',.185,.145,.004,0,.165,.0555,(.92,.89,.78),.001);[bx(m,'brass',w,h,.006,x,y,.0565,BRS,.001) for w,h,x,y in((.20,.010,0,.240),(.20,.010,0,.090),(.010,.16,-.096,.165),(.010,.16,.096,.165))]
    upr(m,'gloss',[(-.090,.095),(.090,.095),(.090,.135),(.04,.150),(-.02,.138),(-.090,.152)],.0575,.0008,(.38,.50,.30),.0001);bx(m,'gloss',.050,.030,.0008,.02,.160,.0585,(.66,.32,.25),.0001);upr(m,'gloss',[(-.008,.175),(.048,.175),(.040,.190),(.000,.190)],.0580,.0008,(.25,.27,.30),.0001);[S(m,'gloss',.013,(x,.166,.0575),(.20,.34,.18),n=8,sy=1.2) for x in(-.045,.065)]
    L(m,'brass',[(0,.785),(.010,.785),(.012,.80),(.006,.812),(.014,.826),(.014,.840),(.005,.860),(0,.866)],(0,0,.022),BRS,14);bx(m,'walnut',.20,.018,.045,0,.055,.0225,C,.006);L(m,'brass',[(0,.0),(.008,.006),(.012,.022),(.022,.040),(0,.046)],(0,0,.022),BRS,14)
    M2=M();[M2.add(k,np.asarray(q[0],float)-[0,.44,0],*q[1:]) for k,l in m.p.items() for q in l];return M2
def mid7(f,d):
    def g():m=M();m.merge(f(),(0,0,d));return m
    return g
_U=['#f1ead9','#c9b27c','#6f7f63','#7f97a6','#a4553f','#3e5148','#d9c3b0'];_W=['#ffffff','#e0b98c','#c08a60','#7b5a48','#4a3a34'];_V=['#51664f','#7f97a6','#a4553f','#d8c48e','#3b4a5e','#efe6d3'];_R=['#ffffff','#5f7a63','#e9e4d6','#3e5148','#a9b7ab'];_n='Colonial Revival'
add12(_n,'Seating',[('cn_sof','Camelback sofa','couch humped back rolled arms three seat formal '+_k,cnsof,_U),('cn_set','Camelback settee','loveseat small sofa humped back rolled arms '+_k,lambda:cnsof(1.42),_U),('cn_chr','Dining chair with a vase-shaped back','side chair cabriole bowed legs shell mahogany '+_k,cnchr,_V),('cn_arm','Armchair with a vase-shaped back','host carver chair cabriole bowed legs shell mahogany '+_k,lambda:cnchr(True),_V),('cn_wsf','Wicker sofa with cushions','couch sunroom porch rattan braided '+_k,cnwks,_U),('cn_wch','Wicker armchair with cushions','sunroom porch rattan braided '+_k,lambda:cnwks(.80),_U)])
add12(_n,'Storage',[('cn_hib','Highboy with carved flames','tall chest of drawers tallboy bonnet scroll pediment cabriole mahogany '+_k,mid7(cnhib,-.01),_W),('cn_low','Lowboy dressing table','dresser vanity drawers shell cabriole mahogany '+_k,cnlow,_W)])
add12(_n,'Tables',[('cn_tlt','Tilt-top tea table','round pedestal pie crust tripod mahogany '+_k,cntlt,_W),('cn_wag','Tea wagon on two big wheels','cart trolley serving sunroom mahogany '+_k,cngrl,_W)])
add12(_n,'Kitchen',[('cn_pan',"Butler's pantry cupboards",'china glass doors sink nickel dish cabinet '+_k,cnpan,_R)])
add12(_n,'Electronics',[('cn_rad','Radio with a horn loudspeaker','wireless three dial 1920s speaker '+_k,cnhrn,_W),('cn_tel','Candlestick telephone','phone 1920s desk '+_k,cntel,['#ffffff'])])
add12(_n,'Play',[('cn_trn','Model railroad with hills and a town','train set layout table tunnel bridge station hobby '+_k,cntrn,['#ffffff'])])
add12(_n,'Wall art',[('cn_bnj','Banjo-shaped wall clock','hanging clock brass painted glass '+_k,cnbld,_W)],'w')
KIT2+=KIT12[K118:]
