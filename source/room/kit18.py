"""More made for the Victorian (runs in kit2's namespace, after kit14)"""
SLV=(.92,.93,.95);GRN=(.10,.17,.11);CRM=(1.02,.98,.88);PNK=(.93,.62,.60)
def carc(m,w,h,d,C,y=0,mat='oak',t=.022,sh=(),back=True):   # an open-fronted case with shelves at the given heights
    [BW(m,mat,t,h,d,(s*(w/2-t/2),y+h/2,0),C,r=.003) for s in(-1,1)];[BW(m,mat,w-2*t,t,d-.004,(0,y+q,0),C,r=.002) for q in(t/2,h-t/2,*sh)]
    if back:BW(m,mat,w-2*t,h,.010,(0,y+h/2,-d/2+.008),tuple(np.array(C)*.8),r=.001)
def door(m,w,h,c,C,mat='oak',glass=False,t=.022,st=.055,knob=0):   # a framed door; its face looks to +z
    x,y,z=c;[BW(m,mat,st,h,t,(x+s*(w/2-st/2),y,z),C,r=.003) for s in(-1,1)];[BW(m,mat,w-2*st,st,t,(x,y+s*(h/2-st/2),z),C,r=.003) for s in(-1,1)]
    if glass:B(m,'clear',w-2*st+.01,h-2*st+.01,.004,(x,y,z))
    else:BW(m,mat,w-2*st+.01,h-2*st+.01,.010,(x,y,z-.003),C);BW(m,mat,w-2*st-.05,h-2*st-.05,.012,(x,y,z+.002),C,r=.005)
    if knob:S(m,'brass',.012,(x+knob*(w/2-st/2),y,z+t/2+.012),n=12);cy(m,'brass',.005,.014,(x+knob*(w/2-st/2),y,z+t/2),rx=pi/2,n=10)
def drwr(m,w,h,c,C,mat='oak',n=2,pull=None):
    x,y,z=c;BW(m,mat,w-.008,h-.008,.022,c,C,r=.005);BW(m,mat,w-.05,h-.045,.006,(x,y,z+.0125),C,r=.002)
    for i in range(n):(pull or pin)(m,x+(0 if n==1 else (i-.5)*w*.55),y+.01,z+.016)
def knobp(m,x,y,z):S(m,'brass',.013,(x,y,z+.014),n=12);cy(m,'brass',.006,.012,(x,y,z),rx=pi/2,n=10)
def vtaps(m,x,y,z,gap=.10):   # brass taps with white cross handles
    for s in(-1,1):cy(m,'brass',.012,.05,(x+s*gap,y,z),n=16);T(m,'brass',[(x+s*gap,y+.04,z),(x+s*gap,y+.055,z+.03),(x+s*gap,y+.045,z+.07),(x+s*gap,y+.02,z+.075)],.008,8,k=5);cy(m,'ceramic',.012,.016,(x+s*gap,y+.055,z),n=14);[T(m,'brass',[(x+s*gap-.026*a,y+.063,z-.026*b),(x+s*gap+.026*a,y+.063,z+.026*b)],.005,7) for a,b in((1,0),(0,1))]
def vstove():   # cast-iron cookstove with nickel trim
    m=M();C=(1.6,1.6,1.7);w,d=.98,.62
    for x in(-1,1):
        for z in(-1,1):T(m,'black',[(x*.38,.24,z*.22),(x*.44,.16,z*.27),(x*.41,.07,z*.24),(x*.46,.012,z*.29)],.020,9,C,k=6);S(m,'black',.03,(x*.46,.014,z*.29),C,sy=.5,n=10)
    BW(m,'black',w,.50,d,(0,.48,0),C,r=.012);BW(m,'black',w+.10,.035,d+.08,(0,.745,0),C,r=.010);BW(m,'black',w+.02,.03,d+.02,(0,.235,0),C,r=.010)
    for x,z in((-.30,-.13),(-.30,.14),(.02,-.13),(.02,.14),(.33,-.13),(.33,.14)):ring(m,'black',.098,.004,(x,.765,z),(3,3,3),n=30);cy(m,'black',.094,.006,(x,.762,z),(1.9,1.9,1.9),n=30);B(m,'steel',.02,.002,.008,(x,.769,z))
    BW(m,'black',.50,.34,.03,(.18,.49,d/2+.008),C,r=.008);BW(m,'steel',.40,.05,.008,(.18,.57,d/2+.026),SLV,r=.003);scroll(m,'steel',(.12,.46,d/2+.028),.05,.005,SLV);scroll(m,'steel',(.24,.46,d/2+.028),.05,.005,SLV,s=-1);S(m,'steel',.02,(.18,.46,d/2+.028),SLV,sy=1.4,n=12)
    BW(m,'black',.30,.17,.03,(-.30,.62,d/2+.008),C,r=.008);BW(m,'black',.30,.17,.03,(-.30,.40,d/2+.008),C,r=.008);[B(m,'black',.18,.008,.004,(-.30,.36+.025*i,d/2+.025),(.2,.2,.2)) for i in range(4)];B(m,'glow',.16,.05,.003,(-.30,.63,d/2+.0245),(.9,.35,.08));[B(m,'black',.010,.06,.006,(-.36+.03*i,.63,d/2+.026),C) for i in range(5)]
    for x,y in((.40,.49),(-.17,.62),(-.17,.40)):T(m,'steel',[(x,y-.02,d/2+.03),(x,y+.02,d/2+.05),(x,y+.04,d/2+.03)],.007,8,SLV,k=4)
    T(m,'steel',[(-w/2-.02,.70,d/2+.02),(-w/2-.02,.70,d/2+.075),(w/2+.02,.70,d/2+.075),(w/2+.02,.70,d/2+.02)],.010,9,SLV)
    BW(m,'black',w,.42,.03,(0,.97,-d/2+.0),C,r=.008);BW(m,'black',w,.26,.20,(0,1.30,-d/2+.09),C,r=.02);BW(m,'steel',w-.10,.02,.006,(0,1.21,-d/2+.192),SLV);[BW(m,'black',.40,.17,.012,(x,1.31,-d/2+.192),C,r=.006) for x in(-.23,.23)];[S(m,'steel',.014,(x,1.31,-d/2+.206),SLV,n=10) for x in(-.06,.06)]
    crest(m,'steel',.44,.10,1.43,-d/2+.10,SLV,n=7);cy(m,'black',.075,.62,(0,1.40,-d/2+.06),C,n=28);[ring(m,'steel',.077,.006,(0,y,-d/2+.06),SLV,n=28) for y in(1.62,1.98)];return m
def vicebx(C=ROSE):   # an oak icebox with brass latches
    m=M();w,d=.80,.52;BW(m,'oak',w,1.18,d,(0,.72,0),C,r=.008);BW(m,'oak',w+.07,.035,d+.06,(0,1.325,0),C,r=.012);BW(m,'oak',w+.05,.06,d+.04,(0,.12,0),C,r=.010);[turn(m,'oak',x*(w/2-.05),z*(d/2-.05),0,.10,.035,C) for x in(-1,1) for z in(-1,1)];z=d/2+.012
    for x,y,ww,hh in((-.195,1.02,.35,.50),(-.195,.46,.35,.52),(.195,.74,.35,1.08)):
        door(m,ww,hh,(x,y,z),C,t=.035,st=.06);s=1 if x<0 else -1
        for q in((y+hh*.3,y-hh*.3) if hh<1 else (y+.36,y-.36)):strap(m,x-s*(ww/2+.012),q,z+.022,.075,s)
        k=x+s*(ww/2-.02);BW(m,'brass',.05,.07,.012,(k,y,z+.024),r=.003);T(m,'brass',[(k,y+.02,z+.03),(k-s*.02,y+.01,z+.052),(k-s*.06,y-.005,z+.045)],.008,8,k=4)
    BW(m,'brass',.13,.045,.004,(-.195,1.235,z+.020),r=.002);crest(m,'oak',.5,.07,1.34,-.02,C,n=7);return m
def vroll():   # a rolltop desk
    m=M();C=ROSE;w,d=1.35,.76
    for s in(-1,1):
        x=s*(w/2-.21);BW(m,'oak',.40,.68,d-.06,(x,.38,0),C,r=.006);[drwr(m,.36,h,(x,y,d/2-.025),C,n=1) for y,h in((.62,.13),(.46,.15),(.24,.25))];BW(m,'oak',.42,.05,d-.04,(x,.03,0),C,r=.008)
        P=[(-d/2+.02,.765),(d/2-.02,.765),(d/2-.03,.83),(d/2-.16,.95),(-.02,1.10),(-.10,1.17),(-d/2+.02,1.17)];a=np.array(P);X=s*(w/2-.015);k=len(a)
        for q in(-1,1):V=np.column_stack([np.full(k,X+q*.013),a[:,1],a[:,0]]);F=np.array([[0,i,i+1] for i in range(1,k-1)]);n=np.cross(V[1]-V[0],V[2]-V[0])[0];m.add('oak',V,F if n*q>0 else F[:,::-1],a,C)
        [beam(m,'oak',(X,a[i,1],a[i,0]),(X,a[(i+1)%k,1],a[(i+1)%k,0]),.03,.012,C) for i in range(k)]
    BW(m,'oak',w+.05,.035,d+.03,(0,.748,0),C,r=.010);BW(m,'oak',.5,.10,.022,(0,.68,d/2-.04),C,r=.003);knobp(m,0,.68,d/2-.03);BW(m,'oak',w-.04,.42,.015,(0,.97,-d/2+.03),C);BW(m,'oak',w+.05,.03,.34,(0,1.185,-d/2+.17),C,r=.009)
    r=np.linspace(0,1,9);[BW(m,'oak',w-.06,.024,.016,(0,1.165-.085*t**1.4,-.10+.13*t),C,r=.006,rx=.5) for t in r]   # the roll, pushed up
    BW(m,'leather',w-.34,.004,.42,(0,.768,.12),(.10,.20,.13),r=.001);W=(w-.10)/6
    for i in range(7):BW(m,'oak',.010,.24,.20,(-w/2+.05+i*W,.89,-d/2+.14),C)
    [BW(m,'oak',w-.10,.010,.20,(0,y,-d/2+.14),C) for y in(.85,.93,1.01)];g=rnd(4)
    for i in range(6):
        x=-w/2+.05+(i+.5)*W
        if i in(0,5):[(drwr(m,W-.012,.075,(x,y,-d/2+.245),C,n=0),S(m,'brass',.007,(x,y,-d/2+.265),n=8)) for y in(.81,.89)]
        else:
            for j in range(3):B(m,'paper',W*.75,.006+.02*g.rand(),.14,(x,(.775,.862,.942)[j]+.006,-d/2+.15),[(1,.97,.88),(.95,.90,.78),(.80,.86,.92)][g.randint(3)],ry=g.uniform(-.05,.05))
    return m
def vdtab():   # dressing table with three mirrors
    m=M();C=ROSE;w,d=1.10,.48;[cabr(m,'oak',x*(w/2-.07),z*(d/2-.07),.62,C,s=x,q=z) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.04,.13,d-.04,(0,.67,0),C,r=.006);[drwr(m,.32,.10,(x,.67,d/2-.018),C,n=1) for x in(-.35,0,.35)];BW(m,'marbt',w+.02,.025,d+.02,(0,.748,0),(1.05,1,.97),r=.008)
    for x,W,H,ry in((0,.44,.72,0),(-.36,.28,.56,.42),(.36,.28,.56,-.42)):
        o=M();oval=lambda a,b,n=40:[(a*np.cos(t),b*np.sin(t),0) for t in np.linspace(0,2*pi,n+1)];T(o,'oak',oval(W/2,H/2),.022,9,C);P=np.array([(0,0,0)]+[(W/2*np.cos(t),H/2*np.sin(t),0) for t in np.linspace(0,2*pi,41)]);F=np.array([[0,i,i+1] for i in range(1,41)]);o.add('mirror',P,F,P[:,:2],N=np.tile((0,0,1.),(len(P),1)));BW(o,'oak',W*.9,H*.9,.010,(0,0,-.012),C)
        if W>.3:crest(o,'oak',.30,.10,H/2+.01,0,C,n=7)
        m.merge(o,(x*1.08,.80+H/2,-.14+abs(x)*.16),ry=ry)
    BW(m,'oak',w-.1,.05,.10,(0,.785,-.16),C,r=.01);return m
def vcurio():   # glass-front curio cabinet
    m=M();C=ROSE;w,d,h=.82,.38,1.62;[cabr(m,'oak',x*(w/2-.05),z*(d/2-.05),.24,C,s=x,q=z,r=.022) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w,.07,d,(0,.26,0),C,r=.006);BW(m,'oak',w+.05,.05,d+.04,(0,h,0),C,r=.014);crest(m,'oak',.62,.15,h+.02,.02,C)
    [pst(m,x*(w/2-.02),z*(d/2-.02),h-.30,.036,C,y=.29) for x in(-1,1) for z in(-1,1)];BW(m,'velvet',w-.06,h-.32,.008,(0,.94,-d/2+.02),(.12,.03,.04));[B(m,'clear',.004,h-.34,d-.07,(s*(w/2-.02),.94,0)) for s in(-1,1)];[BW(m,'oak',w-.06,.014,d-.06,(0,y,0),C) for y in(.62,.95,1.27)]
    door(m,w-.08,h-.36,(0,.945,d/2-.008),C,glass=True,st=.035,knob=1);g=rnd(7)
    for y in(.30,.632,.962,1.282):
        for x in(-.25,-.08,.09,.26):
            k=g.randint(4);c=[(.95,.55,.55),(.35,.50,.80),(.95,.90,.78),(.45,.66,.45)][g.randint(4)]
            if k==0:L(m,'ceramic',[(0,0),(.03,0),(.045,.05),(.02,.10),(.03,.125),(.02,.12)],(x,y,-.02),c,n=20,sm=4)
            elif k==1:L(m,'gloss',[(0,0),(.022,0),(.006,.01),(.006,.06),(.03,.08),(.032,.12)],(x,y,-.02),c,n=18)
            elif k==2:cy(m,'ceramic',.055,.008,(x,y+.055,-.09),c,rx=1.3,n=28);cy(m,'gloss',.035,.004,(x,y+.057,-.082),(1,1,1),rx=1.3,n=24)
            else:S(m,'ceramic',.028,(x,y+.028,0),c,n=14);S(m,'ceramic',.017,(x,y+.068,.006),(1,.92,.85),n=12);S(m,'ceramic',.019,(x,y+.074,-.002),(.35,.2,.12),n=12)
    return m
def vbkcs():   # tall library bookcase, full
    m=M();C=ROSE;w,d,h=1.30,.36,2.15;carc(m,w,h,d,C,sh=(.62,.98,1.34,1.70));BW(m,'oak',w+.04,.62,d+.05,(0,.31,.01),C,r=.006);[door(m,w/2-.03,.50,(s*(w/4),.33,d/2+.045),C,knob=-s) for s in(-1,1)];BW(m,'oak',w+.09,.06,d+.08,(0,.03,.01),C,r=.014);BW(m,'oak',w+.09,.03,d+.09,(0,.63,.01),C,r=.010)
    for y,p in((h-.03,.05),(h+.03,.10),(h+.075,.16)):BW(m,'oak',w+p,.05,d+p,(0,y,.01),C,r=.016)
    crest(m,'oak',.8,.16,h+.09,.10,C);[turn(m,'oak',s*(w/2-.005),d/2+.012,.66,h-.07,.03,C,n=14) for s in(-1,1)];g=rnd(11);cs=[(.42,.08,.07),(.09,.20,.13),(.10,.14,.28),(.38,.22,.10),(.16,.09,.06),(.55,.42,.22)]
    for y,H in((.655,.30),(1.0,.30),(1.36,.30),(1.72,.36)):
        x=-w/2+.05
        while x<w/2-.09:
            t=g.uniform(.022,.052);hh=g.uniform(.20,min(.285,H-.02));cc=cs[g.randint(6)]
            if g.rand()<.05:x+=.03;continue
            BW(m,'leather',t,hh,.19,(x+t/2,y+hh/2,-.02),cc,r=min(.006,t*.3));[B(m,'brass',t*.8,.004,.002,(x+t/2,y+hh*q,.0765)) for q in(.18,.72,.82)];x+=t+.002
    return m
def ovmr(w=1.15,h=1.35):   # gilded overmantel mirror
    m=M();z=.0;a=np.linspace(0,pi,25);R=w/2;y0=h-R*.55;p=[(-R,0,0),(-R,y0,0)]+[(-R*np.cos(t),y0+R*.55*np.sin(t),0) for t in a[1:-1]]+[(R,y0,0),(R,0,0)];q=np.array(p);o=np.vstack([[0,h*.45,.012],q*[.97,1,1]+[0,.012,.012]]);n=len(q);F=np.array([[0,i+1,i] for i in range(1,n)]);F=np.vstack([F,[0,1,n]])
    nn=np.cross(o[F[0,1]]-o[F[0,0]],o[F[0,2]]-o[F[0,0]])[2];m.add('mirror',o,F if nn>0 else F[:,::-1],o[:,:2],N=np.tile((0,0,1.),(len(o),1)))
    T(m,'brass',[tuple(v+[0,0,.022]) for v in q],.034,12);T(m,'brass',[tuple(v*[.945,.985,1]+[0,.01,.02]) for v in q],.010,8);BW(m,'brass',w+.14,.07,.06,(0,-.01,.03),r=.016);crest(m,'brass',.55,.20,h+.0,.03,(1,1,1),n=9);[scroll(m,'brass',(s*(R+.045),.12,.03),.07,.012,(1,1,1),s=s) for s in(-1,1)]
    BW(m,'oak',w*.9,h*.7,.01,(0,h*.42,.004),(.2,.15,.1));return m
def vhall():   # hall stand: mirror, pegs, a seat with a lid and places for umbrellas
    m=M();C=ROSE;w,d,h=.98,.36,2.12;[pst(m,s*(w/2-.03),-d/2+.03,h-.05,.055,C) for s in(-1,1)];[turn(m,'oak',s*(w/2-.03),d/2-.03,0,.72,.034,C) for s in(-1,1)];BW(m,'oak',.54,.36,d-.02,(0,.25,0),C,r=.006);BW(m,'oak',.58,.03,d+.02,(0,.445,.005),C,r=.010);BW(m,'oak',.46,.24,.012,(0,.25,d/2-.006),C,r=.005);BW(m,'oak',w-.04,1.62,.018,(0,1.25,-d/2+.02),C)
    [BW(m,'oak',.05,.028,d-.02,(s*(w/2-.03),.735,0),C,r=.010) for s in(-1,1)];[BW(m,'oak',.19,.02,d-.04,(s*.375,.06,0),(.12,.10,.09)) for s in(-1,1)];[BW(m,'oak',.20,.04,.02,(s*.38,.68,d/2-.03),C,r=.004) for s in(-1,1)]
    BW(m,'mirror',.46,.72,.004,(0,1.33,-d/2+.034));[BW(m,'oak',.05,.82,.03,(s*.255,1.33,-d/2+.04),C,r=.008) for s in(-1,1)];[BW(m,'oak',.56,.05,.03,(0,y,-d/2+.04),C,r=.008) for y in(.945,1.715)];crest(m,'oak',.72,.20,h-.14,-d/2+.035,C)
    for s in(-1,1):
        for y in(1.05,1.40,1.72):x=s*.385;BW(m,'brass',.03,.07,.006,(x,y,-d/2+.033),r=.002);T(m,'brass',[(x,y,-d/2+.035),(x,y-.02,-d/2+.085),(x,y+.03,-d/2+.125)],.006,8,k=5);S(m,'brass',.012,(x,y+.034,-d/2+.127),n=10);T(m,'brass',[(x,y-.02,-d/2+.035),(x,y-.055,-d/2+.06),(x,y-.045,-d/2+.085)],.005,7,k=4)
    T(m,'black',[(.375,.07,.05),(.37,.83,.0)],.014,8,(1,1,1));T(m,'oak',[(.37,.83,0),(.37,.88,-.01),(.35,.90,-.01),(.33,.88,-.01)],.010,8,(.5,.3,.18),k=4);return m
def vgram():   # a gramophone
    m=M();C=ROSE;BW(m,'oak',.34,.035,.34,(0,.018,0),C,r=.010);BW(m,'oak',.29,.13,.29,(0,.098,0),C,r=.006);BW(m,'oak',.33,.022,.33,(0,.170,0),C,r=.009);[T(m,'oak',[(x*.145,.035,z*.145),(x*.145,.165,z*.145)],.012,10,C) for x in(-1,1) for z in(-1,1)]
    cy(m,'velvet',.125,.010,(0,.186,0),(.10,.17,.10),n=44);cy(m,'gloss',.122,.004,(0,.196,0),(.02,.02,.02),n=44);[ring(m,'gloss',r,.0006,(0,.2003,0),(.06,.06,.06),n=44,q=4) for r in(.06,.075,.09,.105)];cy(m,'paper',.036,.001,(0,.2,0),(.62,.12,.12),n=30);cy(m,'steel',.003,.012,(0,.198,0),n=8);T(m,'steel',[(.145,.11,0),(.20,.11,0),(.20,.06,0),(.225,.06,0)],.006,8);cy(m,'oak',.011,.035,(.222,.06,0),C,rz=-pi/2,n=12)
    T(m,'brass',[(0,.18,-.155),(0,.26,-.17),(0,.33,-.14),(0,.37,-.06)],.017,12,k=7);T(m,'brass',[(0,.27,-.165),(0,.262,-.10),(.02,.235,-.02),(.035,.222,.03)],.010,10,k=6);cy(m,'steel',.026,.012,(.035,.215,.032),rx=.5,n=22)
    a=np.linspace(0,2*pi,73);r=np.linspace(0,1,16);R=.018+.235*r**2.2;P=np.array([[(q*(1+.055*k**3*np.cos(9*t)))*np.cos(t),.40*k,(q*(1+.055*k**3*np.cos(9*t)))*np.sin(t)] for q,k in zip(R,r) for t in a]);n=73;F=[]
    for i in range(15):
        for j in range(72):p=i*n+j;F+=[[p,p+n,p+1],[p+1,p+n,p+n+1]]
    F=np.array(F);o=M();N=smooth(P,F);o.add('brass',P+N*.0015,F,P[:,:2],N=N);o.add('brass',P-N*.0015,F[:,::-1],P[:,:2],(.75,.62,.5),N=-N);T(o,'brass',[tuple(P[15*n+j]) for j in range(73)],.004,6);m.merge(o,(0,.355,-.075),rx=.95);return m
def vbirdc():   # a birdcage on a stand
    m=M();C=(1,1,1);cy(m,'brass',.17,.018,(0,0,0),n=40);T(m,'brass',[(0,.02,0),(0,1.62,0),(0,1.76,.05),(0,1.78,.16),(0,1.72,.20)],.011,9,k=6);[T(m,'brass',[(0,.10,0),(.09*np.cos(a),.07,.09*np.sin(a)),(.15*np.cos(a),.022,.15*np.sin(a))],.008,7,k=4) for a in np.arange(3)*2*pi/3]
    z=.20;y=1.02;R=.17;cy(m,'brass',R+.01,.035,(0,y,z),n=44);[ring(m,'brass',R,.003,(0,q,z),n=44) for q in(y+.18,y+.36)]
    for i in range(24):a=i*2*pi/24;T(m,'brass',[(R*np.cos(a),y+.03,z+R*np.sin(a)),(R*np.cos(a),y+.36,z+R*np.sin(a)),(R*.86*np.cos(a),y+.49,z+R*.86*np.sin(a)),(R*.45*np.cos(a),y+.60,z+R*.45*np.sin(a)),(0,y+.635,z)],.0022,5,k=3)
    S(m,'brass',.02,(0,y+.645,z),n=12);ring(m,'brass',.022,.003,(0,y+.685,z),rx=pi/2,n=18);T(m,'oak',[(-.10,y+.20,z),(.10,y+.20,z)],.006,8);S(m,'matte',.024,(.01,y+.235,z),(.95,.80,.25),sy=1.25,n=14);S(m,'matte',.016,(.012,y+.272,z+.012),(.95,.82,.30),n=12);L(m,'matte',[(0,0),(.004,0),(0,.010)],(.012,y+.272,z+.027),(.9,.45,.2),n=8,rx=pi/2);T(m,'matte',[(.01,y+.225,z-.015),(.01,y+.18,z-.045)],.008,6,(.80,.66,.18));S(m,'black',.0022,(.022,y+.277,z+.022),n=6);S(m,'black',.0022,(.002,y+.277,z+.022),n=6);return m
def dome(fl=False):   # under a glass dome: a gilt clock, or dried flowers
    m=M();cy(m,'oak',.115,.028,(0,0,0),(.10,.07,.06),n=44);L(m,'clear',[(.095,.028),(.097,.05),(.095,.24),(.080,.30),(.045,.335),(0,.345)],n=40,sm=4)
    if not fl:
        cy(m,'brass',.065,.02,(0,.028,0),n=30);[(S(m,'brass',.018,(s*.05,.055,0),n=10),T(m,'brass',[(s*.045,.05,0),(s*.055,.12,0),(s*.03,.19,0)],.007,8,k=4)) for s in(-1,1)];cy(m,'brass',.055,.03,(0,.215,-.015),rx=pi/2,n=34);cy(m,'ceramic',.046,.003,(0,.215,.0155),rx=pi/2,n=34);[B(m,'black',.003,.008,.001,(.038*np.sin(a),.215+.038*np.cos(a),.0195),rz=-a) for a in np.arange(12)*pi/6];B(m,'black',.003,.024,.001,(.006,.224,.020),rz=-.5);B(m,'black',.002,.034,.001,(-.010,.226,.0205),rz=.6);crest(m,'brass',.07,.035,.27,0,(1,1,1),n=5);T(m,'brass',[(0,.17,0),(0,.09,0)],.002,6);cy(m,'brass',.018,.004,(0,.085,-.002),rx=pi/2,n=18)
    else:
        g=rnd(3);S(m,'soil',.05,(0,.035,0),sy=.4,n=14)
        for i in range(16):a=g.rand()*6.28;r=g.uniform(0,.055);y=g.uniform(.11,.27);p=(r*np.cos(a),y,r*np.sin(a));T(m,'leafm',[(0,.04,0),(p[0]*.6,y*.6,p[2]*.6),p],.0015,5,(.35,.36,.2),k=3);S(m,'petal',g.uniform(.010,.018),p,[(.72,.30,.32),(.80,.62,.45),(.55,.30,.45),(.85,.78,.62)][g.randint(4)],sy=.8,n=10)
    return m
def jard():   # a glazed pot on its own pedestal, with a parlor palm
    m=M();C=(.22,.42,.30);A=(.82,.62,.26);L(m,'ceramic',[(0,0),(.16,0),(.165,.02),(.12,.06),(.085,.16),(.10,.30),(.075,.42),(.10,.50),(.15,.54),(.15,.56),(0,.56)],C=C,n=40,sm=4);[ring(m,'ceramic',r,.008,(0,y,0),A,n=40) for r,y in((.158,.03),(.10,.30),(.148,.55))];L(m,'ceramic',[(0,.56),(.09,.56),(.10,.58),(.18,.66),(.205,.76),(.19,.83),(.205,.86),(.19,.86),(.17,.80),(0,.80)],C=C,n=44,sm=4);ring(m,'ceramic',.198,.010,(0,.855,0),A,n=44)
    for i in range(10):a=i*2*pi/10;S(m,'ceramic',.03,(.185*np.cos(a),.72,.185*np.sin(a)),A if i%2 else PNK,sy=1.2,n=10)
    cy(m,'soil',.168,.01,(0,.80,0),n=30);g=rnd(6)
    for i in range(26):
        a=i*2.4;el=g.uniform(.55,1.35);ln=g.uniform(.42,.72);b=(.05*np.cos(a),.81,.05*np.sin(a));leaf(m,b,a,el,ln,.075,(.10+.06*g.rand(),.26+.10*g.rand(),.08),droop=g.uniform(.7,1.5),sh='lance',nt=9)
    return m
def dscreen(C2=(.40,.62,.58)):   # folding dressing screen
    m=M()
    for i in range(3):
        o=M();w,h=.52,1.72;[pst(o,s*(w/2-.02),0,h,.035,ROSE) for s in(-1,1)];[BW(o,'oak',w-.05,.04,.03,(0,y,0),ROSE,r=.005) for y in(.12,.62,h-.06)];BW(o,'velvet',w-.07,h-.74,.012,(0,1.13,0),(1,1,1));BW(o,'velvet',w-.07,.46,.012,(0,.37,0),(1,1,1));crest(o,'oak',w*.8,.10,h-.05,0,ROSE,n=7);[S(o,'brass',.016,(s*(w/2-.02),h+.012,0),n=10) for s in(-1,1)]
        for s in(-1,1):scroll(o,'brass',(s*.10,1.38,.010),.08,.004,(1,1,1),s=s);scroll(o,'brass',(s*.10,.88,.010),.08,.004,(1,1,1),s=-s)
        T(o,'brass',[(0,.80,.010),(.02,1.0,.010),(-.02,1.2,.010),(0,1.46,.010)],.004,6,k=5);y=(-1)**i*.42;m.merge(o,((i-1)*.475,0,0),ry=y)
    return m
def tsvc():   # silver tea service on a tray
    m=M();C=SLV;L(m,'steel',[(0,0),(.17,0),(.19,.006),(.215,.016),(.21,.018),(.185,.010),(0,.008)],C=C,n=50);[T(m,'steel',[(s*.205,.016,-.05),(s*.245,.035,-.03),(s*.245,.035,.03),(s*.205,.016,.05)],.006,8,C,k=5) for s in(-1,1)]
    def body(x,z,k,sp=True,lid=True):
        o=M();L(o,'steel',[(0,.0),(.032,0),(.026,.012),(.05,.035),(.062,.065),(.050,.10),(.036,.115),(.038,.12)],C=C,n=30,sm=4)
        if lid:L(o,'steel',[(.038,.12),(.030,.132),(.008,.142),(.008,.150),(.013,.158),(0,.166)],C=C,n=22,sm=3)
        if sp:T(o,'steel',[(.05,.05,0),(.085,.065,0),(.095,.10,0),(.112,.118,0)],.009,9,C,k=6);T(o,'black',[(-.045,.10,0),(-.095,.115,0),(-.10,.06,0),(-.055,.045,0)],.006,8,k=6)
        else:[T(o,'steel',[(s*.045,.09,0),(s*.075,.10,0),(s*.07,.055,0),(s*.052,.05,0)],.004,7,C,k=5) for s in(-1,1)]
        m.merge(o,(x,.010,z),ry=.5,k=k)
    body(-.06,-.05,1.15);body(.085,-.02,.72,False);body(-.02,.095,.62,True,False);return m
def tierc():   # three-tier stand of little cakes
    m=M()
    for y,R in((.02,.13),(.15,.10),(.27,.07)):L(m,'ceramic',[(0,y),(R*.8,y),(R,y+.012),(R,y+.015),(R*.78,y+.006),(0,y+.006)],C=(1,.99,.97),n=40);ring(m,'brass',R,.0025,(0,y+.014,0),n=40)
    T(m,'brass',[(0,0,0),(0,.36,0)],.004,8);ring(m,'brass',.022,.003,(0,.385,0),rx=pi/2,n=20);cy(m,'brass',.05,.012,(0,0,0),n=24);g=rnd(2)
    for y,R,n in((.026,.09,8),(.156,.065,6),(.276,.04,4)):
        for i in range(n):
            a=i*2*pi/n+y;x,z=R*np.cos(a),R*np.sin(a);k=(i+int(y*10))%3
            if k==0:cy(m,'bake',.018,.022,(x,y,z),(.72,.45,.22),n=16);S(m,'matte',.019,(x,y+.024,z),[(.98,.70,.74),(.98,.95,.86),(.75,.85,.62)][i%3],sy=.6,n=12);S(m,'gloss',.005,(x,y+.038,z),(.7,.05,.06),n=8)
            elif k==1:B(m,'bake',.034,.024,.034,(x,y+.012,z),(.90,.72,.42),ry=a);B(m,'matte',.035,.006,.035,(x,y+.026,z),(1,.97,.92),ry=a)
            else:S(m,'bake',.018,(x,y+.014,z),(.80,.55,.28),sy=.8,n=12)
    return m
def swagc():   # swagged curtains with a fringed valance and tiebacks
    m=M();w,h=1.70,2.45;T(m,'brass',[(-w/2,h,.06),(w/2,h,.06)],.018,12);[S(m,'brass',.034,(s*(w/2+.02),h,.06),n=16) for s in(-1,1)]
    u,v,F=grid(40,34)
    for s in(-1,1):
        t=1-v;pin_=.55;W=np.where(t<pin_,.52-.30*(t/pin_)**2.2,.22+.20*((t-pin_)/(1-pin_))**1.2);x=s*(w/2-.02-u*W);y=h-.02-t*(h-.03);z=.06+.028*np.sin(u*2*pi*6)*(.55+.45*np.minimum(1,W/.5));P=np.stack([x,y,z],1);N=smooth(P,F);G=F if N[:,2].mean()>0 else F[:,::-1];N=N if N[:,2].mean()>0 else -N;m.add('velvet',P,G,np.stack([u*.9,v*2.4],1),(1,1,1),N);m.add('velvet',P-N*.004,G[:,::-1],np.stack([u*.9,v*2.4],1),(.8,.8,.8),-N)
        T(m,'brass',[(s*(w/2+.01),1.10,.02),(s*(w/2-.10),1.075,.12),(s*(w/2-.25),1.10,.08)],.010,8,k=5);S(m,'brass',.022,(s*(w/2-.12),1.06,.12),n=10);L(m,'brass',[(0,0),(.022,0),(.016,.09),(.006,.10)],(s*(w/2-.12),.95,.12),n=14)
    for i in range(3):
        c=(i-1)*w/3;u2,v2,F2=grid(26,14);k=u2*2-1;dr=.10+.24*(1-k*k)*1;x=c+k*(w/6+.05);y=h+.035-v2*dr-.05*(1-k*k);z=.105+.03*np.sin(v2*pi*4)*(1-k*k*.6)+.02;P=np.stack([x,y,z],1);N=smooth(P,F2);q=N[:,2].mean()>0;N=N if q else -N;m.add('velvet',P,F2 if q else F2[:,::-1],np.stack([u2*.6,v2*.3],1),(1,1,1),N)
        for j in range(25):kk=j/12-1;yy=h+.035-(.10+.24*(1-kk*kk))-.05*(1-kk*kk);xx=c+kk*(w/6+.05);T(m,'brass',[(xx,yy,.127),(xx,yy-.045,.13)],.0045,5)
    BW(m,'velvet',w+.06,.10,.04,(0,h+.02,.115),(1,1,1),r=.012);return m
def tpil():   # tasselled velvet pillow
    m=M();m.merge(K.pillow('velvet',.46,seed=5));o=M();g=.225
    for x in(-1,1):
        for y in(-1,1):cy(o,'brass',.008,.014,(x*g,y*g-.012 if y<0 else y*g-.002,0),n=10);L(o,'brass',[(0,0),(.014,0),(.010,.045),(.005,.05)],(x*(g+.006),y*g-(.06 if y<0 else .05),.006),n=12)
    T(o,'brass',[(-g,-g,0),(0,-g*.965,0),(g,-g,0),(g*.965,0,0),(g,g,0),(0,g*.965,0),(-g,g,0),(-g*.965,0,0),(-g,-g,0)],.006,7,k=3);m.merge(o,(0,.23,0),rx=-.18);return m
def pram():   # a wicker doll pram
    m=M();C=(1.0,.86,.66);u,v,F=grid(30,16);a=u*2*pi;R=.22+.05*np.sin(v*pi/2);P=np.stack([R*1.45*np.cos(a)*(.75+.25*v),.36+v*.22,R*np.sin(a)*(.75+.25*v)],1);N=smooth(P,F);q=(N*(P-[0,.4,0])).sum(1).mean()>0;m.add('rattan',P,F if q else F[:,::-1],np.stack([u*1.4,v*.25],1),C,N if q else -N);m.add('linen',P*[.97,1,.96]+[0,.004,0],F[:,::-1] if q else F,np.stack([u*1.4,v*.25],1),(1,.95,.92),-N if q else N)
    BW(m,'rattan',.44,.02,.30,(0,.36,0),C);ring4(.01,.01,.58,.001,m,'rattan');T(m,'rattan',[(.39*np.cos(t),.585,.27*np.sin(t)) for t in np.linspace(0,2*pi,33)],.013,8,C);cush(m,.46,.06,.30,(.02,.47,0),'cotton');cush(m,.14,.05,.22,(-.20,.53,0),'cotton')
    u,v,F=grid(18,12);b=v*pi*.55;t=u*pi;P=np.stack([-.10-.30*np.sin(b)*np.abs(np.sin(t))**.5-.0*u,.585+.30*np.cos(b)*np.abs(np.sin(t))**.8,.26*np.cos(t)],1);N=smooth(P,F);[m.add('linen',P+s*N*.003,F if s>0 else F[:,::-1],np.stack([u,v],1),(.95,.80,.80),s*N) for s in(-1,1)]
    for x in(-.25,.25):T(m,'steel',[(x,.10+.05,-.24),(x,.15,.24)],.007,8,SLV);[(T(m,'black',[(x+.15*np.cos(t),.15+.15*np.sin(t),z) for t in np.linspace(0,2*pi,29)],.008,7,(1.5,1.5,1.5)),[T(m,'steel',[(x,.15,z),(x+.145*np.cos(t),.15+.145*np.sin(t),z)],.002,5,SLV) for t in np.arange(10)*pi/5],S(m,'steel',.02,(x,.15,z),SLV,n=10)) for z in(-.24,.24)]
    [T(m,'steel',[(-.25,.15,z),(-.15,.27,z*.85),(0,.33,z*.8),(.15,.27,z*.85),(.25,.15,z)],.007,8,SLV,k=5) for z in(-.22,.22)];[T(m,'steel',[(.36,.50,z),(.50,.66,z),(.56,.78,z)],.007,8,SLV,k=4) for z in(-.16,.16)];T(m,'oak',[(.56,.78,-.18),(.56,.78,.18)],.013,10,ROSE);return m
def dollh():   # a dollhouse, open at the front
    m=M();w,d=.86,.36;W=(1.02,.98,.90);C=(.62,.74,.72);t=.014
    for y,h in((.06,.27),(.33,.25)):
        [BW(m,'enamel',t,h,d,(s*(w/2-t/2),y+h/2,0),C,r=.001) for s in(-1,1)];BW(m,'enamel',w,h,t,(0,y+h/2,-d/2+t/2),[(1,.86,.80),(.80,.88,.98)][y>.1],r=.001);BW(m,'enamel',t,h,d-.02,((-.05 if y<.1 else .08),y+h/2,-.005),W);BW(m,'oak',w,t,d,(0,y,0),(.95,.72,.5))
    BW(m,'oak',w+.06,.055,d+.08,(0,.0275,.01),ROSE,r=.006);BW(m,'enamel',w,t,d,(0,.58,0),W)
    for s in(-1,1):beam(m,'enamel',(s*(w/2+.05),.555,0),(0,.86,0),d+.06,.014,(.52,.30,.28)) if 0 else None
    H=.30;a=np.arctan2(H,w/2+.04);l=np.hypot(H,w/2+.04)
    for s in(-1,1):BW(m,'shakes',l,.014,d+.07,(s*(w/4+.02),.585+H/2,.005),(.72,.42,.38),rz=-s*a,r=.001)
    P=np.array([(-w/2,.585,0),(w/2,.585,0),(0,.585+H-.02,0)]);[m.add('enamel',P+[0,0,z],np.array([[0,1,2]]) if q>0 else np.array([[0,2,1]]),P[:,:2],W) for z,q in((-d/2+.012,1),(-d/2+.004,-1))];BW(m,'brick',.07,.16,.07,(.22,.84,-.06),(1,.8,.75));[BW(m,'enamel',.86+.05-.02*i,.02,.018,(0,.60+.0*i,d/2+.02),W,r=.004) for i in range(1)]
    for x,y in((-.28,.10),(.22,.10),(-.20,.37),(.26,.37)):B(m,'clear',.10,.13,.003,(x,y+.10,-d/2+t+.002));[B(m,'enamel',.11,.008,.006,(x,y+q,-d/2+t+.003),W) for q in(.035,.10,.165)];[B(m,'enamel',.008,.138,.006,(x+s*.051,y+.10,-d/2+t+.003),W) for s in(-1,0,1)]
    BW(m,'oak',.16,.05,.20,(-.29,.38,-.03),ROSE,r=.004);cush(m,.15,.03,.18,(-.29,.415,-.02),'cotton');BW(m,'oak',.16,.12,.012,(-.29,.42,-.13),ROSE,r=.004);cy(m,'oak',.055,.008,(.20,.14,.02),ROSE,n=24);cy(m,'oak',.008,.07,(.20,.07,.02),ROSE,n=10);[(BW(m,'oak',.04,.05,.04,(.20+s*.10,.095,.02),ROSE,r=.003),BW(m,'oak',.006,.06,.04,(.20+s*.118,.14,.02),ROSE)) for s in(-1,1)];cush(m,.17,.05,.07,(-.26,.095,-.06),'velvet');cush(m,.17,.08,.025,(-.26,.14,-.10),'velvet');cy(m,'ceramic',.03,.03,(.30,.345,.0),W,n=18);BW(m,'ceramic',.12,.05,.06,(.27,.37,-.06),W,r=.018);return m
def rhorse():   # a dapple rocking horse
    m=M();C=(.86,.84,.80);[T(m,'oak',[(-.50,.14,z),(-.30,.045,z),(0,.018,z),(.30,.045,z),(.50,.14,z)],.020,10,(.55,.12,.10),k=6) for z in(-.14,.14)];[BW(m,'oak',.05,.02,.30,(x,.07,0),(.55,.12,.10)) for x in(-.24,.24)]
    for x,y,rx,ry_,rz in((.0,.52,.24,.13,.115),(.17,.55,.13,.14,.105),(-.17,.53,.14,.14,.115)):P,F,U=lathe([(np.sin(a),-np.cos(a)) for a in np.linspace(0,pi,16)],24);m.add('matte',P*[rx,ry_,rz]+[x,y,0],F,U,C)
    T(m,'matte',[(.20,.58,0),(.30,.72,0),(.34,.86,0)],.075,14,C,k=5);T(m,'matte',[(.32,.88,0),(.42,.82,0),(.50,.76,0)],.052,12,C,k=4);S(m,'matte',.050,(.50,.76,0),C,n=14);S(m,'matte',.066,(.34,.88,0),C,n=16)
    for x,s in((.20,1),(-.22,-1)):
        for z in(-1,1):T(m,'matte',[(x,.48,z*.06),(x+s*.06,.32,z*.10),(x+s*.03,.20,z*.12),(x+s*.05,.09,z*.14)],.030,10,C,k=5);cy(m,'black',.034,.035,(x+s*.05,.07,z*.14),n=14)
    for i in range(9):t=i/8;p=(.36-.22*t,.95-.30*t,0);T(m,'wool',[p,(p[0]-.05,p[1]-.02,.05),(p[0]-.07,p[1]-.11,.07)],.018,7,(.20,.15,.12),k=4)
    T(m,'wool',[(-.29,.58,0),(-.38,.56,0),(-.42,.42,0),(-.40,.28,0)],.026,8,(.20,.15,.12),k=5);[L(m,'matte',[(0,0),(.018,.01),(0,.06)],(.32,.93,z*.035),C,n=10) for z in(-1,1)];[S(m,'gloss',.009,(.40,.875,z*.047),(.02,.02,.02),n=8) for z in(-1,1)]
    cush(m,.24,.04,.23,(-.01,.645,0),'leather');BW(m,'leather',.05,.012,.26,(0,.56,0),(.4,.1,.08));T(m,'leather',[(.47,.79,.05),(.34,.80,.075),(.20,.70,.09),(.16,.66,0),(.20,.70,-.09),(.34,.80,-.075),(.47,.79,-.05)],.006,7,(.45,.10,.08),k=4);g=rnd(5)
    for i in range(26):a=g.uniform(-.7,.7);x=g.uniform(-.28,.24);z=(-1)**i;S(m,'matte',.018,(x,.52+.13*np.sin(a)*.8,z*.110*np.cos(a)),(.62,.61,.60),n=8,sy=.9)
    return m
def ovalp():   # oval silhouettes in black frames
    m=M()
    for i,(x,s) in enumerate(((-.15,1),(.15,-1))):
        el=lambda a,b,z,n=36:[(x+a*np.cos(t),b*np.sin(t),z) for t in np.linspace(0,2*pi,n+1)];P=np.array([(x,0,.008)]+el(.10,.13,.008));F=np.array([[0,k,k+1] for k in range(1,37)]);m.add('paper',P,F,P[:,:2],(1.02,.97,.86),np.tile((0,0,1.),(len(P),1)));T(m,'gloss',el(.108,.138,.010),.013,9,(.02,.02,.02));T(m,'brass',el(.094,.124,.012),.003,6)
        pr=[(-.045,-.085),(.045,-.085),(.035,-.055),(.012,-.045),(.012,-.030),(.034,-.026),(.036,-.012),(.043,-.006),(.038,.004),(.050,.016),(.040,.030),(.040,.050),(.020,.068),(-.010,.075),(-.034,.062),(-.045,.035),(-.055,.060),(-.068,.050),(-.060,.025),(-.040,.0),(-.030,-.028),(-.022,-.050)];from shapely.geometry import Polygon;from shapely import constrained_delaunay_triangles as cdt
        for q in cdt(Polygon([(x+s*a,b) for a,b in pr])).geoms:V=np.array([(a,b,.0095) for a,b in list(q.exterior.coords)[:3]]);n=np.cross(V[1]-V[0],V[2]-V[0])[2];m.add('matte',V,np.array([[0,1,2]] if n>0 else [[0,2,1]]),V[:,:2],(.02,.02,.02))
        T(m,'velvet',[(x,.148,.010),(x,.20,.006)],.006,6,(.10,.02,.03));S(m,'brass',.009,(x,.205,.008),n=9)
    return m
def wrock():   # wicker porch rocker
    m=M();C=(1.05,1.02,.94);[T(m,'oak',[(s*.25,.13,-.42),(s*.25,.035,-.20),(s*.25,.015,.05),(s*.25,.06,.34)],.016,9,C,k=6) for s in(-1,1)];[T(m,'oak',[(s*.25,.03,z),(s*.26,.42,z*1.02)],.017,9,C) for s in(-1,1) for z in(.20,-.20)];BW(m,'rattan',.54,.03,.48,(0,.41,.01),C,r=.012);T(m,'rattan',[(-.27,.41,.24),(.27,.41,.24),(.27,.41,-.22),(-.27,.41,-.22),(-.27,.41,.24)],.020,9,C)
    a=np.linspace(0,pi,25);R=.30;[T(m,'rattan',[(k*R*np.cos(t),.72+k*.40*np.sin(t),-.25-.10*np.sin(t)) for t in a],.016,8,C) for k in(1,.86)];[T(m,'rattan',[(s*.27,.41,-.22),(s*.30,.72,-.25)],.018,8,C) for s in(-1,1)]
    for i in range(13):x=(i/12-.5)*.50;yt=.72+.34*np.sqrt(max(0,1-(x/.258)**2));T(m,'rattan',[(x,.42,-.225),(x,yt,-.25-.10*(yt-.72)/.4)],.005,5,C)
    for y in np.arange(.48,1.02,.045):q=np.sqrt(max(0,1-max(0,(y-.72)/.36)**2))*.27;T(m,'rattan',[(-q,y,-.235-.05*(y-.45)),(q,y,-.235-.05*(y-.45))],.004,5,C)
    for s in(-1,1):T(m,'rattan',[(s*.29,.64,-.24),(s*.33,.655,0),(s*.33,.64,.22),(s*.29,.60,.27),(s*.26,.42,.22)],.020,9,C,k=6);[T(m,'rattan',[(s*.27,.42,z),(s*.315,.645,z)],.005,5,C) for z in np.linspace(-.16,.18,8)]
    [scroll(m,'rattan',(s*.10,.36,.25),.045,.006,C,s=s) for s in(-1,1)];cush(m,.46,.07,.43,(0,.455,.0),'cotton');return m
def coals():   # coal scuttle with fire tools
    m=M();L(m,'brass',[(0,0),(.10,0),(.105,.02),(.09,.04),(.13,.12),(.16,.24),(.165,.245),(.155,.24),(.12,.11),(0,.06)],(-.12,0,0),C=(.72,.5,.36),n=36,sm=3);T(m,'brass',[(-.27,.22,0),(-.25,.36,0),(-.12,.42,0),(.01,.36,0),(.03,.22,0)],.007,8,k=6);g=rnd(1);[B(m,'matte',.05,.045,.05,(-.12+g.uniform(-.08,.08),.19+g.uniform(0,.04),g.uniform(-.08,.08)),(.035,.035,.04),ry=g.rand()*3,rx=g.rand()*3,r=.012) for i in range(14)]
    cy(m,'black',.10,.018,(.19,0,0),n=30);T(m,'brass',[(.19,.02,0),(.19,.68,0)],.008,9);S(m,'brass',.022,(.19,.70,0),n=14);ring(m,'brass',.055,.005,(.19,.58,0),n=24)
    for i,a in enumerate((0,pi/2,pi,3*pi/2)):
        x,z=.19+.058*np.cos(a),.058*np.sin(a);T(m,'black',[(x,.10,z),(x,.60,z)],.005,7,(2,2,2));L(m,'brass',[(0,0),(.009,.01),(.007,.05),(.012,.07),(0,.08)],(x,.59,z),n=12)
        if i==0:BW(m,'black',.09,.10,.008,(x,.07,z),(2,2,2),ry=pi/2)
        elif i==1:L(m,'jute',[(0,0),(.035,0),(.022,.09),(0,.10)],(x,.03,z),(.55,.42,.28),n=16)
    return m
def fscr():   # fire screen: brass fan
    m=M();C=(1,1,1);n=15
    for i in range(n):
        a=pi*(i+.5)/n;o=M();h=.62;w=.115;u,v,F=grid(4,14);W=w*(.18+.82*v**.8);P=np.stack([(u-.5)*W,v*h+.02*np.sin(u*pi)*v,.012*np.sin(u*pi)*np.ones_like(v)],1);N=smooth(P,F);q=N[:,2].mean()>0;N=N if q else -N;G=F if q else F[:,::-1];o.add('brass',P,G,P[:,:2],C,N);o.add('brass',P-[0,0,.003],G[:,::-1],P[:,:2],(.8,.8,.8),-N);T(o,'brass',[(0,.05,.014),(0,h-.03,.014)],.004,6);m.merge(o,(0,.10,(i%2)*.006),rz=a-pi/2)
    L(m,'brass',[(0,0),(.09,0),(.085,.02),(0,.035)],(0,.10,.02),n=26,rx=pi/2);crest(m,'brass',.18,.08,.06,.03,C,n=5);[(T(m,'brass',[(s*.10,.12,.01),(s*.30,.05,.02),(s*.42,.012,.05)],.012,9,k=5),T(m,'brass',[(s*.30,.05,0),(s*.32,.012,-.13)],.010,8)) for s in(-1,1)];BW(m,'brass',.62,.03,.03,(0,.075,0),r=.008);return m
def treadle():   # treadle sewing machine
    m=M();C=ROSE;K_=(1.6,1.6,1.7);BW(m,'oak',.90,.035,.44,(0,.735,0),C,r=.010);BW(m,'oak',.86,.08,.38,(0,.68,0),C,r=.004)
    for s in(-1,1):
        [drwr(m,.15,.12,(s*.36,.63-.0-.125*i,.195),C,n=1,pull=knobp) for i in range(2)];BW(m,'oak',.16,.27,.34,(s*.36,.57,.015),C,r=.003);x=s*.33
        for a,b in(((x,.44,-.15),(x,.03,-.21)),((x,.44,.15),(x,.03,.21))):T(m,'black',[a,((a[0]+b[0])/2,.24,(a[2]+b[2])/2*.55),b],.013,8,K_,k=6)
        T(m,'black',[(x,.03,-.23),(x,.045,0),(x,.03,.23)],.013,8,K_,k=5);[scroll(m,'black',(x,.30,q*.05),.07,.006,K_,s=q,ax='zy') for q in(-1,1)];[S(m,'black',.02,(x,.02,z),K_,n=10) for z in(-.23,.23)]
    [T(m,'black',[(-.33,y,z),(.33,y,z)],.009,8,K_) for y,z in((.12,-.12),(.30,-.10))];BW(m,'black',.34,.012,.24,(0,.10,.04),K_,rx=.12);[B(m,'black',.30,.006,.008,(0,.112,-.05+.04*i),(3,3,3),rx=.12) for i in range(5)];ring(m,'black',.15,.009,(.27,.28,0),K_,n=34,rx=0) if 0 else T(m,'black',[(.27,.28+.15*np.sin(t),.15*np.cos(t)) for t in np.linspace(0,2*pi,33)],.009,8,K_);[T(m,'black',[(.27,.28,0),(.27,.28+.15*np.sin(t),.15*np.cos(t))],.005,6,K_) for t in np.arange(6)*pi/3]
    G_=(.02,.02,.025);BW(m,'gloss',.36,.03,.17,(0,.768,-.02),G_,r=.008);T(m,'gloss',[(.12,.78,-.02),(.125,.93,-.02),(.09,.985,-.02),(0,.99,-.02),(-.11,.985,-.02),(-.135,.95,-.02)],.034,14,G_,k=6);cy(m,'gloss',.028,.09,(-.135,.865,-.02),G_,n=18);cy(m,'steel',.004,.08,(-.135,.79,-.02),n=8);B(m,'steel',.03,.004,.04,(-.135,.79,-.01));cy(m,'steel',.055,.02,(.155,.95,-.02),SLV,rz=-pi/2,n=28);cy(m,'cotton',.012,.04,(.02,1.02,-.02),(.75,.12,.15),n=12);[T(m,'brass',[(-.08+.05*i,.99,.0155),(-.055+.05*i,1.0,.0155),(-.03+.05*i,.99,.0155)],.0018,5,k=3) for i in range(4)];B(m,'brass',.12,.022,.001,(0,.985,.0155));return m
def hatbx():   # a stack of hat boxes
    m=M();y=0
    for i,(r,h,c) in enumerate(((.20,.17,(.72,.80,.76)),(.165,.15,(.95,.76,.74)),(.13,.12,(.96,.92,.80)))):
        cy(m,'card',r,h,(0,y,0),c,n=52);cy(m,'card',r+.006,.045,(0,y+h-.03,0),tuple(np.array(c)*.72),n=52);[B(m,'cotton',.004,h*.7,.018,(r*np.sin(a)*1.002,y+h*.36,r*np.cos(a)*1.002),(1,.98,.92),ry=a+pi/2) for a in np.arange(12)*pi/6];T(m,'velvet',[(r+.01,y+h-.02,0),(r+.05,y+h*.55,.0),(r+.01,y+h*.4,0)],.004,6,(.3,.1,.1),k=4);y+=h+.015
    [T(m,'velvet',[(0,y,0),(s*.05,y+.03,.01),(s*.07,y+.005,.02),(0,y,0)],.008,7,(.55,.10,.14),k=5) for s in(-1,1)];S(m,'velvet',.014,(0,y+.004,0),(.55,.10,.14),n=10);return m
def wstand():   # washstand with a pitcher and bowl
    m=M();C=ROSE;w,d=.78,.44;[turn(m,'oak',x*(w/2-.04),z*(d/2-.04),0,.72,.032,C) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.04,.12,d-.04,(0,.66,0),C,r=.005);drwr(m,w-.16,.09,(0,.66,d/2-.016),C);BW(m,'oak',w-.06,.022,d-.06,(0,.18,0),C,r=.005);BW(m,'marbt',w+.02,.022,d+.02,(0,.731,0),(1.04,1,.98),r=.006);BW(m,'marbt',w,.17,.018,(0,.825,-d/2+.015),(1.04,1,.98),r=.006);[T(m,'brass',[(s*(w/2+.005),.60,-.10),(s*(w/2+.055),.60,-.08),(s*(w/2+.055),.60,.10),(s*(w/2+.005),.60,.12)],.007,8,k=4) for s in(-1,1)]
    L(m,'ceramic',[(0,.742),(.07,.742),(.075,.755),(.13,.79),(.17,.85),(.175,.855),(.165,.85),(.12,.795),(0,.765)],C=(1,.99,.97),n=44,sm=4);L(m,'ceramic',[(0,.768),(.05,.768),(.055,.78),(.085,.85),(.075,.93),(.045,.99),(.05,1.03),(.06,1.05),(.052,1.05),(.04,1.02),(.038,.98)],C=(1,.99,.97),n=36,sm=4);T(m,'ceramic',[(-.045,1.02,0),(-.11,1.01,0),(-.12,.92,0),(-.08,.86,0)],.010,9,(1,.99,.97),k=6);ring(m,'ceramic',.172,.003,(0,.854,0),(.45,.62,.85),n=44)
    g=rnd(3);[S(m,'gloss',.013,(.083*np.cos(a),.86+.02*np.sin(5*a),.083*np.sin(a)),PNK if i%2 else (.40,.55,.35),n=8) for i,a in enumerate(np.linspace(0,2*pi,13)[:-1])];cush(m,.30,.05,.20,(.12,.215,0),'terry');return m
def himir():   # high-tank toilet
    m=M();W=(1,1,.99);L(m,'ceramic',[(0,0),(.13,0),(.135,.02),(.09,.08),(.085,.17),(.13,.28),(.175,.37),(.185,.40),(.165,.40),(.12,.30),(.05,.24),(0,.235)],(0,0,.08),W,n=44,sm=4);T(m,'oak',[(.165*np.cos(t),.412,.08+.195*np.sin(t)) for t in np.linspace(0,2*pi,37)],.022,10,ROSE);o=M();T(o,'oak',[(.165*np.cos(t),.17+.19*np.sin(t),0) for t in np.linspace(0,2*pi,37)],.018,9,ROSE);BW(o,'oak',.30,.30,.014,(0,.17,0),ROSE,r=.006);m.merge(o,(0,.43,-.13),rx=-.16);BW(m,'ceramic',.20,.10,.16,(0,.36,-.16),W,r=.03)
    T(m,'brass',[(0,.36,-.20),(0,.50,-.235),(0,1.0,-.235),(0,1.72,-.235)],.017,12,k=4);[ring(m,'brass',.022,.006,(0,y,-.235),n=18) for y in(.62,1.2,1.66)];BW(m,'oak',.52,.27,.19,(0,1.86,-.18),ROSE,r=.008);BW(m,'oak',.57,.03,.23,(0,2.005,-.175),ROSE,r=.010);BW(m,'oak',.42,.17,.010,(0,1.86,-.082),ROSE,r=.004);[T(m,'black',[(s*.18,1.62,-.27),(s*.18,1.70,-.25),(s*.18,1.72,-.12)],.010,8,(2,2,2),k=4) for s in(-1,1)]
    T(m,'brass',[(.10,2.02,-.18),(.30,2.03,-.16)],.006,8);T(m,'brass',[(.30,2.03,-.16),(.30,1.15,-.16)],.0025,6);L(m,'ceramic',[(0,0),(.012,.005),(.016,.05),(.008,.09),(0,.092)],(.30,1.06,-.16),W,n=16,sm=3);return m
def psink():   # pedestal sink with brass taps
    m=M();W=(1,1,.99);L(m,'ceramic',[(0,0),(.15,0),(.155,.025),(.11,.07),(.085,.20),(.08,.45),(.10,.62),(.15,.70),(0,.70)],(0,0,-.02),W,n=40,sm=4);BW(m,'ceramic',.60,.13,.46,(0,.765,0),W,r=.045,seg=.03);BW(m,'ceramic',.62,.025,.48,(0,.835,0),W,r=.011);L(m,'ceramic',[(.19,.008),(.17,.002),(.10,-.04),(0,-.05)],(0,.85,.03),(.86,.86,.86),n=40,sm=3);ring(m,'ceramic',.19,.010,(0,.850,.03),W,n=40);cy(m,'brass',.018,.004,(0,.802,.03),n=18);BW(m,'ceramic',.60,.09,.025,(0,.88,-.225),W,r=.010);vtaps(m,0,.848,-.17);return m
VT=['#7a2436','#2f5d56','#2f3f6b','#a77a35','#5d3a63','#c79a96','#3b3a3a','#efe6d2']
add12('Victorian','Kitchen',[('vstove','Cast iron cookstove','range oven wood burning coal antique kitchen',vstove),('vicebx','Oak icebox','refrigerator fridge ice antique kitchen pantry',vicebx,OILC)])
add12('Victorian','Tables',[('vroll','Rolltop desk','office writing study library drawers',vroll,OILC),('vdtab','Dressing table with three mirrors','vanity makeup bedroom marble',vdtab,OILC),('treadl','Treadle sewing machine','sewing room table antique iron',treadle),('wstand','Washstand with pitcher and bowl','bedroom bathroom marble',wstand,OILC)])
add12('Victorian','Storage',[('vcurio','Curio cabinet','china glass display porcelain living parlor',vcurio,OILC),('vbkcs','Tall library bookcase','books bookshelf office study',vbkcs,OILC),('vhall','Hall stand with mirror','coat rack hooks umbrella entry hallway',vhall,OILC),('hatbx','Stack of hat boxes','closet bedroom ribbon',hatbx)])
add12('Victorian','Wall art',[('ovmr','Gilded overmantel mirror','large gold arched fireplace living',ovmr),('ovalp','Oval silhouettes','portraits pictures black frames hallway',ovalp)],'w')
add12('Victorian','Little things',[('vgram','Gramophone','record player phonograph music horn',vgram),('vbirdc','Birdcage on a stand','canary brass parlor living',vbirdc),('domec','Gilt clock under glass','mantel dome living',dome),('domef','Dried flowers under glass','dome mantel cloche living',O(dome,fl=True)),('coals','Coal scuttle and fire tools','fireplace hearth poker shovel living',coals),('fscr','Brass fan fire screen','fireplace hearth living',fscr),('dscren','Folding dressing screen','room divider bedroom velvet',dscreen,VT)])
add12('Victorian','Plants',[('jard','Palm in a glazed jardiniere','parlor plant pedestal majolica living',jard)])
add12('Victorian','Dishes',[('tsvc','Silver tea service','teapot sugar creamer tray dining',tsvc),('tierc','Three-tier cake stand','tea party dessert cakes dining',tierc)])
add12('Victorian','Soft things',[('swagc','Swagged velvet curtains','drapes window valance fringe living',swagc,VT)],'w')
add12('Victorian','Soft things',[('tpil','Tasselled velvet pillow','cushion throw sofa',tpil,VT)])
add12('Victorian','Kids',[('pramd','Wicker doll pram','toy carriage stroller',pram),('dollh','Dollhouse','toy miniature furniture',dollh),('rhorse','Dapple rocking horse','toy ride wooden',rhorse)])
add12('Victorian','Seating',[('wrock','Wicker porch rocker','rocking chair porch patio white',wrock,WHL)])
add12('Victorian','Bathroom',[('hitlt','High-tank toilet','pull chain oak seat',himir),('psink','Pedestal sink with brass taps','basin washbasin',psink)])
