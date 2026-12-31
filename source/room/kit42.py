"""Made for the cedar house of 1974 (runs in kit2's namespace, after kit41): low corduroy cushions, burnt orange and avocado, dark wood with sculpted doors, chrome, smoked and amber glass, knotted cord. All our own drawing."""
MU2,AV2,OR2,CH2,CR2,GO2=(.80,.56,.16),(.40,.44,.18),(.78,.32,.11),(.27,.15,.09),(.93,.87,.74),(.86,.60,.14);WN2=(.52,.33,.20);WD2=(.40,.24,.14);SM2=(.42,.34,.28);AM2=(1.0,.62,.22);CM2=(.92,.93,.95)
FT2=['#c98a2c','#b5542a','#7a7a35','#5b3a26','#e6d8b8','#8c3f2a','#3f6a66'];PT2=['#d2902f','#7f8440','#c25a2c','#efe4c8','#5a3a28','#8a3a2c'];WT2=['#ffffff','#e0b98c','#a87452','#6b4a38']
from basin import bowl,cut,ring_
def bv2(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):BW(m,mat,w,h,d,(x,y+h/2,z),C,r=r,uvrot=k.pop('uvrot',h>max(w,d)),**k)   # y is the under side
def cap2(m,mat,r,l,c,C=(1,1,1),ax='x',n=14,sq=1.):   # a round roll with soft ends, by its middle
    k=min(r*.55,l*.3);P=[(0,-l/2)]+[(r-k+k*np.sin(a),-l/2+k-k*np.cos(a)) for a in np.linspace(0,pi/2,5)]+[(r-k+k*np.cos(a),l/2-k+k*np.sin(a)) for a in np.linspace(0,pi/2,5)]+[(0,l/2)];o=M();L(o,mat,P,C=C,n=n);o2=M();o2.merge(o,(0,0,0),**({} if ax=='y' else dict(rz=pi/2) if ax=='x' else dict(rx=pi/2)));m.merge(o2,c)
def cyl2(m,mat,r,h,x,y,z,C=(1,1,1),r2=None,n=28,**k):cy(m,mat,r,h,(x,y,z),C,r2,n=n,**k)
def rb2(m,w,h,d,x,y,z,n,mat='linen',C=(1,1,1),up=False):   # a cushion sewn in channels; up: the back, its channels upright on a slope
    e=w/n;[BW(m,mat,e*1.03,h,d,(x+(i-(n-1)/2)*e,y+h/2,z),C,r=min(e*.46,h*.46,d*.46),seg=.07,puff=.006) for i in range(n)]
def star2(m,R=.27,y=.03,n=5,mat='steel',C=CM2,h=.36):   # a swivel foot
    for i in range(n):a=i*2*pi/n+.3;limb(m,mat,[(0,y+.05,0),(R*.55*np.cos(a),y+.035,R*.55*np.sin(a)),(R*np.cos(a),y-.005,R*np.sin(a))],[.045,.036,.026],[.036,.026,.018],C,up=(0,1,0),k=4,n=8);S(m,'black',.018,(R*np.cos(a),.016,R*np.sin(a)),(.08,.08,.08),n=8)
    cyl2(m,mat,.026,h-y,0,y,0,C,n=16);cyl2(m,mat,.042,.05,0,y+.03,0,C,n=16)
def drp2(m,w,h,x,y,z,C=WN2,k=0,mat='oak',kn=1):   # a door or drawer with a sculpted middle: a dark ground, a frame, a raised swelling shape
    bv2(m,mat,w,h,.018,x,y,z,C,r=.003,uvrot=h>w);n=28;t=np.linspace(0,2*pi,n+1)[:-1];a,b=w/2-.045,h/2-.045
    if a>.02 and b>.02:
        e=3.2;c_,s_=np.cos(t),np.sin(t);r=1/(np.abs(c_)**e+np.abs(s_)**e)**(1/e);Q=np.c_[a*r*c_,b*r*s_];upr(m,mat,Q,z+.008,.014,tuple(np.array(C)*.62),.006,c=(x,y+h/2,0));Q=np.c_[(a-.022)*c_*(1-.10*s_**2),(b-.022)*s_];min(a,b)>.045 and upr(m,mat,Q,z+.018,.016,C,.008,c=(x,y+h/2,0))
    if kn:
        if k:X=x+k*(w/2-.026);T(m,'brass',[(X,y+h/2-.05,z+.012),(X,y+h/2-.035,z+.034),(X,y+h/2+.035,z+.034),(X,y+h/2+.05,z+.012)],.005,6,BR7,k=3)
        else:S(m,'brass',.013,(x,y+h/2,z+.042),BR7,n=10)
def case2(m,w,h,d,y=.10,C=WN2,mat='oak',top=True):   # a cabinet body on a set-back plinth
    bv2(m,mat,w-.10,y,d-.08,0,0,-.01,tuple(np.array(C)*.45),r=.002);bv2(m,mat,w,h-y,d-.02,0,y,-.01,C,r=.004,uvrot=False);top and bv2(m,mat,w+.02,.024,d+.01,0,h,0,C,r=.006)
def fring2(m,x0,x1,y,z,l=.09,C=CR2,n=None,mat='cord',ax='x'):
    n=n or max(3,int(abs(x1-x0)/.022))
    for i in range(n):u=x0+(x1-x0)*(i+.5)/n;q=.012*np.sin(i*7.3);p=(lambda a,yy,b:(a,yy,b)) if ax=='x' else (lambda a,yy,b:(b,yy,a));T(m,mat,[p(u,y,z),p(u+q*.4,y-l*.5,z),p(u+q,y-l,z)],.0035,4,C)
def knt2(m,x,y,z,r=.009,C=CR2):S(m,'cord',r,(x,y,z),C,n=7)
def mac2(m,W,H,z,C=CR2,rows=9,cols=8,shape=lambda t:1.,r=.0045):   # a net of knotted cord hanging down from y=0
    P=lambda i,j:((j+(.5 if i%2 else 0)-cols/2)*W/cols*shape(i/rows),-H*i/rows,z)
    for i in range(rows):
        for j in range(cols+(0 if i%2 else 1)):
            for e in((0,-1) if i%2==0 else(0,1)):
                b=(i+1,j+e);lim=cols+(0 if (i+1)%2 else 1)
                if 0<=b[1]<lim:A_,B_=P(i,j),P(*b);T(m,'cord',[A_,((A_[0]+B_[0])/2,(A_[1]+B_[1])/2,z+.004),B_],r,4,C)
            knt2(m,*P(i,j),r*2.0,C)
    return P
# ---------- seats
def svsof(n=3,l=0):   # low, on a dark plinth, all channels; l: a long seat at one end
    m=M();e=.76;w=n*e;D=.94;bv2(m,'oak',w-.12,.07,D-.14,0,0,0,(.16,.10,.07));bv2(m,'linen',w,.12,D,0,.07,0,(.90,.90,.90),r=.03,seg=.1)
    for i in range(n):x=(i-(n-1)/2)*e;rb2(m,e-.012,.20,D-.27,x,.18,.13,6);rb2(m,e-.012,.44,.20,x,.26,-D/2+.13,6)
    if l:x=(n-1)/2*e;bv2(m,'oak',e-.12,.07,.70,x,0,.80,(.16,.10,.07));bv2(m,'linen',e,.12,.80,x,.07,.86,(.90,.90,.90),r=.03,seg=.1);rb2(m,e-.012,.20,.80,x,.18,.86,6);[rb2(m,.20,.44,.36,-w/2+.10,.26,-.10+.36*k,2) for k in(0,)] if 0 else None
    for x,y,z,c_,q in((-w/2+.32,.50,-.10,(.95,.72,.30),.25),(w/2-.34,.50,-.10,(.40,.24,.15),-.2)):cush(m,.40,.40,.13,(x,y+.05,z),C=c_,puff=.05,rx=-.32,rz=q*.3)
    return m
def svlou():   # a lounge chair of three fat rolls in a chrome cradle
    m=M();w=.74
    for s in(-1,1):T(m,'steel',[(s*(w/2+.03),.02,.36),(s*(w/2+.03),.02,-.34),(s*(w/2+.03),.06,-.44),(s*(w/2+.03),.42,-.42),(s*(w/2+.03),.74,-.50)],.016,9,CM2,k=5);T(m,'steel',[(s*(w/2+.03),.02,.36),(s*(w/2+.03),.05,.44),(s*(w/2+.03),.30,.40),(s*(w/2+.03),.34,.30),(s*(w/2+.03),.30,-.36)],.016,9,CM2,k=5)
    for y,z in((.02,-.10),(.28,-.30),(.30,.30),(.60,-.462)):T(m,'steel',[(-w/2-.03,y,z),(0,y,z),(w/2+.03,y,z)],.014,8,CM2)
    for r,y,z in((.13,.42,.26),(.135,.41,.04),(.13,.44,-.18),(.13,.64,-.30),(.125,.86,-.38)):cap2(m,'linen',r,w,(0,y,z),n=20)
    return m
def svchr(h=.46,arm=0):   # a molded tub on a swivel star foot
    m=M();star2(m,h=h-.03);a=np.linspace(-2.35,2.35,27);P=[];n=len(a);R=.235
    for y,rr in((h-.02,.80),(h+.05,.97),(h+.18,1.02),(h+.36,1.06)):P.append((y,rr))
    top=lambda t:.10+.90*(.5+.5*np.cos(t*1.12))**.8
    for s_,mt,C in((1,'oak',WN2),(0,'linen',(1,1,1))):
        V=[(R*(rr if s_ else rr-.05)*np.sin(t),h-.02+(y-h+.02)*top(t)*(1.02 if s_ else 1.),-R*(rr if s_ else rr-.05)*np.cos(t)) for y,rr in P for t in a];V=np.array(V);F=[];
        for i in range(len(P)-1):
            for j in range(n-1):k=i*n+j;F+=[[k,k+1,k+n+1],[k,k+n+1,k+n]]
        F=np.array(F);N=smooth(V,F);out=V*[1,0,1];f=(N*out).sum(1).mean()
        if (f>0)!=bool(s_):F=F[:,::-1];N=-N
        m.add(mt,V,F,V[:,[1,0]]*1.,C,N)
    e=[(R*1.035*np.sin(t),h-.02+.38*top(t)*1.01,-R*1.035*np.cos(t)) for t in a];T(m,'oak',e,.010,7,WN2);cyl2(m,'oak',.19,.02,0,h-.045,0,WN2);L(m,'linen',[(0,h-.03),(.20,h-.03),(.222,h),(.222,h+.03),(.19,h+.055),(0,h+.062)],sm=3,n=36);return m
def svstl():   # counter stool
    m=M();cyl2(m,'steel',.20,.016,0,0,0,CM2,n=40);L(m,'steel',[(.20,.016),(.06,.035),(.03,.07),(0,.07)],C=CM2,sm=3);cyl2(m,'steel',.024,.58,0,.05,0,CM2);ring(m,'steel',.15,.009,(0,.22,0),CM2);[T(m,'steel',[(0,.22,0),(.07*np.cos(t),.22,.07*np.sin(t)),(.15*np.cos(t),.22,.15*np.sin(t))],.006,6,CM2) for t in(0,2.09,4.19)];cyl2(m,'oak',.185,.02,0,.60,0,WN2);L(m,'leather',[(0,.62),(.19,.62),(.205,.65),(.20,.685),(.15,.70),(0,.70)],sm=3,n=40)
    a=np.linspace(-.95,.95,11);[T(m,'steel',[(s*.10,.62,-.12),(s*.13,.66,-.21),(s*.13,.86,-.20)],.008,7,CM2,k=4) for s in(-1,1)];limb(m,'leather',[(.215*np.sin(t),.865,-.215*np.cos(t)) for t in a],.13,.035,up=(0,1,0),k=0,n=12);return m
def svotm(R=.36,h=.36):   # round, tufted, fringed to the floor
    m=M();cyl2(m,'black',R*.8,.05,0,0,0,(.08,.07,.06));L(m,'velvet',[(0,.05),(R-.02,.05),(R,.09),(R,h-.10),(R+.012,h-.06),(R-.02,h-.01),(R*.6,h+.012),(0,h+.004)],sm=3,n=44);T(m,'cord',[(( R+.010)*np.cos(t),h-.11,(R+.010)*np.sin(t)) for t in np.linspace(0,2*pi,41)],.009,6,GO2);[T(m,'cord',[((R+.012)*np.cos(t),h-.12,(R+.012)*np.sin(t)),((R+.014)*np.cos(t+.006),(h-.10)/2,(R+.014)*np.sin(t+.006)),((R+.016)*np.cos(t),.012,(R+.016)*np.sin(t))],.0065,4,GO2) for t in np.arange(96)*2*pi/96];[S(m,'velvet',.016,(r*np.cos(t),h+.006,r*np.sin(t)),(.75,.75,.75),sy=.5,n=8) for r,k in((0,1),(R*.55,6)) for t in np.arange(k)*2*pi/k];return m
def svbag():   # a big slumped bag sewn from patches
    m=M();n,q=14,49;C6=[OR2,MU2,CH2,CR2,AV2,(.62,.24,.16),(.30,.42,.40)];v=np.linspace(0,1,n);prof=lambda t:(.50*np.sin(pi*min(1,t*1.02)**.62)**.60 if t<1 else 0,.62*t**.92)
    def pt(t,a):r,y=prof(t);return np.array([r*1.02*np.cos(a),y+.16*max(0,t-.25)*np.sin(-a)*(1-t*.3)*-(-1),r*1.10*np.sin(a)-.05*t])
    for i in range(7):
        a0,a1=i*2*pi/7,(i+1)*2*pi/7;V=[];k=9
        for t in v:
            for j in range(k):u=j/(k-1);a=a0+(a1-a0)*u;p=pt(t,a);b=1+.028*np.sin(pi*u)**.5*np.sin(pi*t);V.append((p[0]*b,p[1],p[2]*b))
        V=np.array(V);F=[]
        for r in range(n-1):
            for j in range(k-1):e=r*k+j;F+=[[e,e+1,e+k+1],[e,e+k+1,e+k]]
        F=np.array(F);F=F if (np.cross(V[F[60,1]]-V[F[60,0]],V[F[60,2]]-V[F[60,0]])@(V[F[60,0]]*[1,0,1]))>0 else F[:,::-1];m.add('velvet',V,F,np.c_[V[:,0]+V[:,2],V[:,1]],C6[i],smooth(V,F));T(m,'cord',[tuple(pt(t,a0)*[1.002,1,1.002]) for t in np.linspace(.04,.97,10)],.006,5,(.20,.12,.08))
    p=pt(.99,0);S(m,'velvet',.05,(p[0]*0,.605,-.05),CH2,sy=.5,n=12);T(m,'velvet',[(-.05,.62,-.05),(0,.68,-.05),(.05,.62,-.05)],.010,6,CH2,k=4);return m
def svfls():   # a square floor pillow with a sewn flower
    m=M();BW(m,'velvet',.68,.17,.68,(0,.085,0),r=.075,seg=.05,puff=.03);[upr(m,'velvet',[(.115*np.cos(a)+.088*np.cos(t),.115*np.sin(a)+.088*np.sin(t)) for t in np.linspace(0,2*pi,15)[:-1]],0,.010,CR2,.003,c=(0,0,0)) if 0 else None for a in(0,)]
    for a in np.arange(6)*pi/3:slab(m,'velvet',[(.135*np.cos(a)+.082*np.cos(t),.135*np.sin(a)+.082*np.sin(t)) for t in np.linspace(0,2*pi,17)[:-1]],.186,.012,CR2,.005)
    slab(m,'velvet',[(.075*np.cos(t),.075*np.sin(t)) for t in np.linspace(0,2*pi,19)[:-1]],.192,.014,GO2,.005);[S(m,'velvet',.024,(x*.315,.09,z*.315),(.70,.70,.70),n=9) for x in(-1,1) for z in(-1,1)];return m
def svhng(H=2.30):   # a sling seat of knotted cord on a hoop, hung from the ceiling
    m=M();cyl2(m,'black',.045,.02,0,-.02,0,(.12,.10,.09));T(m,'cord',[(0,-.02,0),(0,-.35,0),(0,-.62,0)],.014,8,CR2);ring(m,'brass',.05,.008,(0,-.66,0),BR7,rx=pi/2);Y=-1.02;R=.36
    a=np.linspace(0,2*pi,25);f=lambda t:np.array([R*1.06*np.cos(t),Y-.02-.30*(.5+.5*np.sin(t))-0*t,R*np.sin(t)]);T(m,'oak',[tuple(f(t)) for t in a],.017,9,(1.0,.78,.50))
    for t in np.arange(12)*pi/6+.13:T(m,'cord',[(0,-.69,0),tuple(f(t)*.55+np.array([0,-.70*.45,0])),tuple(f(t))],.006,5,CR2)
    lo=lambda t,u:(lambda p:np.array([p[0]*(1-u**2.0)+0,p[1]-(.40*np.sin(u*pi/2)+(.0)),p[2]*(1-u**2.0)+.02]))(f(t))
    for i in range(20):t=i*2*pi/20;T(m,'cord',[tuple(lo(t+.16*(k%2)*2-.16,u)) for k,u in enumerate(np.linspace(0,.94,8))],.006,4,CR2)
    for i in range(20):t=i*2*pi/20;T(m,'cord',[tuple(lo(t-.16*(k%2)*2+.16,u)) for k,u in enumerate(np.linspace(0,.94,8))],.006,4,CR2)
    [T(m,'cord',[tuple(lo(t,u)) for t in a],.006,5,CR2) for u in(.34,.62,.82)];L(m,'velvet',[(0,Y-.545),(.21,Y-.53),(.27,Y-.46),(.24,Y-.415),(0,Y-.40)],(0,-.0,.02),sm=3,n=30);cush(m,.42,.36,.13,(0,Y-.22,-.20),'velvet',C=(.75,.75,.75),puff=.05,rx=-.22);[fring2(m,-.03,.03,Y-.72+0*k,.02,.22,CR2,8) for k in(0,)];S(m,'cord',.030,(0,Y-.72,.02),CR2,n=9);T(m,'cord',[(0,Y-.52,.02),(0,Y-.62,.02),(0,Y-.70,.02)],.013,7,CR2);return m
# ---------- tables
def svtab(R=.60,h=.74):   # round top with a dark rim on a fluted drum
    m=M();cyl2(m,'oak',R*.52,.05,0,0,0,WD2,n=44);[cyl2(m,'oak',.028,h-.09,R*.47*np.cos(t),.05,R*.47*np.sin(t),WN2,n=9) for t in np.arange(34)*2*pi/34];cyl2(m,'oak',R*.44,h-.09,0,.05,0,WD2,n=30);L(m,'oak',[(0,h-.045),(R-.03,h-.045),(R,h-.03),(R,h-.008),(R-.012,h),(0,h)],C=WN2,n=60);ring(m,'oak',R-.06,.003,(0,h-.001,0),WD2,n=60,q=5);return m
def svcof(w=1.20,d=.62,h=.36):   # two chunks of cedar beam carry a thick smoked glass
    m=M()
    for s in(-1,1):bv2(m,'oak',.24,h-.02,d-.20,s*.34,0,0,(.80,.46,.27),r=.02,uvrot=True);[bv2(m,'oak',.246,.010,d-.194,s*.34,y,0,(.34,.20,.12),r=.002) for y in(.10,.22)]
    bv2(m,'clear',w,.016,d,0,h-.016,0,SM2,r=.006);return m
def svcub():   # a cube with slots for magazines
    m=M();a=.42;[bv2(m,'oak',.022,a,a,s*(a/2-.011),0,0,WN2) for s in(-1,1)];bv2(m,'oak',a,.022,a,0,a-.022,0,WN2);bv2(m,'oak',a-.05,.02,a-.02,0,.02,0,WN2);bv2(m,'oak',a-.05,.018,a-.02,0,.25,0,WN2);bv2(m,'oak',a-.05,a-.04,.012,0,.02,-a/2+.012,WD2);bv2(m,'oak',.014,.215,a-.03,.03,.04,0,WN2)
    for x,c_ in((-.13,OR2),(-.112,CR2),(-.094,AV2),(-.074,MU2),(.10,(.30,.42,.44)),(.12,CR2),(.142,OR2)):BW(m,'card',.010,.20,.28,(x,.142,.035),c_,r=.002,rz=.05 if x<0 else -.05)
    return m
def svdsk(w=1.25):   # a flat desk: chrome hoops for legs, two drawers with sculpted fronts
    m=M();h=.74;d=.60;bv2(m,'oak',w,.032,d,0,h-.032,0,WN2);bv2(m,'oak',w-.18,.115,d-.06,0,h-.147,-.01,WD2,r=.003);[drp2(m,(w-.22)/2,.105,s*(w-.22)/4,h-.142,d/2-.04,WN2,0) for s in(-1,1)]
    for s in(-1,1):T(m,'steel',[(s*(w/2-.10),h-.04,-d/2+.05),(s*(w/2-.10),.05,-d/2+.05),(s*(w/2-.10),.014,-d/2+.09),(s*(w/2-.10),.014,d/2-.09),(s*(w/2-.10),.05,d/2-.05),(s*(w/2-.10),h-.04,d/2-.05)],.014,8,CM2)
    T(m,'steel',[(-w/2+.10,.18,-d/2+.05),(0,.18,-d/2+.05),(w/2-.10,.18,-d/2+.05)],.010,7,CM2);return m
# ---------- storage
def svwal():   # a whole wall: ladder posts, shelves, a cabinet with sculpted doors, a drop front
    m=M();w,h,d=1.92,2.06,.36;X=(-w/2+.02,-.31,.33,w/2-.02);[bv2(m,'oak',.034,h,.034,x,0,z,WD2) for x in X for z in(-d/2+.02,d/2-.02)]
    F_=lambda i,y:(bv2(m,'oak',X[i+1]-X[i]-.034,.022,d-.01,(X[i]+X[i+1])/2,y,0,WN2));[F_(i,y) for i in range(3) for y in((.10,.66,1.02,1.38,1.74,2.02) if i!=1 else (.10,.72,1.38,1.74,2.02))]
    for i in(0,2):c_=(X[i]+X[i+1])/2;e=(X[i+1]-X[i]-.04);bv2(m,'oak',e,.54,d-.05,c_,.12,-.015,WD2);[drp2(m,e/2-.004,.53,c_+s*e/4,.125,d/2-.035,WN2,-s) for s in(-1,1)]
    c_=(X[1]+X[2])/2;e=X[2]-X[1]-.04;bv2(m,'oak',e,.60,d-.05,c_,.12,-.015,WD2);[drp2(m,e,.145,c_,.125+.15*k,d/2-.035,WN2,0) for k in range(4)];[bv2(m,'oak',X[i+1]-X[i]-.034,1.96 if 0 else .012,.012,(X[i]+X[i+1])/2,y,-d/2+.02,WD2) for i in range(3) for y in(1.2,1.56)]
    return m
def svstr():   # the long music cabinet: cloth fronts, record player under a lid that stands open
    m=M();w,h,d=1.50,.66,.44;[beam(m,'oak',(s*(w/2-.14),.20,z*(d/2-.09)),(s*(w/2-.09),0,z*(d/2-.05)),.032,.032,WD2) for s in(-1,1) for z in(-1,1)];bv2(m,'oak',w,.018,d,0,.18,0,WN2);bv2(m,'oak',w,h-.20,.014,0,.19,-d/2+.01,WD2);[bv2(m,'oak',.02,h-.18,d,s*(w/2-.01),.18,0,WN2) for s in(-1,1)];bv2(m,'oak',w-.04,.35,d-.05,0,.195,-.005,WD2)
    for s in(-1,1):bv2(m,'linen',.46,.33,.012,s*.49,.205,d/2-.03,(.60,.44,.26));[bv2(m,'oak',.010,.34,.018,s*.49+x,.20,d/2-.018,WN2) for x in np.linspace(-.225,.225,9)];[bv2(m,'oak',.47,.016,.022,s*.49,y,d/2-.018,WN2) for y in(.196,.528)]
    [drp2(m,.235,.34,s*.121,.20,d/2-.022,WN2,-s) for s in(-1,1)];y=h-.10;bv2(m,'gloss',w-.04,.012,d-.03,0,y,0,(.10,.09,.08));cyl2(m,'steel',.150,.018,-.38,y+.012,.0,CM2,n=44);cyl2(m,'gloss',.146,.004,-.38,y+.030,0,(.03,.03,.035),n=44);cyl2(m,'paper',.048,.002,-.38,y+.034,0,OR2,n=24);[ring(m,'gloss',r,.0009,(-.38,y+.034,0),(.10,.10,.11),n=36,q=4) for r in(.07,.095,.12)];S(m,'steel',.005,(-.38,y+.040,0),CM2,n=8);cyl2(m,'steel',.022,.04,-.18,y+.012,-.13,CM2);T(m,'steel',[(-.18,y+.055,-.13),(-.17,y+.055,.02),(-.235,y+.045,.10)],.005,6,CM2);bv2(m,'gloss',.022,.012,.035,-.243,y+.036,.105,(.05,.05,.05))
    bv2(m,'steel',.60,.006,.22,.36,y+.012,.02,CM2);bv2(m,'glow',.50,.004,.05,.36,y+.017,-.05,(1,.72,.36));bv2(m,'gloss',.004,.004,.05,.42,y+.021,-.05,OR2);[cyl2(m,'steel',.019,.024,.36+x,y+.018,.075,CM2,n=18) for x in(-.22,-.13,.13,.22)];[bv2(m,'gloss',.03,.012,.016,.36+x,y+.018,.075,(.10,.09,.08)) for x in(-.05,0,.05)]
    o=M();bv2(o,'oak',w-.044,d-.02,.018,0,0,0,WN2,uvrot=False);bv2(o,'oak',w-.10,d-.08,.004,0,.03,.011,WD2,uvrot=False);m.merge(o,(0,h-.02,-d/2+.03),rx=-.12);[T(m,'brass',[(s*(w/2-.05),y+.05,.0),(s*(w/2-.05),h+.12,-.14)][:2]+[(s*(w/2-.05),h+.20,-d/2+.045)],.004,5,BR7) for s in(-1,1)];return m
def svtv():   # a television in a wooden cabinet on the floor
    m=M();w,h,d=1.04,.74,.50;[beam(m,'oak',(s*(w/2-.10),.13,z*(d/2-.09)),(s*(w/2-.07),0,z*(d/2-.06)),.035,.035,WD2) for s in(-1,1) for z in(-1,1)];bv2(m,'oak',w,h-.13,d-.03,0,.13,-.015,WN2,r=.008,uvrot=False);bv2(m,'oak',w+.02,.022,d+.01,0,h-.002,0,WN2);X=-.15
    a,b=.335,.255;t=np.linspace(0,2*pi,33)[:-1];e=5.;c_,s_=np.cos(t),np.sin(t);r=1/(np.abs(c_)**e+np.abs(s_)**e)**(1/e);Q=lambda k:np.c_[(a+k)*r*c_,(b+k)*r*s_];cy_=.13+(h-.13)/2;upr(m,'gloss',Q(.028),d/2-.032,.016,(.07,.06,.055),.004,c=(X,cy_,0));n=8;g_=np.linspace(-1,1,n+1);V=[];F=[]
    for j in g_:
        for i in g_:V.append((X+a*.97*i,cy_+b*.95*j,d/2-.012+.018*(1-(i*i+j*j)*.5)))
    for j in range(n):
        for i in range(n):k=j*(n+1)+i;F+=[[k,k+1,k+n+2],[k,k+n+2,k+n+1]]
    V=np.array(V);m.add('gloss',V,np.array(F),V[:,:2],(.055,.065,.070),smooth(V,np.array(F)));T(m,'steel',[(X+(a+.012)*q[0],cy_+(b+.012)*q[1],d/2-.012) for q in np.c_[r*c_,r*s_][list(range(32))+[0]]],.006,6,CM2)
    bv2(m,'gloss',.215,.51,.010,.375,cy_-.255,d/2-.030,(.11,.09,.075));[(cyl2(m,'steel',.040,.022,.375,y,d/2-.022,CM2,n=26,rx=pi/2),cyl2(m,'gloss',.022,.026,.375,y,d/2-.018,(.06,.05,.05),n=16,rx=pi/2)) for y in(cy_+.18,cy_+.07)];[bv2(m,'linen',.17,.006,.006,.375,cy_-.225+.016*i,d/2-.022,(.62,.46,.28)) for i in range(12)];[S(m,'steel',.010,(.375+x,cy_-.005,d/2-.016),CM2,n=9) for x in(-.05,0,.05)]
    S(m,'gloss',.040,(X+.10,h+.02,-.06),(.07,.06,.055),sy=.6,n=14);[T(m,'steel',[(X+.10,h+.03,-.06),(X+.10+s*.30,h+.42,-.10)][:1]+[(X+.10+s*.12,h+.20,-.08),(X+.10+s*.26,h+.42,-.10)],.0035,5,CM2) for s in(-1,1)];return m
def svdrs(w=1.45,h=.76,d=.46,n=3):   # low chest with sculpted fronts
    m=M();case2(m,w,h,d);rows=3;e=(w-.02)/n;H_=(h-.12)/rows
    for i in range(n):
        for j in range(rows):drp2(m,e-.008,H_-.008,(i-(n-1)/2)*e,.106+j*H_,d/2-.012,WN2,0)
    return m
def svwar():   # wardrobe with folding doors of slats
    m=M();w,h,d=1.10,2.02,.58;case2(m,w,h,d,.08);n=4;e=(w-.03)/n
    for i in range(n):
        x=(i-(n-1)/2)*e;z=d/2-.004;[bv2(m,'oak',.042,h-.12,.024,x+s*(e/2-.024),.09,z,WN2) for s in(-1,1)];[bv2(m,'oak',e-.09,.06,.024,x,y,z,WN2,uvrot=False) for y in(.09,1.02,h-.09)]
        for y0,y1 in((.16,1.01),(1.09,h-.10)):[BW(m,'oak',e-.09,.030,.006,(x,y,z+.001),(.60,.39,.24),r=.001,rx=-.6) for y in np.arange(y0+.012,y1,.0335)]
    [S(m,'brass',.015,(s*(e*.5 if 0 else .03),1.05,d/2+.022),BR7,n=11) for s in(-1,1)];return m
def svnst():
    m=M();case2(m,.52,.52,.40,.08);drp2(m,.50,.15,0,.365,.19,WN2,0);drp2(m,.50,.262,0,.092,.19,WN2,0);return m
def svcrt():   # a slatted crate, full of records
    m=M();a=.38;[bv2(m,'oak',.022,.34,.022,x*(a/2-.011),0,z*(a/2-.011),(1.0,.76,.48)) for x in(-1,1) for z in(-1,1)];[bv2(m,'oak',a,.075,.010,0,y,s*(a/2+.004),(1.0,.76,.48),uvrot=False) for y in(.015,.125,.235) for s in(-1,1)];[bv2(m,'oak',.010,.075,a-.01,s*(a/2+.004),y,0,(1.0,.76,.48),uvrot=False) for y in(.015,.125,.235) for s in(-1,1)];bv2(m,'oak',a-.02,.010,a-.02,0,.012,0,(.85,.62,.40));K_=[OR2,CR2,CH2,MU2,(.30,.42,.44),AV2,(.62,.24,.16),(.16,.16,.18),(.85,.74,.52)]
    for i in range(22):BW(m,'card',.312,.312,.005,(0,.182+.004*np.sin(i*2.1),-.155+.0138*i),K_[(i*5)%9],r=.001,rx=-.10)
    return m
def svdiv():   # room divider of turned spindles between posts
    m=M();w=1.05;h=1.95;[bv2(m,'oak',.055,h,.055,s*(w/2-.0275),0,0,WD2) for s in(-1,1)];[bv2(m,'oak',w-.06,.05,.045,0,y,0,WD2,uvrot=False) for y in(.06,.66,h-.07)];[bv2(m,'oak',.32,.03,.05,s*(w/2-.0275),0,0,WD2) if 0 else bv2(m,'oak',.06,.035,.36,s*(w/2-.0275),0,0,WD2) for s in(-1,1)];bv2(m,'oak',w-.08,.54,.014,0,.115,0,WN2);[S(m,'oak',.05,(x,.385,z*.012),WN2,n=14,sy=1.5) for x in(-.30,0,.30) for z in(-1,1)] if 0 else [bv2(m,'oak',.012,.54,.024,x,.115,0,WD2) for x in np.linspace(-.40,.40,9)]
    L_=h-.78;P=[(0,0),(.016,0),(.016,L_*.10),(.007,L_*.14),(.026,L_*.25),(.010,L_*.38),(.016,L_*.42),(.016,L_*.58),(.010,L_*.62),(.026,L_*.75),(.007,L_*.86),(.016,L_*.90),(.016,L_),(0,L_)];[L(m,'oak',P,(x,.71,0),WN2,n=9,sm=2) for x in np.linspace(-w/2+.105,w/2-.105,9)];return m
# ---------- beds
def svwbd(w=1.70,l=2.20):   # a water bed: a heavy plank frame, a padded rail, shelves and mirror at the head
    m=M();W=w+.12;bv2(m,'oak',w-.25,.12,l-.35,0,0,.06,(.14,.09,.06));[bv2(m,'oak',.055,.28,l,s*(W/2-.028),.12,.06,WN2,uvrot=False) for s in(-1,1)];[bv2(m,'oak',W,.28,.055,0,.12,z,WN2,uvrot=False) for z in(l/2+.035,)];bv2(m,'oak',W-.1,.02,l-.06,0,.12,.05,WD2);[BW(m,'leather',.12,.07,l,(s*(W/2-.03),.425,.06),(.62,.36,.22),r=.034,seg=.1) for s in(-1,1)];BW(m,'leather',W,.07,.12,(0,.425,l/2+.035),(.62,.36,.22),r=.034,seg=.1)
    z0=-l/2-.02;bv2(m,'oak',W+.10,1.18,.025,0,0,z0-.20,WD2,uvrot=False);[bv2(m,'oak',.03,1.18,.22,x,0,z0-.09,WN2) for x in(-W/2-.04,-.42,.42,W/2+.04)];[bv2(m,'oak',W+.10,.028,.24,0,y,z0-.09,WN2,uvrot=False) for y in(.44,.80,1.18)];bv2(m,'mirror',.80,.33,.004,0,.835,z0-.185);[drp2(m,(W+.10-.90)/2-.02,.30,s*(.42+(W/2+.04-.42)/2),.478,z0+.012,WN2,-s) for s in(-1,1)]
    g=17;u=np.linspace(-1,1,g);V=np.array([(w/2*.985*x,.375+.055*(1-x**6)*(1-z**6)+.010*np.sin(3.1*x+2*z)*np.cos(2.7*z),.05+(l/2-.03)*z) for z in u for x in u]);F=[];[F.extend([[j*g+i,(j+1)*g+i,(j+1)*g+i+1],[j*g+i,(j+1)*g+i+1,j*g+i+1]]) for j in range(g-1) for i in range(g-1)];F=np.array(F);m.add('velvet',V,F,V[:,[0,2]],(1,1,1),smooth(V,F));[cush(m,.62,.17,.40,(s*.40,.50,-l/2+.30),'cotton',C=(.94,.88,.74),puff=.05,rx=.18) for s in(-1,1)];[cush(m,.34,.12,.34,(s*.22,.56,-l/2+.52),'velvet',C=c_,puff=.045,rx=.75) for s,c_ in((-1,(.95,.70,.28)),(1,(.44,.27,.17)))];return m
def svcap(w=1.02,l=2.02):   # a captain's bed: six drawers underneath, a low bookcase at the head
    m=M();bv2(m,'oak',w-.10,.06,l-.10,0,0,.05,(.16,.10,.07));bv2(m,'oak',w,.46,l,0,.06,.05,WN2,uvrot=False)
    for s in(-1,1):
        for i in range(3):
            for j in range(2):o=M();drp2(o,.63,.205,0,0,0,WN2,0);m.merge(o,(s*(w/2+.002),.082+.215*j,.05+(i-1)*.655),ry=s*pi/2)
    z=-l/2-.06;bv2(m,'oak',w,1.0,.024,0,0,z-.11,WD2,uvrot=False);[bv2(m,'oak',.024,1.0,.23,s*(w/2-.012),0,z,WN2) for s in(-1,0,1)];[bv2(m,'oak',w,.024,.23,0,y,z,WN2,uvrot=False) for y in(.52,.976)];BW(m,'cotton',w-.03,.17,l-.04,(0,.605,.05),(.94,.92,.86),r=.05,seg=.1);BW(m,'linen',w+.012,.055,l*.72,(0,.685,.05+l*.13),r=.026,seg=.1,puff=.01);[BW(m,'linen',w+.018,.006,.045,(0,.712,z_),c_,r=.002,seg=.2) for z_,c_ in((-.18,CR2),(-.09,(.62,.24,.12)),(0,GO2))];cush(m,.62,.17,.38,(0,.76,-l/2+.29),'cotton',C=(.95,.93,.87),puff=.05,rx=.25);return m
def svrnd(R=.98):   # a round bed
    m=M();cyl2(m,'oak',R-.12,.12,0,0,0,(.14,.09,.06),n=48);L(m,'velvet',[(0,.10),(R-.03,.10),(R,.13),(R,.34),(R-.03,.37),(0,.37)],sm=2,n=60,C=(.70,.70,.70));L(m,'velvet',[(0,.36),(R-.07,.36),(R-.025,.40),(R-.025,.47),(R-.08,.535),(0,.55)],sm=3,n=60);a=np.linspace(-1.05,1.05,19)
    for t in np.linspace(-1.0,1.0,15):cap2(m,'velvet',.075,.92,((R+.03)*np.sin(t),.50,-(R+.03)*np.cos(t)),ax='y',n=12)
    for s,z,c_,q in((-.36,-.52,CR2,.25),(.36,-.52,CR2,-.25),(0,-.34,GO2,0)):cush(m,.52 if q else .36,.16,.38 if q else .34,(s,.64,z),'velvet',C=c_,puff=.05,rx=.30,ry=q)
    return m
# ---------- lamps
def svmsh():   # a one-piece glowing mushroom
    m=M();L(m,'gloss',[(0,0),(.105,0),(.110,.012),(.075,.06),(.052,.14),(.062,.21),(0,.21)],C=(1,1,1),sm=3,n=32);L(m,'glow',[(.060,.205),(.150,.215),(.172,.240),(.160,.285),(.105,.335),(.04,.355),(0,.358)],C=(1.0,.60,.26),sm=3,n=36);return m
def svlav():   # wax that rises and sinks in colored water
    m=M();L(m,'walnut',[(0,0),(.070,0),(.072,.006),(.072,.060),(.066,.068),(0,.068)],C=(1,1,1),n=30);L(m,'brass',[(.058,.068),(.060,.078),(0,.080)],C=BR7,n=30);L(m,'clear',[(.053,.078),(.055,.086),(.055,.380),(.053,.388),(0,.388)],C=(1.0,.78,.40),sm=3,n=30);L(m,'brass',[(.058,.384),(.060,.392),(.056,.412),(0,.414)],C=BR7,n=30);[S(m,'glow' if y<.14 else 'gloss',r,(x,y,z),(.95,.36,.08),sy=q,n=14) for r,x,y,z,q in((.042,0,.104,0,.6),(.027,.012,.180,.004,1.3),(.020,-.014,.245,0,1.1),(.023,.008,.305,-.004,1.2),(.013,.004,.355,.003,.9))];return m
def svpol(H=2.42):   # a pole pressed between floor and ceiling with three turning cones
    m=M();cyl2(m,'black',.045,.02,0,0,0,(.08,.07,.07));cyl2(m,'brass',.013,H-.04,0,.02,0,BR7,n=14);cyl2(m,'black',.035,.02,0,H-.02,0,(.08,.07,.07));cyl2(m,'oak',.022,.34,0,.92,0,WN2,n=16)
    for y,a,c_ in((1.36,.35,OR2),(1.62,2.5,MU2),(1.88,4.5,AV2)):
        o=M();T(o,'brass',[(0,0,0),(.07,.01,0),(.13,0,0)],.007,6,BR7);q=M();L(q,'gloss',[(.026,.0),(.040,-.03),(.082,-.17),(.078,-.17),(.036,-.03),(0,-.015)],C=c_,n=26);S(q,'glow',.036,(0,-.105,0),(1,.80,.50),n=12);cyl2(q,'brass',.027,.03,0,-.005,0,BR7,n=14);o.merge(q,(.15,.0,0),rz=.55);m.merge(o,(0,y,0),ry=a)
    return m
def svswg():   # an amber glass globe on a looped chain
    m=M();cyl2(m,'brass',.05,.022,0,-.022,0,BR7,n=24)
    for i in range(17):ring(m,'brass',.017,.0035,(0,-.045-.031*i,0),BR7,n=10,q=5,rx=pi/2) if i%2 else (lambda o:(ring(o,'brass',.017,.0035,(0,0,0),BR7,n=10,q=5,rx=pi/2),m.merge(o,(0,-.045-.031*i,0),ry=pi/2)))(M())
    y=-.57;L(m,'brass',[(0,y),(.05,y),(.075,y-.03),(.09,y-.055),(0,y-.055)],C=BR7,n=28);n=26;P=[(.088,y-.05),(.150,y-.10),(.178,y-.18),(.165,y-.27),(.11,y-.33),(.03,y-.355),(0,y-.356)];Pc=curve([(a,b,0) for a,b in P],4);V=[];k=len(Pc)
    for r_,yy,_ in Pc:
        for j in range(n*2+1):t=j*pi/n;V.append((r_*(1+.035*(j%2))*np.cos(t),yy,r_*(1+.035*(j%2))*np.sin(t)))
    V=np.array(V);q=n*2+1;F=[];[F.extend([[i*q+j,i*q+j+1,(i+1)*q+j+1],[i*q+j,(i+1)*q+j+1,(i+1)*q+j]]) for i in range(k-1) for j in range(q-1)];F=np.array(F);e=len(F)//2;F=F if np.cross(V[F[e,1]]-V[F[e,0]],V[F[e,2]]-V[F[e,0]])@(V[F[e,0]]-[0,y-.18,0])>0 else F[:,::-1];m.add('glow',V,F,V[:,:2],(.98,.50,.14),smooth(V,F));S(m,'brass',.013,(0,y-.365,0),BR7,n=9);return m
def svglb():   # five smoked globes on a chrome spray
    m=M();cyl2(m,'steel',.07,.025,0,-.025,0,CM2);cyl2(m,'steel',.010,.40,0,-.42,0,CM2,n=12);S(m,'steel',.045,(0,-.44,0),CM2,n=18)
    for i in range(5):a=i*2*pi/5;y=-.40-.13*(i%2);p=(.27*np.cos(a),y,.27*np.sin(a));T(m,'steel',[(0,-.44,0),(.15*np.cos(a),(-.44+y)/2+.02,.15*np.sin(a)),p],.007,7,CM2,k=4);S(m,'steel',.026,p,CM2,n=12);q=(p[0]*1.32,y-.02,p[2]*1.32);S(m,'glow',.032,q,(1,.80,.50),n=10);S(m,'clear',.088,q,(.62,.44,.28),n=20)
    return m
def svspt():   # a cedar beam with three cylinder spots
    m=M();bv2(m,'oak',.86,.06,.09,0,-.06,0,(.80,.46,.27),uvrot=False)
    for x,a,b in((-.30,.35,.5),(0,-.30,-2.4),(.30,.35,1.9)):o=M();cyl2(o,'gloss',.042,.13,0,-.13,0,(.92,.86,.72),n=22);cyl2(o,'glow',.034,.003,0,-.133,0,(1,.82,.52),n=18);q=M();q.merge(o,(0,0,0),rx=a);m.merge(q,(x,-.075,0),ry=b);cyl2(m,'black',.012,.03,x,-.085,0,(.08,.07,.07),n=10)
    return m
def svcei():   # a shallow drum of amber glass blocks
    m=M();cyl2(m,'oak',.19,.025,0,-.025,0,WD2,n=40);cyl2(m,'glow',.155,.075,0,-.10,0,(1,.66,.30),n=36);n=16;[(lambda o:(BW(o,'clear',.058,.078,.012,(0,0,.170),(.95,.62,.26),r=.004),m.merge(o,(0,-.064,0),ry=i*2*pi/n)))(M()) for i in range(n)];L(m,'oak',[(.184,-.105),(.19,-.108),(.19,-.120),(.160,-.120),(.160,-.105),(.184,-.105)],C=WD2,n=40);return m
def svscn():   # a cylinder that throws light up and down the wall
    m=M();bv2(m,'oak',.09,.17,.018,0,-.085,.009,WD2);T(m,'brass',[(0,0,.018),(0,0,.04),(0,0,.06)],.010,8,BR7);L(m,'gloss',[(.046,-.15),(.050,-.15),(.050,.15),(.046,.15),(.046,-.15)],(0,0,.095),n=28);[cyl2(m,'glow',.044,.004,0,y,.095,(1,.76,.42),n=20) for y in(-.128,.124)];return m
def svopt():   # a fountain of light threads
    m=M();cyl2(m,'gloss',.055,.10,0,0,0,(.08,.07,.07),n=26,r2=.045);g=rnd(7)
    for i in range(90):a=i*2.4;e=g.uniform(.10,1.35);R=.19*np.sin(e)+.01;y=.10+.20*np.cos(e)**.8+.05-.10*np.sin(e)**2;p=(R*np.cos(a),y,R*np.sin(a));T(m,'clear',[(.02*np.cos(a),.10,.02*np.sin(a)),(R*.42*np.cos(a),.10+(y-.10)*.85+.02,R*.42*np.sin(a)),p],.0011,3,(.85,.90,1.));S(m,'glow',.0042,p,[(.45,.75,1.),(1.,.62,.25),(.95,.45,.70)][i%3],n=5)
    return m
def svbal():   # a ball of little mirrors
    m=M();cyl2(m,'steel',.03,.02,0,-.02,0,CM2);T(m,'steel',[(0,-.02,0),(0,-.12,0),(0,-.22,0)],.004,5,CM2);cyl2(m,'steel',.022,.03,0,-.245,0,CM2,n=14);R=.18;c=np.array([0,-.42,0]);S(m,'black',R-.004,tuple(c),(.10,.10,.11),n=26);V=[];F=[];N=[];U_=[];k=13
    for i in range(k):
        t0=-pi/2+pi*(i+.5)/k;n=max(3,round(26*np.cos(t0)));dt=pi/k*.45;da=pi/n*.92
        for j in range(n):
            a=j*2*pi/n;nn=np.array([np.cos(t0)*np.cos(a),np.sin(t0),np.cos(t0)*np.sin(a)]);u=np.array([-np.sin(a),0,np.cos(a)]);v=np.cross(u,nn);b=len(V);p=c+nn*R;w_=R*np.cos(t0)*np.sin(da);h_=R*np.sin(dt)
            for q,e in((-1,-1),(1,-1),(1,1),(-1,1)):V.append(p+u*q*w_+v*e*h_);N.append(nn);U_.append((q*.01,e*.01))
            f=[[b,b+1,b+2],[b,b+2,b+3]];x=np.cross(V[b+1]-V[b],V[b+2]-V[b])@nn;F+=f if x>0 else [q_[::-1] for q_ in f]
    C=np.repeat(np.array([[.86,.90,.96],[.70,.74,.80],[.98,.94,.86],[.55,.60,.68]])[(np.arange(len(V)//4)*7)%4],4,0);[m.add('steel',np.array(V)[np.r_[i:i+4]],np.array([[0,1,2],[0,2,3]]) if (np.array(F[i//2])-i==[0,1,2]).all() else np.array([[2,1,0],[3,2,0]]),np.array(U_)[i:i+4],tuple(C[i]),np.array(N)[i:i+4]) for i in range(0,len(V),4)];return m
# ---------- heat
def svfir(H=1.98):   # a cone fireplace on a round hearth, its pipe going up through the ceiling
    m=M();cyl2(m,'stonef' if 0 else 'ceramic',.56,.09,0,0,0,(.62,.52,.42),n=52);[cyl2(m,'ceramic',.565,.004,0,y,0,(.40,.33,.27),n=52) for y in(.043,)];L(m,'enamel',[(0,.09),(.24,.09),(.25,.10),(.22,.16),(0,.16)],C=(.10,.09,.09),n=36);n=48;R0,R1=.47,.085;y0,y1=.52,1.42;L(m,'enamel',[(.30,.16),(.36,.17),(.46,.36),(.47,.40),(.44,.40),(.32,.21),(.0,.20)],n=n);op=1.05
    def cone(r0,r1,C,s,mt='enamel'):
        a=np.linspace(op,2*pi-op,33);V=np.array([(r*np.sin(t),y,r*np.cos(t)) for y,r in((.40,r0),(.74,r0+(r1-r0)*.33)) for t in a]);F=[];[F.extend([[j,j+1,j+34],[j,j+34,j+33]]) for j in range(32)];F=np.array(F);N=smooth(V,F);f=(N*(V*[1,0,1])).sum(1).mean()
        if (f>0)!=(s>0):F=F[:,::-1];N=-N
        m.add(mt,V,F,V[:,[0,1]],C,N)
    cone(R0,.085+.0,(1,1,1),1) if 0 else cone(.47,.15,(1,1,1),1);cone(.455,.135,(.10,.09,.09),-1);r7=.47+(.15-.47)*.33;L(m,'enamel',[(r7,.74),(.13,1.22),(R1,1.36),(0,1.36)],n=n);L(m,'enamel',[(r7-.012,.742),(.12,1.20),(0,1.20)][::-1],n=n,C=(.10,.09,.09));T(m,'enamel',[((r7+.003)*np.sin(t),.742,(r7+.003)*np.cos(t)) for t in np.linspace(0,2*pi,41)],.013,7);[T(m,'enamel',[(.468*s*np.sin(op),.395,.468*np.cos(op)),(.42*s*np.sin(op),.57,.42*np.cos(op)),((r7+.002)*s*np.sin(op),.74,(r7+.002)*np.cos(op))],.012,7) for s in(-1,1)]
    cyl2(m,'enamel',R1,.40,0,1.36,0,n=28);cyl2(m,'enamel',R1+.006,.03,0,1.74,0,(.80,.80,.80),n=28);cyl2(m,'black',.080,H-1.76,0,1.76,0,(.09,.08,.08),n=24)
    for a,x,z,y in((.3,-.04,.05,.245),(-.35,.05,.0,.25),(1.2,0,.02,.31)):cap2(m,'oak',.035,.36,(x,y,z),(.30,.18,.11)) if 0 else m.merge((lambda o:(cyl2(o,'oak',.036,.36,0,-.18,0,(.42,.26,.16),n=10),o)[1])(M()),(x,y,z),rz=pi/2,ry=a)
    for i in range(9):a=i*2.4;r=.02+.012*i;h=.16-.010*i;L(m,'glow',[(0,0),(.024,.03),(.020,.07),(.007,h*.8),(0,h)],(r*np.cos(a),.31,r*np.sin(a)),[(1.,.44,.10),(1.,.64,.20),(1.,.30,.06)][i%3],n=8,sm=2)
    return m
# ---------- kitchen
def svbas(k='dr',w=.60):   # dark sculpted fronts below a speckled counter
    m=M();h,d=.90,.60;bv2(m,'oak',w-.0,.10,d-.09,0,0,-.03,(.14,.09,.06));bv2(m,'oak',w,h-.14,d-.02,0,.10,-.01,WD2,uvrot=True);bv2(m,'gloss',w+.004,.040,d+.02,0,h-.04,.01,(.90,.76,.48),r=.008);bv2(m,'gloss',w+.004,.085,.018,0,h,-d/2+.012,(.90,.76,.48),r=.004)
    if k=='dr':drp2(m,w-.014,.17,0,h-.225,d/2-.018,(1,1,1),0);[drp2(m,(w-.02)/2,.545,s*w/4,.115,d/2-.018,(1,1,1),-s) for s in(-1,1)]
    elif k=='d3':[drp2(m,w-.014,e,0,y,d/2-.018,(1,1,1),0) for y,e in((.115,.27),(.39,.20),(.595,.17))]
    return m
def svsnk(w=.90):
    m=M();h,d=.90,.60;bv2(m,'oak',w,.10,d-.09,0,0,-.03,(.14,.09,.06));bv2(m,'oak',w,.60,d-.02,0,.10,-.01,WD2);bv2(m,'oak',w,.16,.02,0,.70,d/2-.03,WD2);[bv2(m,'oak',.02,.17,d-.02,s*(w/2-.01),.70,-.01,WD2) for s in(-1,1)];a,b=.35,.20;[bv2(m,'gloss',(w-2*a)/2,.04,d+.02,s*(w/2-(w-2*a)/4),h-.04,.01,(.90,.76,.48),r=.004) for s in(-1,1)];[bv2(m,'gloss',2*a+.004,.04,e,0,h-.04,z,(.90,.76,.48),r=.004) for z,e in((d/2+.02-(d/2+.02-b-.02)/2,d/2+.02-b-.02),(-d/2+(d/2-b+.02)/2,d/2-b+.02))];bv2(m,'gloss',w,.085,.018,0,h,-d/2+.012,(.90,.76,.48),r=.004)
    E_=(.86,.60,.20);[(basin(m,'enamel',x-.155,x+.155,-b+.03,b+.0,h+.004,.17),) for x in()] if 0 else None
    for x in(-.172,.172):
        e=.158;q=.18;z=.02;bv2(m,'enamel',2*e,.008,2*q,x,h-.17,z,E_);[bv2(m,'enamel',.012,.175,2*q+.02,x+s*e,h-.17,z,E_) for s in(-1,1)];[bv2(m,'enamel',2*e+.012,.175,.012,x,h-.17,z+s*q,E_) for s in(-1,1)];cyl2(m,'steel',.03,.004,x,h-.161,z,CM2,n=18)
    z=.02;[bv2(m,'enamel',2*a+.05,.012,.034,0,h-.002,z+s*(.18+.012),E_,r=.005) for s in(-1,1)];[bv2(m,'enamel',.034,.012,.40,x,h-.002,z,E_,r=.005) for x in(-a+.003,0,a-.003)]
    cyl2(m,'steel',.024,.04,0,h,-.215,CM2);T(m,'steel',[(0,h+.03,-.215),(0,h+.20,-.215),(-.015,h+.24,-.16),(-.075,h+.22,-.05),(-.09,h+.17,-.03)],.011,9,CM2,k=5);[(cyl2(m,'steel',.016,.035,x,h,-.215,CM2,n=14),cyl2(m,'clear',.026,.03,x,h+.035,-.215,(.96,.90,.80),n=8)) for x in(-.10,.10)];[drp2(m,(w-.02)/2,.545,s*w/4,.115,d/2-.018,(1,1,1),-s) for s in(-1,1)];drp2(m,w-.014,.17,0,h-.225,d/2-.018,(1,1,1),0,kn=0);return m
def svupr(w=.80,h=.72):   # wall cupboard: sculpted doors round amber bull's-eye glass
    m=M();d=.32;[bv2(m,'oak',.018,h,d,s*(w/2-.009),-h/2,d/2,WD2) for s in(-1,1)];[bv2(m,'oak',w-.03,.018,d-.01,0,y-h/2,d/2,WD2,uvrot=False) for y in(0,h*.5,h-.018)];bv2(m,'oak',w-.02,h-.01,.010,0,-h/2+.005,.006,WD2);[(cyl2(m,'gloss',.045,.09,x,y,.15,c_,n=20)) for x,y,c_ in((-.25,-h/2+.018,OR2),(-.12,-h/2+.018,CR2),(.13,-h/2+.018,MU2),(.26,-h/2+.018,AV2),(-.2,.018,CR2),(.2,.018,OR2))]
    for s in(-1,1):
        x=s*w/4;e=w/2-.006;z=d+.009;f=.055;[bv2(m,'oak',f,h,.018,x+q*(e/2-f/2),-h/2,z,(1,1,1)) for q in(-1,1)];[bv2(m,'oak',e-2*f+.004,f,.018,x,y,z,(1,1,1),uvrot=False) for y in(-h/2,h/2-f)];bv2(m,'clear',e-2*f,h-2*f,.005,x,-h/2+f,z,(1.0,.72,.34));g=(e-2*f);nx=3;ny=6;[(cyl2(m,'gloss',g/nx*.36,.008,x+(i-1)*g/nx,-h/2+f+(j+.5)*(h-2*f)/ny,z-.004,(.80,.42,.10),n=14,rx=pi/2)) for i in range(nx) for j in range(ny)];T(m,'brass',[(x-s*(e/2-.028),-h/2+.10,z+.010),(x-s*(e/2-.028),-h/2+.115,z+.030),(x-s*(e/2-.028),-h/2+.175,z+.030),(x-s*(e/2-.028),-h/2+.19,z+.010)],.005,6,BR7)
    return m
def svrng(w=.76):   # enamel range: four coils, a clock panel, a dark oven window
    m=M();h,d=.91,.66;bv2(m,'black',w-.06,.08,d-.10,0,0,-.02,(.07,.06,.06));bv2(m,'enamel',w,h-.10,d-.04,0,.08,-.02,r=.006,uvrot=False);bv2(m,'enamel',w,.022,d,0,h-.022,0,(1,1,1),r=.008)
    for x,z,r in((-.19,.13,.095),(.19,.13,.075),(-.19,-.13,.075),(.19,-.13,.095)):cyl2(m,'steel',r+.022,.005,x,h-.002,z,CM2,n=30);T(m,'black',[((.02+(r-.02)*t)*np.cos(t*20),h+.011,(.02+(r-.02)*t)*np.sin(t*20)) if 0 else (x+(.02+(r-.02)*t)*np.cos(t*20),h+.010,z+(.02+(r-.02)*t)*np.sin(t*20)) for t in np.linspace(0,1,56)],.0065,5,(.10,.09,.09))
    bv2(m,'enamel',w-.03,.58,.030,0,.24,d/2-.028,r=.010,uvrot=False);bv2(m,'gloss',.44,.27,.008,0,.40,d/2+.000,(.05,.045,.04),r=.02);T(m,'steel',[(-.29,.755,d/2-.01),(-.29,.755,d/2+.032),(0,.755,d/2+.036),(.29,.755,d/2+.032),(.29,.755,d/2-.01)],.011,8,CM2);bv2(m,'enamel',w-.03,.13,.030,0,.095,d/2-.028,r=.008,uvrot=False);T(m,'steel',[(-.14,.165,d/2),(-.14,.165,d/2+.02),(.14,.165,d/2+.02),(.14,.165,d/2)],.008,7,CM2)
    bv2(m,'enamel',w,.20,.06,0,h,-d/2+.035,r=.008,uvrot=False);bv2(m,'gloss',w-.06,.13,.006,0,h+.035,-d/2+.067,(.09,.075,.065));cyl2(m,'white',.042,.006,0,h+.10,-d/2+.070,CR2,n=26,rx=pi/2);bv2(m,'black',.004,.030,.003,0,h+.10,-d/2+.078,(.05,.05,.05));BW(m,'black',.022,.004,.003,(.010,h+.104,-d/2+.0795),(.05,.05,.05),r=.001);[(cyl2(m,'gloss',.022,.022,x,h+.10,-d/2+.068,(.06,.05,.05),n=18,rx=pi/2),bv2(m,'steel',.004,.030,.004,x,h+.085,-d/2+.092,CM2)) for x in(-.28,-.19,-.10,.10,.19,.28)];return m
def svfrg(w=.90,h=1.72):   # two tall doors side by side, wood along the handles
    m=M();d=.70;bv2(m,'black',w-.06,.07,d-.08,0,0,-.02,(.07,.06,.06));bv2(m,'enamel',w,h-.07,d-.08,0,.07,-.04,r=.01,uvrot=False);a=.34*w/.9
    for x,e,s in((-w/2+a/2,a,1),(a/2,w-a,-1)):bv2(m,'enamel',e-.008,h-.085,.055,x,.075,d/2-.045,r=.018,uvrot=False);X=x+s*(e/2-.030);bv2(m,'oak',.026,1.05,.030,X,.42,d/2+.010,WN2,r=.008);[bv2(m,'steel',.030,.05,.034,X,y,d/2+.008,CM2,r=.006) for y in(.40,1.44)]
    bv2(m,'gloss',.17,.26,.006,-w/2+a/2-.02,1.02,d/2-.016,(.08,.07,.06),r=.012);bv2(m,'steel',.12,.012,.03,-w/2+a/2-.02,1.045,d/2-.006,CM2);bv2(m,'steel',w-.05,.014,.006,0,h-.10,d/2-.016,CM2);return m
def svhud(w=.76):   # an enamel hood with a wood band
    m=M();o=M();upr(o,'enamel',[(0,-.08),(.45,-.08),(.45,-.05),(.17,.17),(0,.17)],-(w-.02)/2,w-.02,r=.006);m.merge(o,(0,0,0),ry=-pi/2);bv2(m,'enamel',w,.10,.46,0,-.17,.23,r=.010,uvrot=False);bv2(m,'oak',w+.004,.045,.012,0,-.142,.464,WN2,uvrot=False);bv2(m,'black',w-.08,.006,.38,0,-.176,.23,(.10,.09,.09));cyl2(m,'glow',.04,.004,0,-.180,.30,(1,.84,.56),n=18);return m
def svfnd():   # a pot of melted cheese over a flame, forks, bread
    m=M();cyl2(m,'oak',.15,.016,0,0,0,WN2,n=40);[T(m,'black',[(.10*np.cos(a),.016,.10*np.sin(a)),(.088*np.cos(a),.09,.088*np.sin(a)),(.094*np.cos(a),.112,.094*np.sin(a))],.006,6,(.08,.07,.07)) for a in np.arange(3)*2.094+.4];ring(m,'black',.093,.006,(0,.112,0),(.08,.07,.07));L(m,'brass',[(0,.016),(.030,.016),(.032,.042),(.018,.050),(0,.050)],C=BR7,n=20);L(m,'glow',[(0,.05),(.008,.062),(0,.085)],C=(.40,.62,1.),n=9);L(m,'enamel',[(0,.112),(.070,.112),(.098,.135),(.108,.175),(.106,.205),(.098,.205),(.098,.175),(.0,.172)],n=36,sm=2);cyl2(m,'gloss',.0975,.004,0,.184,0,(.94,.72,.28),n=30);T(m,'oak',[(.105,.180,0),(.17,.190,0),(.235,.200,0)],.011,8,WN2);[T(m,'steel',[(.03*np.cos(a),.19,.03*np.sin(a)),(.09*np.cos(a),.235,.09*np.sin(a)),(.165*np.cos(a),.31,.165*np.sin(a))],.0022,5,CM2) or S(m,'gloss',.007,(.172*np.cos(a),.317,.172*np.sin(a)),c_,n=8,sy=1.4) for a,c_ in((2.2,OR2),(3.1,AV2),(4.1,MU2))]
    g=rnd(4);[BW(m,'grain',.026,.024,.026,(-.02+g.uniform(-.09,.09),.028,.115+g.uniform(-.015,.02)),(.80,.55,.30),r=.006,ry=g.uniform(0,3)) for i in range(7)];return m
def svdsh():   # stoneware for two: brown rims, a painted flower
    m=M();[(L(m,'ceramic',[(0,.004+.012*i),(.10,.004+.012*i),(.132,.018+.012*i),(.130,.022+.012*i),(.098,.010+.012*i),(0,.009+.012*i)],C=CR2,n=36),ring(m,'ceramic',.130,.0032,(0,.021+.012*i,0),(.42,.25,.14),n=36,q=6)) for i in range(4)];y=.047;[slab(m,'ceramic',[(.034*np.cos(a)+.020*np.cos(t),.034*np.sin(a)+.020*np.sin(t)) for t in np.linspace(0,2*pi,13)[:-1]],y,.0012,OR2,.0004) for a in np.arange(6)*pi/3];cyl2(m,'ceramic',.017,.0016,0,y,0,GO2,n=16)
    for x,z in((.20,.03),(-.02,.205)):L(m,'ceramic',[(0,0),(.036,0),(.042,.02),(.042,.085),(.038,.085),(.036,.02),(0,.012)],(x,0,z),CR2,n=26);ring(m,'ceramic',.040,.003,(x,.086,z),(.42,.25,.14),n=26,q=6);cyl2(m,'ceramic',.0426,.020,x,.030,z,OR2,n=26);T(m,'ceramic',[(x+.040,.070,z),(x+.068,.065,z),(x+.066,.030,z),(x+.040,.022,z)],.006,6,CR2,k=4);cyl2(m,'gloss',.037,.002,x,.070,z,(.16,.08,.04),n=20)
    return m
def svcan():   # four canisters with mushrooms on them
    m=M();x=-.27
    for r,h in((.075,.20),(.066,.17),(.057,.14),(.048,.115)):
        x+=r;cyl2(m,'ceramic',r,h,x,0,0,CR2,n=30);cyl2(m,'ceramic',r+.004,.014,x,h,0,(.50,.30,.17),n=30);cyl2(m,'ceramic',r*.8,.012,x,h+.014,0,(.50,.30,.17),n=26);S(m,'ceramic',r*.24,(x,h+.036,0),(.50,.30,.17),n=12);s=h*.24
        for dx,k,c_ in((-.42*r,.8,MU2),(.18*r,1.15,OR2)):
            z=np.sqrt(max(0,r*r-dx*dx))-.004;upr(m,'ceramic',[(-.006*k,0),(.006*k,0),(.005*k,s*k),(-.005*k,s*k)],z,.007,(.80,.62,.40),.001,c=(x+dx,h*.22,0));upr(m,'ceramic',[(s*.62*k*np.cos(t),s*.62*k*np.sin(t)*.8) for t in np.linspace(0,pi,10)],z,.009,c_,.002,c=(x+dx,h*.22+s*k,0))
        x+=r+.022
    return m
def svper():   # a tall chrome coffee urn
    m=M();cyl2(m,'black',.075,.02,0,0,0,(.07,.06,.06),n=30);L(m,'steel',[(0,.02),(.072,.02),(.078,.05),(.070,.20),(.058,.245),(0,.245)],C=CM2,n=34);L(m,'steel',[(.060,.245),(.052,.262),(.020,.275),(0,.275)],C=CM2,n=30);cyl2(m,'clear',.016,.026,0,.274,0,(.98,.90,.74),n=14);S(m,'glow' if 0 else 'clear',.016,(0,.300,0),(.98,.90,.74),n=12);limb(m,'steel',[(-.066,.13,0),(-.10,.17,0),(-.128,.235,0)],[.030,.022,.016],[.026,.018,.014],CM2,k=4,n=10);T(m,'oak',[(.066,.225,0),(.112,.225,0),(.122,.15,0),(.108,.07,0),(.074,.062,0)],.012,8,WN2,k=4);[ring(m,'steel',.0775,.0022,(0,y,0),CM2,n=30,q=5) for y in(.06,.07)];return m
# ---------- bathroom
def svtub(w=1.72,d=.86,h=.56):   # a deep tub sunk in a cedar box with a step
    m=M();[bv2(m,'oak',.10,h-.04,.022,-w/2+.055+i*(w-.01)/17*1.0,0,d/2-.011,(.80,.46,.27)) if 0 else bv2(m,'oak',(w)/18-.004,h-.035,.022,-w/2+(i+.5)*w/18,0,d/2-.011,(.80,.46,.27) if i%3 else (.72,.40,.23)) for i in range(18)];[bv2(m,'oak',.022,h-.035,d-.02,s*(w/2-.011),0,0,(.76,.43,.25)) for s in(-1,1)];a,b=.70,.29;[bv2(m,'oak',w+.03,.035,e,0,h-.035,z,(.80,.46,.27),uvrot=False) for z,e in((d/2+.015-(d/2+.015-b)/2,d/2+.015-b),(-d/2+(d/2-b)/2,d/2-b))];[bv2(m,'oak',w/2+.015-a,.035,2*b,s*(w/2+.015+a)/2,h-.035,0,(.80,.46,.27)) for s in(-1,1)]
    n=40;t=np.linspace(0,2*pi,n+1);e=3.4;c_,s_=np.cos(t),np.sin(t);r=1/(np.abs(c_)**e+np.abs(s_)**e)**(1/e);V=[];lv=[(1.05,h+.012),(1.0,h+.016),(.96,h+.006),(.93,h-.10),(.88,h-.28),(.80,h-.38),(.60,h-.41),(0,h-.41)];[V.extend(np.c_[(a*k)*r*c_,np.full(n+1,y),(b*(k if k<=1 else 1.09))*r*s_]) for k,y in lv];V=np.array(V);q=n+1;F=[];[F.extend([[i*q+j,i*q+j+1,(i+1)*q+j+1],[i*q+j,(i+1)*q+j+1,(i+1)*q+j]]) for i in range(len(lv)-1) for j in range(n)];F=np.array(F);f=F[(len(lv)-2)*n*2-20];F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[1]>0 else F[:,::-1];m.add('enamel',V,F,V[:,[0,2]],(1,1,1),smooth(V,F))
    cyl2(m,'steel',.022,.03,.60,h+.0,-b-.075,CM2);T(m,'steel',[(.60,h+.02,-b-.075),(.60,h+.14,-b-.075),(.58,h+.16,-b-.02),(.55,h+.12,-b+.06)],.014,9,CM2,k=5);[(cyl2(m,'steel',.016,.03,x,h,-b-.075,CM2,n=14),cyl2(m,'clear',.026,.03,x,h+.03,-b-.075,(.96,.80,.52),n=8)) for x in(.48,.72)];cyl2(m,'steel',.03,.004,.30,h-.409,0,CM2,n=18);bv2(m,'oak',.80,.18,.26,-.20,0,d/2+.13,(.76,.43,.25),uvrot=False);cyl2(m,'ceramic',.05,.09,-.76,h,-b-.06,(.62,.70,.40),n=20);[leaf(m,(-.76,h+.09,-b-.06),a,1.0,.16,.03,LF1,1.2,'lance',5,.2,ns=2) for a in np.arange(9)*.7];return m
def svvan(w=1.10):   # long low vanity: sculpted doors, a shell basin set in a gold-flecked top
    m=M();h,d=.82,.52;bv2(m,'oak',w-.06,.09,d-.10,0,0,-.02,(.14,.09,.06));bv2(m,'oak',w,h-.13,d-.02,0,.09,-.01,WD2,uvrot=False);[drp2(m,w/4-.008,h-.16,(i-1.5)*w/4,.10,d/2-.018,(1,1,1),1 if i%2==0 else -1) for i in range(4)];bv2(m,'gloss',w+.03,.042,d+.02,0,h-.04,.005,(.95,.89,.74),r=.012);bv2(m,'gloss',w+.03,.10,.018,0,h,-d/2+.010,(.95,.89,.74),r=.004);g=rnd(3);[pbx(m,'brass',g.uniform(.01,.04),.0007,.0018,(g.uniform(-w/2,w/2),h+.0025,g.choice([-1,1])*g.uniform(.19,.245)),BR7) for i in range(46)]
    n=36;t=np.linspace(0,2*pi,n+1);V=[];lv=[(1.07,-.032),(1.05,-.024),(1.0,-.021),(.95,-.030),(.90,-.066),(.80,-.110),(.64,-.138),(.40,-.150),(0,-.152)];cut(m,ring_(.214,.150,2.,40,0,.015)[:-1],h-.16,h+.03)
    for k,y in lv:sc=1+.035*np.cos(t*9)*(k>.4);V.extend(np.c_[.235*k*sc*np.cos(t),np.full(n+1,h+y+.034),.165*k*sc*np.sin(t)+.015])
    V=np.array(V);q=n+1;F=[];[F.extend([[i*q+j,i*q+j+1,(i+1)*q+j+1],[i*q+j,(i+1)*q+j+1,(i+1)*q+j]]) for i in range(len(lv)-1) for j in range(n)];F=np.array(F);f=F[-20];F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[1]>0 else F[:,::-1];m.add('enamel',V,F,V[:,[0,2]],np.repeat([1-.4*min(1,max(0,(-.021-y)/.12)) for _,y in lv],n+1)[:,None]*(.98,.94,.86),smooth(V,F));cyl2(m,'brass',.017,.003,0,h-.1175,.015,BR7,n=16);T(m,'brass',[(0,h+.0,-.185),(0,h+.10,-.185),(0,h+.115,-.14),(0,h+.085,-.075)],.011,8,BR7,k=5);[(cyl2(m,'brass',.015,.02,x,h,-.185,BR7,n=12),cyl2(m,'clear',.024,.028,x,h+.02,-.185,(.98,.88,.66),n=8)) for x in(-.09,.09)];return m
def svtoi():   # a low colored toilet with a wide tank
    m=M();L(m,'enamel',[(0,0),(.125,0),(.130,.02),(.105,.12),(.118,.24),(.175,.35),(.185,.385),(0,.385)],(0,0,.06),sm=3,n=36,C=(1,1,1));bv2(m,'enamel',.20,.36,.30,0,.0,-.17,r=.03);o=M();wv=[(.185*np.cos(t),.235*np.sin(t)*(1.0 if np.sin(t)>0 else .8)) for t in np.linspace(0,2*pi,33)[:-1]];slab(m,'enamel',[(a,b+.06) for a,b in wv],.372,.026,(1,1,1),.010);slab(m,'enamel',[(a*1.02,b*1.02+.06) for a,b in wv],.400,.024,(.94,.94,.94),.010);bv2(m,'enamel',.52,.32,.18,0,.37,-.235,r=.022,uvrot=False);bv2(m,'enamel',.54,.032,.20,0,.692,-.235,r=.012,uvrot=False);cyl2(m,'steel',.015,.012,-.18,.63,-.145,CM2,n=12,rx=pi/2);T(m,'steel',[(-.18,.63,-.130),(-.145,.628,-.128),(-.11,.622,-.130)],.007,6,CM2);return m
def svmir(w=.90,h=.62):   # a mirror with a row of round bulbs above and below
    m=M();bv2(m,'oak',w+.10,h+.26,.022,0,-h/2-.13,.011,WD2,uvrot=False);quad(m,'mirror',w,h,(0,0,.0245));[bv2(m,'steel',w+.10,.085,.035,0,y,.035,CM2,uvrot=False) for y in(h/2+.025,-h/2-.11)];n=6;[S(m,'glow',.038,((i-(n-1)/2)*w/n*1.04,y,.085),(1,.86,.60),n=14) for i in range(n) for y in(h/2+.0675,)];[bv2(m,'oak',.03,h+.04,.030,s*(w/2+.02),-h/2-.02,.030,WN2) for s in(-1,1)];return m
# ---------- for the wall
def svowl():   # a knotted owl on a branch
    m=M();br1(m,[(-.24,0,.02),(0,.012,.02),(.24,-.005,.02)],.013,(.52,.36,.24));C=(.90,.80,.62);sh=lambda t:.80+.55*np.sin(pi*min(1,t*1.1)) if t<.92 else .75;mac2(m,.26,.52,.024,C,13,8,sh,.0052)
    for s in(-1,1):ring(m,'cord',.040,.008,(s*.060,-.125,.036),(.42,.25,.14),n=20,rx=pi/2);ring(m,'cord',.027,.006,(s*.060,-.125,.038),C,n=18,rx=pi/2);S(m,'oak',.019,(s*.060,-.125,.040),(.24,.13,.08),n=12);[T(m,'cord',[(s*.10,-.02,.03),(s*(.135+.012*k),-.015+.028*k,.032),(s*(.150+.016*k),.05-.01*k,.032)],.004,4,C) for k in range(3)]
    L(m,'oak',[(0,-.045),(.010,-.03),(.013,0),(0,.012)],(0,-.155,.042),GO2,n=10);br1(m,[(-.17,-.53,.03),(0,-.525,.03),(.17,-.535,.03)],.011,(.52,.36,.24));[S(m,'cord',.016,(s*.045+k*.016,-.522,.042),(.42,.25,.14),n=8) for s in(-1,1) for k in(-1,0,1)];fring2(m,-.13,.13,-.54,.03,.20,C,26);T(m,'cord',[(-.20,.005,.02),(0,.17,.012),(.20,.0,.02)],.005,5,C);return m
def svmac(w=.72):   # a wide knotted hanging with long fringe and wooden beads
    m=M();cyl2(m,'oak',.013,w+.12,-(w+.12)/2,0,.022,WN2,n=14,rz=-pi/2);[S(m,'oak',.022,(s*(w/2+.065),0,.022),WN2,n=12) for s in(-1,1)];mac2(m,w,.40,.024,CR2,8,14,lambda t:1.,.0052)
    for j in range(15):x=(j-7)*w/14;l=.52-.030*abs(j-7);[T(m,'cord',[(x+e,-.40,.024),(x+e*1.6,-.40-l*.5,.024),(x+e*1.2,-.40-l,.024)],.0042,4,CR2 if j%2 else (.80,.50,.26)) for e in(-.012,-.004,.004,.012)];S(m,'oak',.013,(x,-.415-.02*(7-abs(j-7)),.026),(OR2,WN2,GO2)[j%3],n=9)
    T(m,'cord',[(-w/2,.01,.022),(0,.20,.010),(w/2,.01,.022)],.006,5,CR2);return m
def svclk(R=.34):   # wood rays round a small dial
    m=M()
    for i in range(24):
        a=i*2*pi/24;l=(R,R*.80,R*.90,R*.80)[i%4];o=M();upr(o,'oak' if i%2==0 else 'brass',[(-.006,.10),(.006,.10),(.017 if i%2==0 else .008,l*.72),(0,l),(-.017 if i%2==0 else -.008,l*.72)],0,.012,WN2 if i%2==0 else BR7,.003);m.merge(o,(0,0,.006),rz=a)
    cyl2(m,'brass',.118,.018,0,0,.004,BR7,n=44,rx=pi/2);cyl2(m,'gloss',.106,.004,0,0,.022,CR2,n=40,rx=pi/2);[pbx(m,'black',.005,.018,.002,(.088*np.sin(a),.088*np.cos(a),.0275),(.15,.10,.07)) if i%3==0 else S(m,'black',.003,(.09*np.sin(a),.09*np.cos(a),.027),(.15,.10,.07),n=6) for i in range(12) for a in[i*pi/6]];[(lambda o:(pbx(o,'black',.006,l,.002,(0,l/2-.01,0),(.12,.08,.06)),m.merge(o,(0,0,z),rz=a)))(M()) for l,a,z in((.055,1.05,.029),(.080,-1.05,.031))];S(m,'brass',.008,(0,0,.031),BR7,n=8);return m
def svstg(w=.62,h=.50):   # a sailboat drawn with thread round nails
    m=M();bv2(m,'velvet',w,h,.018,0,-h/2,.009,(.13,.09,.08));[bv2(m,'oak',w+.04,.022,.030,0,y,.015,WN2,uvrot=False) for y in(-h/2-.018,h/2-.004)];[bv2(m,'oak',.022,h+.03,.030,s*(w/2+.008),-h/2-.015,.015,WN2) for s in(-1,1)];z=.034;nl=lambda p:cyl2(m,'brass',.0022,.018,p[0],p[1],.017,BR7,n=5,rx=pi/2);th=lambda a,b,C,k=0:T(m,'cord',[(*a,z+k),((a[0]+b[0])/2,(a[1]+b[1])/2,z+k),(*b,z+k)],.0008,3,C)
    def web(a,b,c,C,n=15,k=0):
        a,b,c=map(np.array,(a,b,c));P=[a+(b-a)*t for t in np.linspace(0,1,n)];Q=[b+(c-b)*t for t in np.linspace(0,1,n)];[th(p,q,C,k) for p,q in zip(P,Q)];[nl(p) for p in P[::2]+Q[::2]]
    web((-.02,.20),(-.02,-.09),(.21,-.09),GO2);web((.21,-.09),(-.02,-.09),(-.02,.20),(.95,.60,.22),12,.002);web((-.04,.15),(-.04,-.09),(-.21,-.09),OR2);web((-.21,-.09),(-.04,-.09),(-.04,.15),(.92,.46,.20),12,.002);H_=[(-.24,-.12),(.24,-.12),(.17,-.18),(-.17,-.18)];[th((-.24+.48*t,-.12),(.17-.34*t,-.18),CR2) for t in np.linspace(0,1,26)];[th(H_[i],H_[(i+1)%4],CR2,.002) for i in range(4)];[nl(p) for p in H_];return m
def svstp(w=1.10,h=.62):   # wide bands of wood that bend round a corner
    m=M()
    for i,c_ in enumerate((CH2,OR2,MU2,CR2)):
        r0,r1=.40-.085*i,.40-.085*(i+1)+.004;cx,cy_=.10,-h/2+.02;t=np.linspace(0,pi/2,13);Q=[(-w/2,cy_+r0+.13),(cx,cy_+r0+.13)] if 0 else None;P=[(-w/2,cy_+.10+r0),*[(cx+r0*np.sin(a),cy_+.10+r0*np.cos(a)) for a in t],(cx+r0,-h/2)];I=[(cx+r1,-h/2),*[(cx+r1*np.sin(a),cy_+.10+r1*np.cos(a)) for a in t[::-1]],(-w/2,cy_+.10+r1)]
        n=len(P);V=np.array(P+I[::-1]);k=np.arange(n-1);F=np.r_[np.c_[k,k+1,n+k+1],np.c_[k,n+k+1,n+k]];z=.010+.007*i;V3=np.c_[V,np.full(2*n,z)];nn=np.cross(V3[F[0,1]]-V3[F[0,0]],V3[F[0,2]]-V3[F[0,0]])[2];F=F if nn>0 else F[:,::-1];m.add('gloss',V3,F,V,c_,np.tile((0,0,1.),(2*n,1)))
        for A_ in(P,I):
            E=np.array(A_);V4=np.r_[np.c_[E,np.full(n,0.)],np.c_[E,np.full(n,z)]];F4=np.r_[np.c_[k,k+1,n+k+1],np.c_[k,n+k+1,n+k]];m.add('gloss',np.r_[V4,V4],np.r_[F4,F4[:,::-1]+2*n],np.r_[V4[:,:2],V4[:,:2]],tuple(np.array(c_)*.7))
    return m
def svbtf():   # three brass butterflies
    m=M()
    for x,y,s,a in((-.24,-.08,1.,.25),(.04,.08,1.3,-.15),(.30,-.04,.8,.5)):
        o=M()
        for e in(-1,1):
            for P,C in(([(0,0),(.05,.075),(.115,.10),(.128,.055),(.085,.005),(.02,-.012)],BR7),([(0,-.005),(.06,-.012),(.095,-.055),(.065,-.095),(.025,-.075)],(.66,.40,.22))):
                Q=np.array([(e*u,v) for u,v in curve([(p[0],p[1],0) for p in P+P[:1]],4)[:-1,:2]]);q=M();upr(q,'brass',Q,0,.003,C,.001);o.merge(q,(0,0,.012),ry=-e*.45)
        T(o,'brass',[(0,-.05,.016),(0,0,.020),(0,.05,.016)],.006,6,(.40,.25,.14));[T(o,'brass',[(0,.05,.016),(e*.015,.085,.022),(e*.035,.105,.024)],.0016,4,BR7) for e in(-1,1)];m.merge(o,(x,y,0),rz=a) if s==1 else [m.merge(o,(x,y,0),rz=a)]
    return m
def svbed(w=.92,H=2.06):   # strings of wooden beads for a doorway
    m=M();bv2(m,'oak',w,.030,.030,0,H-.03,0,WD2,uvrot=False);n=26;K_=[WN2,OR2,GO2,(.98,.76,.48),AV2]
    for i in range(n):
        x=(i-(n-1)/2)*(w-.03)/n;l=H-.05-.14*(.5+.5*np.cos((i-(n-1)/2)/n*2*pi))*0;T(m,'cord',[(x,H-.03,0),(x,H/2,0),(x,.05,0)],.0012,3,CR2)
        for k in range(24):y=H-.075-k*(H-.13)/24;c_=K_[int((abs(i-(n-1)/2)*.55+k)//3)%5];r=.0105 if k%3 else .0135;L(m,'gloss',[(0,-r*1.5),(r,-r*.6),(r,r*.6),(0,r*1.5)],(x,y,0),c_,n=5)
    return m
# ---------- small
def svter(R=.15):   # a glass globe garden
    m=M();cyl2(m,'oak',.09,.02,0,0,0,WN2,n=28);c=.02+R*.94;L(m,'soil',[(0,.035),(R*.60,.035),(R*.88,.085),(R*.90,.10),(R*.5,.112),(0,.118)],sm=2,n=28);L(m,'white',[(R*.62,.036),(R*.885,.084),(R*.86,.086)],n=28,C=(.80,.72,.56)) if 0 else None;g=rnd(5);[leaf(m,(g.uniform(-.05,.05),.11,g.uniform(-.05,.05)),i*2.4,1.15-.5*g.rand(),g.uniform(.07,.13),.030,(LF1,LF2,LF3)[i%3],1.2,('lance','oval')[i%2],5,.2,ns=2) for i in range(26)];[S(m,'leafm',.022,(.07*np.cos(a),.11,.07*np.sin(a)),(.32,.44,.16),sy=.6,n=9) for a in np.arange(5)*1.25];cyl2(m,'ceramic',.008,.03,.045,.115,.05,CR2,n=8);S(m,'gloss',.019,(.045,.146,.05),(.80,.22,.12),sy=.6,n=10)
    t=np.linspace(-1.35,1.12,15);L(m,'clear',[(0,c-R*np.sin(1.35)-.001)]+[(R*np.cos(a),c+R*np.sin(a)) for a in t]+[(R*np.cos(1.12)+.006,c+R*np.sin(1.12)+.010)],n=36);return m
def svgrp():   # big glass grapes on driftwood
    m=M();br1(m,[(-.05,.050,0),(-.12,.095,.01),(-.19,.082,.02)],.013,(.52,.36,.24));br1(m,[(-.12,.095,.01),(-.13,.125,.03),(-.10,.15,.04)],.008,(.52,.36,.24));P=[(-.02,.030,.04),(-.02,.030,-.04),(.05,.030,0),(.05,.030,.075),(.05,.030,-.075),(.12,.030,.035),(.12,.030,-.035),(.185,.030,0),(.015,.078,0),(.085,.078,.035),(.085,.078,-.035),(.145,.075,0),(.05,.118,0)];[S(m,'clear',.033,p,[(1.0,.56,.16),(.96,.44,.10),(1.0,.66,.24)][i%3],n=14) for i,p in enumerate(P)];[S(m,'gloss',.030,p,(.93,.56,.13),n=11) for p in P];return m
def svcnd():   # a wicker bottle under drips of colored wax
    m=M();L(m,'gloss',[(0,.004),(.055,.004),(.066,.04),(.066,.10),(.045,.15),(.018,.19),(.016,.23),(0,.23)],C=(.10,.22,.11),sm=3,n=28);[T(m,'grain',[(.0685*np.cos(t)*(1 if y<.10 else 1-(y-.10)*5.0),y+.004*np.sin(t*9+i*pi),.0685*np.sin(t)*(1 if y<.10 else 1-(y-.10)*5.0)) for t in np.linspace(0,2*pi,28)],.006,5,(.80,.58,.32)) for i,y in enumerate(np.arange(.010,.128,.0115))];cyl2(m,'ceramic',.012,.11,0,.225,0,(.80,.24,.10),n=14);g=rnd(8)
    for i in range(22):a=i*2.4;c_=[(.80,.24,.10),(.90,.62,.20),(.92,.86,.72),(.40,.46,.20)][i%4];l=g.uniform(.03,.115);y0=.232-.002*(i%4);f=lambda y:np.interp(y,[.10,.15,.19,.23],[.064,.047,.021,.019]);Y=np.linspace(y0,y0-l,6);T(m,'ceramic',[(f(y)*np.cos(a),y,f(y)*np.sin(a)) for y in Y],.0045,5,c_);S(m,'ceramic',.0068,(f(Y[-1])*np.cos(a),Y[-1],f(Y[-1])*np.sin(a)),c_,n=7)
    L(m,'glow',[(0,0),(.006,.007),(.007,.016),(.003,.032),(0,.040)],(0,.337,0),(1.,.72,.34),n=9,sm=1);return m
def svtel():   # a desk telephone with a round dial
    m=M();P=[(-.10,0),(.10,0),(.10,.030),(.045,.105),(-.055,.115),(-.10,.075)];o=M();upr(o,'gloss',P,-.095,.19,r=.012);m.merge(o,(0,0,0),ry=-pi/2);q=M();cyl2(q,'gloss',.066,.010,0,0,0,(.92,.90,.84),n=34);cyl2(q,'gloss',.060,.006,0,.010,0,(.10,.09,.08),n=30);[cyl2(q,'gloss',.0095,.0024,.043*np.cos(a),.0155,.043*np.sin(a),(.96,.94,.88),n=12) for a in np.arange(10)*.52-.4];cyl2(q,'gloss',.022,.0045,0,.0155,0,(.96,.94,.88),n=18);m.merge(q,(0,.074,.066),rx=.93)
    [bv2(m,'gloss',.03,.028,.075,s*.062,.108,-.045,r=.008) for s in(-1,1)];limb(m,'gloss',[(-.088,.152,-.045),(-.05,.168,-.045),(.05,.168,-.045),(.088,.152,-.045)],[.036,.030,.030,.036],[.026,.024,.024,.026],k=5,n=12);[cyl2(m,'gloss',.032,.032,s*.098,.122,-.045,n=22) for s in(-1,1)];n=70;T(m,'gloss',[(-.118-.055*np.sin(t*pi)+.0075*np.cos(t*130),.020+.10*(1-t)**2+.0,-.045+.11*t+.0075*np.sin(t*130)) for t in np.linspace(0,1,n*2)],.0024,4,(.85,.85,.85));return m
def svpad():   # a two-player paddle game for the television
    m=M();bv2(m,'gloss',.36,.055,.20,0,0,0,(.10,.085,.075),r=.012);bv2(m,'oak',.362,.022,.202,0,.016,0,WN2,uvrot=False);bv2(m,'steel',.30,.003,.13,0,.055,0,CM2);[(cyl2(m,'gloss',.028,.022,s*.095,.058,.01,OR2 if s<0 else GO2,n=24),pbx(m,'gloss',.003,.003,.022,(s*.095,.082,.018),CR2)) for s in(-1,1)];[bv2(m,'gloss',.012,.012,.018,x,.058,-.03,(.92,.88,.80)) for x in(-.03,0,.03)];bv2(m,'gloss',.05,.006,.006,0,.058,.035,OR2);return m
def svtap():   # tape player with a pile of fat cartridges
    m=M();bv2(m,'oak',.34,.12,.24,0,0,0,WN2,r=.006,uvrot=False);bv2(m,'steel',.32,.10,.008,0,.010,.118,CM2);bv2(m,'gloss',.115,.028,.010,-.075,.060,.120,(.06,.05,.05));bv2(m,'gloss',.102,.022,.05,-.075,.063,.135,OR2,r=.003);[cyl2(m,'steel',.013,.018,x,.030,.122,CM2,n=16,rx=pi/2) for x in(-.13,-.02,.04)];[S(m,'glow',.004,(.03+.02*i,.075,.125),(1,.5,.15) if i==1 else (.5,.2,.08),n=7) for i in range(4)];cyl2(m,'steel',.022,.02,.12,.055,.122,CM2,n=22,rx=pi/2)
    for i,c_ in enumerate((CR2,AV2,MU2,(.62,.24,.16))):BW(m,'gloss',.102,.022,.135,(.235,.0115+.0235*i,.01),c_,r=.003,ry=.10*((i*5)%3-1));BW(m,'paper',.080,.0012,.085,(.235,.0235+.0235*i,.0),(.95,.90,.80),r=.0005,ry=.10*((i*5)%3-1))
    return m
def svskt():   # lace-up roller skates
    m=M()
    for x,a in((-.075,.12),(.075,-.10)):
        o=M();slab(o,'gloss',[(.038*np.cos(t)*(1 if np.sin(t)>0 else .82),.128*np.sin(t)) for t in np.linspace(0,2*pi,25)[:-1]],.085,.016,(.20,.12,.08),.004)
        for y,rx_,z0,z1 in(): pass
        V=[];n=22;lv=[(.100,.036,-.120,.120),(.120,.040,-.122,.122),(.150,.040,-.120,.100),(.175,.038,-.116,.035),(.215,.036,-.112,-.005),(.285,.040,-.115,.000),(.290,.034,-.108,-.008)]
        for y,rx_,z0,z1 in lv:c_,r_=(z0+z1)/2,(z1-z0)/2;V+=[(rx_*np.cos(t),y,c_+r_*np.sin(t)) for t in np.linspace(0,2*pi,n+1)]
        V=np.array(V);q=n+1;F=[];[F.extend([[i*q+j,(i+1)*q+j+1,i*q+j+1],[i*q+j,(i+1)*q+j,(i+1)*q+j+1]]) for i in range(len(lv)-1) for j in range(n)];F=np.array(F);o.add('leather',V,F,V[:,[1,2]],(1,1,1),smooth(V,F));ring(o,'leather',.040,.006,(0,.287,-.058),(.95,.82,.55),n=18,q=6);[T(o,'cord',[(-.022,.165+.022*k,.070-.017*k),(0,.170+.022*k,.078-.017*k),(.022,.165+.022*k,.070-.017*k)],.0028,4,CR2) for k in range(5)]
        for z in(-.085,.075):bv2(o,'steel',.03,.040,.03,0,.045,z,CM2);cyl2(o,'steel',.007,.10,-.05,.031,z,CM2,n=8,rz=-pi/2);[cyl2(o,'gloss',.030,.028,s*.045-.014,.031,z,GO2,n=20,rz=-pi/2) for s in(-1,1)]
        cyl2(o,'gloss',.018,.035,0,.045,.130,(.62,.20,.10),n=14);m.merge(o,(x,0,0),ry=a)
    return m
def svrok():   # a stone with two eyes, asleep in a box of straw
    m=M();bv2(m,'card',.15,.010,.12,0,0,0,(.72,.52,.33));[bv2(m,'card',.15,.055,.004,0,0,s*.058,(.72,.52,.33),uvrot=False) for s in(-1,1)];[bv2(m,'card',.004,.055,.12,s*.073,0,0,(.72,.52,.33)) for s in(-1,1)];g=rnd(2);[T(m,'grain',[(g.uniform(-.065,.065),.012+g.uniform(0,.024),g.uniform(-.05,.05)) for _ in range(3)],.0016,3,(.92,.76,.42),k=3) for i in range(60)];S(m,'ceramic',.042,(0,.058,0),(.56,.53,.50),sy=.74,sx=1.25,n=18);[(S(m,'gloss',.011,(s*.016,.080,.026),(.97,.97,.95),n=12),S(m,'gloss',.0062,(s*.016+.002,.080,.0345),(.04,.04,.04),n=9)) for s in(-1,1)];return m
def svfrn():   # a fern in a net of knotted cord
    m=M();cyl2(m,'brass',.02,.012,0,-.012,0,BR7,n=14);ring(m,'oak',.030,.006,(0,-.05,0),WN2,rx=pi/2,n=18);y=-.62;L(m,'ceramic',[(0,y-.15),(.075,y-.15),(.115,y-.08),(.125,y-.01),(.120,y),(.108,y-.012),(0,y-.02)],C=OR2,sm=2,n=32);cyl2(m,'soil',.108,.004,0,y-.018,0,n=20)
    for i in range(4):
        a=i*pi/2+.4;b=a+pi/4;p=lambda r,t,yy:(r*np.cos(t),yy,r*np.sin(t));[T(m,'cord',[(0,-.07,0),p(.07,a,-.34),p(.128,a+e,y+.01)],.0046,5,CR2) for e in(-.05,.05)];knt2(m,*p(.050,a,-.27),.012);knt2(m,*p(.129,a,y),.011);[T(m,'cord',[p(.129,a,y),p(.128,a+e*pi/8,y-.055),p(.110,a+e*pi/4,y-.105)],.0046,5,CR2) for e in(-1,1)];knt2(m,*p(.112,b,y-.108),.011);T(m,'cord',[p(.112,b,y-.108),p(.075,b,y-.160),(0,y-.185,0)],.0046,5,CR2);S(m,'oak',.012,p(.062,a,-.31),(OR2,GO2)[i%2],n=9)
    S(m,'cord',.022,(0,y-.19,0),CR2,n=9);fring2(m,-.03,.03,y-.19,0,.22,CR2,12);g=rnd(6)
    for i in range(34):leaf(m,(.03*np.cos(i*2.4),y-.012,.03*np.sin(i*2.4)),i*2.4,1.25-.55*g.rand(),g.uniform(.26,.42),.050,(LF1,LF2,LF3)[i%3],2.1,'lance',9,.25,ns=2)
    return m
def svorg():   # a home organ: two short keyboards, a bench
    m=M();w,d=1.08,.50;[bv2(m,'oak',.035,.92,d-.06,s*(w/2-.018),0,-.03,WN2) for s in(-1,1)];bv2(m,'oak',w-.06,.56,.02,0,.08,-.10,WD2,uvrot=False);bv2(m,'oak',w,.06,d,0,.60,0,WN2,uvrot=False);bv2(m,'oak',w,.03,.26,0,.93,-.13,WN2,uvrot=False);bv2(m,'oak',w-.04,.28,.02,0,.66,-.235,WD2,uvrot=False)
    for y,z,n in((.665,.12,29),(.735,-.03,29)):
        W_=.86;e=W_/n;bv2(m,'oak',w-.05,.035,.15,0,y-.030,z,WD2,uvrot=False);[bv2(m,'gloss',e-.0015,.014,.125,(i-(n-1)/2)*e,y,z+.005,(.95,.92,.84),r=.002) for i in range(n)];[bv2(m,'gloss',e*.55,.012,.078,(i-(n-1)/2+.5)*e,y+.013,z-.018,(.05,.045,.04),r=.002) for i in range(n-1) if i%7 not in(2,6)]
    o=M();BW(o,'gloss',w-.08,.11,.012,(0,0,0),(.12,.10,.085),r=.003);[BW(o,'gloss',.022,.050,.012,(-.40+.035*i,-.01,.010),(OR2,CR2,GO2,CR2)[i//3%4],r=.003) for i in range(24)];m.merge(o,(0,.855,-.125),rx=-.35);bv2(m,'oak',.50,.17,.012,0,.965,-.16,WN2,uvrot=False);[bv2(m,'paper',.19,.14,.004,s*.10,.985,-.150,(.95,.93,.87)) for s in(-1,1)];[bv2(m,'oak',.040,.020,.22,(i-6)*.062,.05,.02,WN2 if i%2 else (.16,.10,.07)) for i in range(13)];bv2(m,'black',.11,.03,.18,.34,.05,.10,(.10,.09,.09))
    [bv2(m,'oak',.03,.42,.26,s*.29,0,.52,WN2) for s in(-1,1)];bv2(m,'oak',.55,.05,.03,0,.20,.52,WN2,uvrot=False);BW(m,'leather',.66,.07,.30,(0,.455,.52),(.62,.36,.22),r=.030,seg=.08);return m
def svspk():   # a tall loudspeaker, its cloth held by wooden lattice
    m=M();w,h,d=.38,.72,.32;bv2(m,'oak',w,h,d-.02,0,.02,-.01,WN2);bv2(m,'black',w-.05,.02,d-.05,0,0,0,(.08,.07,.06));bv2(m,'linen',w-.05,h-.05,.012,0,.045,d/2-.020,(.38,.26,.16),r=.004);[bv2(m,'oak',w-.05,.010,.012,0,.045+i*(h-.06)/8,d/2-.010,WD2,uvrot=False) for i in range(9)];[bv2(m,'oak',.010,h-.05,.012,(i-2)*(w-.06)/4,.045,d/2-.010,WD2) for i in range(5)];return m
# ---------- garden
def svhtb(R=.92,h=.92):   # a round tub of cedar staves, steaming, with steps
    m=M();n=34;C7=[(.80,.46,.27),(.72,.40,.23),(.86,.52,.32)]
    for i in range(n):o=M();bv2(o,'oak',2*pi*R/n-.003,h,.042,0,0,R,C7[(i*5)%3],r=.006);m.merge(o,(0,0,0),ry=i*2*pi/n)
    cyl2(m,'oak',R-.02,.05,0,.04,0,(.60,.34,.20),n=40);[ring(m,'steel',R+.024,.008,(0,y,0),(.55,.56,.58),n=52,q=6) for y in(.14,.44,.76)];cyl2(m,'water',R-.03,.01,0,h-.14,0,n=44);L(m,'oak',[(R-.34,h-.42),(R-.03,h-.42),(R-.03,h-.38),(R-.34,h-.38),(R-.34,h-.42)],C=(.76,.43,.25),n=40);L(m,'oak',[(R-.05,h),(R+.06,h),(R+.06,h+.035),(R-.05,h+.035),(R-.05,h)],C=(.80,.46,.27),n=n)
    [(bv2(m,'oak',.74,.045,.30,0,.26*(i+1)-.045,R+.62-.27*i,(.76,.43,.25),uvrot=False)) for i in range(3)];[beam(m,'oak',(s*.36,.02,R+.78),(s*.36,.78,R+.06),.035,.14,(.72,.40,.23)) for s in(-1,1)];cyl2(m,'steel',.05,.5,-R*.3,0,-R-.10,(.5,.5,.52),n=16);T(m,'steel',[(-R*.3,.46,-R-.10),(-R*.3,.60,-R-.10),(-R*.3,.66,-R-.02)],.03,9,(.5,.5,.52),k=4);return m
def svbik():   # a child's bicycle: long seat, tall bars, small wheels
    m=M();R=.235;xa,xb=-.40,.42;yb=.27
    for x in(xa,xb):o=M();wheel9(o,R,(.08,.08,.08),24);m.merge(o,(x,R+.0,0))
    y=R;h_=(.27,.60);st=(-.17,.52);[T(m,'gloss',[a,tuple((np.array(a)+b)/2),b],.014,9) for a,b in(((xa,y,.035),(-.02,yb,.02)),((xa,y,-.035),(-.02,yb,-.02)),((xa,y,.035),(*st,.01)),((xa,y,-.035),(*st,-.01)),((-.02,yb,0),(*st,0)))];T(m,'gloss',[(-.02,yb,0),(.12,.35,0),(h_[0]+.02,.54,0)],.018,10,k=5);T(m,'gloss',[(*st,0),(.05,.61,0),h_+(0,)],.016,10,k=5);T(m,'gloss',[(.262,.64,0),(.285,.52,0),(.31,.46,0)],.018,10);[T(m,'steel',[(.30,.48,s*.05),(.36,.38,s*.052),(xb,y,s*.045)],.010,8,CM2,k=4) for s in(-1,1)];bv2(m,'steel',.05,.03,.12,.302,.465,0,CM2)
    [T(m,'steel',[(.262,.66,0),(.262,.68,s*.05),(.24,.96,s*.17),(.20,1.02,s*.24),(.05,1.00,s*.27)],.010,8,CM2,k=5) for s in(-1,1)];[cyl2(m,'rubber',.016,.12,.13,1.013,s*.262,GO2,n=12,rz=pi/2) if 0 else T(m,'rubber',[(.14,1.012,s*.255),(.09,1.007,s*.264),(.03,.998,s*.274)],.016,9,GO2) for s in(-1,1)];limb(m,'leather',[(-.62,.90,0),(-.52,.74,0),(-.38,.66,0),(-.18,.655,0),(.0,.685,0)],[.13,.15,.16,.13,.08],[.040,.05,.05,.05,.04],CR2,up=(0,1,0) if 0 else (0,1,.001),k=5,n=14) if 0 else limb(m,'leather',[(-.60,.88,0),(-.51,.74,0),(-.38,.665,0),(-.18,.655,0),(.0,.685,0)],[.045,.05,.05,.05,.04],[.13,.15,.16,.13,.08],CR2,up=(0,0,1),k=5,n=14)
    [T(m,'steel',[(xa,y,s*.055),(-.52,.55,s*.075),(-.60,.90,s*.055)],.007,7,CM2,k=4) for s in(-1,1)];T(m,'steel',[(-.60,.90,-.055),(-.61,.93,0),(-.60,.90,.055)],.007,7,CM2);cyl2(m,'steel',.055,.006,-.02,yb,.035,CM2,n=24,rx=pi/2);[T(m,'steel',[(-.02,yb,s*.045),(-.02+s*.06,yb-s*.09,s*.055),(-.02+s*.07,yb-s*.10,s*.10)],.007,6,CM2) for s in(-1,1)];[bv2(m,'rubber',.07,.02,.07,-.02+s*.07,yb-s*.10-.01,s*.13,(.10,.10,.10)) for s in(-1,1)];T(m,'gloss',[((xa+(-.055)*np.sin(0)),y+.03,.036),(-.2,yb+.045,.036),(-.02,yb+.055,.036)],.004,5,(.30,.30,.32));T(m,'gloss',[(xa,y-.03,.036),(-.2,yb-.048,.036),(-.02,yb-.055,.036)],.004,5,(.30,.30,.32));T(m,'steel',[(-.06,yb-.02,-.04),(-.05,.12,-.12),(-.03,.008,-.19)],.007,6,CM2);[T(m,'gloss',[(x+(R+.022)*np.cos(t),R+(R+.022)*np.sin(t),0) for t in np.linspace(a0,a1,14)],.016,7) for x,a0,a1 in((xa,.6,3.0),(xb,.45,2.5))];return m
def svlwn():   # a folding chair of woven web
    m=M();w=.54;[T(m,'steel',[(s*w/2,.02,.26),(s*w/2,.34,-.10),(s*w/2,.56,-.24)],.012,8,CM2) for s in(-1,1)];[T(m,'steel',[(s*w/2,.02,-.28),(s*w/2,.32,.12),(s*w/2,.60,.24)],.012,8,CM2) for s in(-1,1)];sb=[(.40,.25),(.37,-.20)];bk=[(.42,-.21),(.92,-.38)];[T(m,'steel',[(s*(w/2-.03),sb[0][0],sb[0][1]),(s*(w/2-.03),.38,0),(s*(w/2-.03),sb[1][0],sb[1][1])],.011,8,CM2) for s in(-1,1)];[T(m,'steel',[(s*(w/2-.03),bk[0][0]-.04,bk[0][1]),(s*(w/2-.03),.66,-.29),(s*(w/2-.03),*bk[1])],.011,8,CM2) for s in(-1,1)];[T(m,'steel',[(-w/2+q,y,z),(0,y,z),(w/2-q,y,z)],.011,8,CM2) for y,z,q in((.02,.26,0),(.02,-.28,0),(.40,.25,.03),(.92,-.38,.03))];[bv2(m,'oak',.045,.020,.44,s*(w/2+.0),.60,.02,WN2,r=.008) for s in(-1,1)]
    W_=w-.06;K_=[(1,1,1),CR2,(1,1,1)]
    for (y0,z0),(y1,z1) in((sb[0],sb[1]),bk):
        l=np.hypot(y1-y0,z1-z0);o=M();a=np.arctan2(y1-y0,-(z1-z0));n=6;[BW(o,'canvas',.055,.003,l,((i-2.5)*W_/6,.002*(i%2*2-1)+.012,0),K_[i%3],r=.001,seg=.05) for i in range(6)];[BW(o,'canvas',W_+.02,.003,.055,(0,.013,(i-(n-1)/2)*l/n),K_[(i+1)%3],r=.001,seg=.05) for i in range(n)];m.merge(o,(0,(y0+y1)/2,(z0+z1)/2),rx=a)
    return m
def svpln(w=1.30,d=.52,h=.42):   # stacked timbers full of marigolds
    m=M();n=3;e=h/n;C6=[(.44,.32,.23),(.36,.26,.19),(.50,.37,.27)]
    for i in range(n):q=.13 if i%2 else 0;[bv2(m,'oak',w-2*q*1,e-.006,.13,0,i*e,s*(d/2-.065),C6[(i+(s>0))%3],r=.012,uvrot=False) for s in(-1,1)];[bv2(m,'oak',.13,e-.006,d-.26+2*q-0,s*(w/2-.065),i*e,0,C6[(i+1+(s>0))%3],r=.012,uvrot=False) for s in(-1,1)]
    bv2(m,'soil',w-.22,.03,d-.22,0,h-.07,0);g=rnd(9);[leaf(m,(g.uniform(-w/2+.15,w/2-.15),h-.05,g.uniform(-.12,.12)),g.uniform(0,6.28),1.2-.6*g.rand(),g.uniform(.10,.20),.035,(LF1,LF2,LF3)[i%3],1.0,'lance',4,.2,ns=2) for i in range(90)]
    for i in range(26):x,z,y=g.uniform(-w/2+.15,w/2-.15),g.uniform(-.13,.13),h+g.uniform(.10,.20);T(m,'leafm',[(x,h-.05,z),(x,(y+h)/2,z),(x,y,z)],.0024,3,LF1);S(m,'petal',.030,(x,y,z),(GO2,(.92,.46,.10),(.95,.74,.24))[i%3],sy=.62,n=8);S(m,'petal',.017,(x,y+.014,z),((.80,.30,.06),(.70,.24,.06),(.86,.50,.08))[i%3],sy=.6,n=6)
    return m
def svfen(w=1.8,h=1.55):   # boards on the slant in a frame
    m=M();P=.09;[bv2(m,'oak',P,h+.05,P,s*(w/2-P/2),0,0,(.76,.43,.25)) for s in(-1,1)];[bv2(m,'oak',P+.03,.03,P+.03,s*(w/2-P/2),h+.05,0,(.66,.37,.21)) for s in(-1,1)];[bv2(m,'oak',w-2*P,.07,.05,0,y,0,(.76,.43,.25),uvrot=False) for y in(.08,h-.09)];x0,x1,y0,y1=-w/2+P,w/2-P,.15,h-.09;k=.135;C6=[(.80,.46,.27),(.72,.40,.23),(.86,.52,.32)];i=0
    for c in np.arange(y0-x1,y1-x0,k*1.4142):   # the lines y = x + c, cut to the frame
        pts=[]
        for x,y in((x0,x0+c),(x1,x1+c)):
            if y0-1e-6<=y<=y1+1e-6:pts.append((x,y))
        for x,y in((y0-c,y0),(y1-c,y1)):
            if x0-1e-6<=x<=x1+1e-6:pts.append((x,y))
        pts=sorted(set((round(a,4),round(b,4)) for a,b in pts))
        if len(pts)<2 or np.hypot(pts[-1][0]-pts[0][0],pts[-1][1]-pts[0][1])<.12:continue
        i+=1;beam(m,'oak',(*pts[0],0),(*pts[-1],0),.018,k-.012,C6[i%3])
    return m
# ---------- doors
def svdor_(o,s,g,c,H):   # cedar boards on the slant round a tall slit of glass, a long pull
    bv2(o,'gloss',g,H,.034,c,0,0,(.70,.70,.70),r=.003);x0,x1=c-g/2+.05,c+g/2-.05;k=.13;sl=c+s*(g/2-.17) if g>.6 else None;C6=[(.96,.96,.96),(.86,.86,.86),(1.06,1.04,1.02)]
    for z in(1,-1):
        [bv2(o,'gloss',.05,H,.012,c+e*(g/2-.025),0,z*.020,(1,1,1)) for e in(-1,1)];[bv2(o,'gloss',g-.10,.05,.012,c,y,z*.020,(1,1,1),uvrot=False) for y in(0,H-.05)];i=0
        for q in np.arange(.05-(x1-x0),H-.05,k*1.4142):
            p=[];f=(lambda x:q+(x-x0)) if z>0 else (lambda x:q+(x1-x))
            for x in(x0,x1):
                if .05<=f(x)<=H-.05:p.append((x,f(x)))
            for y in(.05,H-.05):
                x=x0+(y-q) if z>0 else x1-(y-q)
                if x0<=x<=x1:p.append((x,y))
            p=sorted(set((round(a,4),round(b,4)) for a,b in p));i+=1
            if len(p)>1 and np.hypot(p[-1][0]-p[0][0],p[-1][1]-p[0][1])>.10:beam(o,'gloss',(*p[0],z*.020),(*p[-1],z*.020),.010,k-.008,C6[i%3])
        if sl:X=c+s*(-.16);[bv2(o,'gloss',.018,1.24,.018,X+e*.068,.62,z*.026,(.80,.80,.80)) for e in(-1,1)];[bv2(o,'gloss',.15,.018,.018,X,y,z*.026,(.80,.80,.80),uvrot=False) for y in(.61,1.85)];bv2(o,'clear',.12,1.22,.004,X,.63,z*.028,(.96,.70,.34))
        X=c+s*(g/2-.055);T(o,'brass',[(X,.84,z*.024),(X,.86,z*.062),(X,1.24,z*.062),(X,1.26,z*.024)],.009,8,BR7)
def svdgl_(o,s,g,c,H):   # amber bottle-bottom glass in a wide frame
    f=.085;[bv2(o,'gloss',f,H,.040,c+e*(g/2-f/2),0,0,(1,1,1)) for e in(-1,1)];[bv2(o,'gloss',g-2*f,h_,.038,c,y,0,(1,1,1),uvrot=False) for y,h_ in((0,.20),(H-.09,.09))];y0,y1=.20,H-.09;W=g-2*f;bv2(o,'clear',W,y1-y0,.006,c,y0,0,(1.0,.84,.58));nx=max(2,round(W/.15));ny=round((y1-y0)/(W/nx));e=W/nx;k=(y1-y0)/ny
    for z in(1,-1):
        [pbx(o,'gloss',.012,y1-y0,.010,(c-W/2+e*i,(y0+y1)/2,z*.007),(.72,.72,.72)) for i in range(1,nx)];[pbx(o,'gloss',W,.012,.010,(c,y0+k*j,z*.007),(.72,.72,.72)) for j in range(1,ny)];X=c+s*(g/2-.042);T(o,'brass',[(X,.92,z*.022),(X,.935,z*.056),(X,1.125,z*.056),(X,1.14,z*.022)],.009,8,BR7)
    R_=min(e,k)*.33;V=[];F=[];N=[]
    for i in range(nx):
        for j in range(ny):
            for z in(1,-1):b=len(V);x,y=c-W/2+e*(i+.5),y0+k*(j+.5);V+=[(x,y,z*.009)]+[(x+z*R_*np.cos(t),y+R_*np.sin(t),z*.005) for t in np.arange(10)*2*pi/10];N+=[(0,0,z)]+[(.5*z*np.cos(t),.5*np.sin(t),.85*z) for t in np.arange(10)*2*pi/10];F+=[(b,b+1+q,b+1+(q+1)%10) for q in range(10)]
    V=np.array(V);m_=np.array(F);o.add('brass',V,m_,V[:,:2],(.92,.50,.14),np.array(N,float))
KM42={};DN='Seventies'
add12(DN,'Seating',[('sv_sof','Low corduroy sofa','couch channel modular conversation pit 1970s seventies',svsof,FT2),('sv_sec','Low corduroy corner sofa','couch sectional chaise modular 1970s seventies',lambda:svsof(4,1),FT2),('sv_lov','Low corduroy loveseat','couch small modular 1970s seventies',lambda:svsof(2),FT2),('sv_lou','Roll cushion lounge chair','armchair chrome bolster 1970s seventies',svlou,FT2),('sv_chr','Swivel tub dining chair','barrel chrome star foot 1970s seventies',svchr,FT2),('sv_stl','Chrome swivel stool','counter bar padded 1970s seventies',svstl,FT2),('sv_otm','Fringed velvet ottoman','footstool pouf round tassel 1970s seventies',svotm,FT2),('sv_bag','Patchwork bean bag','floor seat lounge kids 1970s seventies',svbag),('sv_fls','Floor pillow with a flower','cushion lounge daisy 1970s seventies',svfls,FT2)])
add12(DN,'Seating',[('sv_hng','Hanging chair of knotted cord','macrame swing hoop ceiling 1970s seventies',svhng,FT2)],'c')
add12(DN,'Tables',[('sv_tab','Round table on a fluted drum','dining pedestal wood 1970s seventies',svtab,WT2),('sv_cof','Glass top on cedar blocks','coffee table 1970s seventies',svcof,WT2),('sv_cub','Cube side table with magazines','end lamp rack 1970s seventies',svcub,WT2),('sv_dsk','Desk on chrome hoops','writing study drawers 1970s seventies',svdsk,WT2)])
add12(DN,'Storage',[('sv_wal','Wall unit with sculpted doors','bookcase shelves cabinet drawers 1970s seventies',svwal,WT2),('sv_drs','Low dresser with sculpted fronts','chest of drawers bedroom 1970s seventies',svdrs,WT2),('sv_war','Wardrobe with slatted folding doors','closet armoire louver 1970s seventies',svwar,WT2),('sv_nst','Sculpted nightstand','bedside table drawer 1970s seventies',svnst,WT2),('sv_crt','Crate of record albums','music vinyl box 1970s seventies',svcrt),('sv_div','Spindle room divider','screen turned wood partition 1970s seventies',svdiv,WT2)])
add12(DN,'Beds',[('sv_wbd','Water bed with a mirrored shelf','queen headboard bookcase velvet 1970s seventies',svwbd,FT2),('sv_rnd','Round velvet bed','circle king 1970s seventies',svrnd,FT2),('sv_cap',"Captain's bed with six drawers",'single twin storage kids bookcase 1970s seventies',svcap,FT2)])
add12(DN,'Lamps',[('sv_msh','Glowing mushroom lamp','table bedside amber glass 1970s seventies',svmsh,PT2),('sv_lav','Lamp of floating wax','bubble blob liquid motion night light 1970s seventies',svlav),('sv_pol','Pole lamp with three cones','floor tension spring ceiling reading 1970s seventies',svpol),('sv_opt','Fountain of light threads','fiber optic table lamp 1970s seventies',svopt)])
add12(DN,'Lamps',[('sv_swg','Amber glass swag lamp','pendant chain hanging ceiling 1970s seventies',svswg),('sv_glb','Five glass globes','chandelier chrome ceiling spray 1970s seventies',svglb),('sv_spt','Three spotlights on a cedar beam','track cans ceiling 1970s seventies',svspt),('sv_cei','Amber glass-block ceiling light','flush round hall 1970s seventies',svcei),('sv_bal','Mirror ball','disco party dance ceiling sparkle 1970s seventies',svbal)],'c')
add12(DN,'Lamps',[('sv_scn','Cylinder wall light','sconce up down 1970s seventies',svscn,PT2)],'w')
add12(DN,'Heating and cooling',[('sv_fir','Cone fireplace on a round hearth','wood burning fire stove enamel pipe chimney 1970s seventies',svfir,PT2)])
add12(DN,'Kitchen',[('sv_bas','Base cabinet with sculpted fronts','cupboard counter 1970s seventies',svbas,WT2),('sv_bs2','Three sculpted drawers','base cabinet counter 1970s seventies',lambda:svbas('d3'),WT2),('sv_snk','Double sink in gold enamel','cabinet faucet counter 1970s seventies',svsnk,WT2),('sv_rng','Enamel range with coil burners','stove oven cooker avocado harvest gold 1970s seventies',svrng,PT2),('sv_frg','Two-door enamel refrigerator','fridge freezer avocado harvest gold 1970s seventies',svfrg,PT2),('sv_per','Chrome coffee percolator','pot urn 1970s seventies',svper),('sv_can','Mushroom canisters','flour sugar coffee tea jars ceramic 1970s seventies',svcan)])
add12(DN,'Kitchen',[('sv_upr',"Wall cupboard with bull's-eye glass",'upper cabinet bottle 1970s seventies',svupr,WT2),('sv_hud','Enamel range hood','vent fan kitchen 1970s seventies',svhud,PT2)],'w')
add12(DN,'Bathroom',[('sv_tub','Deep tub in a cedar box','bath soak step 1970s seventies',svtub,PT2),('sv_van','Long vanity with a shell basin','sink cabinet gold fleck 1970s seventies',svvan,WT2),('sv_toi','Low colored toilet','water closet avocado gold 1970s seventies',svtoi,PT2)])
add12(DN,'Bathroom',[('sv_mir','Mirror with a row of bulbs','vanity light makeup 1970s seventies',svmir)],'w')
add12(DN,'Wall art',[('sv_owl','Macramé owl','macrame knotted cord bird hanging 1970s seventies',svowl),('sv_mac','Macramé wall hanging','macrame knotted cord fringe beads 1970s seventies',svmac),('sv_clk','Sunburst wall clock','starburst rays wood brass 1970s seventies',svclk),('sv_stg','String-art sailboat','thread nails picture velvet 1970s seventies',svstg),('sv_stp','Bending stripes in wood','supergraphic rainbow painted 1970s seventies',svstp),('sv_btf','Three brass butterflies','metal wall sculpture 1970s seventies',svbtf)],'w')
add12(DN,'Little things',[('sv_ter','Glass globe garden','terrarium plants moss mushroom 1970s seventies',svter),('sv_grp','Glass grapes on driftwood','fruit centerpiece 1970s seventies',svgrp),('sv_cnd','Bottle under candle drips','wax wicker flask 1970s seventies',svcnd),('sv_tel','Dial telephone','desk phone rotary cord 1970s seventies',svtel,PT2),('sv_rok','Rock with eyes in a box','stone toy straw gift 1970s seventies',svrok),('sv_skt','Lace-up roller skates','wheels rink kids sports 1970s seventies',svskt,PT2)])
add12(DN,'Hangings' if 0 else 'Curtains' if 0 else 'Little things',[('sv_bed','Curtain of wooden beads','doorway strings beaded 1970s seventies',svbed)])
add12(DN,'Dishes',[('sv_dsh','Brown-rimmed plates and mugs','stoneware flower dishes 1970s seventies',svdsh)])
add12(DN,'Food',[('sv_fnd','Fondue pot with forks and bread','melted cheese party 1970s seventies',svfnd,PT2)])
add12(DN,'Music',[('sv_str','Long stereo cabinet','record player radio console speakers 1970s seventies',svstr,WT2),('sv_org','Home organ with a bench','keyboard piano 1970s seventies',svorg,WT2),('sv_spk','Loudspeaker with a wooden lattice','stereo sound 1970s seventies',svspk,WT2),('sv_tap','Cartridge tape player','music eight track stereo 1970s seventies',svtap)])
add12(DN,'Electronics',[('sv_tv','Television in a wooden cabinet','tv console antenna screen 1970s seventies',svtv,WT2),('sv_pad','Two-knob paddle game','video game console tv 1970s seventies',svpad)])
add12(DN,'Plants',[('sv_frn','Fern in a macramé hanger','macrame hanging plant pot ceiling 1970s seventies',svfrn)],'c')
add12(DN,'Garden',[('sv_htb','Cedar hot tub with steps','spa soak wood round deck yard 1970s seventies',svhtb),('sv_bik',"Child's bicycle with a long seat",'bike kids tall bars yard 1970s seventies',svbik,PT2),('sv_lwn','Folding chair of woven web','lawn aluminum patio 1970s seventies',svlwn,FT2),('sv_pln','Timber planter of marigolds','flowers railroad tie yard 1970s seventies',svpln)])
add12(DN,'Fences',[('sv_fen','Slanted cedar fence','boards yard privacy 1970s seventies',svfen,WT2)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drced'+x_+('_o' if o_ else ''),'Slanted cedar door with a slit of glass' if not(j_ or o_) else '','seventies doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),svdor_),PT2));KIT2.append(('dramb'+x_+('_o' if o_ else ''),'Amber bottle-glass door' if not(j_ or o_) else '','seventies garden doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),svdgl_),PT2))
_h=[('linen','sof sec lov lou chr'),('velvet','otm fls hng wbd rnd'),('leather','stl skt'),('cotton',''),('oak','tab cof cub dsk wal drs war nst div bas bs2 snk upr van str org spk tv fen'),('gloss','msh scn tel bik'),('enamel','fir rng frg hud tub toi fnd'),('canvas','lwn')]
for _m,_l in _h:KM42.update({'sv_'+i:_m for i in _l.split()})
KM42['sv_cap']='linen';KM42.update({d_+x_+o_:'gloss' for d_ in('drced','dramb') for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(sv_msh=(0,.8),sv_lav=(0,.5),sv_pol=(0,1.2),sv_opt=(0,.4),sv_swg=(0,1.4),sv_glb=(0,1.8),sv_spt=(0,1.4),sv_cei=(0,1.5),sv_scn=(0,.7),sv_mir=(0,.7),sv_fir=(0,1.0))
