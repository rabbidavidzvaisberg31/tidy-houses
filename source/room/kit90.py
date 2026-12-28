"""The French château's own things: carved stone fireplace, curtained bed, two-part cabinet, high-backed armchair, folding stool, orange tree and clipped spiral in white garden boxes."""
K90=len(KIT12);_k='french château renaissance loire castle'
def b9(*a,**k):k.setdefault('seg',.45);return b0(*a,**k)
_LS=(.88,.84,.75);_LD=(.78,.73,.63);_WN=(.40,.25,.15);_WD=(.30,.18,.10);_LW=(.95,.95,.93);_IK=(.16,.16,.17)
def shell9(m,mat,x,y,z,r,C,n=9):   # a scallop shell, lying against the front
    for i in range(n):a=(i-(n-1)/2)*pi/(n+.6);T(m,mat,[(x,y,z),(x+r*.55*np.sin(a),y+r*.55*np.cos(a),z+r*.16),(x+r*np.sin(a),y+r*np.cos(a),z+r*.05)],r*.115,5,C,k=6)
    S(m,mat,r*.14,(x,y,z+r*.03),C,n=8)
def chfir(W=2.0,H=2.86):   # stone columns, a frieze of shells, a tall panel with a garland and pinnacles
    m=M();D=.60;f=D/2;sw=.27;h=1.22;b9(m,'stonef',W+.30,.06,D+.46,0,.03,.10,_LD,r=.010)
    for s in(-1,1):
        x=s*(W/2-sw/2);b9(m,'stonef',sw,h,D-.06,x,.06+h/2,-.03,_LS,r=.008);L(m,'stonef',[(0,.06),(.115,.06),(.115,.16),(.095,.18),(.100,.21),(.078,.24),(.082,.60),(.070,1.02),(.082,1.05),(.105,1.13),(.125,1.20),(.125,1.28),(0,1.28)],(x,0,f+.02),_LS,n=20)
        for i in range(8):a=i*pi/4;K.tube(m,'stonef',np.array([(x+.079*np.cos(a),.27,f+.02+.079*np.sin(a)),(x+.070*np.cos(a),1.0,f+.02+.070*np.sin(a))]),.008,4,_LD)
        for q in(-1,1):S(m,'stonef',.032,(x+q*.10,1.20,f+.115),_LD,n=10)
    b9(m,'black',W-2*sw+.02,h,.03,0,.06+h/2,-D/2+.02,(.12,.11,.10),r=.002);[b9(m,'black',.02,h,D-.10,s*(W/2-sw-.005),.06+h/2,-.02,(.16,.14,.13),r=.002) for s in(-1,1)]
    y=.06+h;b9(m,'stonef',W+.04,.30,D+.06,0,y+.15,.03,_LS,r=.008);b9(m,'stonef',W+.14,.05,D+.16,0,y+.025,.06,_LS,r=.014);b9(m,'stonef',W+.26,.08,D+.30,0,y+.34,.09,_LS,r=.018);b9(m,'stonef',W+.16,.05,D+.18,0,y+.285,.06,_LD,r=.012)
    for i in range(7):shell9(m,'stonef',(i-3)*.27,y+.10,f+.075,.085,_LD,7)
    y+=.38;h2=H-y-.34;b9(m,'stonef',W-.16,h2,.34,0,y+h2/2,-D/2+.17,_LS,r=.006);z=-D/2+.345   # above the shelf
    for s in(-1,1):
        x=s*(W/2-.20);b9(m,'stonef',.20,h2,.07,x,y+h2/2,z+.03,_LS,r=.008);b9(m,'stonef',.26,.07,.11,x,y+h2-.035,z+.04,_LD,r=.012);b9(m,'stonef',.26,.07,.11,x,y+.035,z+.04,_LD,r=.012);b9(m,'stonef',.09,h2-.34,.02,x,y+h2/2,z+.070,_LD,r=.010)
        x=s*(W/2-.20);L(m,'stonef',[(0,0),(.075,0),(.075,.05),(.045,.09),(.030,.15),(.062,.22),(.066,.29),(.030,.36),(.012,.46),(0,.47)],(x,H-.14,z-.10),_LS,n=16)
    b9(m,'stonef',W-.06,.07,.44,0,H-.31,-D/2+.22,_LS,r=.014);b9(m,'stonef',W+.04,.07,.50,0,H-.24,-D/2+.25,_LS,r=.020);b9(m,'stonef',W-.10,.10,.36,0,H-.16,-D/2+.18,_LD,r=.010)
    cyy=y+h2/2;R=min(.27,h2*.36)   # a ring of leaves and fruit round a smooth shield
    for i in range(26):
        a=i*2*pi/26;q=(R*np.sin(a),cyy+R*np.cos(a),z+.035);S(m,'stonef',.034 if i%2 else .042,q,_LD if i%2 else _LS,n=8)
        if i%2==0:S(m,'stonef',.022,((R+.052)*np.sin(a+.1),cyy+(R+.052)*np.cos(a+.1),z+.022),_LD,n=7);S(m,'stonef',.022,((R-.050)*np.sin(a+.1),cyy+(R-.050)*np.cos(a+.1),z+.022),_LD,n=7)
    upr(m,'stonef',[(R*.62*np.cos(t),R*.62*np.sin(t)) for t in np.linspace(0,2*pi,28)[:-1]],z-.003,.030,_LS,r=.010,c=(0,cyy,0));shell9(m,'stonef',0,cyy-.055,z+.034,.125,_LD,9)
    for s in(-1,1):T(m,'cord',[(s*(R+.05),cyy+R*.6,z+.03),(s*(R+.16),cyy+R*.35,z+.035),(s*(R+.27),cyy+R*.72,z+.03)],.016,14,_LD,k=6);T(m,'cord',[(s*(R+.27),cyy+R*.72,z+.03),(s*(R+.28),cyy,z+.03),(s*(R+.24),cyy-R*.75,z+.03)],.012,12,_LD,k=6)
    g=rnd(4)
    for x,yy,zz,q in((-.06,.19,.02,.05),(.07,.19,-.12,-.04),(0,.27,-.05,.10)):o=M();cy(o,'oak',.048,.74,(0,-.37,0),(.40,.26,.17),n=11);m.merge(o,(x,yy,zz),rz=pi/2+q)
    for s in(-1,1):T(m,'black',[(s*.36,.08,.16),(s*.36,.26,.16),(s*.36,.46,.16)],.016,8,_IK,k=8);S(m,'brass',.036,(s*.36,.49,.16),BRS,n=14);T(m,'black',[(s*.36,.10,.14),(s*.36,.14,.02),(s*.36,.13,-.20)],.014,7,_IK,k=6)
    for i in range(13):x=g.uniform(-.28,.28);k=1-abs(x)*1.6;L(m,'glow',[(0,0),(.036,.05),(.032,.13),(.011,.26*k+.08),(0,.35*k+.10)],(x,.27,g.uniform(-.14,.04)),[(1.,.44,.10),(1.,.64,.20),(1.,.30,.06)][i%3],n=8)
    return m
def drap9(m,p,q,y0,y1,C,folds=8,amp=.026,tie=None,mat='velvet',k=11):   # cloth in folds between two places on the floor plan; tie: drawn together at that height towards the first place
    n=folds*5+1;p,q=np.array(p,float),np.array(q,float);d=q-p;l=np.linalg.norm(d);d/=l;nn=np.array([d[1],-d[0]]);V=[]
    for i in range(k):
        v=i/(k-1);y=y1+(y0-y1)*v;w=1.
        if tie:w=1-.62*np.exp(-((y-tie)/.42)**2)
        for j in range(n):u=j/(n-1);a=amp*(.35+.65*min(1,v*4))*np.sin(u*folds*2*pi)*(1.25-.25*w);c=p+d*(u*l*w)+nn*a;V.append((c[0],y,c[1]))
    V=np.array(V);F=np.array([f for i in range(k-1) for j in range(n-1) for f in((i*n+j,i*n+j+1,(i+1)*n+j),(i*n+j+1,(i+1)*n+j+1,(i+1)*n+j))]);uv=np.stack([np.tile(np.linspace(0,l*1.6,n),k),V[:,1]],1);N=smooth(V,F)
    m.add(mat,V,F,uv,C,N);m.add(mat,V-N*.004,F[:,::-1],uv,C,-N)
def chbed():   # four slim posts, a flat roof with a deep edge, curtains tied back at the corners
    m=M();w,l=1.66,2.08;H=2.34;B1=(.20,.30,.50);GO=(.80,.62,.30);w1=(1,1,1)
    for x in(-1,1):
        for z in(-1,1):L(m,'walnut',[(0,0),(.052,0),(.052,.42),(.040,.46),(.048,.52),(.030,.58),(.036,.90),(.026,1.5),(.030,H-.30),(.036,H-.16),(0,H-.16)],(x*(w/2+.03),0,z*(l/2+.01)),_WN,n=16)
    for s in(-1,1):b9(m,'walnut',.045,.24,l,s*(w/2+.02),.32,0,_WN,r=.008)
    b9(m,'walnut',w,.24,.045,0,.32,l/2,_WN,r=.008);b9(m,'walnut',w,.92,.05,0,.66,-l/2,_WN,r=.010);b9(m,'velvet',w-.16,.52,.05,0,.98,-l/2+.035,w1,r=.022)
    b9(m,'linen',w-.03,.24,l-.08,0,.50,0,(.96,.94,.90),r=.05,seg=.08);b9(m,'velvet',w+.03,.10,l*.66,0,.60,l*.155,w1,r=.040,seg=.06);b9(m,'velvet',w+.034,.018,.05,0,.652,-l*.155,GO,r=.004)
    for s in(-1,1):o=M();b9(o,'linen',.64,.17,.42,0,0,0,(.98,.97,.94),r=.080,seg=.05);m.merge(o,(s*.38,.69,-.78),rx=.26)
    b9(m,'walnut',w+.20,.05,l+.16,0,H-.135,0,_WN,r=.010);b9(m,'linen',w+.06,.012,l+.02,0,H-.170,0,(.93,.90,.82),r=.002)
    Y=H-.10
    for a,b in(((-w/2-.11,l/2+.09),(w/2+.11,l/2+.09)),((-w/2-.11,-l/2-.03),(-w/2-.11,l/2+.09)),((w/2+.11,l/2+.09),(w/2+.11,-l/2-.03))):   # the edge of the roof: a pleated valance with gold braid
        a_,b_=np.array(a),np.array(b);L_=np.linalg.norm(b_-a_);al=abs(a[1]-b[1])<.01;c=(a_+b_)/2;drap9(m,a,b,Y-.30,Y,w1,folds=int(L_/.15),amp=.012,k=3)
        for yy,h_ in((Y-.012,.030),(Y-.292,.024)):b9(m,'cord',L_+.03 if al else .035,h_,.035 if al else L_+.03,c[0],yy,c[1],GO,r=.006)
    for s in(-1,1):
        drap9(m,(s*(w/2+.055),l/2+.03),(s*(w/2+.055),l/2-.58),.05,Y-.06,w1,folds=6,amp=.030,tie=1.10);drap9(m,(s*(w/2+.055),-l/2-.01),(s*(w/2+.055),-l/2+.62),.05,Y-.06,w1,folds=6,amp=.030,tie=1.10)
        for z in(l/2-.10,-l/2+.12):K.tube(m,'cord',np.array([(s*(w/2+.055)+.070*np.cos(t),1.10,z+.125*np.sin(t)) for t in np.linspace(0,2*pi,18)]),.011,6,GO);L(m,'cord',[(0,0),(.020,.004),(.013,.10),(.016,.12),(0,.135)],(s*(w/2+.128),.955,z),GO,n=10)
    drap9(m,(-w/2+.02,-l/2+.035),(w/2-.02,-l/2+.035),1.10,Y-.06,w1,folds=9,amp=.014,k=4)
    for x in(-1,1):
        for z in(-1,1):L(m,'velvet',[(0,0),(.045,0),(.050,.03),(.030,.07),(.052,.12),(.058,.18),(.030,.24),(0,.255)],(x*(w/2+.05),H-.11,z*(l/2+.03)),w1,n=14)
    return m
def chcab():   # two cupboards, the upper one narrower; diamond panels, little columns, an open pediment
    m=M();W,D=1.16,.52;w=_WN
    def part(W,H,D,y):
        b9(m,'walnut',W,H,D,0,y+H/2,0,w,r=.006);f=D/2
        for s in(-1,1):
            x=s*(W/4-.02);b9(m,'walnut',W/2-.13,H-.12,.024,x,y+H/2,f+.010,w,r=.006);ww,hh=(W/2-.23),(H-.24)
            b9(m,'walnut',ww,hh,.014,x,y+H/2,f+.026,_WD,r=.004);o=M();q=min(ww,hh)*.60;b9(o,'walnut',q,q,.030,0,0,0,w,r=.010);m.merge(o,(x,y+H/2,f+.040),rz=pi/4);S(m,'walnut',.030,(x,y+H/2,f+.052),_WD,n=12)
            for a in(-1,1):
                for b in(-1,1):S(m,'walnut',.016,(x+a*(ww/2-.02),y+H/2+b*(hh/2-.02),f+.032),w,n=8)
            S(m,'brass',.013,(s*.045,y+H/2,f+.034),BRS,n=12)
        for x in(-W/2+.045,0,W/2-.045):L(m,'walnut',[(0,.01),(.034,.01),(.034,.05),(.022,.07),(.027,H*.45),(.020,H-.10),(.034,H-.06),(.034,H-.02),(0,H-.02)],(x,y,f+.028),w,n=14)
    b9(m,'walnut',W+.08,.07,D+.10,0,.095,.01,w,r=.014);[L(m,'walnut',[(0,0),(.045,0),(.055,.02),(.050,.05),(.030,.062),(0,.062)],(s*(W/2-.05),0,z),_WD,n=14) for s in(-1,1) for z in(-D/2+.06,D/2-.02)]
    part(W,.74,D,.13);b9(m,'walnut',W+.04,.13,D+.05,0,.935,.01,w,r=.006);[b9(m,'walnut',W/2-.10,.09,.02,s*W/4,.935,D/2+.040,w,r=.005) for s in(-1,1)];[S(m,'brass',.013,(s*W/4,.935,D/2+.058),BRS,n=12) for s in(-1,1)];b9(m,'walnut',W+.10,.045,D+.11,0,1.022,.012,w,r=.014)
    part(W-.20,.70,D-.12,1.045);W-=.20;D-=.12;b9(m,'walnut',W+.04,.08,D+.06,0,1.785,.01,_WD,r=.006);b9(m,'walnut',W+.14,.05,D+.13,0,1.85,.012,w,r=.016)
    for s in(-1,1):   # the open pediment, an urn in its gap
        l=.36;o=M();b9(o,'walnut',l,.05,D+.10,0,0,0,w,r=.012);m.merge(o,(s*(W/2+.05-l/2*.93),1.945,.012),rz=-s*.40);upr(m,'walnut',[(s*.14,0),(s*(W/2+.02),0),(s*.14,.155)] if s>0 else [(-(W/2+.02),0),(-.14,0),(-.14,.155)],D/2-.06,.03,_WD,r=.003,c=(0,1.875,0));cy(m,'walnut',.034,.05,(s*.14,2.02,D/2+.01),w,n=16) if 0 else None
    b9(m,'walnut',.16,.07,.16,0,1.91,.02,w,r=.008);L(m,'walnut',[(0,0),(.045,0),(.030,.03),(.020,.05),(.062,.12),(.070,.17),(.050,.21),(.020,.24),(.024,.27),(0,.30)],(0,1.945,.02),w,n=20)
    return m
def charm():   # tall upholstered back, arms that curl like a sheep's leg bone, a turned H between the legs
    m=M();w=.60;sh=.44;wd=_WN;v=(1,1,1)
    for s in(-1,1):
        T(m,'walnut',[(s*(w/2-.03),.0,.27),(s*(w/2-.035),.05,.262),(s*(w/2-.055),.16,.235),(s*(w/2-.02),.30,.275),(s*(w/2-.03),.42,.25)],.026,20,wd,k=10);T(m,'walnut',[(s*(w/2-.03),.42,-.25),(s*(w/2-.03),.20,-.255),(s*(w/2-.03),0,-.31)],.024,10,wd,k=8)
        T(m,'walnut',[(s*(w/2-.03),.42,.18),(s*(w/2-.015),.54,.205),(s*(w/2+.012),.64,.17)],.021,12,wd,k=8);T(m,'walnut',[(s*(w/2-.02),.73,-.24),(s*(w/2+.005),.715,-.08),(s*(w/2+.025),.645,.08),(s*(w/2+.03),.665,.21),(s*(w/2+.05),.650,.29),(s*(w/2+.05),.605,.30)],.024,26,wd,k=10)
        T(m,'walnut',[(s*(w/2-.03),.15,.24),(s*(w/2-.06),.165,0),(s*(w/2-.03),.15,-.25)],.018,14,wd,k=8)
    T(m,'walnut',[(-w/2+.06,.165,0),(-.10,.150,0),(0,.185,0),(.10,.150,0),(w/2-.06,.165,0)],.018,18,wd,k=8);T(m,'walnut',[(-w/2+.05,.30,.262),(-.12,.27,.268),(0,.33,.27),(.12,.27,.268),(w/2-.05,.30,.262)],.018,18,wd,k=8)
    b9(m,'velvet',w-.03,.12,.56,0,sh+.02,0,v,r=.045,seg=.05);b9(m,'cord',w-.02,.018,.565,0,sh-.030,0,(.78,.62,.34),r=.005)
    o=M();b9(o,'velvet',w-.03,.74,.085,0,.37,0,v,r=.040,seg=.06);R=[(-(w/2-.015),.0),(w/2-.015,.0)]+[((w/2-.015)*np.cos(t),.075*np.sin(t)) for t in np.linspace(.01,pi-.01,16)];upr(o,'velvet',R,-.040,.080,v,r=.030,c=(0,.715,0))
    for i in range(12):[S(o,'brass',.008,(s*(w/2-.045),.05+.058*i,.044),BRS,n=7) for s in(-1,1)]
    m.merge(o,(0,sh+.075,-.255),rx=-.17);return m
def chsto():   # two crossed frames and a cushion with fringe
    m=M();w=(.92,.88,.76);G_=(.80,.62,.30)
    for z in(-.20,.20):
        for s in(-1,1):T(m,'gloss',[(-s*.27,.012,z),(-s*.17,.10,z),(0,.215,z+s*.012*(1 if z>0 else -1)),(s*.17,.33,z),(s*.25,.43,z)],.017,20,w,k=10);S(m,'brass',.024,(s*.275,.024,z),BRS,n=12)
        S(m,'brass',.026,(0,.215,z+.018*np.sign(z)),BRS,n=12)
    for s in(-1,1):o=M();cy(o,'gloss',.015,.42,(0,-.21,0),w,n=12);m.merge(o,(s*.25,.43,0),rx=pi/2);o=M();cy(o,'gloss',.012,.40,(0,-.20,0),w,n=12);m.merge(o,(s*.265,.025,0),rx=pi/2)
    b9(m,'velvet',.58,.085,.46,0,.475,0,(1,1,1),r=.038,seg=.05);b9(m,'cord',.585,.016,.465,0,.445,0,G_,r=.005)
    for i in range(27):x=-.28+.56*i/26;[b9(m,'cord',.012,.062,.006,x,.408,s*.232,G_,r=.002) for s in(-1,1)]
    for i in range(21):z=-.22+.44*i/20;[b9(m,'cord',.006,.062,.012,s*.292,.408,z,G_,r=.002) for s in(-1,1)]
    return m
def box9(m,w=.56,h=.56):   # a white garden box with iron straps and a ball on every corner; its sides come off
    t=.035
    for s in(-1,1):
        for i in range(4):[b9(m,'white',.120,h-.12,t,(i-1.5)*.123,.10+(h-.12)/2,s*(w/2-t/2),_LW,r=.004),b9(m,'white',t,h-.12,.120,s*(w/2-t/2),.10+(h-.12)/2,(i-1.5)*.123,_LW,r=.004)]
        for y in(.17,h-.09):b9(m,'black',w-.06,.030,.008,0,y,s*(w/2+.003),_IK,r=.002);b9(m,'black',.008,.030,w-.06,s*(w/2+.003),y,0,_IK,r=.002)
        for x in(-1,1):b9(m,'white',.062,h+.02,.062,x*(w/2-.02),(h+.02)/2+.005,s*(w/2-.02),_LW,r=.006);S(m,'white',.040,(x*(w/2-.02),h+.055,s*(w/2-.02)),_LW,n=16)
    b9(m,'soil',w-.06,.04,w-.06,0,h-.07,0,(.20,.14,.10),r=.006)
def chorg():   # an orange tree: a clear stem, a round head of dark leaves, fruit and a few blossoms
    m=M();box9(m);T(m,'bark',[(0,.46,0),(.012,.80,.01),(-.008,1.10,0),(0,1.34,0)],.026,10,(.40,.33,.25),k=9);g=rnd(11);R=.40;c=np.array((0,1.62,0));S(m,'leafm',R*.70,tuple(c),(.07,.13,.05),n=12)
    for i in range(430):
        y=1-2*(i+.5)/430;a=i*2.39996;r=np.sqrt(1-y*y);d=np.array((r*np.cos(a),y,r*np.sin(a)));p=c+d*R*g.uniform(.66,.90);k=g.uniform(.75,1.15);leaf(m,tuple(p),-a if 0 else np.arctan2(d[2],d[0])+g.uniform(-.8,.8),np.arcsin(np.clip(d[1],-1,1))*.6+g.uniform(-.3,.5),.125*k,.044*k,(.13*k,.29*k,.09*k),droop=.7,nt=4,ns=2)
    for i in range(17):
        y=1-2*(i+.5)/17;a=i*2.39996+.7;r=np.sqrt(1-y*y);S(m,'matte',.036,tuple(c+np.array((r*np.cos(a),y*.92,r*np.sin(a)))*R*1.0),(.93,.46,.07),n=12)
    for i in range(14):y=1-2*(i+.5)/14;a=i*2.39996+2.1;r=np.sqrt(1-y*y);S(m,'petal',.014,tuple(c+np.array((r*np.cos(a),y,r*np.sin(a)))*R*1.05),(.98,.97,.92),n=6)
    return m
def chspi():   # box clipped into a winding cone
    m=M();box9(m);g=rnd(5);cy(m,'bark',.024,1.5,(0,.48,0),(.36,.29,.21),n=10);N=5.2;P=[]
    for i in range(110):t=i/109;r=.215*(1-t)+.02;a=t*N*2*pi;P.append((r*np.cos(a),.70+1.42*t**.93,r*np.sin(a),.145*(1-t)+.050))
    for i,(x,y,z,q) in enumerate(P):
        if i%3==0:S(m,'leafm',q*.86,(x,y,z),(.07,.14,.05),n=7)
    for i in range(1500):
        x,y,z,q=P[int(g.uniform(0,109.99)**1. )];u=g.normal(size=3);u/=np.linalg.norm(u);p=np.array((x,y,z))+u*q*g.uniform(.80,.98);k=g.uniform(.7,1.2);leaf(m,tuple(p),np.arctan2(u[2],u[0])+g.uniform(-1,1),g.uniform(-.2,1.1),.046*k,.026*k,(.14*k,.30*k,.10*k),droop=.3,nt=2,ns=1)
    return m
_s='French château';_v=['#2f4f86','#7d2f3a','#4a6a4c','#c9a24a','#ffffff','#5a4a6a']
add12(_s,'Heating and cooling',[('ca_fir','Carved stone fireplace with shells','mantel hearth fire limestone '+_k,chfir,['#ffffff','#e9d3b0','#cfcfcb'])])
add12(_s,'Beds',[('ca_bed','Bed with a roof and tied-back curtains','four poster canopy drapes double '+_k,chbed,_v)])
add12(_s,'Storage',[('ca_cab','Walnut cabinet in two parts','cupboard armoire buffet diamond panels '+_k,chcab,None)])
add12(_s,'Seating',[('ca_arm','Tall armchair with curling arms','chair velvet '+_k,charm,_v),('ca_sto','Folding stool with a fringed cushion','x frame footstool court '+_k,chsto,_v)])
add12(_s,'Garden',[('ca_org','Orange tree in a white garden box','citrus planter terrace fruit '+_k,chorg,None),('ca_spi','Clipped spiral in a white garden box','topiary boxwood planter terrace '+_k,chspi,None)])
LAMP.update(ca_fir=(0,1.3))
KIT2+=KIT12[K90:]
