"""Made for the Tudor cottage of 1927 (runs in kit2's namespace, after kit39): oak with folded-linen panels, twisted and melon-shaped legs, five-petal roses, wrought iron, pewter, leather and tapestry. All our own drawing; no arms, no weapons, no writing."""
OKU=(.40,.245,.135);OD0=(.27,.16,.09);OL0=(.55,.36,.21);IRU=(.075,.07,.068);PW0=(.62,.62,.60);CR0=(.90,.85,.73);GNU=(.17,.29,.20);RSU=(.55,.13,.13);GD0=(.72,.52,.24);STU=(.72,.67,.57);BL0=(.17,.27,.47)
WC0=['#ffffff','#7a5540','#3c2b22','#cfa57c','#6f7f6a'];TX0=['#7a2b2b','#2f4a37','#a9803f','#33476a','#6b4a3a','#d8c8a4','#5a3550'];LE0=['#6e3b22','#2f2a27','#7d2f2a','#33473a','#a5733f','#3d2a22'];EN0=['#efe6cf','#a9c2ab','#9fb9c9','#d9b36a','#8f3b34','#3d4a46']
bxu=bx4
from basin import bowl,cut,ring_
def fo0(m,w,h,x,y,z,C=OKU,n=None,d=.011,mat='walnut'):   # carved folds, like a hanging cloth; y is the foot
    n=n or max(2,round(w/.075));k=n*6;X=np.linspace(-w/2,w/2,k+1);t=np.linspace(0,n*2*pi,k+1);Z=d*(.5+.5*np.cos(t))**1.4*(.55+.45*np.cos(X/w*pi));e=.35*Z;V=np.r_[np.c_[x+X,y+.4*e+.004,z+Z],np.c_[x+X,y+h-.4*e-.004,z+Z]];j=np.arange(k);F=np.r_[np.c_[j,j+1,j+k+2],np.c_[j,j+k+2,j+k+1]];g=np.gradient(Z,X);N=np.c_[-g,0*g,1+0*g];N/=np.linalg.norm(N,axis=1,keepdims=True);m.add(mat,V,F,V[:,[1,0]],C,np.r_[N,N])
def tw0(m,x,z,y0,y1,r=.022,C=OKU,s=1,mat='walnut',tn=None):   # a post twisted like a stick of barley sugar
    h=y1-y0;nt=9;tn=tn or max(1.5,h/(r*5.2));ny=max(8,round(tn*7));P=[];N=[];k=s*2*pi*tn/h;e=.30*r;R=.74*r
    for i in range(ny+1):
        y=h*i/ny;q=k*y;f=min(1,i/2,(ny-i)/2);cx,cz=e*f*np.cos(q),e*f*np.sin(q)
        for j in range(nt+1):a=j*2*pi/nt;c_,s_=np.cos(a),np.sin(a);P.append((x+cx+R*c_,y0+y,z+cz+R*s_));n=np.array([c_,e*k*(c_*np.sin(q)-s_*np.cos(q)),s_]);N.append(n/np.linalg.norm(n))
    i,j=np.meshgrid(np.arange(ny),np.arange(nt),indexing='ij');a=(i*(nt+1)+j).ravel();F=np.r_[np.c_[a,a+nt+1,a+nt+2],np.c_[a,a+nt+2,a+1]];P=np.array(P);m.add(mat,P,F,np.c_[P[:,1],np.arctan2(P[:,2]-z,P[:,0]-x)*r],C,np.array(N))
def tl0(m,x,z,h,w=.05,C=OKU,s=1,y=0,b=.09):   # a square leg with a twisted middle and a bun foot
    L(m,'walnut',[(0,0),(w*.42,0),(w*.62,.018),(w*.55,.040),(w*.35,.046),(0,.046)],(x,y,z),C,n=12);bxu(m,'walnut',w,b,w,x,y+.046,z,C);bxu(m,'walnut',w,b*1.1,w,x,y+h-b*1.1,z,C);y0,y1=y+.046+b,y+h-b*1.1;[L(m,'walnut',[(0,0),(w*.46,0),(w*.46,.012),(0,.012)],(x,q,z),C,n=12) for q in(y0,y1-.012)];tw0(m,x,z,y0+.012,y1-.012,w*.45,C,s)
def ml0(m,x,z,h,R=.075,C=OKU,y=0):   # the great melon leg
    w=R*1.25;bxu(m,'walnut',w,.09,w,x,y,z,C);bxu(m,'walnut',w,.08,w,x,y+h-.08,z,C);L(m,'walnut',[(0,.09),(R*.55,.09),(R*.42,.12),(R*.50,.14),(R*.95,.14+(h-.30)*.32),(R,.14+(h-.30)*.52),(R*.86,.14+(h-.30)*.74),(R*.42,h-.17),(R*.40,h-.13),(R*.66,h-.10),(R*.62,h-.08),(0,h-.08)],(x,y,z),C,n=20)
    for i in range(10):a=i*pi/5;q=.14+(h-.30)*.52;T(m,'walnut',[(x+R*f*np.cos(a),y+.14+(h-.30)*t,z+R*f*np.sin(a)) for t,f in((.12,.62),(.32,.965),(.52,1.01),(.74,.875),(.92,.60))],.0055,5,OD0)
def ro0(m,x,y,z,r,A=OKU,B=OD0,mat='walnut',ax='z'):   # a flower of five petals, twice over
    d=(lambda k:(x,y,z+k)) if ax=='z' else (lambda k:(x,y+k,z));p=lambda R,o:[(R*(.74+.26*abs(np.cos(2.5*(t-o))))*np.cos(t),R*(.74+.26*abs(np.cos(2.5*(t-o))))*np.sin(t)) for t in np.arange(30)*pi/15];fan8(m,mat,d(.0012),p(r,pi/2),A,ax);fan8(m,mat,d(.0032),p(r*.60,pi/2+pi/5),B,ax);fan8(m,mat,d(.0050),p(r*.24,0),GD0 if mat!='walnut' else OL0,ax)
def pn0(m,w,h,x,y,z,C=OKU,k=0,fold=True,fr=.045,mat='walnut'):   # a door or drawer: frame round a folded or plain panel; k: iron handle at that side
    pbx(m,mat,w-.004,h-.004,.012,(x,y+h/2,z-.004),tuple(c*.72 for c in C));[pbx(m,mat,fr,h-.004,.016,(x+s*(w/2-fr/2-.002),y+h/2,z+.006),C) for s in(-1,1)];[pbx(m,mat,w-2*fr,fr,.0158,(x,q,z+.006),C) for q in(y+fr/2+.002,y+h-fr/2-.002)]
    if fold and h>.16:fo0(m,w-2*fr-.012,h-2*fr-.012,x,y+fr+.006,z+.002,C)
    elif not fold:pbx(m,mat,w-2*fr-.035,max(.01,h-2*fr-.035),.010,(x,y+h/2,z+.006),C)
    if k:X=x+k*(w/2-fr/2);pbx(m,'black',.020,.075,.003,(X,y+h*.52,z+.0155),IRU);ring(m,'black',.016,.0030,(X,y+h*.52-.020,z+.024),IRU,n=16,q=5,rx=pi/2)
    elif k is not None and not k and h<=w:S(m,'black',.011,(x,y+h/2,z+.026),IRU,n=8);cy(m,'black',.017,.003,(x,y+h/2,z+.013),IRU,rx=pi/2,n=12)
def hg0(m,x,y,z,l,s=1):   # a strap hinge that ends in a point
    upr(m,'black',[(0,-.014),(l*.80,-.007),(l*.86,-.020),(l,0),(l*.86,.020),(l*.80,.007),(0,.014)] if s>0 else [(-a,b) for a,b in [(0,.014),(l*.80,.007),(l*.86,.020),(l,0),(l*.86,-.020),(l*.80,-.007),(0,-.014)]],0,.005,IRU,.001,c=(x,y,z));[S(m,'black',.0055,(x+s*l*q,y,z+.005),IRU,n=6) for q in(.12,.45,.72)]
def nl0(m,p,r=.0055,mat='brass',C=GD0):[S(m,mat,r,q,C,n=6) for q in p]
def ld0(m,w,h,x,y,z,nx=3,ny=5,glass='clear',C=(.10,.10,.10)):   # small panes set in lead: slanting lines; y is the foot
    pbx(m,glass,w,h,.004,(x,y+h/2,z),(1,1,1));p,q=w/nx/2,h/ny/2
    for e in(1,-1):
        for k in range(-ny,nx+ny+1):
            P=[]
            for X in(0,w):
                Y=(2*k*1.0-X/p)*q*-e+(0 if e>0 else 0) if 0 else e*(X/p-2*k)*q
                if -1e-6<=Y<=h+1e-6:P.append((X,Y))
            for Y in(0,h):
                X=(2*k+e*Y/q)*p
                if 1e-6<X<w-1e-6:P.append((X,Y))
            if len(P)>=2:
                a,b=np.array(P[0]),np.array(P[1]);d=b-a;l=np.hypot(*d)
                if l>.01:o=M();pbx(o,'black',l,.0045,.009,(0,0,0),C);c=(a+b)/2;m.merge(o,(x-w/2+c[0],y+c[1],z),rz=np.arctan2(d[1],d[0]))
def rail0(m,w,d,h,C=OKU,x=0,z=0,s=.045,t=.05):   # stretchers low between four legs
    [bxu(m,'walnut',w-s,s*.8,s*.7,x,h,z+q*d/2,C) for q in(-1,1)];[bxu(m,'walnut',s*.7,s*.8,d-s,x+q*w/2,h,z,C) for q in(-1,1)]
def top0(m,w,d,y,t=.034,C=OKU,x=0,z=0,n=0):bxu(m,'walnut',w,t,d,x,y,z,C,r=.008);n and [pbx(m,'walnut',w-.01,.0006,.003,(x,y+t+.0002,z-d/2+d*i/n),OD0) for i in range(1,n)]
# ---------- seats
def tusof(n=3,TS=False):   # a sofa with high straight sides, tied at the corners with cord
    w=.70*n+.18;d=.88;m=M();bxu(m,'walnut',w-.04,.05,d-.05,0,.06,0,OKU);[L(m,'walnut',[(0,0),(.028,0),(.042,.018),(.036,.05),(.02,.06),(0,.06)],(a*(w/2-.07),0,b*(d/2-.07)),OKU,n=12) for a in(-1,1) for b in(-1,1)];cush(m,w-.12,.22,d-.10,(0,.22,.03),'velvet',puff=.01)
    BW(m,'velvet',w,.86,.13,(0,.54,-d/2+.075),r=.03,seg=.12);[BW(m,'velvet',.10,.78,d-.10,(s*(w/2-.05),.50,.03),r=.03,seg=.12) for s in(-1,1)]
    for i in range(n):x=-w/2+.09+.70*(i+.5);cush(m,.685,.17,d-.20,(x,.42,.055),'velvet',puff=.035);cush(m,.66,.40,.18,(x,.70,-d/2+.215),'velvet',puff=.06,rx=-.14)
    for s in(-1,1):
        x=s*(w/2-.045);S(m,'walnut',.036,(x,1.005,-d/2+.075),OKU,n=12);S(m,'walnut',.032,(x,.925,d/2-.10),OKU,n=12);T(m,'cord',[(x,.985,-d/2+.10),(x+s*.03,.90,-d/2+.20),(x+s*.03,.88,-d/2+.05),(x,.96,-d/2+.13)],.012,7,GD0,k=5);[T(m,'cord',[(x+s*.045,.90,-d/2+.15+.03*q),(x+s*.055,.78,-d/2+.15+.03*q)],.008,6,GD0) for q in(0,1)];[L(m,'cord',[(0,0),(.022,0),(.012,.09),(.018,.105),(0,.12)],(x+s*.055,.68,-d/2+.15+.03*q),GD0,n=10) for q in(0,1)]
        cush(m,.42,.40,.14,(s*(w/2-.30),.66,.05),'linen',C=(.86,.80,.62) if s>0 else (.40,.50,.38),puff=.055,rx=-.16,ry=-s*.7)
    [T(m,'cord',[(-w/2+.06,y,z),(0,y,z),(w/2-.06,y,z)],.007,6,GD0) for y,z in((.115,d/2-.02),)];return m
def tuwng():   # leather wing chair with brass nails
    m=M();w,d=.78,.80;[limb(m,'walnut',[(a*.30,.24,.28),(a*.34,.12,.33),(a*.33,.02,.36)],[.055,.045,.030],None,OKU,up=(1,0,0),k=5) if 0 else tl0(m,a*.31,.31,.24,.050,s=a,b=.03) for a in(-1,1)];[T(m,'walnut',[(a*.27,.24,-.28),(a*.28,0,-.36)],.022,8,OKU) for a in(-1,1)]
    cush(m,w-.12,.16,d-.10,(0,.30,.01),'leather',puff=.01);cush(m,w-.20,.15,d-.18,(0,.43,.06),'leather',puff=.04);BW(m,'leather',w-.14,.82,.13,(0,.78,-d/2+.13),r=.05,seg=.10,rx=-.12)
    for s in(-1,1):
        cush(m,.12,.32,d-.22,(s*(w/2-.07),.46,.02),'leather',puff=.012);T(m,'leather',[(s*(w/2-.065),.635,-d/2+.10),(s*(w/2-.060),.635,.15),(s*(w/2-.055),.62,.29)],.066,12)
        Q=[(-.34,.60),(-.02,.62),(-.03,.82),(-.10,1.02),(-.22,1.17),(-.42,1.19)];o=M();upr(o,'leather',[(-z,y) for z,y in Q][::-1],-.035,.07,(1,1,1),.022);m.merge(o,(s*(w/2-.075),0,0),ry=pi/2)
        nl0(m,[(s*(w/2-.008) if 0 else s*(w/2-.055)+.045*np.cos(t),.62+.045*np.sin(t),.330) for t in np.linspace(0,2*pi,13)[:-1]]);nl0(m,[(s*(w/2-.058),.235,z) for z in np.linspace(-.28,.30,18)])
    nl0(m,[(x,.232,d/2-.045) for x in np.linspace(-w/2+.09,w/2-.09,20)]);[S(m,'leather',.012,(x,y,-d/2+.21-(y-.7)*.13),(.8,.8,.8),n=8) for x,y in((-.16,.72),(0,.72),(.16,.72),(-.08,.86),(.08,.86),(-.16,1.0),(0,1.0),(.16,1.0))];return m
def tuarm():   # oak armchair, a carved and paneled back
    m=M();w,d=.62,.54;[tl0(m,a*(w/2-.03),d/2-.03,.42,.052,s=a) for a in(-1,1)];[bxu(m,'walnut',.05,1.16,.05,a*(w/2-.03),0,-d/2+.03,OKU) for a in(-1,1)];rail0(m,w-.06,d-.06,.09);bxu(m,'walnut',w+.01,.030,d+.01,0,.42,0,OKU);bxu(m,'walnut',w-.05,.05,d-.05,0,.37,0,OKU);cush(m,w-.10,.07,d-.10,(0,.485,.01),'leather',puff=.02)
    z=-d/2+.03;bxu(m,'walnut',w-.10,.62,.018,0,.47,z,tuple(c*.8 for c in OKU));[bxu(m,'walnut',w-.10,h,.034,0,y,z,OKU) for y,h in((.46,.06),(.72,.05),(1.06,.08))];[fo0(m,(w-.14)/2-.01,.20,s*(w-.10)/4,.52,z+.009) for s in(-1,1)];o=[(.17*np.cos(t),.17*np.sin(t)*.80) for t in np.linspace(0,2*pi,33)[:-1]];T(m,'walnut',[(a,.915+b,z+.012) for a,b in o+o[:1]],.010,6,OL0);ro0(m,0,.915,z+.010,.10,OL0,OKU);[ro0(m,s*.20,y,z+.0095,.030,OL0,OKU) for s in(-1,1) for y in(.81,1.02)]
    upr(m,'walnut',[(-w/2,1.14),(w/2,1.14),(w/2,1.19),(w*.32,1.20),(w*.18,1.28),(0,1.31),(-w*.18,1.28),(-w*.32,1.20),(-w/2,1.19)],z-.020,.040,OKU,.006);ro0(m,0,1.215,z+.021,.045,OL0,OD0)
    for s in(-1,1):T(m,'walnut',[(s*(w/2-.03),.70,z+.02),(s*(w/2-.02),.70,.0),(s*(w/2-.02),.67,d/2-.02),(s*(w/2-.02),.645,d/2+.03)],.024,10,OKU,k=5);tw0(m,s*(w/2-.03),d/2-.05,.45,.665,.018,OKU,s)
    return m
def tucha():   # dining chair: twisted posts, leather held by nails
    m=M();w,d=.47,.44;[tl0(m,a*(w/2-.025),d/2-.025,.44,.042,s=a,b=.07) for a in(-1,1)];[bxu(m,'walnut',.040,.46,.040,a*(w/2-.022),0,-d/2+.022,OKU) for a in(-1,1)];rail0(m,w-.05,d-.05,.10,s=.036);bxu(m,'walnut',w-.01,.05,d-.01,0,.41,0,OKU);cush(m,w-.02,.06,d-.02,(0,.480,0),'leather',puff=.016)
    o=M();[tw0(o,a*(w/2-.022),0,0,.52,.018,OKU,a) for a in(-1,1)];[S(o,'walnut',.024,(a*(w/2-.022),.555,0),OKU,n=10) for a in(-1,1)];BW(o,'leather',w-.075,.30,.035,(0,.34,0),r=.014,seg=.12);[bxu(o,'walnut',w-.06,.035,.024,0,y,0,OKU) for y in(.14,.495)];upr(o,'walnut',[(-w*.33,.53),(w*.33,.53),(w*.20,.56),(0,.605),(-w*.20,.56)],-.010,.020,OKU,.004);nl0(o,[(x,y,.020) for x in np.linspace(-w/2+.055,w/2-.055,9) for y in(.205,.475)]);nl0(o,[(s*(w/2-.055),y,.020) for s in(-1,1) for y in np.linspace(.24,.44,6)]);m.merge(o,(0,.44,-d/2+.022),rx=-.10);nl0(m,[(x,.455,d/2-.004) for x in np.linspace(-w/2+.03,w/2-.03,13)]);return m
def tustl():   # high-backed settle with a chest under the seat
    m=M();w,d=1.40,.56;bxu(m,'walnut',w-.05,.36,d-.05,0,.05,0,tuple(c*.85 for c in OKU));[pn0(m,(w-.06)/3,.34,(i-1)*(w-.06)/3,.06,d/2-.018,k=None) for i in range(3)];top0(m,w,d,.41,.028);bxu(m,'walnut',w-.02,.06,d-.03,0,0,0,OKU);z=-d/2+.03
    bxu(m,'walnut',w-.06,1.02,.022,0,.43,z-.008,tuple(c*.8 for c in OKU));[pn0(m,(w-.10)/4,.56,(i-1.5)*(w-.10)/4,.50,z+.012,k=None) for i in range(4)];[pn0(m,(w-.10)/4,.26,(i-1.5)*(w-.10)/4,1.08,z+.012,k=None,fold=False) for i in range(4)];[ro0(m,(i-1.5)*(w-.10)/4,1.21,z+.0245,.065,OL0,OD0) for i in range(4)];bxu(m,'walnut',w+.02,.05,.09,0,1.42,z+.01,OKU)
    for s in(-1,1):upr(m,'walnut',[(-d/2,0),(-d/2,1.44)][::-1]+[(d/2,0),(d/2,.62),(d/2-.03,.68),(d/2-.12,.66),(-.02,.72),(-.12,1.0),(-.16,1.34),(-d/2+.09,1.44)] if 0 else [(-d/2,.0),(d/2,.0),(d/2,.60),(d/2-.04,.67),(.12,.66),(.0,.74),(-.10,1.0),(-.13,1.32),(-d/2+.10,1.43),(-d/2,1.43)],-.019,.038,OKU,.006,c=(0,0,0)) if 0 else (lambda o:(upr(o,'walnut',[(d/2,1.43),(d/2-.10,1.43),(.13,1.32),(.10,1.0),(0,.74),(-.12,.66),(-d/2+.04,.67),(-d/2,.60),(-d/2,0),(d/2,0)][::-1],-.019,.038,OKU,.006),m.merge(o,(s*(w/2-.0),0,0),ry=pi/2)))(M())
    cush(m,w-.10,.08,d-.08,(0,.478,.02),'velvet',puff=.02);[cush(m,.40,.38,.14,(s*(w/2-.27),.70,-.06),'linen',C=(.84,.78,.60) if s<0 else (.62,.30,.26),puff=.05,rx=-.18) for s in(-1,1)];return m
def tustu(k=0):   # joint stool; a longer one for the table
    m=M();w,d,h=(.46,.30,.46) if not k else (1.60,.32,.46);top0(m,w,d,h-.030,.030);bxu(m,'walnut',w-.08,.065,d-.07,0,h-.095,0,OKU)
    for a in(-1,1):
        for b in(-1,1):o=M();bxu(o,'walnut',.046,.10,.046,0,0,0,OKU);L(o,'walnut',[(0,.10),(.022,.10),(.014,.125),(.024,.18),(.018,.25),(.014,.30),(.022,.315),(0,.315)],(0,0,0),OKU,n=12);bxu(o,'walnut',.046,h-.345,.046,0,.315,0,OKU);m.merge(o,(a*(w/2-.055),0,b*(d/2-.045)),rx=0)
    rail0(m,w-.11,d-.09,.045,s=.042);[ro0(m,x,h-.063,d/2-.0345,.022,OL0,OD0) for x in np.linspace(-w/2+.14,w/2-.14,3 if not k else 9)];return m
def tufst():   # tufted leather footstool, big enough to sit on
    m=M();w,d=1.02,.62;[ml0(m,a*(w/2-.08),b*(d/2-.08),.24,.050) for a in(-1,1) for b in(-1,1)] if 0 else [L(m,'walnut',[(0,0),(.030,0),(.046,.03),(.040,.07),(.022,.085),(.034,.11),(.034,.13),(0,.13)],(a*(w/2-.08),0,b*(d/2-.08)),OKU,n=14) for a in(-1,1) for b in(-1,1)];tuf6(m,w,d,(0,.31,0),rx=-pi/2,nx=7,ny=4,d=.12,mat='leather') if 0 else cush(m,w,.20,d,(0,.31,0),'leather',puff=.05);bxu(m,'walnut',w-.03,.09,d-.03,0,.13,0,OKU)
    nl0(m,[(x,.222,b*(d/2-.012)) for x in np.linspace(-w/2+.05,w/2-.05,30) for b in(-1,1)]);nl0(m,[(a*(w/2-.012),.222,z) for z in np.linspace(-d/2+.05,d/2-.05,17) for a in(-1,1)]);nl0(m,[(x,.4175 if 0 else .447,z) for x in np.linspace(-.38,.38,5) for z in(-.16,0,.16)],.010,'leather',(.75,.75,.75)) if 0 else None;return m
# ---------- tables
def turef():   # refectory table on four melon legs
    m=M();w,d,h=2.30,.92,.77;top0(m,w,d,h-.045,.045,n=4);bxu(m,'walnut',w-.22,.10,d-.20,0,h-.145,0,OKU);[ml0(m,a*(w/2-.19),b*(d/2-.17),h-.145,.082) for a in(-1,1) for b in(-1,1)];[bxu(m,'walnut',w-.50,.055,.075,0,.03,b*(d/2-.17),OKU) for b in(-1,1)];[bxu(m,'walnut',.075,.055,d-.46,a*(w/2-.19),.03,0,OKU) for a in(-1,1)];n=11
    for b in(-1,1):o=M();[ro0(o,-w/2+.24+(w-.48)*i/(n-1),h-.095,0,.032,OL0,OD0) if i%2==0 else pbx(o,'walnut',.085,.030,.006,(-w/2+.24+(w-.48)*i/(n-1),h-.095,.001),OD0) for i in range(n)];m.merge(o,(0,0,b*(d/2-.0985)),ry=0 if b>0 else pi)
    return m
def tugat():   # oval table with leaves held up by gates, twisted legs
    m=M();h=.74;Q=[(.62*np.cos(t),.46*np.sin(t)) for t in np.linspace(0,2*pi,41)[:-1]];slab(m,'walnut',Q,h-.024,.024,OKU,.006);[pbx(m,'walnut',.003,.0006,.88,(x,h+.0002,0),OD0) for x in(-.20,.20)];[tl0(m,a*.16,b*.28,h-.024,.042,s=a*b,b=.10) for a in(-1,1) for b in(-1,1)];bxu(m,'walnut',.30,.09,.52,0,h-.114,0,OKU);rail0(m,.32,.56,.06,s=.040)
    [(tl0(m,a*.46,.08*a,h-.026,.036,s=a,b=.10),bxu(m,'walnut',.28,.030,.026,a*.31,.075,.08*a,OKU),bxu(m,'walnut',.28,.030,.026,a*.31,h-.12,.08*a,OKU)) for a in(-1,1)];return m
def tucof():   # low table, a slab on twisted legs with a shelf
    m=M();w,d,h=1.15,.62,.45;top0(m,w,d,h-.036,.036,n=3);bxu(m,'walnut',w-.12,.075,d-.12,0,h-.111,0,OKU);[tl0(m,a*(w/2-.09),b*(d/2-.09),h-.036,.056,s=a*b,b=.07) for a in(-1,1) for b in(-1,1)];rail0(m,w-.18,d-.18,.065,s=.046);[pbx(m,'walnut',w-.24,.012,.05,(0,.088,z),OKU) for z in np.linspace(-d/2+.15,d/2-.15,6)];return m
def tusid():   # eight-sided lamp table
    m=M();h=.64;R=.27;Q=[(R*np.cos(t),R*np.sin(t)) for t in np.arange(8)*pi/4+pi/8];slab(m,'walnut',Q,h-.028,.028,OKU,.007);slab(m,'walnut',[(x*.84,y*.84) for x,y in Q],h-.085,.058,OKU,.003);tw0(m,0,0,.14,h-.085,.050,OKU,1,tn=2.4);L(m,'walnut',[(0,.09),(.07,.09),(.06,.12),(.045,.14),(0,.14)],(0,0,0),OKU,n=18);[bxu(m,'walnut',.40,.05,.06,0,.045,0,OKU,ry=q) for q in(0,)];bxu(m,'walnut',.44,.05,.065,0,.045,0,OKU);bxu(m,'walnut',.065,.05,.44,0,.0452,0,OKU);[S(m,'walnut',.030,(x,.026,z),OKU,sy=.85,n=10) for x,z in((-.20,0),(.20,0),(0,-.20),(0,.20))];ro0(m,0,h+.0004,0,.09,OL0,OD0,ax='y');return m
def tudsk():   # writing desk with a slanting front let down on two arms
    m=M();w,d,h=.92,.46,1.06;[tl0(m,a*(w/2-.04),d/2-.05,.62,.050,s=a,b=.09) for a in(-1,1)];[tl0(m,a*(w/2-.04),-d/2+.04,.62,.050,s=-a,b=.09) for a in(-1,1)];rail0(m,w-.08,d-.09,.07);bxu(m,'walnut',w,.16,d,0,.60,0,OKU);[pn0(m,w/2-.05,.12,s*(w/4-.012),.62,d/2+.004,fold=False,fr=.018) for s in(-1,1)]
    for s in(-1,1):o=M();upr(o,'walnut',[(-d/2,0),(d/2,0),(d/2,.32),(-.0,.32),(-d/2,.04)],-.010,.020,OKU,.003);m.merge(o,(s*(w/2-.010),.76,0),ry=pi/2)
    bxu(m,'walnut',w,.022,.24,0,1.08,-d/2+.12,OKU);bxu(m,'walnut',w-.04,.32,.016,0,.76,-d/2+.012,OD0);[bxu(m,'walnut',.014,.20,.19,x,.76,-d/2+.115,OKU) for x in(-.28,-.10,.10,.28)];bxu(m,'walnut',w-.05,.014,.19,0,.955,-d/2+.115,OKU);[pbx(m,'walnut',.15,.012,.18,(x,.86,-d/2+.112),OKU) for x in(-.37,-.19,.19,.37)];pn0(m,.19,.185,0,.765,-d/2+.21,fold=False,fr=.022)
    bxu(m,'walnut',w-.06,.020,.36,0,.752,d/2+.13,OKU);pbx(m,'leather',w-.16,.002,.28,(0,.773,d/2+.13),(.30,.38,.28));[pbx(m,'walnut',.022,.05,.24,(s*(w/2-.09),.725,d/2+.12),OKU) for s in(-1,1)];[pbx(m,'paper',.11,.07,.05,(x,.80,-d/2+.12),CR0) for x in(-.36,.36)];cy(m,'black',.022,.045,(.30,.773,d/2+.06),IRU,n=14);T(m,'cotton',[(.30,.80,d/2+.06),(.325,.90,d/2+.045),(.37,1.00,d/2+.02)],.004,5,CR0);return m
# ---------- chests and cupboards
def tuche():   # chest with folded-linen panels
    m=M();w,d,h=1.20,.52,.60;bxu(m,'walnut',w-.03,h-.10,d-.03,0,.07,0,tuple(c*.85 for c in OKU));top0(m,w+.03,d+.03,h-.034,.034);[bxu(m,'walnut',.07,h-.034,.07,a*(w/2-.035),0,b*(d/2-.035),OKU) for a in(-1,1) for b in(-1,1)];[pn0(m,(w-.14)/4,h-.17,(i-1.5)*(w-.14)/4,.085,d/2-.010,k=None) for i in range(4)];[(lambda o:(pn0(o,d-.14,h-.17,0,.085,0,k=None),m.merge(o,(s*(w/2-.010),0,0),ry=s*pi/2)))(M()) for s in(-1,1)]
    pbx(m,'black',.10,.12,.004,(0,h-.105,d/2+.006),IRU);cy(m,'black',.012,.004,(0,h-.12,d/2+.008),(.02,.02,.02),rx=pi/2,n=10);[hg0(m,s*(w/2-.12),h+.003,.0,.01) for s in()];return m
def tucrt():   # court cupboard: two melon posts in front, carved doors, open below
    m=M();w,d,h=1.30,.50,1.50;top0(m,w+.04,d+.03,h-.036,.036);bxu(m,'walnut',w,.11,d-.02,0,h-.146,0,OKU);[ro0(m,x,h-.092,d/2-.009,.035,OL0,OD0) for x in np.linspace(-w/2+.12,w/2-.12,7)];bxu(m,'walnut',w-.02,.44,d-.14,0,h-.586,-.055,tuple(c*.85 for c in OKU));[pn0(m,.38,.42,x,h-.576,d/2-.120,k=s) for x,s in((-.42,1),(0,None) if 0 else (.42,-1))];pn0(m,.44,.42,0,h-.576,d/2-.120,k=None,fold=False);ro0(m,0,h-.366,d/2-.106,.12,OL0,OD0)
    top0(m,w+.03,d+.02,h-.622,.036);bxu(m,'walnut',w,.15,d-.02,0,h-.772,0,OKU);[pn0(m,w/2-.05,.125,s*(w/4-.01),h-.760,d/2-.008,fold=False,fr=.018) for s in(-1,1)]
    for s in(-1,1):L(m,'walnut',[(0,0),(.034,0),(.020,.03),(.055,.14),(.052,.24),(.020,.36),(.034,.40),(.034,.44),(0,.44)],(s*(w/2-.055),h-.586,d/2-.07),OKU,n=16);ml0(m,s*(w/2-.07),d/2-.07,h-.772-.07,.062,y=.07);bxu(m,'walnut',.07,h-.83,.07,s*(w/2-.05),.07,-d/2+.06,OKU)
    top0(m,w,d-.01,.075,.030);bxu(m,'walnut',w-.02,.06,d-.04,0,.02,0,OKU);bxu(m,'walnut',w-.06,h-.85,.014,0,.10,-d/2+.03,OD0);[S(m,'walnut',.036,(a*(w/2-.07),.020,b*(d/2-.07)),OKU,sy=.62,n=10) for a in(-1,1) for b in(-1,1)];return m
def tubks():   # bookcase: leaded doors over linen-fold ones
    m=M();w,d,h=1.12,.40,2.05;K0=tuple(c*.8 for c in OKU);bxu(m,'walnut',w,.62,d,0,.06,0,K0);bxu(m,'walnut',w+.02,.06,d+.02,0,0,0,OKU);[pn0(m,w/2-.012,.58,s*(w/4-.002),.08,d/2+.004,k=-s) for s in(-1,1)];top0(m,w+.03,d+.03,.68,.030);D=d-.06;[bxu(m,'walnut',.026,h-.79,D,s*(w/2-.02),.71,-.02,OKU) for s in(-1,1)];bxu(m,'walnut',w-.05,h-.79,.012,0,.71,-.02-D/2+.006,OD0);[bxu(m,'walnut',w-.06,.022,D-.02,0,y,-.025,OKU) for y in(.712,1.12,1.53)];top0(m,w+.05,d+.03,h-.05,.05);bxu(m,'walnut',w,.05,D+.01,0,h-.10,-.015,OKU);r=np.random.default_rng(4)
    for y in(.735,1.143,1.553):
        x=-w/2+.05
        while x<w/2-.09:b=r.uniform(.024,.048);hh=r.uniform(.21,.31);c=[(.36,.12,.10),(.14,.24,.17),(.40,.26,.12),(.15,.18,.30),(.24,.15,.10),(.62,.50,.32)][int(r.integers(6))];r.random()<.88 and (pbx(m,'leather',b,hh,.18,(x+b/2,y+hh/2,-.02),c),pbx(m,'brass',b+.0006,.006,.002,(x+b/2,y+hh*.78,.0705),GD0));x+=b+.003
    for s in(-1,1):x=s*(w/4-.002);W=w/2-.012;[bxu(m,'walnut',.045,h-.80,.022,x+q*(W/2-.0225),.715,d/2-.045,OKU) for q in(-1,1)];[bxu(m,'walnut',W-.09,.045,.0218,x,y,d/2-.045,OKU) for y in(.715,h-.130)];ld0(m,W-.09,h-.89,x,.76,d/2-.045,3,8);S(m,'black',.010,(x-s*(W/2-.022),1.30,d/2-.022),IRU,n=8)
    return m
def tuwar():   # wardrobe with six panels, long iron hinges
    m=M();w,d,h=1.25,.60,2.00;bxu(m,'walnut',w-.02,h-.14,d-.03,0,.08,-.01,tuple(c*.8 for c in OKU));bxu(m,'walnut',w+.02,.09,d+.01,0,0,0,OKU);top0(m,w+.06,d+.04,h-.045,.045);bxu(m,'walnut',w+.01,.09,d+.005,0,h-.135,0,OKU);[ro0(m,x,h-.09,d/2+.003,.030,OL0,OD0) for x in np.linspace(-w/2+.12,w/2-.12,8)]
    for s in(-1,1):
        x=s*(w/4-.002);W=w/2-.02;pn0(m,W,.78,x,1.07,d/2-.012,k=None);pn0(m,W,.94,x,.115,d/2-.012,k=-s)
        for y in(.36,1.62):hg0(m,s*(w/2-.015),y,d/2+.004,.40,-s)
    return m
def tudrs():   # chest of drawers with raised panels
    m=M();w,d,h=1.08,.52,.96;bxu(m,'walnut',w-.02,h-.13,d-.02,0,.10,0,tuple(c*.8 for c in OKU));top0(m,w+.04,d+.03,h-.034,.034);bxu(m,'walnut',w+.01,.05,d,0,.075,0,OKU);[L(m,'walnut',[(0,0),(.032,0),(.046,.03),(.040,.06),(.024,.075),(0,.075)],(a*(w/2-.07),0,b*(d/2-.07)),OKU,n=14) for a in(-1,1) for b in(-1,1)];y=.135
    for hh,n in((.23,1),(.21,1),(.19,1),(.145,2)):
        for i in range(n):W=(w-.05)/n;pn0(m,W-.008,hh-.008,(i-(n-1)/2)*W,y,d/2-.004,k=None,fold=False,fr=.026);[(cy(m,'brass',.020,.003,((i-(n-1)/2)*W+q*W*.27,y+hh/2+.008,d/2+.010),GD0,rx=pi/2,n=12),S(m,'brass',.010,((i-(n-1)/2)*W+q*W*.27,y+hh/2-.012,d/2+.018),GD0,sy=1.7,n=8)) for q in(-1,1)]
        y+=hh
    return m
def tunst():m=M();w,d,h=.46,.40,.66;[tl0(m,a*(w/2-.03),b*(d/2-.03),h-.024,.042,s=a*b,b=.06) for a in(-1,1) for b in(-1,1)];top0(m,w+.02,d+.02,h-.024,.024);bxu(m,'walnut',w-.05,.15,d-.05,0,h-.174,0,OKU);pn0(m,w-.09,.13,0,h-.164,d/2-.022,fold=False,fr=.020);bxu(m,'walnut',w-.03,.018,d-.03,0,.13,0,OKU);return m
def tuwel():   # dresser with blue and white plates standing in rows
    m=M();w,d,h=1.45,.48,2.00;top0(m,w+.03,d+.03,.84,.034);bxu(m,'walnut',w-.02,.76,d-.02,0,.08,0,tuple(c*.8 for c in OKU));bxu(m,'walnut',w,.08,d,0,0,0,OKU);[pn0(m,(w-.04)/3,.17,(i-1)*(w-.04)/3,.66,d/2-.006,fold=False,fr=.024) for i in range(3)];[pn0(m,(w-.04)/3,.55,(i-1)*(w-.04)/3,.095,d/2-.006,k=(1,-1,-1)[i]) for i in range(3)];z=-d/2+.12
    [bxu(m,'walnut',.026,h-.92,.22,s*(w/2-.02),.874,z,OKU) for s in(-1,1)];bxu(m,'walnut',w-.05,h-.92,.012,0,.874,-d/2+.018,OKU);top0(m,w+.04,.28,h-.045,.045,z=z+.015);upr(m,'walnut',[(-w/2+.03,h-.14),(-w/2+.10,h-.115),(-w*.28,h-.10),(0,h-.085),(w*.28,h-.10),(w/2-.10,h-.115),(w/2-.03,h-.14),(w/2-.03,h-.045),(-w/2+.03,h-.045)],z+.098,.016,OKU,.002)
    for y in(1.20,1.55):bxu(m,'walnut',w-.05,.020,.20,0,y,z-.0,OKU);bxu(m,'walnut',w-.05,.016,.010,0,y+.048,z+.09,OKU)
    for y,n,r in((.878,5,.135),(1.224,5,.125),(1.574,6,.105)):
        for i in range(n):x=-w/2+.05+(w-.10)*(i+.5)/n;o=M();L(o,'ceramic',[(0,.008),(r*.62,.008),(r,.020),(r,.024),(r*.62,.013),(0,.013)],(0,0,0),(.93,.94,.94),n=28);[ring(o,'ceramic',r*q,.0022,(0,.0150+.0085*max(0,(q-.62)/.38),0),BL0,n=28,q=4) for q in(.66,.93)];ro0(o,0,.0142,0,r*.42,BL0,(.80,.86,.92),'ceramic','y');[fan8(o,'ceramic',(r*.80*np.cos(t),.0200,r*.80*np.sin(t)),[(r*.085*np.cos(a),r*.085*np.sin(a)) for a in np.arange(6)*pi/3],BL0,'y') for t in np.arange(10)*pi/5];m.merge(o,(x,y+r*.985,z-.085),rx=pi/2-.17)
    for i,x in enumerate(np.linspace(-w/2+.14,w/2-.14,7)):T(m,'black',[(x,1.198,z+.05),(x,1.180,z+.05),(x,1.172,z+.062)],.0025,5,IRU);L(m,'ceramic',[(0,0),(.026,0),(.034,.035),(.036,.062),(.033,.062),(.030,.03),(0,.008)],(x,1.112,z+.05),(.92,.93,.93),n=16);cy(m,'ceramic',.0357,.008,(x,1.150,z+.05),BL0,n=16)
    return m
def tuhal():   # wall rack for coats: linen folds and iron hooks
    m=M();w=1.10;bxu(m,'walnut',w,.34,.022,0,0,.011,OKU);[fo0(m,(w-.10)/4-.02,.19,(i-1.5)*(w-.08)/4,.085,.022) for i in range(4)];bxu(m,'walnut',w+.06,.026,.17,0,.34,.085,OKU);[bxu(m,'walnut',.03,.10,.12,s*(w/2-.05),.24,.07,OKU) for s in(-1,1)]
    for x in np.linspace(-w/2+.12,w/2-.12,6):pbx(m,'black',.022,.07,.004,(x,.045,.024),IRU);T(m,'black',[(x,.055,.024),(x,.045,.075),(x,.075,.105),(x,.105,.100)],.0055,7,IRU,k=5);S(m,'black',.010,(x,.110,.099),IRU,n=8);T(m,'black',[(x,.030,.024),(x,.012,.050),(x,.024,.062)],.0045,6,IRU)
    return m
def tuscr():   # folding screen of three leather panels
    m=M()
    for i,(x,z,a) in enumerate(((-.50,.06,.28),(0,0,-.0),(.50,.06,-.28))):
        o=M();w,h=.50,1.72;[bxu(o,'walnut',.040,h,.028,s*(w/2-.02),0,0,OKU) for s in(-1,1)];[bxu(o,'walnut',w-.08,hh,.026,0,y,0,OKU) for y,hh in((.05,.06),(.62,.05),(h-.06,.06))]
        for q in(-1,1):p=M();pbx(p,'leather',w-.08,h-.72,.012,(0,.67+(h-.73)/2,.004),(1,1,1));pbx(p,'leather',w-.08,.52,.012,(0,.365,.004),(1,1,1));nl0(p,[(s*(w/2-.052),y,.012) for s in(-1,1) for y in np.linspace(.69,h-.08,20)]);ro0(p,0,1.20,.0105,.095,GD0,RSU,'gloss');[ro0(p,s*.10,y,.0105,.036,GD0,GNU,'gloss') for s in(-1,1) for y in(.95,1.45)];[ro0(p,0,y,.0105,.036,GD0,GNU,'gloss') for y in(.37,)];o.merge(p,(0,0,0),ry=0 if q>0 else pi)
        m.merge(o,(x*.97,0,z),ry=a)
    return m
# ---------- beds
def tubed(w=1.60,four=True):   # paneled bed; the big one has four posts, a paneled roof and hangings
    m=M();l=2.05;H=2.12;mb=.20;hb=1.30 if four else 1.08;bxu(m,'walnut',w,.24,.05,0,.16,l/2-.02,OKU);[bxu(m,'walnut',.045,.20,l-.10,s*(w/2-.0),.20,0,OKU) for s in(-1,1)];n=4 if four else 3;bxu(m,'walnut',w-.04,hb-.20,.030,0,.20,-l/2+.03,tuple(c*.8 for c in OKU));[pn0(m,(w-.10)/n,.46,(i-(n-1)/2)*(w-.10)/n,.56,-l/2+.052,k=None) for i in range(n)]
    if four:[pn0(m,(w-.10)/n,.24,(i-(n-1)/2)*(w-.10)/n,1.03,-l/2+.052,k=None,fold=False) for i in range(n)];[ro0(m,(i-(n-1)/2)*(w-.10)/n,1.15,-l/2+.066,.070,OL0,OD0) for i in range(n)]
    BW(m,'cotton',w-.07,.22,l-.12,(0,.45,.01),(.94,.92,.86),r=.05,seg=.10);BW(m,'velvet',w-.02,.10,l*.66,(0,.545,l*.155),r=.035,seg=.10,puff=.012);BW(m,'cotton',w-.015,.030,.24,(0,.596,-l*.145),(.93,.90,.82),r=.014,seg=.10);k=2 if w>1.2 else 1
    for i in range(k):x=(i-(k-1)/2)*w*.47;cush(m,.68,.18,.42,(x,.64,-l/2+.29),'cotton',C=(.95,.93,.88),puff=.05,rx=.32);cush(m,.44,.15,.38,(x*.80,.69,-l/2+.55),'velvet',C=(1,1,1),puff=.045,rx=.62)
    for a in(-1,1):
        for z in(-l/2+.03,l/2-.03):
            if not four:bxu(m,'walnut',.07,hb+.06 if z<0 else .56,.07,a*(w/2-.01),0,z,OKU);S(m,'walnut',.042,(a*(w/2-.01),(hb+.06 if z<0 else .56)+.03,z),OKU,n=12);continue
            bxu(m,'walnut',.095,.56,.095,a*(w/2-.02),0,z,OKU);L(m,'walnut',[(0,0),(.044,0),(.026,.04),(.075,.16),(.078,.26),(.060,.36),(.026,.42),(.040,.45),(0,.45)],(a*(w/2-.02),.56,z),OKU,n=18);tw0(m,a*(w/2-.02),z,1.01,H-.12,.030,OKU,a)
    if not four:return m
    [bxu(m,'walnut',w+.10,.14,.05,0,H-.13,s*(l/2-.01),OKU) for s in(-1,1)];[bxu(m,'walnut',.05,.14,l+.02,s*(w/2+.02),H-.13,0,OKU) for s in(-1,1)];bxu(m,'walnut',w+.16,.03,l+.12,0,H+.008,0,OKU);pbx(m,'walnut',w+.02,.010,l,(0,H-.02,0),tuple(c*.7 for c in OKU));[ro0(m,x,H-.06,l/2+.0165,.036,OL0,OD0) for x in np.linspace(-w/2+.10,w/2-.10,9)]
    for a in(-1,1):   # hangings gathered at the four posts
        for z,b in((-l/2+.16,1),(l/2-.17,-1)):
            ny=9;nx=19;P=[]
            for j in range(ny):
                y=.24+(H-.40)*j/(ny-1);t=abs(y-1.05)/.9;W=(.17+.16*min(1,t)**.8)
                for i in range(nx):u=i/(nx-1)-.5;P.append((a*(w/2+.045+.020*np.cos(i*pi*.5*2)),y,z+b*(u*W-.02)))
            P=np.array(P);i,j=np.meshgrid(np.arange(nx-1),np.arange(ny-1));q=(j*nx+i).ravel();F=np.r_[np.c_[q,q+1,q+nx+1],np.c_[q,q+nx+1,q+nx]];N=smooth(P,F);s=1 if N[:,0].mean()*a>0 else -1;[m.add('velvet',P,F if e*s>0 else F[:,::-1],P[:,[1,2]],(1,1,1),N*s*e) for e in(1,-1)];T(m,'cord',[(a*(w/2+.075),1.07,z-.09),(a*(w/2+.09),1.05,z),(a*(w/2+.075),1.07,z+.09)],.010,7,GD0)
    BW(m,'velvet',w+.06,.17,.018,(0,H-.215,l/2+.0),r=.006,seg=.12);[BW(m,'velvet',.018,.17,l,(s*(w/2+.022),H-.215,0),r=.006,seg=.12) for s in(-1,1)];return m
# ---------- hearth
def arc0(w,h,rs=.16,n=9):   # the outline of a flat pointed arch, from the left foot round to the right one
    t=np.linspace(-1,1,2*n+1);return [(-w/2,0)]+[(u*w/2,h-rs*(.40*abs(u)+.60*abs(u)**3.2)) for u in t]+[(w/2,0)]
def tufir():   # limestone fireplace with a flat pointed arch, oak above it, logs burning on iron dogs
    m=M();W,w,h,d=1.70,1.05,.86,.34;A=arc0(w,h,.17);H=1.20;P=[(-W/2,0),(-W/2,H),(W/2,H),(W/2,0)]
    for a,b in zip(A[1:-2],A[2:-1]):upr(m,'matte',[a,b,(b[0],H),(a[0],H)],-d/2+.02,d-.06,STU,0)
    for s in(-1,1):bxu(m,'matte',(W-w)/2,H,d-.06,s*(W+w)/4,0,-.01,STU);bxu(m,'matte',(W-w)/2+.05,.12,d-.02,s*((W+w)/4),0,.0,STU)
    T(m,'matte',[(x,y,d/2-.040) for x,y in A],.022,8,tuple(c*.92 for c in STU));T(m,'matte',[(x*1.10,y+.045*(y>.01),d/2-.040) for x,y in A],.012,7,STU);[ro0(m,s*w*.44,h+.085,d/2-.0385,.052,tuple(c*.88 for c in STU),tuple(c*.72 for c in STU),'matte') for s in(-1,1)]
    bxu(m,'matte',W+.10,.07,d+.05,0,H,.0,STU);bxu(m,'matte',W+.04,.04,d,0,H-.04,0,STU);bxu(m,'black',w+.02,h+.03,.02,0,0,-d/2+.012,(.10,.085,.075));[bxu(m,'black',.02,h,d-.06,s*(w/2+.0),0,-.01,(.12,.10,.09)) for s in(-1,1)] if 0 else None;bxu(m,'matte',W+.12,.05,.34,0,0,d/2+.15,tuple(c*.85 for c in STU));bxu(m,'black',w,.012,d-.04,0,.0,0,(.12,.11,.10))
    y=H+.07;z=-d/2+.05;bxu(m,'walnut',W-.02,.92,.06,0,y,z-.01,tuple(c*.8 for c in OKU));[pn0(m,(W-.08)/4,.46,(i-1.5)*(W-.08)/4,y+.03,z+.026,k=None) for i in range(4)];[pn0(m,(W-.08)/4,.32,(i-1.5)*(W-.08)/4,y+.52,z+.026,k=None,fold=False) for i in range(4)];[ro0(m,(i-1.5)*(W-.08)/4,y+.68,z+.0385,.085,OL0,OD0) for i in range(4)];bxu(m,'walnut',W+.08,.06,.16,0,y+.90,z+.05,OKU);bxu(m,'walnut',W+.02,.05,.11,0,y+.855,z+.03,OKU);[tw0(m,x,z+.045,y,y+.86,.022,OKU,s) for x,s in((-W/2+.02,1),(W/2-.02,-1))]
    for s in(-1,1):T(m,'black',[(s*.30,.10,-.06),(s*.30,.10,.09),(s*.30,.13,.12)],.012,7,IRU,k=4);T(m,'black',[(s*.30,.05,.12),(s*.30,.30,.12)],.012,8,IRU);S(m,'brass',.028,(s*.30,.33,.12),GD0,n=12);T(m,'black',[(s*.37,.0,.13),(s*.33,.07,.125),(s*.30,.09,.12),(s*.27,.07,.125),(s*.23,.0,.13)],.010,7,IRU,k=4)
    for x0,y0,z0,x1,y1,z1,r in((-.36,.155,.05,.35,.15,.06,.050),(-.33,.15,-.06,.36,.155,-.05,.055),(-.22,.245,.0,.27,.25,.01,.048)):T(m,'walnut',[(x0,y0,z0),((x0+x1)/2,y0+.012,z0),(x1,y1,z1)],r,10,(.17,.11,.08))
    flames0(m,0,.205,.01,.62)
    return m
def tutoo():   # hearth tools in a stand
    m=M();cy(m,'black',.13,.022,(0,0,0),IRU,n=24);tw0(m,0,0,.02,.72,.011,IRU,mat='black',tn=9);ring(m,'black',.030,.006,(0,.755,0),IRU,n=18,q=6,rx=pi/2);[T(m,'black',[(0,.64,0),(.05*np.cos(a),.655,.05*np.sin(a)),(.085*np.cos(a),.64,.085*np.sin(a)),(.10*np.cos(a),.66,.10*np.sin(a))],.0055,6,IRU) for a in np.arange(3)*2*pi/3+.5]
    for i,a in enumerate(np.arange(3)*2*pi/3+.5):
        o=M();T(o,'black',[(0,.10,0),(0,.62,0)],.006,7,IRU);L(o,'brass',[(0,.60),(.012,.62),(.014,.66),(.009,.69),(0,.70)],(0,0,0),GD0,n=10)
        if i==0:pbx(o,'black',.10,.11,.006,(0,.10,0),IRU);[pbx(o,'black',.006,.11,.022,(s*.05,.10,.010),IRU) for s in(-1,1)]
        elif i==1:L(o,'cord',[(0,.02),(.040,.02),(.030,.14),(.012,.18),(0,.18)],(0,0,0),(.42,.30,.18),n=14)
        else:T(o,'black',[(0,.10,0),(0,.05,0)],.006,6,IRU);T(o,'black',[(0,.09,0),(.03,.075,0),(.035,.055,0)],.005,6,IRU)
        m.merge(o,(.10*np.cos(a),.02,.10*np.sin(a)),ry=-a)
    return m
def tubsk():   # iron cradle of split logs
    m=M();[T(m,'black',[(-.24,.36,z),(-.20,.12,z),(0,.06,z),(.20,.12,z),(.24,.36,z)],.010,8,IRU,k=5) for z in(-.17,.17)];[T(m,'black',[(x,y,-.17),(x,y,.17)],.008,6,IRU) for x,y in((-.215,.20),(.215,.20),(-.10,.075),(.10,.075))];[T(m,'black',[(s*.06,.06,z),(s*.11,.03,z),(s*.15,0,z)],.009,6,IRU) for s in(-1,1) for z in(-.17,.17)];T(m,'black',[(0,.38 if 0 else .36,-.17),(0,.56,-.10),(0,.60,0),(0,.56,.10),(0,.36,.17)],.008,7,IRU,k=6) if 0 else [S(m,'black',.017,(s*.24,.375,z),IRU,n=8) for s in(-1,1) for z in(-.17,.17)]
    for i,(x,y,r) in enumerate(((-.12,.145,.055),(.0,.135,.052),(.12,.145,.056),(-.07,.235,.052),(.06,.235,.055),(-.14,.29,.045),(.0,.325,.050),(.14,.30,.046))):cy(m,'walnut',r,.40,(x,y,-.20+.01*(i%3)),(.30,.21,.14),rx=pi/2,n=11);[cy(m,'walnut',r*.90,.002,(x,y,z),(.80,.60,.40),rx=pi/2,n=11) for z in(-.201+.01*(i%3)-.0005,.2005+.01*(i%3))]
    return m
def tubel():   # leather bellows
    m=M();o=M();Q=[(-.09*np.sin(t)*(1-.35*np.cos(t)**2*(np.cos(t)<0)),.16*np.cos(t)+.02) for t in np.linspace(0,2*pi,29)[:-1]][::-1];slab(o,'walnut',Q,0,.012,OKU,.003);slab(o,'walnut',Q,.050,.012,OKU,.003);slab(o,'leather',[(a*.96,b*.96) for a,b in Q],.012,.038,(.40,.24,.15),.006);[bxu(o,'walnut',.030,.012,.11,0,y,.225,OKU) for y in(0,.050)];L(o,'brass',[(0,0),(.020,0),(.013,.05),(.007,.15),(0,.15)],(0,.031,-.13),GD0,n=12,rx=-pi/2);ro0(o,0,.0622,.02,.045,OL0,OD0,ax='y');nl0(o,[(a*.90,.063,b*.90) for a,b in Q[::2]],.004);m.merge(o,(0,0,0));return m
# ---------- lamps
def fl0(m,x,y,z,h=.085):cndl(m,x,y,z,h,.0105)
def tuchd(R=.46,n=8):   # iron wheel of candles on four twisted bars
    m=M();H=1.02;cy(m,'black',.065,.03,(0,-.03,0),IRU,n=20);T(m,'black',[(0,-.03,0),(0,-.42,0)],.008,7,IRU);ring(m,'black',.026,.006,(0,-.44,0),IRU,n=16,q=6,rx=pi/2);o=M();L(o,'black',[(R-.006,0),(R+.006,0),(R+.006,.055),(R-.006,.055),(R-.006,0)],(0,0,0),IRU,n=48);[ring(o,'black',R+.004,.006,(0,y,0),IRU,n=48,q=5) for y in(.002,.053)];m.merge(o,(0,-H,0))
    for a in np.arange(4)*pi/2+pi/4:q=M();l=np.hypot(R,H-.52);tw0(q,0,0,0,l,.0075,IRU,mat='black',tn=12);m.merge(q,(R*np.cos(a),-H+.05,R*np.sin(a)),rz=0,rx=0) if 0 else T(m,'black',[(R*np.cos(a),-H+.05,R*np.sin(a)),(R*.62*np.cos(a),-H+.18,R*.62*np.sin(a)),(.02*np.cos(a),-.47,.02*np.sin(a))],.0075,7,IRU,k=5)
    for i in range(n):a=i*2*pi/n;x,z=(R+.045)*np.cos(a),(R+.045)*np.sin(a);T(m,'black',[(R*np.cos(a),-H+.02,R*np.sin(a)),((R+.035)*np.cos(a),-H+.005,(R+.035)*np.sin(a)),(x,-H+.05,z)],.006,6,IRU,k=4);L(m,'black',[(0,0),(.014,0),(.036,.012),(.037,.018),(0,.010)],(x,-H+.05,z),IRU,n=14);fl0(m,x,-H+.058,z)
    [ro0(m,0,0,0,.001) for _ in()];return m
def lan0(m,w,h,y,C=IRU,n=6):   # a six-sided lantern with leaded panes; y is its foot
    a=np.arange(n)*2*pi/n;P=lambda r:[(r*np.cos(t),r*np.sin(t)) for t in a];slab(m,'black',P(w/2+.012),y,.014,C,.003);slab(m,'black',P(w/2+.012),y+h-.014,.014,C,.003);rr=w/2*np.cos(pi/n);W=w/2*2*np.sin(pi/n)
    for t in a:T(m,'black',[(w/2*np.cos(t),y,w/2*np.sin(t)),(w/2*np.cos(t),y+h,w/2*np.sin(t))],.006,5,C)
    for i in range(n):t=a[i]+pi/n;o=M();ld0(o,W-.008,h-.03,0,.015,0,2,3,'shade');m.merge(o,(rr*np.cos(t),y,rr*np.sin(t)),ry=pi/2-t)
    S(m,'glow',.030,(0,y+h*.45,0),(1,.80,.46),sy=1.3,n=10);L(m,'black',[(0,h),(w/2+.02,h),(w*.30,h+.05),(w*.16,h+.10),(.012,h+.14),(0,h+.15)],(0,y,0),C,n=n)
def tulan():m=M();lan0(m,.27,.34,-.86);cy(m,'black',.06,.022,(0,-.022,0),IRU,n=18);[ring(m,'black',.017,.0035,(0,-.04-.032*i,0),IRU,n=12,q=5,rx=pi/2 if 1 else 0) if i%2 else ring(m,'black',.013,.0035,(0,-.04-.032*i,0),IRU,n=12,q=5) for i in range(11)];return m
def tucei():   # a shallow leaded lamp close to the ceiling
    m=M();n=8;R=.20;a=np.arange(n)*2*pi/n+pi/n;P=lambda r:[(r*np.cos(t),r*np.sin(t)) for t in a];slab(m,'black',P(R+.012),-.020,.020,IRU,.003);slab(m,'black',P(R+.010),-.125,.012,IRU,.003);slab(m,'shade',P(R-.004),-.124,.008,(1,.93,.80),.001);W=2*R*np.sin(pi/n);rr=R*np.cos(pi/n)
    for i in range(n):t=a[i]+pi/n;o=M();ld0(o,W-.006,.092,0,0,0,2,2,'shade');m.merge(o,(rr*np.cos(t),-.112,rr*np.sin(t)),ry=pi/2-t)
    S(m,'glow',.028,(0,-.07,0),(1,.80,.46),n=10);return m
def tusco():   # two candles on an iron arm with a pierced plate
    m=M();upr(m,'black',[(0,-.02),(.045,.03),(.045,.24),(.018,.27),(.035,.31),(0,.35),(-.035,.31),(-.018,.27),(-.045,.24),(-.045,.03)][::1],0,.006,IRU,.001);ro0(m,0,.215,.007,.030,tuple(c*3 for c in IRU),IRU,'black')
    for s in(-1,1):T(m,'black',[(0,.10,.006),(s*.04,.06,.05),(s*.10,.075,.075),(s*.11,.115,.08)],.0065,7,IRU,k=5);L(m,'black',[(0,0),(.014,0),(.038,.012),(.039,.018),(0,.010)],(s*.11,.115,.08),IRU,n=14);fl0(m,s*.11,.123,.08)
    return m
def tutbl():   # table lamp: twisted oak and a shade of amber mica in iron ribs
    m=M();h=.40;bxu(m,'walnut',.17,.03,.17,0,0,0,OKU);bxu(m,'walnut',.12,.025,.12,0,.03,0,OKU);tw0(m,0,0,.055,.34,.026,OKU,tn=2.6);cy(m,'black',.020,.03,(0,.34,0),IRU,n=12);T(m,'black',[(0,.36,0),(0,.56,0)],.005,6,IRU);S(m,'glow',.028,(0,.43,0),(1,.76,.40),sy=1.3,n=10);n=8;a=np.arange(n)*2*pi/n+pi/n;L(m,'shade',[(.205,.36),(.115,.565),(.111,.565),(.201,.36),(.205,.36)],(0,0,0),(1,.88,.66),n=8);t0=0
    [T(m,'black',[(.2065*np.cos(i*2*pi/n),.36,.2065*np.sin(i*2*pi/n)),(.1165*np.cos(i*2*pi/n),.565,.1165*np.sin(i*2*pi/n))],.0040,5,IRU) for i in range(n)];[ring(m,'black',r,.0042,(0,y,0),IRU,n=8,q=5) for r,y in((.2065,.36),(.1165,.565))];S(m,'black',.012,(0,.575,0),IRU,n=8);return m
def tuflo():   # iron floor lamp with scrolled feet
    m=M();tw0(m,0,0,.20,1.36,.0125,IRU,mat='black',tn=12);[T(m,'black',[(0,.30,0),(.07*np.cos(a),.16,.07*np.sin(a)),(.16*np.cos(a),.03,.16*np.sin(a)),(.215*np.cos(a),.012,.215*np.sin(a)),(.225*np.cos(a),.045,.225*np.sin(a)),(.200*np.cos(a),.050,.200*np.sin(a))],.0085,7,IRU,k=5) for a in np.arange(3)*2*pi/3+.5];S(m,'black',.022,(0,.30,0),IRU,n=10);cy(m,'black',.024,.03,(0,1.36,0),IRU,n=12);S(m,'glow',.032,(0,1.45,0),(1,.76,.40),sy=1.3,n=10);T(m,'black',[(0,1.38,0),(0,1.64,0)],.005,6,IRU);n=8;L(m,'shade',[(.235,1.38),(.125,1.63),(.121,1.63),(.231,1.38),(.235,1.38)],(0,0,0),(1,.88,.66),n=8)
    [T(m,'black',[(.2365*np.cos(i*2*pi/n),1.38,.2365*np.sin(i*2*pi/n)),(.1265*np.cos(i*2*pi/n),1.63,.1265*np.sin(i*2*pi/n))],.0045,5,IRU) for i in range(n)];[ring(m,'black',r,.0048,(0,y,0),IRU,n=8,q=5) for r,y in((.2365,1.38),(.1265,1.63))];S(m,'black',.014,(0,1.65,0),IRU,n=8);return m
# ---------- walls
def tutap(k=0):   # woven hanging: an orange tree, two hares and hundreds of flowers
    m=M();w,h=(1.50,1.75) if not k else (.95,1.30);G=(.10,.17,.17) if not k else (.33,.10,.12);r=np.random.default_rng(6+k);z=.012;pbx(m,'cotton',w,h,.010,(0,h/2,z-.005),(.62,.45,.24));pbx(m,'cotton',w-.10,h-.10,.012,(0,h/2,z-.0045),G);T(m,'black',[(-w/2-.09,h+.03,.02),(w/2+.09,h+.03,.02)],.011,8,IRU);[S(m,'black',.022,(s*(w/2+.10),h+.03,.02),IRU,n=10) for s in(-1,1)];[pbx(m,'cotton',.05,.075,.006,(x,h+.02,.014),(.62,.45,.24)) for x in np.linspace(-w/2+.05,w/2-.05,9 if not k else 6)]
    e=lambda x,y,a,b,C,d=0,q=0.,n=12:fan8(m,'cotton',(x,y,z+.0030+d),[(a*np.cos(t)*np.cos(q)-b*np.sin(t)*np.sin(q),a*np.cos(t)*np.sin(q)+b*np.sin(t)*np.cos(q)) for t in np.linspace(0,2*pi,n,endpoint=False)],C)
    st=lambda P,W,C,d=0.:[(lambda a,b:fan8(m,'cotton',((a[0]+b[0])/2,(a[1]+b[1])/2,z+.0030+d),(lambda n_:[a-(a+b)/2-n_,b-(a+b)/2-n_,b-(a+b)/2+n_,a-(a+b)/2+n_])(np.array([-(b-a)[1],(b-a)[0]])/np.hypot(*(b-a))*W/2),C))(np.array(a),np.array(b)) for a,b in zip(P[:-1],P[1:])]
    cx=0;ty=h*.60;st([(0,.24),(.01,.45),(-.01,ty)],.055,(.45,.31,.18),.0002);[st([(0,ty-.12),(s*.10,ty-.02),(s*.20,ty+.05)],.026,(.45,.31,.18),.0002) for s in(-1,1)]
    for i in range(110 if not k else 60):
        a=r.uniform(0,2*pi);q=np.sqrt(r.uniform(0,1));x=q*np.cos(a)*w*.29;y=ty+.13+q*np.sin(a)*h*.17;e(x,y,.048,.021,[(.25,.38,.22),(.35,.46,.25),(.18,.30,.22),(.46,.50,.27)][i%4],.0004+.0001*(i%7),r.uniform(0,pi),7)
    for i in range(14 if not k else 9):a=i*2.4;q=np.sqrt((i+.5)/14);e(q*np.cos(a)*w*.25,ty+.13+q*np.sin(a)*h*.145,.026,.026,(.86,.52,.18),.0014,0,10)
    for s in(-1,1):   # hares
        x=s*w*.27;y=.30;c=(.80,.72,.58);e(x,y,.105,.068,c,.0016,s*.25,14);e(x-s*.090,y+.078,.044,.036,c,.0018,0,12);e(x-s*.072,y+.150,.052,.014,c,.0017,pi/2-s*-.25,8);e(x-s*.092,y+.150,.052,.013,(.70,.60,.46),.0018,pi/2+s*.10,8);e(x+s*.105,y-.005,.026,.026,(.92,.88,.80),.0018,0,8);e(x-s*.045,y-.062,.050,.014,c,.0018,0,8);e(x+s*.055,y-.066,.046,.018,c,.0018,0,8);e(x-s*.102,y+.086,.006,.006,(.12,.08,.06),.0022,0,6)
    n=0
    for i in range(400):   # sprigs of flowers all over the ground
        x,y=r.uniform(-w/2+.09,w/2-.09),r.uniform(.09,h-.10)
        if (x/(w*.33))**2+((y-ty-.13)/(h*.21))**2<1 or abs(x)<.06 and y<ty or abs(abs(x)-w*.27)<.17 and .2<y<.50:continue
        n+=1
        if n>(95 if not k else 48):break
        C=[(.84,.76,.60),(.72,.28,.24),(.78,.58,.26),(.55,.62,.66),(.80,.52,.46)][n%5];st([(x,y-.045),(x,y)],.005,(.42,.50,.30),.0001);e(x-.014,y-.028,.014,.005,(.42,.50,.30),.0002,.6,6);e(x+.014,y-.022,.014,.005,(.42,.50,.30),.0002,-.6,6);fan8(m,'cotton',(x,y+.006,z+.0034),[(.020*(.70+.30*np.cos(5*t))*np.cos(t),.020*(.70+.30*np.cos(5*t))*np.sin(t)) for t in np.arange(15)*2*pi/15],C)
    for i in range(int((w-.05)/.10)):x=-w/2+.05+(i+.5)*(w-.10)/int((w-.05)/.10);[e(x,y,.030,.012,(.32,.16,.13),.0,0,6) for y in(.025,h-.025)]
    for i in range(int((h-.05)/.10)):y=.05+(i+.5)*(h-.10)/int((h-.05)/.10);[e(x,y,.012,.030,(.32,.16,.13),.0,0,6) for x in(-w/2+.025,w/2-.025)]
    return m
def tumir():   # mirror with twisted columns and a carved top
    m=M();w,h=.66,1.02;bxu(m,'walnut',w,h,.030,0,0,.015,OKU);pbx(m,'mirror',w-.22,h-.20,.004,(0,h/2,.032),(1,1,1));[tw0(m,s*(w/2-.055),.045,.06,h-.06,.020,OKU,s) for s in(-1,1)];[bxu(m,'walnut',w+.03,.06,.075,0,y,.038,OKU) for y in(0,h-.06)];upr(m,'walnut',[(-w/2,h),(w/2,h),(w*.34,h+.05),(w*.16,h+.13),(0,h+.17),(-w*.16,h+.13),(-w*.34,h+.05)],.010,.028,OKU,.005);ro0(m,0,h+.075,.039,.050,OL0,OD0);[pbx(m,'walnut',.014,h-.18,.012,(s*(w/2-.105),h/2,.034),OL0) for s in(-1,1)];return m
def tuplt():   # three pewter plates on a wall
    m=M()
    for x,y,r in((0,.42,.17),(-.21,.15,.135),(.21,.15,.135)):o=M();L(o,'steel',[(0,.012),(r*.62,.012),(r*.66,.020),(r*.98,.026),(r,.031),(r*.98,.033),(r*.66,.026),(r*.62,.018),(0,.018)],(0,0,0),PW0,n=36);[ring(o,'steel',r*q,.0016,(0,.0315,0),tuple(c*.7 for c in PW0),n=36,q=4) for q in(.90,)];ro0(o,0,.0184,0,r*.24,tuple(c*.80 for c in PW0),PW0,'steel','y');m.merge(o,(x,y,0),rx=pi/2)
    return m
def tuhrn():   # a coiled brass horn on a cord
    m=M();P=[];n=52
    for i in range(n+1):t=i/n;a=t*2*pi*1.72+.6;R=.150+.012*t;P.append((R*np.cos(a),.24+R*np.sin(a),.030+.020*np.sin(a*.9)))
    T(m,'brass',P,.0085,8,GD0);a=np.array(P[-1]);d=a-np.array(P[-2]);d/=np.linalg.norm(d);o=M();L(o,'brass',[(0,0),(.009,0),(.012,.06),(.022,.12),(.052,.175),(.066,.185),(.062,.187),(.048,.177),(.018,.12),(.0,.07)],(0,0,0),GD0,n=28);m.merge(o,tuple(a),rz=-np.arctan2(d[0],d[1]));L(m,'steel',[(0,0),(.006,0),(.010,-.022),(.013,-.026),(.0,-.020)],P[0],PW0,n=12) if 0 else S(m,'steel',.012,P[0],PW0,n=8)
    T(m,'cord',[(-.09,.36,.03),(0,.47,.014),(.09,.36,.03)],.0055,6,RSU,k=5);S(m,'black',.011,(0,.473,.010),IRU,n=8);return m
def tuclk():   # tall clock with a brass face, sun and moon
    m=M();w,d=.46,.27;bxu(m,'walnut',w+.04,.34,d+.03,0,.04,0,OKU);bxu(m,'walnut',w+.07,.05,d+.05,0,0,0,OKU);pn0(m,w-.02,.29,0,.06,d/2+.020,k=None,fold=False);bxu(m,'walnut',w-.08,1.05,d-.05,0,.38,0,tuple(c*.85 for c in OKU));pn0(m,w-.10,1.03,0,.39,d/2-.018,k=1);bxu(m,'walnut',w,.05,d,0,1.41,0,OKU);bxu(m,'walnut',w,.50,d,0,1.46,0,OKU);[tw0(m,s*(w/2-.030),d/2+.026,1.47,1.93,.019,OKU,s) for s in(-1,1)];bxu(m,'walnut',w+.05,.05,d+.06,0,1.94,.015,OKU)
    upr(m,'walnut',[(-w/2-.01,1.99),(w/2+.01,1.99),(w*.34,2.03),(w*.16,2.11),(0,2.15),(-w*.16,2.11),(-w*.34,2.03)],-.02,.05,OKU,.006);ro0(m,0,2.055,.031,.045,OL0,OD0);[S(m,'brass',.024,(s*(w/2-.02),2.012,.02),GD0,n=10) for s in(-1,1)];z=d/2+.004;pbx(m,'brass',.335,.335,.006,(0,1.67,z),GD0);cy(m,'steel',.145,.004,(0,1.67,z+.002),(.86,.85,.80),rx=pi/2,n=40);[ring(m,'brass',r,.0035,(0,1.67,z+.007),GD0,n=40,q=5,rx=pi/2) for r in(.146,.100)]
    for i in range(12):a=i*pi/6;o=M();pbx(o,'black',.012 if i%3==0 else .006,.030,.002,(0,.122,0),IRU);m.merge(o,(0,1.67,z+.0075),rz=-a)
    for l,a,q in((.075,-1.05,.011),(.112,.95,.007)):o=M();pbx(o,'black',q,l,.002,(0,l/2-.01,0),IRU);m.merge(o,(0,1.67,z+.0095+l*.01),rz=-a)
    S(m,'brass',.008,(0,1.67,z+.011),GD0,n=8);st8(m,0,1.885 if 0 else 1.735,z+.0085,.022,GD0,'brass',.55,12);[ro0(m,s*.135,1.67+t*.135,z+.0035,.026,(.52,.36,.15),(.80,.62,.32),'brass') for s in(-1,1) for t in(-1,1)];return m
# ---------- kitchen
def tueng():   # enameled range on legs with its oven up at one side
    m=M();w,d=1.10,.58;[T(m,'black',[(a*(w/2-.06),.40,b*(d/2-.06)),(a*(w/2-.045),.20,b*(d/2-.05)),(a*(w/2-.055),.03,b*(d/2-.055)),(a*(w/2-.02),0,b*(d/2-.02))],.017,8,IRU,k=5) for a in(-1,1) for b in(-1,1)];x0=-.20;bxu(m,'gloss',.68,.24,d-.03,x0,.56,0);bxu(m,'gloss',.68,.05,d,x0,.80,0);pbx(m,'black',.62,.006,d-.06,(x0,.852,0),IRU);bxu(m,'gloss',w,.17,d-.03,0,.39,0);bxu(m,'gloss',.40,.62,d-.02,.35,.56,0)
    for a in(-1,1):
        for b in(-1,1):x,z=x0+a*.155,b*.125;ring(m,'black',.085,.006,(x,.862,z),IRU,n=24,q=5);cy(m,'steel',.034,.010,(x,.852,z),(.35,.35,.35),n=16);[pbx(m,'black',.20,.010,.010,(x,.868,z),IRU),pbx(m,'black',.010,.010,.20,(x,.868,z),IRU)]
    z=d/2;[bxu(m,'gloss',W,H,.018,x,y,z-.012,tuple(.97 for _ in range(3))) for W,H,x,y in((.345,.40,.35,.65),(.345,.075,.35,.565),(.345,.14,.35,.405),(.64,.14,x0,.405))];ring(m,'black',.05,.004,(.35,.87,z+.002),IRU,n=22,q=5,rx=pi/2);cy(m,'steel',.045,.004,(.35,.87,z-.002),(.85,.85,.80),rx=pi/2,n=22);pbx(m,'black',.003,.035,.002,(.355,.88,z+.004),IRU);[bar(m,x,y,z+.004,l,mat='steel') for x,y,l in((.35,.60,.16),(.35,.475,.16),(x0,.475,.30))];bar(m,.19,.86,z+.004,.14,vert=True,mat='steel')
    [(cy(m,'black',.017,.030,(x0-.24+.12*i,.70,z-.012),IRU,rx=pi/2,n=14)) for i in range(5)];T(m,'brass',[(x0-.32,.735,z+.006),(x0,.735,z+.006),(x0+.32,.735,z+.006)],.007,7,GD0);bxu(m,'gloss',.68,.30,.022,x0,.85,-d/2+.016);bxu(m,'gloss',.68,.018,.17,x0,1.15,-d/2+.09);return m
def tufrg():   # an early electric refrigerator on legs, its round works on top
    m=M();w,d=.72,.62;[bxu(m,'gloss',.055,.24,.055,a*(w/2-.03),0,b*(d/2-.03)) for a in(-1,1) for b in(-1,1)];BW(m,'gloss',w,1.10,d-.05,(0,.79,-.02),r=.018,seg=.2);[bxu(m,'gloss',W,1.02,.045,x,.28,d/2-.038) for W,x in((w-.05,0),)];[(bxu(m,'steel',.05,.085,.020,-w/2+.055,y,d/2-.012,(.75,.75,.73))) for y in(.40,1.10)];bxu(m,'steel',.030,.15,.030,w/2-.075,.74,d/2-.012,(.75,.75,.73));T(m,'steel',[(w/2-.075,.80,d/2+.02),(w/2-.12,.80,d/2+.035),(w/2-.19,.795,d/2+.025)],.010,8,(.75,.75,.73),k=4);bxu(m,'gloss',w+.02,.025,d-.02,0,1.34,-.02);cy(m,'gloss',.215,.235,(0,1.385,-.02),n=40);L(m,'gloss',[(0,.05),(.12,.045),(.20,.018),(.217,0),(0,0)],(0,1.62,-.02),n=40)
    [ring(m,'gloss',.222,.007,(0,y,-.02),n=40,q=5) for y in np.linspace(1.41,1.60,7)];[T(m,'steel',[(.20*np.cos(a),1.365,-.02+.20*np.sin(a)),(.20*np.cos(a),1.39,-.02+.20*np.sin(a))],.012,6,(.6,.6,.6)) for a in np.arange(4)*pi/2+.7];return m
def tubas(k=0):   # base cabinet: plank doors, iron hinges, a slab of oak
    m=M();w,h,d=(.80,.90,.60);bxu(m,'gloss',w,h-.14,d-.03,0,.10,-.01);bxu(m,'black',w-.02,.10,d-.09,0,0,-.03,(.10,.09,.08));bxu(m,'walnut',w,.040,d+.02,0,h-.040,.0,OL0);z=d/2-.022
    if k:
        y=.115
        for hh in(.29,.25,.17):pbx(m,'gloss',w-.02,hh-.012,.020,(0,y+hh/2,z),(1,1,1));[(T(m,'black',[(s*w*.25-.05,y+hh*.56,z+.010),(s*w*.25-.045,y+hh*.44,z+.034),(s*w*.25+.045,y+hh*.44,z+.034),(s*w*.25+.05,y+hh*.56,z+.010)],.0055,6,IRU,k=4)) for s in(-1,1)];y+=hh
        return m
    pbx(m,'gloss',w-.02,.145,.020,(0,h-.125,z),(1,1,1));T(m,'black',[(-.05,h-.115,z+.010),(-.045,h-.135,z+.034),(.045,h-.135,z+.034),(.05,h-.115,z+.010)],.0055,6,IRU,k=4)
    for s in(-1,1):
        W=w/2-.012;[pbx(m,'gloss',W/3-.005,h-.32,.020,(s*(w/4)+(i-1)*W/3,.11+(h-.32)/2,z),(1,1,1)) for i in range(3)];[hg0(m,s*(w/2-.012),y,z+.011,.25,-s) for y in(.21,.58)];ring(m,'black',.018,.0035,(s*.045,.47,z+.020),IRU,n=14,q=5,rx=pi/2);cy(m,'black',.013,.004,(s*.045,.49,z+.010),IRU,rx=pi/2,n=10)
    return m
def tusnk():   # wide enamel sink with a drainboard on turned legs
    m=M();w,d,h=1.25,.58,.90;sinkw(m,.56,.40,h,-.26,.02) if 0 else None;x0=-.28;bw,bd=.56,.42;y=h-.20
    [bxu(m,'ceramic',W,.20,D,x,y,z,(.95,.94,.90)) for W,D,x,z in((.067,d,-w/2+.0335,0),(.03,d,x0+bw/2+.015,0),(bw+.02,.05,x0,d/2-.025),(bw+.02,.11,x0,-d/2+.055))];bxu(m,'ceramic',bw+.02,.03,bd+.02,x0,y-.02,.03,(.95,.94,.90));cy(m,'steel',.028,.005,(x0,y+.010,.03),(.6,.6,.6),n=16);W=w/2-(x0+bw/2+.03);xc=x0+bw/2+.03+W/2;bxu(m,'ceramic',W,.045,d,xc,h-.045,0,(.95,.94,.90));[pbx(m,'ceramic',.012,.006,d-.16,(xc-W/2+.05+i*.055,h+.002,.03),(.90,.89,.85)) for i in range(int((W-.06)/.055))]
    bxu(m,'ceramic',w,.24,.035,0,h,-d/2+.018,(.95,.94,.90));[(T(m,'steel',[(x0+s*.10,h+.12,-d/2+.035),(x0+s*.10,h+.12,-d/2+.085)],.012,8,(.72,.72,.70)),[pbx(m,'steel',a,b,.010,(x0+s*.10,h+.12,-d/2+.092),(.72,.72,.70)) for a,b in((.055,.010),(.010,.055))]) for s in(-1,1)];T(m,'steel',[(x0,h+.12,-d/2+.035),(x0,h+.16,-d/2+.10),(x0,h+.15,-d/2+.22),(x0,h+.10,-d/2+.235)],.012,9,(.72,.72,.70),k=5);T(m,'steel',[(x0-.10,h+.12,-d/2+.06),(x0+.10,h+.12,-d/2+.06)],.010,8,(.72,.72,.70))
    [L(m,'gloss',[(0,0),(.022,0),(.030,.03),(.020,.07),(.034,.30),(.028,.52),(.040,.60),(.040,y-.0),(.040,y+(a>0)*.156),(0,y+(a>0)*.156)],(a*(w/2-.07),0,d/2-.07),n=14) for a in(-1,1)];[bxu(m,'gloss',.05,y+(a>0)*.156,.05,a*(w/2-.07),0,-d/2+.05) for a in(-1,1)];T(m,'steel',[(x0,y-.01,.03),(x0,y-.20,.03),(x0,y-.28,-.02),(x0,y-.20,-.10),(x0,y-.20,-d/2+.03)],.020,9,(.62,.62,.60),k=5);return m
def tuupr():   # wall cupboard with leaded doors
    m=M();w,h,d=.80,.78,.34;[bxu(m,'gloss',.024,h,d-.03,s*(w/2-.012),0,d/2-.015) for s in(-1,1)];[bxu(m,'gloss',w-.04,.024,d-.03,0,y,d/2-.015) for y in(0,.36,h-.024)];bxu(m,'gloss',w-.04,h-.02,.012,0,.01,.006,(.94,.94,.94));bxu(m,'walnut',w+.05,.04,d+.02,0,h,d/2,OKU)
    for s in(-1,1):x=s*w/4;W=w/2-.008;[bxu(m,'gloss',.05,h-.008,.022,x+q*(W/2-.025),.004,d-.022) for q in(-1,1)];[bxu(m,'gloss',W-.10,.05,.0218,x,y,d-.022) for y in(.004,h-.054)];ld0(m,W-.10,h-.108,x,.054,d-.022,3,5);ring(m,'black',.016,.0035,(s*.035,.24,d-.002),IRU,n=14,q=5,rx=pi/2)
    for y,k in((.024,0),(.384,1)):
        for i in range(4):L(m,'ceramic',[(0,0),(.045,0),(.060,.055),(.056,.055),(.042,.006),(0,.006)] if k else [(0,0),(.030,0),(.036,.085),(.033,.085),(.028,.006),(0,.006)],(-.27+.18*i,y,.15),((.93,.93,.92),(.62,.74,.80))[i%2],n=18)
    return m
def tuhod():   # copper hood under an oak beam
    m=M();w,h,d=1.05,.62,.52;P=[(-w/2,0,.0),(w/2,0,0),(w/2,0,d),(-w/2,0,d)];q=[(-w*.36,h,0),(w*.36,h,0),(w*.36,h,d*.55),(-w*.36,h,d*.55)];CO=(.72,.40,.24);B_=[(-w/2,.10,0),(w/2,.10,0),(w/2,.10,d),(-w/2,.10,d)]
    for a,b in((0,1),(1,2),(2,3),(3,0)):
        V=np.array([B_[a],B_[b],q[b],q[a]],float);n=np.cross(V[1]-V[0],V[2]-V[0]);c=V.mean(0)-np.array([0,.3,d*.4]);F=np.array([[0,1,2],[0,2,3]]);n/=np.linalg.norm(n);s=1 if n@c>0 else -1;m.add('brass',V,F if s>0 else F[:,::-1],V[:,:2],CO,np.tile(n*s,(4,1)))
    [T(m,'brass',[B_[i],q[i]],.007,6,CO) for i in(2,3)];bxu(m,'walnut',w+.08,.12,.06,0,0,d-.0,OKU);[bxu(m,'walnut',.06,.12,d,s*(w/2+.01),0,d/2,OKU) for s in(-1,1)];nl0(m,[(x,.125,d+.012) for x in np.linspace(-w/2+.05,w/2-.05,15)],.007,'brass',CO);pbx(m,'black',w-.06,.004,d-.06,(0,.09,d/2),(.10,.09,.08));[ro0(m,x,.06,d+.031,.030,OL0,OD0) for x in(-.30,0,.30)];return m
def tuisl():   # work table: thick top, melon legs, a shelf for bowls
    m=M();w,d,h=1.45,.75,.90;bxu(m,'walnut',w,.065,d,0,h-.065,0,OL0,r=.008);bxu(m,'walnut',w-.14,.15,d-.14,0,h-.215,0,OKU);[ml0(m,a*(w/2-.13),b*(d/2-.13),h-.215,.062) for a in(-1,1) for b in(-1,1)];[pbx(m,'walnut',w-.20,.022,.085,(0,.17,z),OKU) for z in np.linspace(-d/2+.14,d/2-.14,6)];[pn0(m,.52,.125,s*.32,h-.203,d/2-.068,fold=False,fr=.020) for s in(-1,1)];r=[(0,0),(.09,0),(.15,.07),(.17,.12),(.163,.12),(.14,.07),(.085,.010),(0,.010)];[L(m,'ceramic',[(a*q,b*q) for a,b in r],(x,.182,0),C,n=30) for x,q,C in((-.40,1.1,(.80,.66,.44)),(.02,.95,(.93,.92,.88)),(.38,.80,(.50,.62,.66)))];return m
# ---------- dishes and food
def tutea():   # teapot shaped like a cottage, with two cups
    m=M();bxu(m,'ceramic',.15,.085,.105,0,0,0,(.94,.90,.80));[pbx(m,'ceramic',.006,.085,.002,(x,.0425,.0532),(.30,.18,.10)) for x in(-.070,-.035,.035,.070)];[pbx(m,'ceramic',.148,.006,.002,(0,y,.0534),(.30,.18,.10)) for y in(.004,.050,.082)];upr(m,'ceramic',[(-.013,0),(.013,0),(.013,.036),(0,.046),(-.013,.036)],.052,.004,(.45,.17,.13),.0);[pbx(m,'ceramic',.022,.020,.003,(s*.052,.066,.0535),(.75,.82,.84)) for s in(-1,1)]
    P=np.array([[-.090,.082,.064],[.090,.082,.064],[.070,.135,0],[-.070,.135,0],[-.090,.082,-.064],[.090,.082,-.064]]);
    for f in([0,1,2,3],[5,4,3,2],[1,5,2],[4,0,3]):V=P[f];n=np.cross(V[1]-V[0],V[2]-V[0]);n/=np.linalg.norm(n);m.add('ceramic',V,np.array([[0,i,i+1] for i in range(1,len(f)-1)]),V[:,:2],(.62,.42,.22),np.tile(n,(len(f),1)))
    bxu(m,'ceramic',.022,.045,.022,.0,.125,0,(.70,.34,.24));T(m,'ceramic',[(-.074,.035,0),(-.105,.050,0),(-.122,.088,0)],.011,9,(.94,.90,.80),k=4);T(m,'ceramic',[(.074,.075,0),(.112,.078,0),(.118,.040,0),(.076,.020,0)],.007,8,(.30,.18,.10),k=5)
    for x,z in((-.10,.14),(.10,.15)):L(m,'ceramic',[(0,0),(.030,0),(.062,.010),(.060,.013),(.030,.006),(0,.006)],(x,0,z),(.94,.91,.83),n=24);L(m,'ceramic',[(0,.006),(.018,.006),(.034,.040),(.037,.056),(.034,.056),(.030,.040),(0,.014)],(x,0,z),(.94,.91,.83),n=22);cy(m,'ceramic',.032,.002,(x,.045,z),(.45,.24,.10),n=20);T(m,'ceramic',[(x+.035,.046,z),(x+.056,.042,z),(x+.050,.022,z),(x+.028,.022,z)],.0035,6,(.94,.91,.83),k=4)
    return m
def tupew():   # pewter jug and two mugs
    m=M();L(m,'steel',[(0,0),(.055,0),(.060,.008),(.050,.018),(.070,.070),(.066,.120),(.042,.170),(.048,.215),(.044,.215),(.036,.17),(0,.10)],(0,0,0),PW0,n=32);T(m,'steel',[(.044,.200,0),(.100,.195,0),(.108,.120,0),(.066,.070,0)],.007,8,PW0,k=5);T(m,'steel',[(-.040,.205,0),(-.066,.222,0)],.012,8,PW0);[ring(m,'steel',r,.0022,(0,y,0),PW0,n=30,q=4) for r,y in((.0705,.085),(.0445,.165))]
    for x,z in((-.14,.07),(.15,.09)):L(m,'steel',[(0,0),(.044,0),(.046,.010),(.040,.018),(.036,.100),(.039,.106),(.035,.106),(.032,.018),(0,.012)],(x,0,z),PW0,n=26);T(m,'steel',[(x+.036,.088,z),(x+.074,.084,z),(x+.072,.034,z),(x+.039,.026,z)],.0055,7,PW0,k=5)
    return m
def tusco2():   # scones with jam and cream
    m=M();L(m,'ceramic',[(0,0),(.08,0),(.150,.012),(.148,.016),(.08,.007),(0,.007)],(0,0,0),(.93,.93,.92),n=36);[ring(m,'ceramic',.142,.002,(0,.0152,0),BL0,n=36,q=4)];r=np.random.default_rng(3)
    for i,(x,y,z) in enumerate(((-.055,.010,.040),(.055,.010,.045),(0,.010,-.055),(-.075,.010,-.030),(.002,.050,-.002))):L(m,'bake' if 0 else 'matte',[(0,0),(.034,0),(.036,.012),(.034,.022),(.037,.034),(.028,.043),(0,.045)],(x,y,z),(.86,.66,.38),n=16,sm=1);[S(m,'matte',.0045,(x+.026*np.cos(a),y+.034+.004*np.sin(a*3),z+.026*np.sin(a)),(.20,.09,.07),n=6) for a in r.uniform(0,6.3,4)]
    for x,C,c in((-.215,(.62,.08,.10),.030),(.215,(.96,.93,.84),.036)):L(m,'ceramic',[(0,0),(.030,0),(.046,.020),(.044,.040),(.040,.040),(.038,.020),(0,.008)],(x,0,.02),(.93,.93,.92),n=24);L(m,'gloss' if x<0 else 'matte',[(0,0),(.039,0),(.028,.010),(.010,.012 if x<0 else .026),(0,.014 if x<0 else .030)],(x,.030,.02),C,n=20,sm=1);T(m,'steel',[(x,.045,.02),(x+.035,.075,.04),(x+.060,.100,.055)],.003,6,PW0)
    return m
def tupie():   # apple pie with a woven top
    m=M();L(m,'steel',[(0,0),(.105,0),(.140,.034),(.150,.036),(.150,.040),(.138,.040),(.10,.006),(0,.006)],(0,0,0),(.70,.70,.68),n=36);L(m,'matte',[(0,.010),(.120,.010),(.133,.036),(.10,.046),(0,.050)],(0,0,0),(.70,.42,.15),n=32);n=26;[S(m,'matte',.0165,(.139*np.cos(a),.044,.139*np.sin(a)),(.84,.62,.34),sy=.62,n=8) for a in np.arange(n)*2*pi/n]
    for k in range(2):
        for i in range(-3,4):
            q=i*.036;l=np.sqrt(max(0,.134**2-q*q));P=[(t*l,.050+.006*(1-t*t)+(.004 if (j+i+k)%2 else .0),q) for j,t in enumerate(np.linspace(-1,1,9))];P=P if not k else [(z,y,x) for x,y,z in P]
            for a,b in zip(P[:-1],P[1:]):beam(m,'matte',a,b,.017,.005,(.86,.64,.35))
    return m
def turst():   # roast chicken with potatoes and rosemary on a platter
    m=M();Q=[(.23*np.cos(t),.155*np.sin(t)) for t in np.linspace(0,2*pi,41)[:-1]];slab(m,'ceramic',Q,0,.012,(.93,.93,.92),.004);T(m,'ceramic',[(a*.97,.014,b*.97) for a,b in Q+Q[:1]],.0045,5,BL0);C=(.66,.34,.12);S(m,'gloss',.085,(0,.068,0),C,sx=1.30,sy=.72,n=20);S(m,'gloss',.055,(-.050,.082,0),(.70,.38,.14),sx=1.2,sy=.75,n=16)
    for s in(-1,1):T(m,'gloss',[(.030,.060,s*.060),(.090,.075,s*.066),(.128,.060,s*.050)],.027,10,C);T(m,'matte',[(.128,.060,s*.050),(.165,.052,s*.038)],.008,7,(.90,.84,.70));S(m,'matte',.012,(.170,.052,s*.037),(.92,.86,.74),n=8);T(m,'gloss',[(-.060,.070,s*.055),(-.030,.050,s*.088),(-.075,.040,s*.080)],.016,8,C,k=4)
    for i in range(12):a=i*2*pi/12+.1;x,z=.178*np.cos(a),.112*np.sin(a);S(m,'matte',.021,(x,.026,z),((.86,.68,.34),(.80,.58,.26))[i%2],sx=1.2,sy=.85,n=9)
    [leaf(m,(.19*np.cos(a),.030,.12*np.sin(a)),a+1,.9,.05,.008,(.25,.36,.20),droop=.2,nt=2) for a in np.arange(14)*.45];return m
# ---------- bathroom
def tutub():   # built-in tub with a paneled oak side
    m=M();w,d,h=1.70,.78,.56;bxu(m,'walnut',w,h-.05,.04,0,0,d/2-.03,tuple(c*.8 for c in OKU));[pn0(m,(w-.06)/5,h-.14,(i-2)*(w-.06)/5,.07,d/2-.006,k=None) for i in range(5)];bxu(m,'walnut',w+.0,.06,.02,0,0,d/2-.004,OKU);[bxu(m,'ceramic',W,.055,D,x,h-.055,z,(.95,.94,.90),r=.012) for W,D,x,z in((w+.02,.10,0,d/2-.04),(w+.02,.12,0,-d/2+.06),(.14,d-.20,-w/2+.07,-.0),(.14,d-.20,w/2-.07,0))]
    k=32;t=np.linspace(0,2*pi,k+1)[:-1];R=lambda a,b,y:np.array([(np.sign(np.cos(q))*abs(np.cos(q))**.55*a,y,np.sign(np.sin(q))*abs(np.sin(q))**.55*b+.01) for q in t]);A=[R(w/2-.13,d/2-.09,h-.004),R(w/2-.17,d/2-.11,h-.10),R(w/2-.24,d/2-.15,.14),R(w/2-.34,d/2-.22,.09)];V=np.concatenate(A+[[[0,.09,.01]]]);j=np.arange(k);j2=(j+1)%k;F=np.concatenate([np.r_[np.c_[a*k+j,a*k+j2,(a+1)*k+j2],np.c_[a*k+j,(a+1)*k+j2,(a+1)*k+j]] for a in range(3)]+[np.c_[3*k+j,3*k+j2,np.full(k,4*k)]]);N=smooth(V,F);F,N=(F,N) if N[4*k,1]>0 else (F[:,::-1],-N);m.add('ceramic',V,F,V[:,[0,2]],(.95,.94,.90),N)
    P=R(w/2-.185,d/2-.12,.36);m.add('water',np.r_[P,[[0,.36,.01]]],(lambda f:f)(np.c_[j2,j,np.full(k,k)]),np.r_[P,[[0,.36,.01]]][:,[0,2]],(.72,.86,.86),np.tile((0,1.,0),(k+1,1)));x=w/2-.09;[(T(m,'steel',[(x,h,z),(x,h+.07,z)],.012,8,(.74,.74,.72)),[pbx(m,'steel',a,.010,b,(x,h+.075,z),(.74,.74,.72)) for a,b in((.06,.010),(.010,.06))]) for z in(-.10,.12)];T(m,'steel',[(x,h,.01),(x,h+.12,.01),(x-.05,h+.15,.01),(x-.13,h+.13,.01)],.014,9,(.74,.74,.72),k=5);return m
def tuvan():   # washstand: linen folds, a stone top, a pewter bowl
    m=M();w,d,h=.78,.52,.84;bxu(m,'walnut',w-.02,h-.12,d-.03,0,.08,-.01,tuple(c*.8 for c in OKU));bxu(m,'walnut',w,.08,d-.01,0,0,0,OKU);[pn0(m,w/2-.016,h-.14,s*(w/4-.004),.09,d/2-.018,k=-s) for s in(-1,1)];bxu(m,'matte',w+.03,.045,d+.02,0,h-.045,0,STU);L(m,'steel',[(0,0),(.09,0),(.17,.05),(.205,.115),(.200,.118),(.165,.056),(.08,.010),(0,.010)],(0,h,.03),PW0,n=36);ring(m,'steel',.203,.005,(0,h+.116,.03),PW0,n=36,q=5);cy(m,'black',.018,.003,(0,h+.011,.03),IRU,n=12)
    T(m,'black',[(0,h,-.20),(0,h+.24,-.20),(0,h+.27,-.16),(0,h+.24,-.08)],.012,9,IRU,k=5);[(T(m,'black',[(s*.11,h,-.20),(s*.11,h+.05,-.20)],.010,7,IRU),pbx(m,'black',.05,.010,.010,(s*.11,h+.055,-.20),IRU),pbx(m,'black',.010,.010,.05,(s*.11,h+.055,-.20),IRU)) for s in(-1,1)];bxu(m,'matte',w+.03,.10,.02,0,h,-d/2,STU);return m
def tutoi():   # toilet with an oak seat and an oak tank high on brackets
    m=M();L(m,'ceramic',[(0,0),(.12,0),(.125,.03),(.09,.09),(.10,.22),(.175,.36),(.185,.385),(.15,.385),(.10,.30),(0,.26)],(0,0,.10),(.95,.94,.90),n=32);cy(m,'water',.11,.003,(0,.30,.10),(.75,.87,.88),n=24);bxu(m,'ceramic',.18,.34,.20,0,.0,-.10,(.95,.94,.90),r=.03);t=np.linspace(0,2*pi,37)[:-1];o=M();[T(o,'walnut',[(.155*np.cos(a),0,.175*np.sin(a)) for a in np.linspace(0,2*pi,33)],.024,8,OKU)];m.merge(o,(0,.402,.10));o=M();slab(o,'walnut',[(.18*np.cos(a),.20*np.sin(a)) for a in t],0,.022,OKU,.006);m.merge(o,(0,.62,-.115),rx=pi/2+.12);bxu(m,'walnut',.24,.03,.05,0,.39,-.09,OKU)
    y=1.62;z=-.16;bxu(m,'walnut',.50,.32,.19,0,y,z,tuple(c*.85 for c in OKU));pn0(m,.50,.32,0,y,z+.098,k=None);bxu(m,'walnut',.55,.035,.23,0,y+.32,z+.01,OKU);[T(m,'black',[(s*.17,y-.16,z-.08),(s*.17,y-.02,z-.06),(s*.17,y-.008,z+.08)],.008,7,IRU,k=4) for s in(-1,1)];T(m,'brass',[(0,.40 if 0 else .36,-.18),(0,1.0,-.18),(0,y,-.17)],.018,10,GD0);T(m,'black',[(.27,y+.24,z+.02),(.29,y+.24,z+.05)],.006,6,IRU);T(m,'brass',[(.29,y+.24,z+.05),(.29,1.05,z+.05)],.0022,4,GD0);L(m,'walnut',[(0,0),(.012,.006),(.015,.03),(.008,.075),(0,.08)],(.29,.97,z+.05),OKU,n=10);return m
def tumdc():m=M();w,h,d=.52,.70,.15;bxu(m,'walnut',w,h,d-.02,0,0,d/2-.01,tuple(c*.85 for c in OKU));[bxu(m,'walnut',.06,h,.022,s*(w/2-.03),0,d-.012,OKU) for s in(-1,1)];[bxu(m,'walnut',w-.12,.06,.0218,0,y,d-.012,OKU) for y in(0,h-.06)];pbx(m,'mirror',w-.12,h-.12,.004,(0,h/2,d-.008),(1,1,1));bxu(m,'walnut',w+.05,.035,d+.02,0,h,d/2,OKU);upr(m,'walnut',[(-w/2,h+.035),(w/2,h+.035),(w*.22,h+.065),(0,h+.11),(-w*.22,h+.065)],d-.04,.024,OKU,.004);ro0(m,0,h+.066,d-.015,.022,OL0,OD0);[hg0(m,-w/2+.004,y,d,.11,1) for y in(.12,h-.12)];return m
# ---------- small things
def tucan():m=M();[(L(m,'black',[(0,0),(.055,0),(.058,.008),(.020,.022),(.010,.035),(.009,h-.02),(.026,h-.006),(.027,h),(0,h)],(x,0,z),IRU,n=20),cndl(m,x,h,z,.11,.011)) for x,z,h in((-.075,0,.24),(.075,.02,.18))];return m
def tubok():   # an open book on a carved stand
    m=M();w,d=.44,.30;o=M();bxu(o,'walnut',w,.016,d,0,0,0,OKU);bxu(o,'walnut',w,.030,.018,0,.016,d/2-.010,OKU);pbx(o,'leather',w-.05,.006,d-.05,(0,.019,-.01),(.36,.13,.11))
    for s in(-1,1):
        X=np.linspace(0,.185,9);Y=.026+.022*np.sin(np.clip(X/.185,0,1)*pi)**.7*np.exp(-X*4)+.004;V=np.r_[np.c_[s*X,Y,0*X-.125],np.c_[s*X,Y,0*X+.105]];j=np.arange(8);F=np.r_[np.c_[j,j+9,j+10],np.c_[j,j+10,j+1]];N=smooth(V,F);F,N=(F,N) if N[:,1].mean()>0 else (F[:,::-1],-N);o.add('paper',V,F,V[:,[0,2]],(.90,.85,.73),N);[pbx(o,'paper',.115 if i%5 else .07,.0004,.0035,(s*.105,.0415-.000*i,-.095+.0135*i),(.35,.28,.22)) for i in range(14)];pbx(o,'paper',.030,.0008,.030,(s*.062,.0420,-.088),RSU if s<0 else BL0)
    pbx(o,'cord',.006,.0010,.27,(.004,.040,.02),RSU);m.merge(o,(0,.055,0),rx=.42);[bxu(m,'walnut',.022,.10,.20,s*.16,0,-.03,OKU) for s in(-1,1)] if 0 else [T(m,'walnut',[(s*.16,0,-.13),(s*.16,.10,-.10),(s*.16,.03,.12)],.010,7,OKU) for s in(-1,1)];return m
def tuumb():   # a leather bucket for umbrellas and walking sticks
    m=M();L(m,'leather',[(0,0),(.115,0),(.135,.50),(.129,.50),(.108,.012),(0,.012)],(0,0,0),(1,1,1),n=30);[ring(m,'brass',r,.007,(0,y,0),GD0,n=30,q=5) for r,y in((.117,.02),(.136,.495))];nl0(m,[(.1235*np.cos(a),.12,.1235*np.sin(a)) for a in np.arange(16)*pi/8],.005)
    for i,(x,z,a,b) in enumerate(((.04,.03,.10,.06),(-.05,.02,-.12,.05),(0,-.05,.03,-.10))):
        o=M()
        if i<2:L(o,'cotton',[(0,.03),(.010,.05),(.030,.42),(.026,.60),(.010,.66),(0,.66)],(0,0,0),((.13,.14,.18),(.36,.12,.12))[i],n=12);T(o,'walnut',[(0,.02,0),(0,.70,0)],.007,7,OKU);T(o,'walnut',[(0,.70,0),(0,.80,0),(.02,.85,0),(.06,.85,0),(.075,.80,0)],.011,8,OL0,k=5)
        else:T(o,'walnut',[(0,.02,0),(0,.86,0)],.010,8,OD0);S(o,'brass',.024,(0,.875,0),GD0,n=10)
        m.merge(o,(x,0,z),rz=-a,rx=b)
    return m
def tuchs():   # chess set, the pieces plain and turned
    m=M();s=.42;bxu(m,'walnut',s+.05,.030,s+.05,0,0,0,OKU);q=s/8;[pbx(m,'walnut',q,.002,q,(-s/2+q*(i+.5),.031,-s/2+q*(j+.5)),(.74,.56,.36) if (i+j)%2 else (.20,.12,.07)) for i in range(8) for j in range(8)];H=[.056,.060,.068,.088,.096,.068,.060,.056]
    B0=[(0,0),(.016,0),(.016,.006),(.009,.012),(.006,.030)]
    def pc(x,z,k,C):
        h=[.045,.052,.058,.064,.078,.084][k];P=[(a,b) for a,b in B0]+[(.0055,h*.68),(.011,h*.72),(.006,h*.76)];L(m,'walnut',P+[(.004,h*.77),(0,h*.77)],(x,.032,z),C,n=10)
        if k==0:S(m,'walnut',.0095,(x,.032+h*.86,z),C,n=8)
        elif k==1:cy(m,'walnut',.011,.014,(x,.032+h*.74,z),C,n=10);[pbx(m,'walnut',.005,.005,.005,(x+.008*np.cos(a),.032+h*.74+.016,z+.008*np.sin(a)),C) for a in np.arange(4)*pi/2]
        elif k==2:T(m,'walnut',[(x,.032+h*.74,z-.003),(x,.032+h*.92,z-.006),(x,.032+h*1.0,z+.002),(x,.032+h*.90,z+.014)],.0065,7,C,k=4)
        elif k==3:L(m,'walnut',[(0,0),(.008,.004),(.009,.010),(.003,.021),(0,.022)],(x,.032+h*.76,z),C,n=10)
        else:L(m,'walnut',[(0,0),(.007,0),(.012,.014),(.008,.015),(0,.016 if k==5 else .021)],(x,.032+h*.77,z),C,n=10);k==5 and S(m,'walnut',.005,(x,.032+h*.77+.021,z),C,n=6)
    W_,B_=(.86,.72,.50),(.16,.09,.055);O_=[1,2,3,4,5,3,2,1];mv={3:2,4:2}
    for i in range(8):x=-s/2+q*(i+.5);pc(x,-s/2+q*.5,O_[i],B_);pc(x,s/2-q*.5,O_[i],W_);pc(x,-s/2+q*(1.5+(1 if i==4 else 0)*1),0,B_);pc(x,s/2-q*(1.5+(2 if i==3 else 0)),0,W_)
    return m
def tudog():   # a cast-iron terrier that holds a door open
    m=M();C=(.07,.07,.075);bxu(m,'black',.24,.018,.09,0,0,0,(.16,.24,.16));T(m,'black',[(-.070,.115,0),(-.02,.118,0),(.045,.120,0)],.047,12,C);S(m,'black',.047,(-.072,.115,0),C,n=12);S(m,'black',.050,(.045,.122,0),C,n=12);[T(m,'black',[(x,.085,z),(x,.018,z)],.017,8,C) for x in(-.075,.055) for z in(-.022,.022)];T(m,'black',[(.055,.140,0),(.075,.185,0)],.036,10,C);BW(m,'black',.095,.050,.052,(.105,.205,0),C,r=.014,seg=.03);BW(m,'black',.045,.045,.044,(.140,.180,0),C,r=.012,seg=.03) if 0 else [T(m,'black',[(.135,.190,z),(.142,.158,z)],.012,7,C) for z in(-.012,.012)]
    for s in(-1,1):L(m,'black',[(0,0),(.012,0),(.008,.022),(0,.036)],(.076,.226,s*.017),C,n=8);S(m,'gloss',.0045,(.118,.219,s*.026),(.85,.72,.40),n=6)
    S(m,'gloss',.009,(.155,.207,0),(.02,.02,.02),n=8);T(m,'black',[(-.108,.140,0),(-.128,.180,0),(-.126,.205,0)],.012,8,C,k=4);ring(m,'leather',.040,.007,(.066,.170,0),(.55,.14,.12),n=20,q=6);return m
def turad():   # radio in an arched oak case
    m=M();w,d,h=.40,.24,.48;Q=[(-w/2,0),(w/2,0),(w/2,h*.50)]+[(w/2*u,h*.50+h*.50*(1-abs(u)**1.7)) for u in np.linspace(.88,-.88,15)]+[(-w/2,h*.50)];upr(m,'walnut',Q,-d/2,d,OKU,.008);bxu(m,'walnut',w+.03,.022,d+.03,0,0,0,OKU);z=d/2+.001;P=[(a*.72,b*.80+.105) for a,b in arc0(w*.92,h*.62,.13,8)];upr(m,'cotton',P[::-1],z-.002,.003,(.72,.56,.30),0);T(m,'walnut',[(a,b,z+.004) for a,b in P+P[:1]],.0075,6,OL0);[T(m,'walnut',[(s*.072,.108,z+.004),(s*.072,.40 if 0 else .385,z+.004)],.007,6,OKU) for s in(-1,1)];T(m,'walnut',[(0,.108,z+.004),(0,.435,z+.004)],.007,6,OKU);ro0(m,0,.31,z+.009,.040,OL0,OD0)
    pbx(m,'glow',.090,.030,.003,(0,.074,z+.001),(1,.78,.42));T(m,'brass',[(-.047,.058,z+.003),(.047,.058,z+.003),(.047,.090,z+.003),(-.047,.090,z+.003),(-.047,.058,z+.003)],.003,5,GD0);[(cy(m,'black',.017,.020,(x,.062,z),(.12,.07,.05),rx=pi/2,n=14)) for x in(-.115,.115)];cy(m,'black',.012,.018,(0,.038,z),(.12,.07,.05),rx=pi/2,n=12);return m
def tugrm():   # cabinet phonograph with its lid up
    m=M();w,d,h=.52,.54,1.02;bxu(m,'walnut',w,h-.10,d,0,.10,0,tuple(c*.85 for c in OKU));[bxu(m,'walnut',.06,.10,.06,a*(w/2-.03),0,b*(d/2-.03),OKU) for a in(-1,1) for b in(-1,1)];[pn0(m,w/2-.012,.42,s*(w/4-.002),.12,d/2+.004,k=-s) for s in(-1,1)];pbx(m,'cotton',w-.08,.36,.004,(0,.76,d/2+.002),(.66,.50,.26));[tw0(m,x,d/2+.010,.58,.94,.012,OKU,1) for x in np.linspace(-w/2+.05,w/2-.05,5)];[bxu(m,'walnut',w,.03,.02,0,y,d/2+.004,OKU) for y in(.55,.94)];bxu(m,'walnut',w+.02,.025,d+.02,0,h-.025,0,OKU);pbx(m,'cotton',w-.06,.003,d-.06,(0,h+.001,0),(.20,.30,.22))
    cy(m,'cotton',.150,.014,(-.02,h+.010,.02),(.18,.30,.22),n=36);cy(m,'gloss',.140,.004,(-.02,h+.024,.02),(.03,.03,.03),n=36);[ring(m,'gloss',r,.0012,(-.02,h+.028,.02),(.10,.10,.10),n=36,q=4) for r in(.075,.095,.115,.132)];cy(m,'gloss',.044,.001,(-.02,h+.028,.02),(.62,.18,.14),n=24);S(m,'steel',.006,(-.02,h+.031,.02),PW0,n=8);T(m,'brass',[(.19,h+.02,-.20),(.19,h+.075,-.20),(.17,h+.080,-.06),(.075,h+.075,.055)],.011,9,GD0,k=5);cy(m,'brass',.028,.018,(.070,h+.060,.065),GD0,rx=pi/2+.4,n=18);T(m,'steel',[(.068,h+.052,.070),(.062,h+.030,.075)],.0016,4,PW0)
    o=M();bxu(o,'walnut',w+.02,.05,d+.02,0,0,-d/2,OKU);pn0(o,.001,.001,9,9,9) if 0 else None;m.merge(o,(0,h+.01,-d/2),rx=-1.30-.0) if 0 else (lambda q:(bxu(q,'walnut',w+.02,d,.045,0,0,0,OKU),m.merge(q,(0,h+.004,-d/2+.03),rx=-.16)))(M());T(m,'steel',[(w/2,.80,0),(w/2+.05,.80,0),(w/2+.055,.70,0),(w/2+.11,.70,0)],.007,7,PW0,k=3);cy(m,'walnut',.012,.05,(w/2+.075,.70,0),OD0,rz=-pi/2,n=10);return m
def tutrk():   # iron-bound trunk
    m=M();w,d,h=.90,.50,.42;bxu(m,'leather',w,h,d,0,0,0);k=14;t=np.linspace(0,pi,k+1);V=np.concatenate([[[s*w/2,h+.15*np.sin(a),d/2*np.cos(a)] for a in t] for s in(-1,1)]);j=np.arange(k);F=np.r_[np.c_[j,j+1,j+k+2],np.c_[j,j+k+2,j+k+1]];N=np.tile(np.c_[0*t,np.sin(t),np.cos(t)*.6],(2,1));N/=np.linalg.norm(N,axis=1,keepdims=True);e=np.cross(V[F[7,1]]-V[F[7,0]],V[F[7,2]]-V[F[7,0]])@N[7];m.add('leather',V,F if e>0 else F[:,::-1],np.c_[V[:,0],np.r_[t,t]*.2],(1,1,1),N)
    for s in(-1,1):E=[(-a[2],a[1]) for a in V[:k+1]];o=M();upr(o,'leather',E[::-1] if E[0][0]>E[-1][0] else E,-.004,.004,(1,1,1),0);m.merge(o,(s*w/2,0,0),ry=pi/2)
    for x in(-w*.36,0,w*.36):T(m,'black',[(x,.0,d/2+.003)]+[(x,h+.153*np.sin(a),(d/2+.003)*np.cos(a)) for a in t]+[(x,0,-d/2-.003)],.009,5,IRU);nl0(m,[(x+q*.0,y,d/2+.011) for y in np.linspace(.05,h-.03,5) for q in(0,)],.007,'black',IRU)
    [T(m,'black',[(-w/2-.003,y,d/2+.003),(w/2+.003,y,d/2+.003)],.008,5,IRU) for y in(.012,h)];[T(m,'black',[(s*(w/2+.003),h*.62,-.07),(s*(w/2+.035),h*.55,-.05),(s*(w/2+.035),h*.55,.05),(s*(w/2+.003),h*.62,.07)],.008,7,IRU,k=4) for s in(-1,1)];pbx(m,'black',.09,.13,.006,(0,h-.045,d/2+.012),IRU);cy(m,'brass',.014,.004,(0,h-.07,d/2+.015),GD0,rx=pi/2,n=12);return m
# ---------- garden
def tugbn():   # oak garden bench with a waving top rail
    m=M();w,d=1.50,.54;C=(.52,.42,.31);[(bxu(m,'oak',.06,.62 if b>0 else 1.0,.06,a*(w/2-.03),0,b*(d/2-.03),C)) for a in(-1,1) for b in(-1,1)];[bxu(m,'oak',w-.04,.022,.085,0,.42,-d/2+.10+i*.096,C) for i in range(5)];bxu(m,'oak',w-.10,.07,.035,0,.35,d/2-.05,C);u=np.linspace(-w/2,w/2,21);y=.97+.10*np.cos(u/w*2*pi)*.6;upr(m,'oak',[(a,.86) for a in u]+[(a,b) for a,b in zip(u[::-1],y[::-1])],-d/2+.012,.036,C,.0);bxu(m,'oak',w-.10,.06,.030,0,.48,-d/2+.03,C);[bxu(m,'oak',.055,.34,.018,x,.53,-d/2+.03,C) for x in np.linspace(-w/2+.12,w/2-.12,13)];[bxu(m,'oak',.075,.03,d,a*(w/2-.03),.62,.01,C) for a in(-1,1)];return m
def tubir():   # a house for doves on a post
    m=M();cy(m,'oak',.055,1.75,(0,0,0),(.44,.35,.26),n=14);[beam(m,'oak',(0,1.45,0),(.24*np.cos(a),1.74,.24*np.sin(a)),.045,.045,(.44,.35,.26)) for a in np.arange(4)*pi/2];n=6;P=lambda r:[(r*np.cos(t),r*np.sin(t)) for t in np.arange(n)*2*pi/n];slab(m,'oak',P(.40),1.75,.030,(.44,.35,.26),.004);slab(m,'matte',P(.29),1.78,.56,(.92,.89,.80),.004);slab(m,'oak',P(.37),2.04,.022,(.44,.35,.26),.004);R=.29*np.cos(pi/n);W=.29
    for i in range(n):
        t=(i+.5)*2*pi/n;o=M()
        for y in(1.80,2.075):upr(o,'black',[(-.040,0),(.040,0),(.040,.10),(.026,.135),(0,.150),(-.026,.135),(-.040,.10)],.0,.004,(.05,.04,.04),0,c=(0,y,0))
        [pbx(o,'oak',.024,.56,.012,(q*W/2,2.06,-.002),(.30,.20,.13)) for q in(-1,)];pbx(o,'oak',W,.026,.012,(0,2.32,.002),(.30,.20,.13));m.merge(o,(R*np.cos(t),0,R*np.sin(t)),ry=pi/2-t)
    L(m,'matte',[(0,2.30),(.41,2.30),(.40,2.33),(.20,2.62),(.02,2.92),(0,2.92)],(0,0,0),(.36,.37,.40),n=6);S(m,'black',.035,(0,2.94,0),IRU,n=10);return m
def tuhiv():   # a straw bee house on an oak stand
    m=M();bxu(m,'oak',.50,.035,.50,0,.42,0,(.50,.38,.26));[bxu(m,'oak',.05,.42,.05,a*.19,0,b*.19,(.50,.38,.26)) for a in(-1,1) for b in(-1,1)];y=.455;C=(.80,.62,.34)
    for i in range(11):t=i/10;r=.20*np.sqrt(max(0,1-t**2.6))+.012;ring(m,'cord',r,.0185,(0,y+.018+.033*i*(1-.12*t),0),tuple(c*(.94+.06*(i%2)) for c in C),n=30,q=7)
    S(m,'cord',.024,(0,y+.36,0),C,n=10);upr(m,'black',[(-.035,0),(.035,0),(.035,.03),(.02,.05),(-.02,.05),(-.035,.03)],.200,.024,(.07,.05,.04),0,c=(0,y+.001,0));return m
def tuurn():   # stone urn with a clipped ball of box
    m=M();bxu(m,'matte',.36,.10,.36,0,0,0,STU);L(m,'matte',[(0,.10),(.13,.10),(.09,.14),(.07,.20),(.11,.26),(.19,.34),(.21,.46),(.18,.50),(.235,.54),(.235,.57),(.19,.57),(.17,.50),(0,.50)],(0,0,0),STU,n=32);cy(m,'soil',.18,.01,(0,.535,0),(.20,.14,.10),n=20);r=np.random.default_rng(8);S(m,'leafm',.215,(0,.78,0),(.10,.17,.08),n=14)
    for i in range(330):
        z=1-2*(i+.5)/330;a=i*2.39996;q=np.sqrt(1-z*z);b=np.array([q*np.cos(a),z,q*np.sin(a)]);leaf(m,tuple(np.array([0,.78,0])+b*.212),a+r.uniform(.9,1.7)*(1,-1)[i%2],r.uniform(-.2,.5),.055,.042,(.20+.08*r.random(),.33+.10*r.random(),.14),droop=.2,nt=2)
    return m
def tuarb():   # a rose arch of oak with a gate
    m=M();C=(.46,.36,.26);[bxu(m,'oak',.09,2.10,.09,a*.66,0,b*.30,C) for a in(-1,1) for b in(-1,1)];[(beam(m,'oak',(-.95,2.06,b*.30),(0,2.62,b*.30),.05,.12,C),beam(m,'oak',(.95,2.06,b*.30),(0,2.62,b*.30),.05,.12,C)) for b in(-1,1)];[beam(m,'oak',(s*x,2.62-.59*x+.07,-.50),(s*x,2.62-.59*x+.07,.50),.05,.045,C) for x in(.06,.34,.62,.88) for s in(-1,1)];[bxu(m,'oak',.035,.030,.56,a*.66,y,0,C) for a in(-1,1) for y in np.arange(.35,2.0,.30)]
    [bxu(m,'oak',.10,.80+.12*np.sin((x+.60)/1.20*pi),.022,x,.10,.0,C) for x in np.linspace(-.545,.545,10)];[bxu(m,'oak',1.18,.07,.030,0,y,-.022,C) for y in(.22,.66)];[hg0(m,-.60,y,.012,.42,1) for y in(.255,.695)];r=np.random.default_rng(12);G=[(.20,.34,.15),(.27,.42,.19),(.16,.28,.13)]
    def pt(t,s):   # up one side and over
        return (s*.70,.15+t*2.0,0) if t<1 else (s*(.70-(t-1)*.72),2.18+(t-1)*.55,0)
    for i in range(430):
        s=(-1,1)[i%2];t=r.uniform(.05,1.95)**.95;x,y,z=pt(t,s);b=(x+r.normal()*.055,y+r.normal()*.055,r.uniform(-.42,.42));leaf(m,b,r.uniform(0,6.28),r.uniform(-.3,.9),.13,.085,G[i%3],droop=.6,nt=2)
        if i%5==0:q=(b[0]+s*.03,b[1]+.02,b[2]);c=((.80,.24,.28),(.90,.58,.58),(.94,.86,.80))[i//5%3];S(m,'petal',.036,q,c,sy=.8,n=8);S(m,'petal',.022,(q[0]+s*.012,q[1]+.014,q[2]),tuple(k*.86 for k in c),n=6)
    return m
def tulmp():   # leaded lantern on a stone foot, for a path
    m=M();bxu(m,'matte',.30,.10,.30,0,0,0,STU);bxu(m,'matte',.18,.66,.18,0,.10,0,STU);bxu(m,'matte',.26,.07,.26,0,.76,0,STU);lan0(m,.23,.27,.835);return m
def tufen(w=1.8):   # fence of split oak pales
    m=M();h=.95;C=(.50,.42,.33);n=round(w/.082);r=np.random.default_rng(2)
    for i in range(n):x=-w/2+w*(i+.5)/n;H=h-.03*r.random();upr(m,'oak',[(-.028,0),(.028,0),(.028,H-.05),(0,H),(-.028,H-.05)],.0,.018,tuple(c*r.uniform(.88,1.08) for c in C),0,c=(x,0,.012))
    [bxu(m,'oak',w,.075,.035,0,y,-.008,C) for y in(.20,.64)];[bxu(m,'oak',.10,1.05,.10,s*(w/2-.05),0,-.055,C) for s in(-1,1)];return m
def tucrq():   # croquet: mallets, balls and hoops in a rack
    m=M();C=[(.16,.28,.52),(.62,.16,.14),(.14,.14,.14),(.82,.64,.18)];w=.80;[bxu(m,'oak',.04,.62,.04,s*w/2,0,0,(.55,.38,.24)) for s in(-1,1)];[bxu(m,'oak',w,.03,.20,0,y,0,(.55,.38,.24)) for y in(.10,)];bxu(m,'oak',w,.04,.10,0,.52,0,(.55,.38,.24));[bxu(m,'oak',.04,.04,.30,s*w/2,0,0,(.55,.38,.24)) for s in(-1,1)]
    for i in range(4):
        x=-.27+.18*i;T(m,'oak',[(x,.17,.085),(x,.95,.055)],.012,8,(.76,.56,.34));cy(m,'oak',.032,.20,(x-.0,.165,-.015),(.66,.44,.26),rx=pi/2,n=16);[cy(m,'gloss',.0328,.016,(x,.165,z),C[i],rx=pi/2,n=16) for z in(.0,.150)];[cy(m,'gloss',.0126,.03,(x,y,.085-.03*(y-.17)/.78),C[i],n=10) for y in(.74,.80)];S(m,'gloss',.046,(x+.0,.177 if 0 else .176,-.066),C[i],n=16)
    [T(m,'steel',[(-.05+.02*i,.13,-.02*i-.0),(-.05+.02*i,.44,-.02*i),(.05+.02*i,.44,-.02*i),(.05+.02*i,.13,-.02*i)],.004,5,(.93,.92,.88)) for i in range(0)];return m
# ---------- doors: oak planks, long iron hinges, a small leaded light
def tudor_(n=0,op=False):
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_;t=.050
    def lf(o,s):
        c=s*w/2;g=w-.004;k=max(3,round(g/.165));bw=g/k;hl=.13 if g>.75 else .10;lx=c;ly0,ly1=1.38,1.78;r_=np.random.default_rng(5)
        for i in range(k):
            x=c-g/2+bw*(i+.5);cut=abs(x-lx)<hl+bw/2-.002;C=tuple(q*(.92+.16*r_.random()) for q in OKU)
            for y0,y1 in(((0,ly0),(ly1,H)) if cut else ((0,H),)):pbx(o,'walnut',bw-.005,y1-y0,t-.010,(x,(y0+y1)/2,0),C)
        pbx(o,'walnut',g-.006,ly0,t-.020,(c,ly0/2,0),OD0);pbx(o,'walnut',g-.006,H-ly1,t-.020,(c,(H+ly1)/2,0),OD0)
        for x0,x1 in((c-g/2,lx-hl),(lx+hl,c+g/2)):x1-x0>.01 and pbx(o,'walnut',x1-x0-.003,ly1-ly0,t-.012,((x0+x1)/2,(ly0+ly1)/2,0),OKU)
        ld0(o,2*hl-.02,ly1-ly0-.02,lx,ly0+.01,0,2,3)
        for z in(-1,1):
            q=M();[pbx(q,'walnut',.030,ly1-ly0+.05,.014,(e*(hl+.004),(ly0+ly1)/2,t/2+.001),OD0) for e in(-1,1)];[pbx(q,'walnut',2*hl+.038,.030,.0138,(0,y,t/2+.001),OD0) for y in(ly0-.010,ly1+.010)];e_=-s*z
            hg_=g*.72;[hg0(q,-e_*-1*0+(-s*z)*(g/2-.012),y,t/2-.004,hg_,s*z) for y in(.30,1.88)]
            [S(q,'black',.0085,(-g/2+bw*(i+.5),y,t/2-.002),IRU,n=6) for i in range(k) for y in(.10,.66,.98,1.22)];kx=s*z*(g/2-.075);pbx(q,'black',.045,.21,.005,(kx,1.04,t/2-.002),IRU);ring(q,'black',.040,.0055,(kx,1.045,t/2+.012),IRU,n=22,q=6,rx=pi/2);S(q,'black',.012,(kx,1.085,t/2+.004),IRU,n=8);pbx(q,'black',.008,.022,.003,(kx,.965,t/2+.002),(.01,.01,.01))
            o.merge(q,(c,0,0),ry=0 if z>0 else pi)
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M()
        if n==2 and op:s=1 if i<2 else -1;x=s*(-W/2+(.0,.066)[i%2])   # each pair folds back against its own side
        lf(o,s);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
def tugls(n=0,op=False):   # oak and leaded glass: for a garden door
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_;t=.046
    def lf(o,s):
        c=s*w/2;g=w-.005;f=.085;[pbx(o,'walnut',f,H,t,(c+e*(g/2-f/2),H/2,0),OKU) for e in(-1,1)];[pbx(o,'walnut',g-2*f,h_,t-.001,(c,y,0),OKU) for y,h_ in((.07,.14),(.62,.10),(H-.055,.11))];pbx(o,'walnut',g-2*f,.44,.016,(c,.355,0),tuple(q*.8 for q in OKU))
        for z in(1,-1):q=M();fo0(q,g-2*f-.03,.40,0,.155,.009);S(q,'black',.017,((-s*z*-1)*(g/2-.042),1.03,t/2+.030),IRU,n=9);cy(q,'black',.022,.004,((-s*z*-1)*(g/2-.042),1.03,t/2-.001),IRU,rx=pi/2,n=12);[pbx(q,'black',.016,.10,.006,(-(-s*z*-1)*(g/2-.006),y,t/2),IRU) for y in(.25,1.05,1.85)];o.merge(q,(c,0,0),ry=0 if z>0 else pi)
        ld0(o,g-2*f,H-.78,c,.67,0,3 if g>.6 else 2,7)
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M()
        if n==2 and op:s=1 if i<2 else -1;x=s*(-W/2+(.0,.060)[i%2])
        lf(o,s);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
KM40={};DN='Tudor'
add12(DN,'Seating',[('tu_sof','High-sided sofa tied with cord','couch velvet tudor cottage english',tusof,TX0),('tu_lov','High-sided loveseat tied with cord','couch velvet small tudor cottage english',lambda:tusof(2),TX0),('tu_wng','Leather wing chair with brass nails','armchair reading fireside tudor cottage library',tuwng,LE0),('tu_arm','Carved oak armchair','paneled back flower tudor cottage',tuarm,LE0),('tu_cha','Dining chair with twisted posts','leather nails tudor cottage',tucha,LE0),('tu_stl','High-backed settle with a chest seat','bench storage entry folded linen tudor cottage',tustl,TX0),('tu_stu','Joint stool','small oak seat side table tudor cottage',tustu,WC0),('tu_bnc','Long oak bench','dining trestle tudor cottage',lambda:tustu(1),WC0),('tu_fst','Big leather footstool','ottoman coffee table tufted nails tudor cottage',tufst,LE0)])
add12(DN,'Tables',[('tu_ref','Long table on melon legs','dining refectory oak carved tudor cottage',turef,WC0),('tu_gat','Oval table with folding gates','gateleg drop leaf twisted breakfast tudor cottage',tugat,WC0),('tu_cof','Low table with twisted legs','coffee oak shelf tudor cottage',tucof,WC0),('tu_sid','Eight-sided lamp table','side end twisted tudor cottage',tusid,WC0),('tu_dsk','Slant-front writing desk','secretary bureau letters quill tudor cottage',tudsk,WC0)])
add12(DN,'Storage',[('tu_che','Chest with folded-linen panels','blanket trunk coffer carved oak tudor cottage',tuche,WC0),('tu_crt','Court cupboard','sideboard buffet carved melon posts dining tudor cottage',tucrt,WC0),('tu_bks','Bookcase with leaded doors','library glass books tudor cottage',tubks,WC0),('tu_war','Wardrobe with folded-linen panels','armoire closet iron hinges tudor cottage',tuwar,WC0),('tu_drs','Oak chest of drawers','dresser brass knobs tudor cottage',tudrs,WC0),('tu_nst','Night table with twisted legs','nightstand bedside drawer tudor cottage',tunst,WC0),('tu_wel','Dresser with blue and white plates','welsh hutch china kitchen dining tudor cottage',tuwel,WC0),('tu_scr','Folding screen of painted leather','room divider flowers tudor cottage',tuscr,LE0),('tu_trk','Leather trunk with iron bands','chest luggage tudor cottage',tutrk,LE0)])
add12(DN,'Storage',[('tu_hal','Carved coat rack with iron hooks','entry hat hall pegs shelf tudor cottage',tuhal,WC0)],'w')
add12(DN,'Beds',[('tu_bed','Four-post bed with a roof and curtains','queen canopy carved oak tester tudor cottage',tubed,TX0),('tu_bd2','Paneled single bed','twin oak folded linen tudor cottage',lambda:tubed(.98,False),TX0)])
add12(DN,'Heating and cooling',[('tu_fir','Stone fireplace with oak above','hearth logs arch carved mantel tudor cottage',tufir),('tu_too','Hearth tools on a twisted stand','fireplace shovel brush poker iron tudor cottage',tutoo),('tu_bsk','Iron cradle of logs','firewood basket fireplace tudor cottage',tubsk),('tu_bel','Leather bellows','fireplace air tudor cottage',tubel)])
add12(DN,'Lamps',[('tu_chd','Iron wheel of eight candles','chandelier ceiling ring tudor cottage',tuchd),('tu_ch2','Small iron wheel of six candles','chandelier ceiling ring tudor cottage',lambda:tuchd(.32,6)),('tu_lan','Leaded hall lantern','pendant ceiling iron chain tudor cottage',tulan),('tu_cei','Leaded ceiling lamp','flush hall bath iron tudor cottage',tucei)],'c')
add12(DN,'Lamps',[('tu_sco','Iron wall bracket with two candles','sconce tudor cottage',tusco)],'w')
add12(DN,'Lamps',[('tu_tbl','Twisted oak lamp with an amber shade','table bedside mica tudor cottage',tutbl,WC0),('tu_flo','Iron floor lamp with an amber shade','reading mica scroll feet tudor cottage',tuflo)])
add12(DN,'Wall art',[('tu_tap','Tapestry of an orange tree and hares','hanging woven flowers tudor cottage',tutap),('tu_tp2','Small red tapestry with an orange tree','hanging woven flowers hares tudor cottage',lambda:tutap(1)),('tu_mir','Mirror between twisted columns','looking glass carved oak tudor cottage',tumir,WC0),('tu_plt','Three pewter plates','wall display tudor cottage',tuplt),('tu_hrn','Coiled brass horn','coaching instrument cord tudor cottage',tuhrn)],'w')
add12(DN,'Little things',[('tu_clk','Tall clock with a brass face','grandfather longcase oak twisted tudor cottage',tuclk,WC0)])
add12(DN,'Kitchen',[('tu_eng','Enameled range with a side oven','stove cooker gas legs 1920s tudor cottage',tueng,EN0),('tu_frg','Early electric refrigerator','fridge legs round top 1920s tudor cottage',tufrg,EN0),('tu_bas','Plank cabinet with iron hinges','base cupboard kitchen counter tudor cottage',tubas,EN0),('tu_bs2','Cabinet with three deep drawers','base kitchen counter tudor cottage',lambda:tubas(1),EN0),('tu_snk','Enamel sink with a drainboard','kitchen legs 1920s tudor cottage',tusnk,EN0),('tu_isl','Work table on melon legs','kitchen island bowls tudor cottage',tuisl,WC0)])
add12(DN,'Kitchen',[('tu_upr','Wall cupboard with leaded doors','upper cabinet dishes kitchen tudor cottage',tuupr,EN0),('tu_hod','Copper hood under an oak beam','range vent kitchen tudor cottage',tuhod)],'w')
add12(DN,'Dishes',[('tu_tea','Cottage teapot and two cups','house shaped tea set tudor cottage',tutea),('tu_pew','Pewter jug and two mugs','pitcher tankard tudor cottage',tupew)])
add12(DN,'Food',[('tu_scn','Scones with jam and cream','tea bake raisins',tusco2),('tu_pie','Apple pie with a woven top','lattice dessert bake',tupie),('tu_rst','Roast chicken with potatoes','platter dinner rosemary',turst)])
add12(DN,'Bathroom',[('tu_tub','Bathtub with a carved oak side','folded linen paneled tudor cottage',tutub,WC0),('tu_van','Washstand with a pewter bowl','sink vanity folded linen stone tudor cottage',tuvan,WC0),('tu_toi','Toilet with a high oak tank','water closet pull chain tudor cottage',tutoi,WC0)])
add12(DN,'Bathroom',[('tu_mdc','Oak medicine cabinet','mirror carved flower tudor cottage',tumdc,WC0)],'w')
add12(DN,'Little things',[('tu_can','Two iron candlesticks','candles tudor cottage',tucan),('tu_bok','Open book on a stand','reading old pages tudor cottage library',tubok),('tu_umb','Leather bucket of umbrellas','stand walking stick entry tudor cottage',tuumb,LE0),('tu_chs','Chess set','board game pieces walnut tudor cottage library',tuchs),('tu_dog','Iron terrier doorstop','dog cast iron scottie tudor cottage',tudog)])
add12(DN,'Music',[('tu_rad','Radio in an arched oak case','tube wireless 1920s 1930s table tudor cottage',turad,WC0),('tu_grm','Cabinet phonograph','record player gramophone crank 1920s tudor cottage',tugrm,WC0)])
add12(DN,'Garden',[('tu_gbn','Oak garden bench with a waving back','seat yard tudor cottage',tugbn),('tu_bir','Dove house on a post','bird dovecote yard tudor cottage',tubir),('tu_hiv','Straw beehive on a stand','skep bees yard tudor cottage',tuhiv),('tu_urn','Stone urn with a clipped ball','boxwood topiary planter yard tudor cottage',tuurn),('tu_arb','Rose arch with a gate','arbor pergola trellis climbing roses yard tudor cottage',tuarb),('tu_lmp','Leaded lantern on a stone post','path light yard tudor cottage',tulmp),('tu_crq','Croquet set in a rack','mallets balls lawn game yard sport tudor cottage',tucrq)])
add12(DN,'Fences',[('tu_fen','Split oak fence','pales pickets yard tudor cottage',tufen)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drtud'+x_+('_o' if o_ else ''),'Oak plank door with iron hinges' if not(j_ or o_) else '','tudor cottage leaded window doorway door' if not(j_ or o_) else '','d','Doors',OO(tudor_,j_,bool(o_)),WC0))
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drtug'+x_+('_o' if o_ else ''),'Oak door with leaded glass' if not(j_ or o_) else '','tudor cottage garden french doorway door' if not(j_ or o_) else '','d','Doors',OO(tugls,j_,bool(o_)),WC0))
_h=[('velvet','sof lov stl bed bd2'),('leather','wng arm cha fst scr trk umb'),('walnut','stu bnc ref gat cof sid dsk che crt bks war drs nst wel hal tbl mir clk isl tub van toi mdc rad grm'),('gloss','eng frg bas bs2 snk upr')]
for _m,_l in _h:KM40.update({'tu_'+i:_m for i in _l.split()})
KM40.update({d_+x_+o_:'walnut' for d_ in('drtud','drtug') for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(tu_chd=(0,2.0),tu_ch2=(0,1.5),tu_lan=(0,1.6),tu_cei=(0,1.5),tu_sco=(0,.8),tu_tbl=(0,.8),tu_flo=(0,1.0),tu_can=(0,.4),tu_fir=(0,.8),tu_lmp=(0,.6))
