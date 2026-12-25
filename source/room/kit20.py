"""More made for the Mediterranean villa (runs in kit2's namespace, after kit19): dark carved wood, wrought iron, clay, painted tile"""
TCL=(.72,.38,.22);MAJ=(.96,.92,.82);COB=(.07,.17,.42);YLW=(.90,.66,.16);LGR=(.20,.34,.12);PLW=(.96,.92,.84)
def ipull(m,x,y,z):ring(m,'black',.020,.004,(x,y-.012,z+.010),IRN,n=16,rx=pi/2);S(m,'black',.009,(x,y+.008,z+.006),IRN,n=9)
def rpan(m,w,h,c,C,mat='oak',n=2,k=3):   # raised square panels set in rows, facing +z
    x,y,z=c;W,H=w/n,h/k
    for i in range(n):
        for j in range(k):q=(x-w/2+(i+.5)*W,y-h/2+(j+.5)*H);BW(m,mat,W-.03,H-.03,.014,(*q,z),C,r=.004);BW(m,mat,W-.09,H-.09,.016,(*q,z+.010),C,r=.007)
def ttile(m,s,c,k=0,mat='gloss',ax=0):   # one painted tile facing +z: a flower, a star or a scroll in cobalt and yellow
    o=M();X(o,mat,s-.004,s-.004,.008,(0,0,0),MAJ,.0015);z=.0045
    def dot(x,y,r,C,sx=1,rz=0):o.merge(M().merge(discf(r,C,sx)),(x,y,z),rz=rz)
    if k%3==0:[dot(.24*s*np.cos(a),.24*s*np.sin(a),.13*s,COB,1.5,a) for a in np.arange(4)*pi/2+pi/4];dot(0,0,.10*s,YLW);[dot(.43*s*a,.43*s*b,.055*s,(.62,.22,.12)) for a in(-1,1) for b in(-1,1)]
    elif k%3==1:[dot(.23*s*np.cos(a),.23*s*np.sin(a),.09*s,(YLW,COB)[i%2],2.2,a) for i,a in enumerate(np.arange(8)*pi/4)];dot(0,0,.09*s,(.62,.22,.12))
    else:[dot(.40*s*a,.40*s*b,.10*s,(.16,.42,.36),1.7,np.arctan2(b,a)) for a in(-1,1) for b in(-1,1)];[dot(.20*s*np.cos(a),.20*s*np.sin(a),.10*s,COB,1.4,a) for a in np.arange(4)*pi/2];dot(0,0,.07*s,YLW)
    return m.merge(o,c,rx=ax)
def discf(r,C,sx=1,n=9):   # a flat painted spot
    a=np.linspace(0,2*pi,n+1)[:-1];V=np.concatenate([[(0,0,0)],np.stack([r*sx*np.cos(a),r*np.sin(a),0*a],1)]);i=np.arange(n);F=np.stack([0*i,1+i,1+(i+1)%n],1);return M().add('gloss',V,F,V[:,:2],C,np.tile((0,0,1.),(n+1,1)))
def ppot(m,r,h,c=(0,0,0),C=TCL,soil=True):   # a plain clay pot with a rolled rim
    L(m,'matte',[(0,0),(r*.68,0),(r*.72,.01),(r*.95,h*.82),(r*1.06,h*.84),(r*1.08,h*.98),(r*.98,h),(r*.93,h*.98),(r*.88,h*.86),(0,h*.86)],c,C,n=40);L(m,'soil',[(0,h*.90),(r*.90,h*.89),(r*.90,h*.86)],c,n=24) if soil else 0
def mrange():   # cobalt range with brass
    m=M();C=(.06,.13,.32);w,d=1.10,.64;BW(m,'enamel',w,.74,d,(0,.50,0),C,r=.010);BW(m,'black',w-.04,.12,d-.06,(0,.07,-.01),(1.5,1.5,1.5));BW(m,'steel',w+.02,.03,d+.03,(0,.885,.005),(.9,.9,.92),r=.006);f=d/2
    BW(m,'black',w-.06,.012,d-.10,(0,.905,0),(1.8,1.8,1.8),r=.004)
    for i,x in enumerate((-.36,0,.36)):
        for z in(-.13,.14):ring(m,'black',.09,.007,(x,.922,z),(2,2,2),n=26);[B(m,'black',.24,.012,.012,(x,.930,z),(2,2,2),ry=a) for a in(0,pi/2)];cy(m,'brass',.034,.012,(x,.912,z),n=20)
    for x,W in((-.265,.50),(.265,.50)):BW(m,'enamel',W,.40,.024,(x,.50,f+.006),C,r=.008);BW(m,'enamel',W-.16,.22,.006,(x,.47,f+.020),(.09,.18,.40),r=.004);[T(m,'brass',[(x-W*.38,.655,f+.02),(x-W*.38,.655,f+.055),(x+W*.38,.655,f+.055),(x+W*.38,.655,f+.02)],.009,9)];ring(m,'brass',.05,.004,(x,.47,f+.026),n=30,rx=pi/2);S(m,'brass',.020,(x,.47,f+.024),n=12)
    BW(m,'enamel',w-.02,.15,.024,(0,.215,f+.006),C,r=.008);T(m,'brass',[(-.3,.235,f+.02),(-.3,.235,f+.05),(.3,.235,f+.05),(.3,.235,f+.02)],.008,9);[(cy(m,'brass',.024,.026,(-.45+.128*i,.80,f+.004),n=20,rx=pi/2),B(m,'black',.004,.026,.006,(-.45+.128*i,.80,f+.032))) for i in range(8)];T(m,'brass',[(-w/2-.02,.875,f+.0),(-w/2-.02,.875,f+.06),(w/2+.02,.875,f+.06),(w/2+.02,.875,f+.0)],.011,10);[BW(m,'brass',.012,.72,.014,(s*(w/2-.004),.51,f+.008)) for s in(-1,1)];return m
def moven():   # wood-fired bread and pizza oven
    m=M();BW(m,'plast',1.30,.82,1.10,(0,.41,0),PLW,r=.02,seg=.2);BW(m,'terra',1.38,.055,1.18,(0,.845,0),r=.012);n=20
    P=[(-.32,.04),(-.32,.36)]+[(.32*np.cos(a),.36+.26*np.sin(a)) for a in np.linspace(pi,0,n)]+[(.32,.36),(.32,.04)];V=np.array([(x,y,.553) for x,y in P]);c=np.array([[0,.3,.553]]);V=np.concatenate([c,V]);k=len(P);F=np.array([[0,i,i+1] for i in range(1,k)]);F=F if np.cross(V[F[0,1]]-V[0],V[F[0,2]]-V[0])[2]>0 else F[:,::-1];m.add('soil',V,F,V[:,:2],(.25,.2,.18),np.tile((0,0,1.),(k+1,1)))
    [cy(m,'matte',.045,.40,(-.20+.10*(i%5)+.05*(i//5),.09+.08*(i//5),.30),[(.34,.23,.15),(.42,.30,.20)][i%2],n=12,rx=pi/2) for i in range(9)]
    [BW(m,'brick',.075,.10,.05,(.355*np.cos(a),.37+.30*np.sin(a),.565),(1,.8,.65),r=.006,rz=a) for a in np.linspace(0,pi,13)];[BW(m,'brick',.075,.085,.05,(s*.355,.07+.095*i,.565),(1,.8,.65),r=.006) for s in(-1,1) for i in range(3)]
    u,v,F=grid(48,16);th=u*2*pi;ph=v*pi/2;R=np.stack([.58*np.cos(ph)*np.cos(th),.87+.60*np.sin(ph)**.92,.50*np.cos(ph)*np.sin(th)-.03],1);N=smooth(R,F);F=F if (N*(R-np.array((0,.9,-.03)))).sum()>0 else F[:,::-1];m.add('plast',R,F,np.stack([u*3,v],1),PLW,smooth(R,F))
    BW(m,'plast',.70,.52,.16,(0,1.13,.47),PLW,r=.03);o=M();k=14;P=[(-.23,0),]+[(.23*np.cos(a),.10+.20*np.sin(a)) for a in np.linspace(pi,0,k)]+[(.23,0)];V=np.concatenate([[(0,.1,0)],[(x,y,0) for x,y in P]]);F=np.array([[0,i,i+1] for i in range(1,len(P))]+[[0,len(P),1]]);F=F if np.cross(V[F[2,1]]-V[0],V[F[2,2]]-V[0])[2]>0 else F[:,::-1];o.add('soil',V,F,V[:,:2],(.2,.15,.12),np.tile((0,0,1.),(len(V),1)));m.merge(o,(0,.875,.553))
    [BW(m,'brick',.055,.085,.05,(.262*np.cos(a),.975+.238*np.sin(a),.560),(1,.8,.65),r=.005,rz=a) for a in np.linspace(0,pi,13)];[BW(m,'brick',.055,.075,.05,(s*.262,.915,.560),(1,.8,.65),r=.005) for s in(-1,1)];g=rnd(3);[S(m,'glow',.03+.02*g.rand(),(g.uniform(-.13,.13),.90+.02*g.rand(),.556),(1,.38+.2*g.rand(),.06),sx=1.3,sy=.8,n=8) for _ in range(10)]
    cy(m,'plast',.12,.42,(0,1.40,.36),PLW,n=28);BW(m,'terra',.32,.03,.32,(0,1.83,.36),r=.006);[ttile(m,.115,(-.49+.14*i,.745,.553),i) for i in range(8)];return m
def mdeskv():   # writing chest on a trestle: many small drawers inlaid with bone
    m=M();C=SPAN;w,d=.96,.42
    for s in(-1,1):
        [turn(m,'oak',s*.36,z,.05,.70,.036,C) for z in(-.14,.14)];BW(m,'oak',.07,.055,.44,(s*.36,.028,0),C,r=.010);BW(m,'oak',.07,.045,.40,(s*.36,.705,0),C,r=.008);beam(m,'oak',(s*.36,.62,.0),(s*.36,.10,0),.02,.12,C) if False else 0
    T(m,'black',[(-.36,.16,0),(-.12,.46,0),(0,.52,0),(.12,.46,0),(.36,.16,0)],.010,9,IRN,k=6);BW(m,'oak',.70,.035,.05,(0,.685,0),C)
    BW(m,'oak',w,.50,d-.05,(0,.985,-.02),C,r=.006);BW(m,'oak',w+.02,.022,d-.02,(0,1.245,-.02),C,r=.006);f=d/2-.045;W=(w-.06)/4;BON=(.92,.86,.70)
    for i in range(4):
        for j in range(3):
            if i in(1,2) and j<2:continue
            x=-w/2+.03+(i+.5)*W;y=.82+.152*j;BW(m,'oak',W-.012,.140,.018,(x,y,f+.004),(.52,.33,.21),r=.003);o=M();[S(o,'card',.008,(.032*np.cos(a),.032*np.sin(a),0),BON,sx=1.9,n=7,rz=a) for a in np.arange(6)*pi/3];[B(o,'card',W-.05,.003,.002,(0,q*.052,0),BON) for q in(-1,1)];[B(o,'card',.003,.104,.002,(q*(W/2-.025),0,0),BON) for q in(-1,1)];m.merge(o,(x,y,f+.0135));S(m,'black',.010,(x,y,f+.020),IRN,n=9)
    BW(m,'oak',2*W-.012,.292,.018,(0,.896,f+.004),(.52,.33,.21),r=.003);[(cy(m,'brass',.013,.20,(s*.17,.795,f+.018),n=14),S(m,'brass',.017,(s*.17,1.0,f+.018),n=10)) for s in(-1,1)];o=M();[S(o,'card',.016,(.06*np.cos(a),.06*np.sin(a),0),BON,sx=2.1,n=8,rz=a) for a in np.arange(8)*pi/4];m.merge(o,(0,.90,f+.0125));S(m,'brass',.014,(0,.90,f+.022),n=10)
    BW(m,'oak',w-.02,.024,.40,(0,.728,d/2+.13),C,r=.004,uvrot=True);BW(m,'leather',w-.14,.003,.30,(0,.7415,d/2+.14),(.30,.10,.07),r=.001);[beam(m,'oak',(s*.36,.700,.10),(s*.36,.700,.42),.04,.03,C) for s in(-1,1)];[strap(m,s*.40,.99+.17,f+.014,.0,1,IRN,'black') for s in()];return m
def mvanit():   # carved dressing table, arched mirror
    m=M();C=SPAN;w,d=1.12,.48;[cabr(m,'oak',x*(w/2-.06),z*(d/2-.06),.62,C,s=x,q=z,r=.034) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.04,.14,d-.05,(0,.67,0),C,r=.006);BW(m,'oak',w+.03,.030,d+.02,(0,.752,0),C,r=.010,uvrot=True);[(BW(m,'oak',.31,.105,.020,(x,.67,d/2-.016),C,r=.006),ipull(m,x,.67,d/2-.004)) for x in(-.35,0,.35)];o=M();n=20;w2,h0=.29,.46
    P=[(-w2,0)]+[(w2*np.cos(a),h0+w2*np.sin(a)) for a in np.linspace(pi,0,n)]+[(w2,0)];V=np.concatenate([[(0,.3,0)],[(x,y,0) for x,y in P]]);k=len(P);F=np.array([[0,i,i%k+1] for i in range(1,k+1)]);F=F if np.cross(V[F[2,1]]-V[0],V[F[2,2]]-V[0])[2]>0 else F[:,::-1];o.add('mirror',V,F,V[:,:2],N=np.tile((0,0,1.),(k+1,1)));T(o,'oak',[(x*1.04,y,.002) for x,y in P],.026,9,C);BW(o,'oak',2*w2+.08,.05,.05,(0,-.005,0),C,r=.010);V2=V.copy();V2[:,2]=-.014;o.add('oak',V2,F[:,::-1],V2[:,:2],C,np.tile((0,0,-1.),(k+1,1)))
    [scroll(o,'oak',(s*.11,h0+w2+.045,0),.06,.013,C,s=s) for s in(-1,1)];S(o,'oak',.035,(0,h0+w2+.07,0),C,n=12);[turn(o,'oak',s*(w2+.075),0,0,.50,.020,C,n=12) for s in(-1,1)];m.merge(o,(0,.79,-.15),rx=-.06);return m
def mdoorc():   # coffee table made from an old door, iron studs
    m=M();C=SPAN;w,d=1.30,.66;[turn(m,'oak',x*(w/2-.09),z*(d/2-.09),0,.35,.048,C) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.12,.06,d-.12,(0,.355,0),C);[BW(m,'oak',(w-.006)/6*1-.004,.045,d-.004,(-w/2+(i+.5)*w/6,.405,0),tuple(np.array(C)*(.88+.05*((i*7)%5))),r=.005) for i in range(6)]
    for z in(-.22,.22):BW(m,'black',w+.006,.006,.055,(0,.430,z),IRN,r=.002);[S(m,'black',.014,(-w/2+.06+i*(w-.12)/7,.433,z),IRN,sy=.7,n=9) for i in range(8)]
    [BW(m,'black',.004,.05,.055,(s*(w/2+.002),.41,z),IRN) for s in(-1,1) for z in(-.22,.22)];ring(m,'black',.05,.007,(.0,.438,0),IRN,n=26);cy(m,'black',.03,.006,(0,.428,0),IRN,n=18);return m
def mconso():   # iron scroll console with a stone top
    m=M();w,d=1.25,.38;BW(m,'traver',w,.045,d,(0,.825,0),r=.014);[BW(m,'black',w-.10,.022,.022,(0,.79,z),IRN) for z in(-.14,.14)]
    for s in(-1,1):
        for z in(-.14,.14):T(m,'black',[(s*.56,.79,z),(s*.60,.60,z),(s*.50,.40,z),(s*.57,.18,z),(s*.60,.012,z*1.1)],.013,9,IRN,k=6);scroll(m,'black',(s*.42,.64,z),.105,.009,IRN,s=s,turns=1.7);scroll(m,'black',(s*.42,.22,z),.075,.008,IRN,s=-s,turns=1.5)
        [T(m,'black',[(s*q,y,-.14),(s*q,y,.14)],.008,8,IRN) for q,y in((.50,.40),(.57,.18))]
    T(m,'black',[(-.57,.18,0),(-.2,.30,0),(0,.34,0),(.2,.30,0),(.57,.18,0)],.010,8,IRN,k=6);S(m,'black',.03,(0,.345,0),IRN,n=12);return m
def mbistro():   # iron cafe table with a marble top
    m=M();cy(m,'marbt',.33,.022,(0,.715,0),n=52);ring(m,'brass',.332,.006,(0,.722,0),n=52);cy(m,'black',.05,.03,(0,.685,0),IRN);L(m,'black',[(0,.12),(.028,.12),(.018,.20),(.020,.40),(.034,.43),(.020,.46),(.017,.66),(.045,.69),(0,.69)],C=IRN,n=20)
    for a in np.arange(3)*2*pi/3+.5:c,s=np.cos(a),np.sin(a);T(m,'black',[(0,.17,0),(.10*c,.19,.10*s),(.20*c,.08,.20*s),(.27*c,.014,.27*s)],.015,9,IRN,k=6);S(m,'black',.022,(.27*c,.014,.27*s),IRN,sy=.6,n=10)
    return m
def marmo():   # panelled armoire
    m=M();C=SPAN;w,d,h=1.30,.60,2.05;BW(m,'oak',w,h-.22,d,(0,h/2+.02,0),C,r=.006);BW(m,'oak',w+.07,.10,d+.05,(0,.09,0),C,r=.014);[S(m,'oak',.055,(x*(w/2-.05),.035,z*(d/2-.05)),C,sy=.65,n=14) for x in(-1,1) for z in(-1,1)];[BW(m,'oak',w+a,.035,d+a*.8,(0,h-.10+.034*i,0),C,r=.012) for i,a in enumerate((.04,.10,.15))];f=d/2+.004
    for s in(-1,1):BW(m,'oak',w/2-.05,h-.36,.022,(s*(w/4-.012),h/2+.005,f),C,r=.004);rpan(m,w/2-.10,h-.42,(s*(w/4-.012),h/2+.005,f+.014),C,n=2,k=5);[S(m,'black',.013,(s*.030,.30+.18*i,f+.016),IRN,n=8) for i in range(9)];ipull(m,s*.055,1.02,f+.022);[strap(m,s*(w/2-.03),y,f+.028,.17,-s,IRN,'black') for y in(.45,1.66)]
    BW(m,'black',.05,.16,.006,(0,1.05,f+.026),IRN,r=.002);return m
def mplatr():   # wall rack of painted plates and jugs
    m=M();C=SPAN;w,h,d=1.05,.86,.17;carc(m,w,h,d,C,y=-h/2,sh=(.30,.58));m2=0;BW(m,'oak',w+.05,.028,d+.04,(0,h/2+.012,.01),C,r=.008);n=30;[BW(m,'oak',w/16-.0,.05-.022*abs(np.sin(i*pi/2)),.014,(-w/2+(i+.5)*w/16,h/2-.03,d/2-.004),C,r=.006) for i in range(16)];[T(m,'oak',[(-w/2,-h/2+y,d/2-.012),(w/2,-h/2+y,d/2-.012)],.007,8,C) for y in(.36,.64)];g=rnd(4)
    for j,(y,r) in enumerate(((.022,.115),(.302,.115),(.582,.105))):
        if j==0:
            for i in range(6):x=-.42+.168*i;L(m,'gloss',[(0,0),(.035,0),(.055,.05),(.048,.11),(.030,.14),(.036,.17),(.031,.17),(.024,.14),(0,.12)],(x,-h/2+y,.02),MAJ,n=24,sm=2);[ring(m,'gloss',q,.0035,(x,-h/2+y+yy,.02),c,n=24) for q,yy,c in((.054,.05,COB),(.0495,.105,YLW))];[S(m,'gloss',.013,(x+.052*np.sin(a),-h/2+y+.078,.02+.052*np.cos(a)),COB,n=7) for a in np.linspace(-1.2,1.2,5)];T(m,'gloss',[(x+.045,-h/2+y+.12,.02),(x+.085,-h/2+y+.11,.02),(x+.052,-h/2+y+.045,.02)],.006,7,COB,k=5)
        else:
            for i in range(4):
                o=M();L(o,'gloss',[(0,.006),(r*.55,.006),(r*.68,.016),(r,.024),(r,.019),(r*.6,.0),(0,0)],C=MAJ,n=36,rx=pi/2);c,e=[(COB,YLW),((.16,.42,.36),COB),((.62,.22,.12),YLW),(YLW,COB)][(i+j)%4];[S(o,'gloss',r*.11,(r*.82*np.cos(a),r*.82*np.sin(a),.021),c,n=8) for a in np.arange(12)*pi/6];[S(o,'gloss',r*.10,(r*.30*np.cos(a),r*.30*np.sin(a),.006),(c,e)[k%2],sx=1.7,n=8,rz=a) for k,a in enumerate(np.arange(8)*pi/4)];q=M();ring(q,'gloss',r*.60,r*.02,(0,0,0),e,n=36,rx=pi/2);o.merge(q,(0,0,.010));m.merge(o,(-.385+.257*i,-h/2+y+r+.004,-.035),rx=-.12)
    return m.merge(M()) if False else _shift(m,(0,0,d/2))
def _shift(m,c):return M().merge(m,c)
def mwiner():   # clay-tube wine rack in an iron frame
    m=M();n,k=5,6;r=.062;w,h=n*2*r+.05,k*2*r+.05;g=rnd(8);d=.30
    for x in(-1,1):[BW(m,'black',.022,h+.10,.022,(x*w/2,(h+.10)/2,z*(d/2-.02)),IRN) for z in(-1,1)]
    [BW(m,'black',w,.018,.022,(0,y,z*(d/2-.02)),IRN) for y in(.07,h+.09) for z in(-1,1)];[BW(m,'black',.018,.018,d-.04,(x*w/2,y,0),IRN) for x in(-1,1) for y in(.07,h+.09)]
    for i in range(n):
        for j in range(k):
            c=(-w/2+.025+r+i*2*r,.08+r+j*2*r);t=tuple(np.array(TCL)*(.85+.3*g.rand()));P=[(r-.002,-d/2),(r-.002,d/2),(r-.012,d/2),(r-.012,-d/2)];o=M();L(o,'matte',P+[P[0]],C=t,n=20);m.merge(o,(c[0],c[1],0),rx=pi/2)
            if g.rand()<.72:b=[(.05,.10,.05),(.10,.03,.05),(.30,.28,.10)][g.randint(3)];o=M();L(o,'gloss',[(0,0),(.034,0),(.037,.01),(.037,.19),(.016,.235),(.0145,.29),(0,.29)],C=b,n=16);cy(o,'plas',.0155,.05,(0,.243,0),[(.5,.06,.08),(.7,.55,.2),(.12,.12,.13)][g.randint(3)],n=14);m.merge(o,(c[0],c[1]-.010,-.13),rx=pi/2)
    return m
def mladder():   # ladder-back chair with a rush seat
    m=M();C=SPAN;[turn(m,'oak',s*.20,.18,0,.47,.020,C,n=12) for s in(-1,1)];[(beam(m,'oak',(s*.185,0,-.18),(s*.185,.45,-.18),.034,.034,C),beam(m,'oak',(s*.185,.45,-.18),(s*.185,1.02,-.25),.034,.032,C),S(m,'oak',.024,(s*.185,1.03,-.252),C,n=10)) for s in(-1,1)]
    for i in range(4):t=(.60+.125*i-.45)/.57;y=.60+.125*i;P=[(x,y+.022*(1-(x/.185)**2),-.18-.07*t-.018*(1-(x/.185)**2)) for x in np.linspace(-.185,.185,7)];[beam(m,'oak',P[j],P[j+1],.014,.055,C) for j in range(6)]
    [T(m,'oak',[(-.19,y,z),(.19,y,z)],.011,9,C) for y,z in((.14,.18),(.27,.18),(.20,-.18))];[T(m,'oak',[(s*.195,y,-.18),(s*.195,y,.18)],.011,9,C) for s in(-1,1) for y in(.12,.24)]
    A=(.96,.78,.48)
    for q in range(4):   # woven in four triangles
        o=M()
        for i in range(9):t=(i+.5)/9;W=.215*t;T(o,'jute',[(-W,.458+.006*np.sin(t*3),.20*t),(W,.458+.006*np.sin(t*3),.20*t)],.0128,6,tuple(np.array(A)*(.86+.14*(i%2))))
        m.merge(o,ry=q*pi/2)
    return m
def mcurul():   # upholstered X bench
    m=M();C=SPAN;w=1.10
    for z in(-.17,.17):
        for s in(-1,1):p=[(s*(w/2-.06),.44,z),(s*(w/2-.16),.34,z),(0,.21,z),(-s*(w/2-.16),.09,z),(-s*(w/2-.05),.012,z)];c=curve(p,6);[beam(m,'oak',tuple(c[i]),tuple(c[i+1]),.045,.034,C) for i in range(len(c)-1)]
        cy(m,'brass',.030,.012,(0,.21,z+(.018 if z>0 else -.030)),n=20,rx=pi/2)
    T(m,'oak',[(0,.21,-.17),(0,.21,.17)],.016,10,C);[BW(m,'oak',.05,.05,.42,(s*(w/2-.05),.45,0),C,r=.010) for s in(-1,1)];cush(m,w,.12,.46,(0,.515,0),'velvet',puff=.03);nails(m,[(x,.468,s*.232) for x in np.linspace(-w/2+.05,w/2-.05,20) for s in(-1,1)]);return m
def mbarst():   # iron bar stool, leather seat and low back
    m=M();[T(m,'black',[(x*.15,.70,z*.15),(x*.19,.35,z*.19),(x*.22,.012,z*.22)],.012,9,IRN,k=5) for x in(-1,1) for z in(-1,1)];o=.19;[T(m,'black',[(a*.205,.24,b*.205),(c*.205,.24,e*.205)],.009,8,IRN) for a,b,c,e in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))];cush(m,.40,.07,.40,(0,.735,0),'leather');BW(m,'black',.38,.02,.38,(0,.695,0),IRN)
    [T(m,'black',[(s*.17,.70,-.17),(s*.18,.90,-.21),(s*.15,1.06,-.24)],.011,9,IRN,k=5) for s in(-1,1)];T(m,'black',[(-.15,1.06,-.24),(0,1.10,-.25),(.15,1.06,-.24)],.011,9,IRN,k=6);[scroll(m,'black',(s*.065,.94,-.215),.06,.007,IRN,s=s) for s in(-1,1)];nails(m,[(x,.72,.205) for x in np.linspace(-.17,.17,8)]);return m
def march():   # tall arched mirror in rough plaster
    m=M();w2,h0=.36,.62;n=24;P=[(-w2,-.72)]+[(w2*np.cos(a),h0-.30+w2*np.sin(a)) for a in np.linspace(pi,0,n)]+[(w2,-.72)];k=len(P);V=np.concatenate([[(0,-.1,.012)],[(x,y,.012) for x,y in P]]);F=np.array([[0,i,i%k+1] for i in range(1,k+1)]);F=F if np.cross(V[F[3,1]]-V[0],V[F[3,2]]-V[0])[2]>0 else F[:,::-1];m.add('mirror',V,F,V[:,:2],N=np.tile((0,0,1.),(k+1,1)))
    c=(0,-.1);Q=P+[P[0]]
    for i in range(len(Q)-1):
        (x0,y0),(x1,y1)=Q[i],Q[i+1];l=np.hypot(x1-x0,y1-y0);out=np.array(((y0-y1)/l,(x1-x0)/l));mid=np.array(((x0+x1)/2,(y0+y1)/2));out=out if np.dot(out,mid-np.array(c))>0 else -out;p=mid+out*.045;BW(m,'plast',l+(.10 if i in(0,k-2,k-1) else .012),.095,.045,(p[0],p[1],.022),PLW,r=.012,rz=np.arctan2(y1-y0,x1-x0))
    return m
def mmural():   # painted tile picture: a lemon tree in a jar
    m=M();n,k=5,7;s=.115;w,h=n*s,k*s;[X(m,'gloss',s-.003,s-.003,.010,(-w/2+(i+.5)*s,-h/2+(j+.5)*s,.008),MAJ,.0015) for i in range(n) for j in range(k)];z=.0136;g=rnd(5)
    def spot(x,y,r,C,sx=1,rz=0,dz=0):m.merge(discf(r,C,sx),(x,y,z+dz),rz=rz)
    [spot(0,-.30+.02*i,.075+.045*np.sin(pi*(i+.8)/8.5),COB,1,0,0) for i in range(8)];[spot(-.07+.035*i,-.215,.014,YLW,1,0,.0004) for i in range(5)];[spot(-.055+.0275*i,-.265,.009,MAJ,1.6,pi/4*(-1)**i,.0004) for i in range(5)]
    [spot(.004*np.sin(i),-.13+.022*i,.012,(.30,.18,.10)) for i in range(9)]
    for i in range(120):a=g.uniform(0,2*pi);r=np.sqrt(g.rand());spot(.20*r*np.cos(a),.17+.17*r*np.sin(a),.019,[(.10,.28,.14),(.18,.40,.16),(.08,.22,.20)][i%3],2,g.uniform(0,3.1),.0002+.0001*(i%5))
    for i in range(17):a=i*2.4;r=np.sqrt((i+.5)/17);x,y=.18*r*np.cos(a),.17+.15*r*np.sin(a);spot(x,y,.023,YLW,1.25,g.uniform(0,3),.0009);spot(x-.006,y+.007,.007,(1,.86,.45),1.3,0,.0012)
    for q in(-1,1):spot(q*.20,-.12,.030,COB,1.6,q*.5,.0002);spot(q*.225,-.10,.016,COB,1,0,.0002);spot(q*.245,-.103,.007,YLW,2,0,.0003);[spot(q*(.165-.012*i),-.135-.01*i,.013,(.16,.42,.36),2.4,q*(.6+.2*i),.0003) for i in range(3)]
    b=.03;[BW(m,'gloss',w+2*b,b,.014,(0,q*(h/2+b/2),.010),COB,r=.004) for q in(-1,1)];[BW(m,'gloss',b,h,.014,(q*(w/2+b/2),0,.010),COB,r=.004) for q in(-1,1)];[m.merge(discf(.008,YLW),(-w/2+w*i/14,q*(h/2+b/2),.0178)) for i in range(15) for q in(-1,1)];return m
def msunm():   # iron sun with a round mirror
    m=M();cy(m,'mirror',.17,.004,(0,0,.018),n=48,rx=pi/2);ring(m,'brass',.175,.014,(0,0,.018),n=48,rx=pi/2);n=24
    for i in range(n):
        a=i*2*pi/n;c,s=np.cos(a),np.sin(a);l=.19 if i%2 else .13;o=M()
        if i%2:T(o,'brass',[(.18,0,.014),(.18+l*.35,.018,.014),(.18+l*.7,-.018,.014),(.18+l,0,.014)],.0065,7,k=6)
        else:P=np.array([(.18,-.020,.012),(.18,.020,.012),(.18+l,0,.012),(.18+l*.3,0,.024)]);F=np.array([[0,2,3],[2,1,3],[1,0,3]]);V=P[F].reshape(-1,3);N=np.repeat([np.cross(V[3*j+1]-V[3*j],V[3*j+2]-V[3*j]) for j in range(3)],3,0);N=N/np.linalg.norm(N,axis=1)[:,None];o.add('brass',V,np.arange(9).reshape(3,3),V[:,:2],N=N)
        m.merge(o,rz=a)
    return m
def mtapes():   # woven hanging with a pomegranate tree
    m=M();w,h=1.10,1.45;T(m,'black',[(-w/2-.07,h/2,.04),(w/2+.07,h/2,.04)],.011,10,IRN);[S(m,'black',.022,(s*(w/2+.08),h/2,.04),IRN,n=10) for s in(-1,1)];FLD=(.30,.08,.07);GLD=(.78,.56,.24);B(m,'wool',w,h-.04,.010,(0,-.02,.03),FLD);z=.0375
    [ring(m,'black',.017,.0035,(-w/2+.06+i*(w-.12)/7,h/2,.04),IRN,n=14) for i in range(8)]
    def spot(x,y,r,C,sx=1,rz=0,dz=0):
        d=discf(r,C,sx,12);[m.merge(M().add('wool',*v),(x,y-.02,z+dz),rz=rz) for v in d.p['gloss']]
    [B(m,'wool',w-2*e,t,.003,(0,s*(h/2-.02-e)-.02,.0355),c) for e,t,c in((.035,.022,GLD),(.115,.012,GLD),(.075,.045,(.08,.12,.20))) for s in(-1,1)];[B(m,'wool',t,h-.04-2*e,.003,(s*(w/2-e),-.02,.0355),c) for e,t,c in((.035,.022,GLD),(.115,.012,GLD),(.075,.045,(.08,.12,.20))) for s in(-1,1)]
    [spot(s*(w/2-.075),-h/2+.10+.082*i,.013,GLD,1.3,pi/4*(i%2*2-1)) for i in range(16) for s in(-1,1)];[spot(-w/2+.14+.0825*i,s*(h/2-.095),.013,GLD,1.3,pi/4*(i%2*2-1)) for i in range(11) for s in(-1,1)]
    [spot(0,-.42+.05*i,.020-.0012*i,GLD) for i in range(12)];LF=[(.24,.34,.16),(.34,.44,.20),(.16,.28,.24)]
    for s in(-1,1):
        for y0,R,t in((-.12,.27,.9),(.10,.25,1.0),(.28,.20,1.2)):
            for i in range(9):q=i/8;x=s*R*np.sin(q*t*1.25);y=y0+R*(1-np.cos(q*t*1.6))*.9;spot(x,y,.010,GLD);spot(x+s*.02,y+.030,.018,LF[i%3],2.1,s*(.9-q),.0006);spot(x+s*.01,y-.030,.018,LF[(i+1)%3],2.1,-s*(.5+q),.0006)
            spot(x+s*.02,y+.035,.052,(.72,.22,.12),1,0,.0010);spot(x+s*.02,y+.030,.030,GLD,1,0,.0014);[spot(x+s*.02+dx,y+.030+dy,.007,(.60,.10,.08),1,0,.0018) for dx,dy in((0,0),(.012,.010),(-.012,.010),(.010,-.012),(-.010,-.012))]
    spot(0,.40,.055,(.72,.22,.12),1,0,.0010);spot(0,.395,.032,GLD,1,0,.0014);[spot(-.16+.032*i,-.45,.024,LF[i%3],1.7,(i-5)*.25,.0004) for i in range(11)];g=rnd(4);[T(m,'wool',[(x,-h/2,.03),(x+g.uniform(-.006,.006),-h/2-.06,.032)],.0035,5,GLD) for x in np.linspace(-w/2+.01,w/2-.01,52)];return m
def mjug():   # painted jug
    m=M();L(m,'gloss',[(0,0),(.055,0),(.06,.01),(.095,.08),(.098,.13),(.07,.19),(.048,.23),(.055,.275),(.049,.275),(.041,.23),(0,.20)],C=MAJ,n=44,sm=4);[ring(m,'gloss',r,.004,(0,y,0),c,n=44) for r,y,c in((.079,.045,COB),(.0855,.165,COB),(.050,.215,YLW))];T(m,'gloss',[(.05,.255,0),(.12,.25,0),(.135,.17,0),(.09,.10,0)],.010,9,COB,k=6);S(m,'gloss',.02,(-.058,.268,0),MAJ,sx=1.3,sy=.6,n=10)
    for a in np.arange(5)*2*pi/5+.6:c,s=np.sin(a),np.cos(a);r=.0985;S(m,'gloss',.016,(r*c,.108,r*s),YLW,n=9);[S(m,'gloss',.012,((r)*np.sin(a+.24*np.cos(b)),.108+.024*np.sin(b),r*np.cos(a+.24*np.cos(b))),COB,n=8) for b in np.arange(6)*pi/3];[S(m,'gloss',.011,(r*np.sin(a+.63),.108+q,r*np.cos(a+.63)),(.16,.42,.36),sy=1.6,n=7) for q in(-.018,.018)]
    return m
def mlembo():   # painted bowl full of lemons
    m=M();L(m,'gloss',[(0,0),(.06,0),(.062,.012),(.12,.05),(.165,.10),(.158,.10),(.112,.056),(0,.02)],C=MAJ,n=48,sm=4);[ring(m,'gloss',r,.004,(0,y,0),c,n=48) for r,y,c in((.163,.10,COB),(.092,.032,YLW))];[S(m,'gloss',.013,(.142*np.cos(a),.072,.142*np.sin(a)),(COB,YLW)[i%2],n=8) for i,a in enumerate(np.arange(20)*pi/10)];g=rnd(4)
    for x,y,z in((-.07,.082,.02),(.05,.084,.06),(.06,.082,-.05),(-.03,.083,-.075),(-.02,.085,.085),(.0,.135,0),(.055,.132,.01),(-.05,.13,-.02)):o=M();S(o,'plas',.032,(0,0,0),(.98,.80,.16),sx=1.22,n=16);S(o,'plas',.010,(.038,0,0),(.96,.76,.14),n=8);m.merge(o,(x,y,z),ry=g.uniform(0,6),rz=g.uniform(-.4,.4))
    [leaf(m,(x,.14,z),y,.5,.075,.030,LGR,mat='leafm') for x,z,y in((.02,.03,.8),(-.04,.02,3.4))];return m
def mampho():   # amphora in an iron stand
    m=M();C=(.78,.50,.33);L(m,'matte',[(0,.10),(.025,.11),(.06,.22),(.125,.42),(.135,.52),(.10,.63),(.05,.69),(.042,.80),(.062,.84),(.052,.84),(.034,.80),(0,.70)],C=C,n=44,sm=4);[T(m,'matte',[(s*.045,.79,0),(s*.12,.80,0),(s*.135,.72,0),(s*.105,.625,0)],.012,9,C,k=6) for s in(-1,1)];[ring(m,'matte',r,.004,(0,y,0),(.35,.16,.10),n=44) for r,y in((.134,.50),(.132,.47))];ring(m,'black',.128,.008,(0,.40,0),IRN,n=36);ring(m,'black',.06,.006,(0,.19,0),IRN,n=24)
    for a in np.arange(3)*2*pi/3:c,s=np.cos(a),np.sin(a);T(m,'black',[(.128*c,.40,.128*s),(.115*c,.25,.115*s),(.14*c,.09,.14*s),(.17*c,.012,.17*s)],.008,8,IRN,k=6)
    return m
def mstarl():   # hanging star lantern in coloured glass
    m=M();ph=(1+5**.5)/2;V=np.array([(a,b*ph,0) for a in(-1,1) for b in(-1,1)]+[(0,a,b*ph) for a in(-1,1) for b in(-1,1)]+[(b*ph,0,a) for a in(-1,1) for b in(-1,1)],float);V/=np.linalg.norm(V[0]);R=.115;y=-.62;cen=np.array((0,y,0))
    f=[(i,j,k) for i in range(12) for j in range(i+1,12) for k in range(j+1,12) if all(abs(np.linalg.norm(V[a]-V[b])-1.0515)<.01 for a,b in((i,j),(j,k),(i,k)))];COL=[(1.05,.80,.38),(1.0,.46,.20),(.42,.72,.86),(.98,.88,.60)]
    for t,(i,j,k) in enumerate(f):
        a,b,c=(V[q]*R for q in(i,j,k));n=(a+b+c)/3;n/=np.linalg.norm(n);tip=n*R*2.05
        for p,q in((a,b),(b,c),(c,a)):
            nn=np.cross(q-p,tip-p);P=[p,q,tip];
            if np.dot(nn,(p+q)/2-n*R*.75)<0:P=[q,p,tip];nn=-nn
            nn/=np.linalg.norm(nn);m.add('shade',np.array(P)+cen,np.array([[0,1,2]]),np.zeros((3,2)),COL[t%4],np.array([nn]*3))
        [bar7(m,'brass',tuple(p+cen),tuple(tip+cen),.0024,(.6,.45,.25)) for p in(a,b,c)]
    [bar7(m,'brass',tuple(V[i]*R+cen),tuple(V[j]*R+cen),.003,(.6,.45,.25)) for i in range(12) for j in range(i+1,12) if abs(np.linalg.norm(V[i]-V[j])-1.0515)<.01];cy(m,'black',.05,.016,(0,-.016,0),IRN);[ring(m,'black',.013,.0028,(0,-.03-.0225*i,0),IRN,n=12,rx=pi/2 if i%2 else 0) for i in range(17)];bulb(m,(0,y,0),.032);return m
def marmil():   # armillary sphere
    m=M();L(m,'stone',[(0,0),(.075,0),(.075,.02),(.05,.03),(.03,.05),(.022,.09),(0,.09)],C=(.9,.85,.75),n=30);cy(m,'brass',.008,.05,(0,.09,0));c=(0,.29,0);R=.15;o=M();ring(o,'brass',R,.005,(0,0,0),n=52);ring(o,'brass',R,.005,(0,0,0),n=52,rx=pi/2);q=M();ring(q,'brass',R*.98,.004,(0,0,0),n=52,rx=pi/2);o.merge(q,ry=pi/2);q=M();ring(q,'brass',R*1.02,.007,(0,0,0),(1,.9,.7),n=52);o.merge(q,rx=.41);[ring(o,'brass',R*np.cos(l),.0032,(0,R*np.sin(l),0),n=44) for l in(.41,-.41,1.16,-1.16)];T(o,'brass',[(0,-R*1.22,0),(0,R*1.25,0)],.004,8);S(o,'brass',.030,(0,0,0),(.55,.75,.8),n=16);S(o,'brass',.010,(0,R*1.27,0),n=10);m.merge(o,c,rz=.41);T(m,'brass',[(0,.13,-.0),(.0,.135,0)],.02,10);return m
def mtpil():   # pillow in a tile pattern
    m=M();m.merge(K.pillow('linen',.46,seed=8),(0,0,0));A=(.16,.26,.44);D=(.80,.55,.22)
    def sf(x,y):return .075+.045*max(0,(1-(x/.225)**2))*max(0,(1-(y/.225)**2))**1.0*1.0
    for s in(-1,1):
        o=M()
        for i in range(3):
            for j in range(3):
                X0,Y0=(-.12+.12*i,-.12+.12*j);z=pilz(X0,Y0)
                def sp(x,y,r,C,sx=1,rz=0,dz=0):[o.merge(M().add('cotton',*v),(X0+x,Y0+y,z+dz),rz=rz) for v in discf(r,C,sx).p['gloss']]
                [sp(.028*np.cos(a),.028*np.sin(a),.012,A,1.7,a) for a in np.arange(4)*pi/2+pi/4];sp(0,0,.011,D,1,0,.0004);[sp(.038*np.cos(a),.038*np.sin(a),.006,D) for a in np.arange(4)*pi/2]
        q=M();q.merge(o,ry=0 if s>0 else pi);m.merge(q,(0,.218,0),rx=-.18)
    return m
def mcurt():   # full linen curtains on an iron rod with rings
    m=M();w,h=1.6,2.3;T(m,'black',[(-w/2-.10,h/2,.08),(w/2+.10,h/2,.08)],.012,12,IRN);[(scroll(m,'black',(s*(w/2+.13),h/2,.08),.045,.008,IRN,s=s),T(m,'black',[(s*(w/2+.02),h/2,.08),(s*(w/2+.02),h/2-.04,.05),(s*(w/2+.02),h/2-.03,.0)],.008,8,IRN,k=5)) for s in(-1,1)]
    for s in(-1,1):
        u,v,F=grid(66,26);yy=v;tie=np.exp(-((yy-.38)/.13)**2);W=.46*(1-.55*tie);ctr=s*(w/2-.23)+s*.10*tie;amp=.030*(1-.35*tie);P=np.stack([ctr+(u-.5)*W,-h/2+yy*(h-.05),.08+amp*np.sin(u*2*pi*8)+.012*np.sin(u*2*pi*3+yy*4)],1);N=smooth(P,F);N=N if N[:,2].mean()>0 else -N;G=F if np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])[2]>0 else F[:,::-1];m.add('linen',np.concatenate([P,P]),np.concatenate([G,G[:,::-1]+len(P)]),np.concatenate([P[:,:2]]*2),(1,1,1),np.concatenate([N,-N]))
        [ring(m,'black',.020,.0035,(s*(w/2-.23)+(i/7-.5)*.42,h/2-.006,.08),IRN,n=14,rx=0) for i in range(8)];y=-h/2+.38*(h-.05);T(m,'jute',[(s*(w/2-.02)+.0,y+.02,.02),(s*(w/2-.23)+s*.10,y-.01,.135),(s*(w/2-.23)-s*.02,y-.0,.10),(s*(w/2-.23)-s*.02,y+.01,.04)],.011,8,(.95,.75,.45),k=6);T(m,'jute',[(s*(w/2-.13),y-.02,.13),(s*(w/2-.13),y-.14,.135)],.016,8,(.95,.75,.45),k=4)
    return m
def mboat():   # wooden fishing boat with a sail
    m=M();u,v,F=grid(22,8);t=u*2-1;W=.075*(1-np.abs(t)**2.3);a=(v-.5)*pi;P=np.stack([t*.19,.075+.02*np.abs(t)**2-.065*np.cos(a)*(1-.35*np.abs(t)**3),W*np.sin(a)],1);N=smooth(P,F);N=N if N[:,1].mean()<0 else -N;G=F if np.cross(P[F[60,1]]-P[F[60,0]],P[F[60,2]]-P[F[60,0]])[1]<0 else F[:,::-1];m.add('matte',np.concatenate([P,P]),np.concatenate([G,G[:,::-1]+len(P)]),np.concatenate([P[:,:2]]*2),(.10,.32,.52),np.concatenate([N,-N]))
    for s in(-1,1):T(m,'matte',[(t*.19,.077+.02*abs(t)**2,s*.075*(1-abs(t)**2.3)) for t in np.linspace(-1,1,13)],.005,7,(.95,.92,.85),k=2)
    [B(m,'oak',.03,.006,.125,(x,.062,0),(1.1,.85,.6)) for x in(-.06,.05)];cy(m,'oak',.005,.30,(-.01,.03,0),(1.1,.85,.6),n=10);T(m,'oak',[(-.10,.12,0),(.10,.33,0)],.004,7,(1.1,.85,.6));V=np.array([(-.10,.12,.002),(.10,.33,.002),(.13,.10,.012)]);V2=np.concatenate([V,V]);m.add('cotton',V2,np.array([[0,2,1],[3,4,5]]),V2[:,:2],(.92,.45,.25),np.array([(0,0,1.)]*3+[(0,0,-1.)]*3))
    [S(m,'matte',.010,(s*.15,.093,z),(.95,.92,.85),n=9) for s in(1,) for z in(-.024,.024)];BW(m,'oak',.12,.012,.06,(0,.006,0),(1.1,.85,.6),r=.003);return m
def mbasin():   # painted basin on a tiled stand with iron legs
    m=M();w,d=.80,.52;BW(m,'plast',w,.10,d,(0,.80,0),PLW,r=.008);n=7;[ttile(m,w/n,(-w/2+(i+.5)*w/n,.80,d/2+.002),i) for i in range(n)];k=5
    for i in range(n):
        for j in range(k):
            x,z=-w/2+(i+.5)*w/n,-d/2+(j+.5)*d/k
            if np.hypot(x,(z-.02)*1.15)>.20:ttile(m,w/n*.98,(x,.852,z),i+j,ax=-pi/2)
    L(m,'gloss',[(0,.72),(.08,.725),(.17,.79),(.205,.858),(.222,.862),(.222,.855),(.21,.845)],(0,0,.02),MAJ,n=48,sm=3);[ring(m,'gloss',r,.0035,(0,y,.02),c,n=44) for r,y,c in((.214,.864,COB),(.155,.775,COB),(.11,.742,YLW))];[S(m,'gloss',.012,(.19*np.cos(a),.822,.02+.19*np.sin(a)),(COB,YLW)[i%2],n=7) for i,a in enumerate(np.arange(18)*pi/9)];cy(m,'brass',.02,.004,(0,.722,.02),n=18)
    T(m,'brass',[(0,.85,-.20),(0,.99,-.20),(0,1.03,-.16),(0,1.02,-.09),(0,.985,-.075)],.012,11,(.62,.42,.24),k=6);[(cy(m,'brass',.013,.04,(s*.10,.855,-.20),(.62,.42,.24),n=14),[T(m,'brass',[(s*.10-.026*a,.905,-.20-.026*b),(s*.10+.026*a,.905,-.20+.026*b)],.005,7,(.62,.42,.24)) for a,b in((1,0),(0,1))]) for s in(-1,1)]
    for s in(-1,1):
        for z in(-1,1):T(m,'black',[(s*.35,.75,z*.21),(s*.37,.40,z*.22),(s*.35,.10,z*.21),(s*.38,.012,z*.23)],.013,9,IRN,k=6)
        scroll(m,'black',(s*.27,.65,.21),.075,.008,IRN,s=s)
    [T(m,'black',[(-.355,.22,z),(.355,.22,z)],.009,8,IRN) for z in(-.21,.21)];[T(m,'black',[(x,.22,-.21),(x,.22,.21)],.006,7,IRN) for x in np.linspace(-.30,.30,9)];[cush(m,.32,.055,.24,(-.12,.26+.058*i,0),'terry') for i in range(3)];return m
def mtmir():   # bath mirror in a frame of painted tiles
    m=M();s=.105;n,k=6,7;[ttile(m,s,((i-(n-1)/2)*s,(j-(k-1)/2)*s,.010),i+j) for i in range(n) for j in range(k) if i in(0,n-1) or j in(0,k-1)];B(m,'mirror',(n-2)*s,(k-2)*s,.004,(0,0,.008));B(m,'black',n*s+.012,k*s+.012,.006,(0,0,.003),IRN);return m
def mtree(kind='olive'):   # a potted tree for inside or a courtyard
    m=M();g=rnd(11 if kind=='olive' else 5);h=.42;ppot(m,.24,.40);C=(.42,.36,.30) if kind=='olive' else (.36,.26,.18);tr=[(0,.34,0),(.02,.55,.01),(-.02,.80,-.01),(.01,1.02,0)];T(m,'matte',tr,.030 if kind=='olive' else .022,9,C,k=6);top=np.array(tr[-1]);LF=[(.20,.26,.16),(.26,.32,.21),(.15,.21,.13)] if kind=='olive' else [(.12,.30,.09),(.18,.38,.11),(.10,.25,.08)]
    for i in range(26):
        a=g.uniform(0,2*pi);e=g.uniform(-.2,1.4);l=g.uniform(.22,.42);dr=np.array((np.cos(a)*np.cos(e),np.sin(e)*.95+.10,np.sin(a)*np.cos(e)));p=[top-(0,.05,0),top+dr*l*.5+g.normal(0,.02,3),top+dr*l];T(m,'matte',[tuple(q) for q in p],.007,5,C,k=3)
        for j in range(22 if kind=='olive' else 14):
            t=.35+.65*g.rand();q=top+dr*l*t+g.normal(0,.018,3);leaf(m,tuple(q),g.uniform(0,2*pi),g.uniform(-.3,1.0),.095 if kind=='olive' else .105,.026 if kind=='olive' else .050,LF[g.randint(3)],nt=3,ns=2)
        if i%2 and kind!='olive':q=top+dr*l*.95+np.array((0,-.045,0));o=M();S(o,'plas',.028,(0,0,0),(.98,.80,.16),sy=1.2,n=12);S(o,'plas',.009,(0,-.034,0),(.96,.76,.14),n=7);m.merge(o,tuple(q),rz=g.uniform(-.4,.4))
        elif i%3==0 and kind=='olive':S(m,'plas',.010,tuple(top+dr*l*.8+np.array((0,-.02,0))),(.20,.18,.14),sy=1.3,n=8)
    return m
def mboug():   # bougainvillea on an iron fan trellis
    m=M();g=rnd(21);ppot(m,.21,.34,C=(.12,.28,.46));[T(m,'black',[(.02*i,.30,-.02),(.05*i,.80,-.03),(.13*i,1.55,-.04)],.006,6,IRN,k=5) for i in range(-3,4)];[T(m,'black',[(-.30*q,y,-.035),(0,y+.03,-.035),(.30*q,y,-.035)],.005,6,IRN,k=4) for y,q in((.75,.45),(1.10,.80),(1.45,1.15))];PK=[(.86,.10,.42),(.92,.20,.52),(.74,.08,.38)]
    for i in range(210):
        t=np.sqrt(g.rand());y=.45+1.15*t;x=g.uniform(-1,1)*(.10+.30*t);z=g.uniform(-.05,.09);q=(x,y,z)
        if i%5<2:leaf(m,q,g.uniform(0,6.3),g.uniform(-.2,.8),.10,.062,(.16,.34,.12),nt=3,ns=2);continue
        o=M();a0=g.uniform(0,6);[leaf(o,(0,0,0),a0+a,.75,.068,.062,PK[g.randint(3)],nt=3,ns=2,mat='petal') for a in np.arange(3)*2*pi/3];S(o,'petal',.004,(0,.018,0),(1,.95,.75),n=5);m.merge(o,q,rx=g.uniform(.1,1.4),ry=g.uniform(-.8,.8))
    [T(m,'matte',[(x*.2,.28,0),(x*.5+.03,.7,0),(x,1.2,0)],.008,6,(.36,.26,.18),k=5) for x in(-.2,-.05,.12,.22)];return m
def mherb():   # three painted pots of herbs on an iron tray
    m=M();BW(m,'black',.56,.012,.19,(0,.010,0),IRN,r=.004);[T(m,'black',[(s*.27,.012,-.07),(s*.31,.05,-.05),(s*.31,.05,.05),(s*.27,.012,.07)],.006,7,IRN,k=5) for s in(-1,1)];g=rnd(6)
    for i,(x,c) in enumerate(((-.18,COB),(0,YLW),(.18,(.16,.42,.36)))):
        L(m,'gloss',[(0,0),(.05,0),(.072,.10),(.078,.105),(.078,.125),(.070,.125),(.066,.10),(0,.10)],(x,.016,0),MAJ,n=30);[S(m,'gloss',.011,(x+.066*np.sin(a),.075,.066*np.cos(a)),c,sy=1.5,n=7) for a in np.arange(10)*pi/5];ring(m,'gloss',.077,.004,(x,.125,0),c,n=30);cy(m,'soil',.066,.004,(x,.122,0),n=18)
        for j in range(70):
            a=g.uniform(0,6.3);r=.055*np.sqrt(g.rand());y=g.uniform(.0,1);b=(x+r*np.cos(a)*(1+y*.5),.13+y*(.10,.15,.09)[i],r*np.sin(a)*(1+y*.5))
            if i==1:T(m,'leafm',[(x+r*np.cos(a),.125,r*np.sin(a)),(x+r*1.5*np.cos(a),.25+.05*g.rand(),r*1.5*np.sin(a))],.0032,5,(.36,.46,.36))
            else:leaf(m,b,a,.5,(.055,0,.040)[i],(.036,0,.022)[i],[(.09,.25,.05),(0,0,0),(.17,.25,.13)][i],nt=3,ns=2)
    return m
def mvinea():   # iron arbour with a grapevine
    m=M();w,d,h=1.9,1.1,2.25;g=rnd(9)
    for x in(-1,1):
        for z in(-1,1):T(m,'black',[(x*w/2,0,z*d/2),(x*w/2,1.75,z*d/2),(x*w*.36,2.18,z*d/2),(0,2.34,z*d/2)],.020,9,IRN,k=6);cy(m,'black',.05,.016,(x*w/2,0,z*d/2),IRN,n=16)
        [T(m,'black',[(x*w/2,y,-d/2),(x*w/2,y,d/2)],.012,8,IRN) for y in(.35,1.05,1.70)];[T(m,'black',[(x*w/2,.35,z),(x*w/2,1.70,z)],.008,7,IRN) for z in(-.27,0,.27)]
    [T(m,'black',[(x,y,-d/2),(x,y,d/2)],.012,8,IRN) for x,y in((-.70,2.18),(-.36,2.29),(0,2.34),(.36,2.29),(.70,2.18))];LF=[(.11,.23,.05),(.16,.27,.06),(.08,.18,.05)]
    for x,z in((-1,-.4),(1,.4),(-1,.35)):T(m,'matte',[(x*w/2,.0,z*d/2),(x*(w/2+.02),.8,z*d/2+.05),(x*(w/2-.0),1.7,z*d/2),(x*.5,2.24,z*.3),(0,2.36,0)],.020,8,(.32,.24,.17),k=6)
    for i in range(330):
        t=g.rand()
        if t<.72:x=g.uniform(-.78,.78);y=2.37-.42*(abs(x)/.95)**2.4+g.uniform(-.04,.07);z=g.uniform(-.6,.6)
        else:s=(-1,1)[g.randint(2)];x=s*(w/2+g.uniform(-.03,.07));y=g.uniform(.5,1.9);z=g.uniform(-.5,.5)
        leaf(m,(x,y,z),g.uniform(0,6.3),g.uniform(-.6,.5),.15,.13,LF[g.randint(3)],nt=3,ns=2)
    for i in range(16):
        x,z=g.uniform(-.65,.65),g.uniform(-.45,.45);y=2.27-.42*(abs(x)/.95)**2.4;o=M();[S(o,'plas',.014,((.045*(1-j/20)+.004)*np.cos(j*2.4),-.007*j,(.045*(1-j/20)+.004)*np.sin(j*2.4)),(.26,.10,.28) if i%3 else (.55,.62,.28),n=6) for j in range(20)];T(o,'matte',[(0,0,0),(0,.08,0)],.004,5,(.32,.24,.17));m.merge(o,(x,y-.02,z))
    return m
def mtbench():   # garden bench of plaster and painted tile
    m=M();w,d=1.60,.55;BW(m,'plast',w,.40,d-.06,(0,.20,0),PLW,r=.02);BW(m,'terra',w+.06,.045,d,(0,.425,0),r=.010);BW(m,'plast',w,.52,.13,(0,.68,-d/2+.075),PLW,r=.025);[S(m,'plast',.16,(s*(w/2-.10),.90,-d/2+.075),PLW,sx=.9,n=16) for s in()];BW(m,'terra',w+.06,.035,.17,(0,.955,-d/2+.075),r=.008);n=11;s=w/n*.97
    [ttile(m,s,((i-(n-1)/2)*s,.545+j*s,-d/2+.143),i+j) for i in range(n) for j in range(2)];[ttile(m,s,((i-(n-1)/2)*s,.245,d/2-.028),i) for i in range(n)];return m
def mmoka():   # stovetop coffee pot with two cups
    m=M();o=M();A=(.86,.87,.89);n=8;L(o,'alu',[(0,0),(.048,0),(.050,.006),(.044,.075),(.036,.088),(0,.088)],C=A,n=n);L(o,'alu',[(0,.088),(.038,.088),(.040,.098),(.054,.175),(.054,.180),(0,.180)],C=A,n=n);L(o,'alu',[(0,.180),(.055,.180),(.050,.192),(.015,.205),(0,.206)],C=A,n=n);S(o,'plas',.011,(0,.217,0),(.04,.04,.04),n=10);T(o,'plas',[(.050,.170,0),(.090,.172,0),(.100,.14,0),(.094,.09,0)],.009,8,(.04,.04,.04),k=5);T(o,'alu',[(-.045,.150,0),(-.064,.176,0)],.013,8,A);m.merge(o,(-.10,0,0))
    for x,z in((.05,.05),(.14,-.04)):L(m,'gloss',[(0,.003),(.030,.003),(.056,.012),(.054,.008),(.030,0),(0,0)],(x,0,z),MAJ,n=28);L(m,'gloss',[(0,.006),(.018,.006),(.030,.03),(.033,.055),(.029,.055),(.025,.03),(0,.012)],(x,0,z),MAJ,n=26);ring(m,'gloss',.0325,.0022,(x,.053,z),COB,n=26);cy(m,'gloss',.027,.002,(x,.043,z),(.12,.06,.03),n=20);T(m,'gloss',[(x+.03,.046,z),(x+.050,.043,z),(x+.046,.022,z),(x+.026,.022,z)],.0035,6,COB,k=5)
    return m
def mpaell():   # two-handled pan of rice
    m=M();L(m,'black',[(0,0),(.17,0),(.205,.045),(.212,.047),(.206,.043),(.172,.006),(0,.006)],C=(2,2,2),n=52);[T(m,'black',[(s*.19,.040,-.05),(s*.255,.055,-.035),(s*.255,.055,.035),(s*.19,.040,.05)],.006,8,(.9,.12,.08),k=5) for s in(-1,1)];cy(m,'grain',.194,.006,(0,.024,0),(1.05,.70,.20),n=44);g=rnd(12)
    for i in range(110):a=g.uniform(0,6.3);r=.182*np.sqrt(g.rand());S(m,'plas',.0062,(r*np.cos(a),.033,r*np.sin(a)),(1.0,.76,.26) if i%6 else (.34,.52,.16),sx=1.6,n=5)
    for i in range(8):a=i*pi/4;c,s=np.cos(a),np.sin(a);B(m,'plas',.075,.006,.016,(.115*c,.037,.115*s),(.80,.12,.07),ry=-a,r=.002)
    for a in np.arange(5)*2*pi/5+.3:o=M();S(o,'plas',.026,(0,0,0),(.98,.84,.22),sy=.5,n=10);m.merge(o,(.150*np.cos(a),.040,.150*np.sin(a)));S(m,'plas',.019,(.150*np.cos(a),.0485,.150*np.sin(a)),(1,.95,.62),sy=.3,n=10)
    return m
MPL=['#efe4cd','#c4a27a','#7d8f7a','#b9674a','#3f5a78'];MVL=['#7a2f26','#8a5a2a','#3f5a44','#2f4766','#cbb79a']
add12('Mediterranean','Kitchen',[('mrang','Cobalt range with brass trim','stove oven cooker blue kitchen italian french',mrange),('moven','Wood-fired pizza oven','bread brick plaster dome kitchen courtyard outdoor',moven)])
add12('Mediterranean','Tables',[('mdeskv','Inlaid writing chest','desk secretary drawers bone spanish vargueno office',mdeskv,OILC),('mvanit','Carved dressing table with arched mirror','vanity makeup bedroom',mvanit,OILC),('mdoorc','Old door coffee table','living iron studs rustic',mdoorc,OILC),('mcons','Iron scroll console','entry hall sofa table stone travertine',mconso),('mbist','Marble cafe table','bistro small dining patio balcony',mbistro)])
add12('Mediterranean','Storage',[('marmo','Paneled villa armoire','wardrobe closet clothes bedroom carved',marmo,OILC),('mwine','Clay-tube wine rack','bottles cellar kitchen iron terracotta',mwiner)])
add12('Mediterranean','Storage',[('mplat','Rack of painted plates','dishes shelf kitchen dining majolica jugs',mplatr,OILC)],'w')
add12('Mediterranean','Seating',[('mladd','Rush-seat ladder-back chair','dining chair woven rustic kitchen',mladder,OILC),('mcuru','Velvet X-bench','ottoman stool bedroom hall upholstered',mcurul,MVL),('mbars','Iron bar stool','counter stool leather kitchen',mbarst,SHD)])
add12('Mediterranean','Wall art',[('march','Arched plaster mirror','tall looking glass hall living',march),('mmurl','Lemon tree tile picture','mural painted majolica kitchen',mmural),('msunm','Sunburst mirror','gold round rays living hall',msunm),('mtaps','Pomegranate tapestry','woven wall hanging rug living',mtapes)],'w')
add12('Mediterranean','Little things',[('mjug','Painted majolica jug','pitcher vase ceramic blue yellow',mjug),('mlemb','Painted bowl of lemons','fruit kitchen centerpiece ceramic',mlembo),('mamph','Amphora on an iron stand','clay vase floor antique',mampho),('marmi','Armillary sphere','globe brass library office astronomy',marmil)])
add12('Mediterranean','Lamps',[('mstar','Star lantern in colored glass','light ceiling pendant moroccan hall',mstarl)],'c')
add12('Mediterranean','Soft things',[('mtpil','Tile-pattern pillow','cushion throw embroidered sofa',mtpil,MPL)])
add12('Mediterranean','Soft things',[('mcurt','Tied linen curtains on an iron rod','drapes window living bedroom',mcurt,MPL)],'w')
add12('Mediterranean','Kids',[('mboat','Wooden fishing boat','toy sail boat play',mboat)])
add12('Mediterranean','Bathroom',[('mbasn','Painted basin on a tiled stand','sink washbasin vanity iron',mbasin)])
add12('Mediterranean','Bathroom',[('mtmir','Painted tile mirror','bathroom looking glass frame',mtmir)],'w')
add12('Mediterranean','Plants',[('moliv','Olive tree in a clay pot','potted courtyard indoor',mtree),('mlemt','Lemon tree in a clay pot','potted citrus courtyard indoor',O(mtree,kind='lemon')),('mboug','Bougainvillea on a trellis','pink flowers vine potted courtyard',mboug),('mherb','Herbs in painted pots','basil rosemary oregano kitchen windowsill',mherb)])
add12('Mediterranean','Garden',[('mvine','Iron arbor with grapevine','pergola grapes courtyard shade',mvinea),('mtben','Tiled garden bench','seat courtyard plaster painted',mtbench)])
add12('Mediterranean','Dishes',[('mmoka','Stovetop coffee pot and cups','espresso kitchen italian',mmoka),('mpael','Pan of paella','rice food dinner spanish',mpaell)])
