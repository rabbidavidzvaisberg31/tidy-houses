"""For the vegetable farm under the ground: every rack grows something you can name (kit2's namespace, after kit74). Our own designs."""
K76=len(KIT12);_W6,_D6=1.3,.52;WL6=(1.,.96,.86);_k6='hydroponic vegetables indoor farm bunker underground shelter'
def L6(m,mat,P,*a,**k):L(m,mat,P if P[0][1]<=P[-1][1] else P[::-1],*a,**k)
def _fr6(m,H=2.0,W=_W6,D=_D6):
    for x in(-W/2,W/2):
        for z in(-D/2,D/2):b8(m,'steel',.035,H,.035,x,H/2,z,STL)
def _tr6(m,y,h=.075,C=WHT5,W=_W6,D=_D6,soil=(.05,.09,.08)):b8(m,'gloss',W,h,D-.02,0,y,0,C,r=.012);b8(m,'soil',W-.05,.006,D-.07,0,y+h/2+.001,0,soil,r=.002)
def _lt6(m,y,c=WL6,W=_W6,D=_D6):[b8(m,'neon',W-.10,.014,.022,0,y,z,c,r=.004) for z in(-.12,.12)];b8(m,'gloss',W,.020,D-.12,0,y+.018,0,WHT5,r=.004)
def _bk6(m,x,z=0,r=.115,h=.25,C=WHT5):L6(m,'gloss',[(0,0),(r*.84,0),(r,h),(r*1.05,h),(r*1.05,h+.012),(r*.93,h+.012),(r*.90,h-.02),(0,h-.02)],(x,0,z),C,n=18);cY(m,'soil',r*.90,.004,x,h-.021,z,SO8,n=14)
def gtom6(C1=(.80,.08,.04),C2=(.86,.10,.05)):   # tall vines on strings, fruit in trusses, the lowest ripe
    def f():
        m=M();g=rnd(761);_fr6(m,2.06);b8(m,'gloss',_W6,.02,_D6-.1,0,.02,0,WHT5);_lt6(m,2.03)
        for i in range(3):
            x=-.43+.43*i;z=.02;_bk6(m,x,z);T(m,'cotton',[(x,.25,z),(x,2.02,z)],.002,3,(.9,.9,.86));T(m,'leafm',[(x,.23,z),(x+.018,.7,z+.012),(x-.018,1.2,z),(x+.012,1.62,z+.01),(x,1.90,z)],.0085,6,(.30,.44,.16),k=2)
            for j in range(18):
                q=j/18;a=j*2.4+i;y=.46+1.42*q;l=.29-.07*q
                T(m,'leafm',[(x,y,z),(x+l*.45*np.cos(a),y+.035,z+l*.45*np.sin(a)*.8)],.0035,3,(.26,.42,.12))
                for e,k in((0,1),(.75,.62),(-.75,.62)):lf8(m,(x+l*.30*np.cos(a),y+.03,z+l*.30*np.sin(a)*.8),a+e,.28,l*.78*k,l*.52*k,(.12+.05*g.rand(),.32+.06*g.rand(),.07),1.3,'fiddle',4,.2,ns=2)
            for t in range(4):
                y=.62+.33*t;a=1.57+(-1)**t*.55;px,pz=x+.075*np.cos(a),z+.075*np.sin(a)+.05;T(m,'leafm',[(x,y+.07,z),(px,y+.06,pz),(px+.01,y-.12,pz+.015)],.003,4,(.30,.46,.14))
                for k in range(6):c=(C1,C2)[k%2] if t<2 else ((.90,.44,.06) if k<3 else (.80,.62,.10)) if t==2 else (.42,.58,.14);S(m,'enamel',.029-.002*k*(1 if t else .6),(px+(-1)**k*.026,y+.035-.031*k,pz+.012+.010*(k%3)),c,.9,n=9)
        return m
    return f
def gpep6():   # bushes hung with red, yellow and green peppers, and two of shiny purple eggplant
    m=M();g=rnd(762);_fr6(m,2.0)
    for lv,y0 in enumerate((.14,1.10)):
        _tr6(m,y0,.14);_lt6(m,y0+.83)
        for i in range(4):
            x=-.47+.313*i;z=0;y=y0+.07;egg=lv==0 and i>1;T(m,'leafm',[(x,y,z),(x+.01,y+.22,z),(x,y+.44,z)],.009,5,(.30,.40,.16) if not egg else (.22,.14,.22))
            for j in range(16):
                q=j/16;a=j*2.4+i;yy=y+.13+.36*q;r=.10*(1-.45*q);T(m,'leafm',[(x,yy-.05,z),(x+r*np.cos(a),yy,z+r*np.sin(a))],.003,3,(.28,.42,.16));lf8(m,(x+r*.8*np.cos(a),yy,z+r*.8*np.sin(a)),a,.35,(.15 if not egg else .19)*(1-.25*q),(.075 if not egg else .115)*(1-.25*q),(.09+.04*g.rand(),.30+.06*g.rand(),.07) if not egg else (.22,.36,.20),1.0,'oval',4,.18,ns=2)
            for k in range(5 if not egg else 3):
                a=.55+k*(2.1/4 if not egg else 1.05);r=.125;px,py,pz=x+r*np.cos(a),y+.30-.055*(k%3),z+r*np.sin(a);T(m,'leafm',[(px*.6+x*.4,py+.06,pz*.6),(px,py+.035,pz),(px,py,pz)],.0045,4,(.24,.42,.10))
                if egg:L6(m,'gloss',[(0,-.205),(.028,-.19),(.042,-.13),(.030,-.05),(.017,-.012),(0,0)],(px,py,pz),(.13,.03,.16),n=12);L6(m,'leafm',[(0,.004),(.022,-.006),(.024,-.03),(.012,-.012)],(px,py,pz),(.22,.36,.10),n=7)
                else:
                    c=((.74,.05,.03),(.92,.60,.05),(.90,.34,.04),(.16,.38,.07))[(i+k)%4 if k<4 else i%4];n=16;P=[(0,-.096),(.018,-.100),(.032,-.085),(.040,-.045),(.041,-.018),(.028,0),(.010,-.007),(0,-.008)];o=M();L6(o,'enamel',P,(0,0,0),c,n=n)
                    for w in o.p['enamel']:
                        for v in w[0]:b=np.arctan2(v[2],v[0]);v[[0,2]]*=1-.10*abs(np.cos(b*1.5))**3
                    m.merge(o,(px,py,pz))
    return m
def gstr6():   # gutters of strawberries, the ripe ones hanging over the edge
    m=M();g=rnd(763);_fr6(m,2.0)
    for k in range(4):
        y=.20+.47*k;_tr6(m,y,.10);_lt6(m,y+.40)
        for i in range(6):
            for s in(-1,1):
                x=-.54+.216*i;z=s*.13;yy=y+.055
                for j in range(6):
                    a=j*1.05+g.uniform(-.2,.2);l=.085;p=(x+.045*np.cos(a),yy+.055+.012*(j%3),z+.045*np.sin(a));T(m,'leafm',[(x,yy,z),p],.002,3,(.30,.46,.14));[lf8(m,p,a+e,.35,l*.78,l*.72,(.13+.05*g.rand(),.36,.08),.7,'oval',3,.15,ns=2) for e in(-.6,.6)]
                if s>0:
                    for j in range(3):
                        px=x-.06+.06*j+g.uniform(-.01,.01);h=.05+.045*((i+j)%3);pz=_D6/2+.018;T(m,'leafm',[(px*.7+x*.3,yy+.03,z+.04),(px,yy+.025,pz-.015),(px,yy-h+.03,pz)],.0018,3,(.36,.52,.18));r=(i+j)%4;L6(m,'enamel',[(0,-.056),(.012,-.048),(.0245,-.018),(.022,-.004),(0,0)],(px,yy-h+.03,pz+.004),(.80,.05,.04) if r else (.86,.74,.52),n=8);L6(m,'leafm',[(0,-.002),(.023,-.007),(0,.005)],(px,yy-h+.031,pz+.004),(.22,.44,.10),n=6)
                if (i+k)%3==0:q=(x+.03,yy+.115,z);[lf8(m,q,a,.15,.016,.015,(.97,.96,.93),0,'oval',2,0,ns=2,mat='petal') for a in np.arange(5)*1.257];S(m,'petal',.005,q,(.95,.78,.15),.7,n=6)
    return m
def gherb6():   # clay pots of basil, chives, parsley, rosemary, mint, thyme, sage and dill
    m=M();g=rnd(764);_fr6(m,2.0)
    def pot(x,y,z,C):L6(m,'terra',[(0,0),(.048,0),(.062,.088),(.068,.088),(.068,.108),(.058,.108),(.055,.092),(0,.092)],(x,y,z),C,n=16);cY(m,'soil',.055,.003,x,y+.092,z,SO8,n=12);return y+.094
    def basil(x,y,z):
        for j in range(5):
            a=j*1.257;h=.10+.05*(j%2);p=(x+.035*np.cos(a),y+h,z+.035*np.sin(a));T(m,'leafm',[(x,y,z),p],.003,4,(.36,.52,.16))
            for k in range(6):lf8(m,(p[0],p[1]-.035*(k//3),p[2]),k*1.57+a+.78*(k//4),.45,.062,.042,(.20,.48+.05*g.rand(),.07),1.1,'oval',3,-.25,ns=2)
    def chive(x,y,z):
        for j in range(17):a=j*2.4;r=.028*(j/17)**.5;l=.17+.08*g.rand();T(m,'leafm',[(x+r*np.cos(a),y,z+r*np.sin(a)),(x+(r+.02)*np.cos(a),y+l*.6,z+(r+.02)*np.sin(a)),(x+(r+.055)*np.cos(a),y+l,z+(r+.055)*np.sin(a))],.0022,3,(.20,.42+.06*g.rand(),.14))
        for j in range(4):a=j*1.6+.5;S(m,'petal',.016,(x+.045*np.cos(a),y+.25,z+.045*np.sin(a)),(.62,.36,.72),.85,n=7);T(m,'leafm',[(x,y,z),(x+.045*np.cos(a),y+.25,z+.045*np.sin(a))],.002,3,(.24,.44,.16))
    def pars(x,y,z,C=(.12,.40,.08),s=1.):
        for j in range(9):
            a=j*2.4;r=.075*(j/9)**.5;p=(x+r*np.cos(a),y+(.16-.6*r)*s,z+r*np.sin(a));T(m,'leafm',[(x,y,z),p],.0022,3,(.30,.50,.16))
            for k in range(4):lf8(m,p,k*1.57,.5-.3*(k%2),.042,.034,tuple(c*g.uniform(.85,1.2) for c in C),.8,'fiddle',3,.3,ns=2)
    def rose(x,y,z,C=(.20,.32,.20),h=.26,n=6,l=.026):
        for j in range(n):
            a=j*2.4;r=.05*(j/n)**.5;q=np.array((x+r*np.cos(a),y+h*(.75+.25*g.rand()),z+r*np.sin(a)));b=np.array((x+r*.3*np.cos(a),y,z+r*.3*np.sin(a)));T(m,'bark' if 'bark' in () else 'leafm',[tuple(b),tuple(q)],.0028,3,(.34,.28,.18))
            for k in range(9):p=b+(q-b)*(.22+.78*k/9);e=k*2.4;lf8(m,tuple(p),e,.75,l,.009,tuple(c*g.uniform(.85,1.25) for c in C),.2,'oval',2,.1,ns=2)
    def mint(x,y,z,C=(.18,.46,.16),w=.032,l=.046):
        for j in range(6):
            a=j*2.4;r=.07*(j/6)**.5;h=.13+.05*g.rand();q=np.array((x+r*np.cos(a),y+h,z+r*np.sin(a)));T(m,'leafm',[(x+r*.4*np.cos(a),y,z+r*.4*np.sin(a)),tuple(q)],.0025,3,(.36,.30,.20))
            for k in range(6):lf8(m,(q[0],y+h*(1-.24*(k//2)),q[2]),a+pi*(k%2)+1.57*(k//2%2),.3,l*(.8+.08*(k//2)),w*(.8+.08*(k//2)),tuple(c*g.uniform(.85,1.2) for c in C),.8,'oval',3,.15,ns=2)
    def thyme(x,y,z):
        for j in range(11):
            a=j*2.4;r=.085*(j/11)**.5;q=(x+r*np.cos(a),y+.07-.5*r*r*8,z+r*np.sin(a));T(m,'leafm',[(x+r*.3*np.cos(a),y,z+r*.3*np.sin(a)),q],.0016,3,(.34,.28,.18))
            for k in range(4):lf8(m,(q[0]*(.5+.1*k)+x*(.5-.1*k),y+(q[1]-y)*(.5+.1*k),q[2]*(.5+.1*k)+z*(.5-.1*k)),k*2.4,.5,.018,.014,(.28,.42,.22),0,'oval',2,0,ns=2)
    def dill(x,y,z):
        for j in range(6):
            a=j*2.4;h=.22+.08*g.rand();q=np.array((x+.05*np.cos(a),y+h,z+.05*np.sin(a)));b=np.array((x,y,z));T(m,'leafm',[tuple(b),tuple(q)],.0025,3,(.30,.50,.20))
            for k in range(6):p=b+(q-b)*(.4+.6*k/6);e=k*2.4;l=.055-.004*k;T(m,'leafm',[tuple(p),(p[0]+l*np.cos(e),p[1]+l*.6,p[2]+l*np.sin(e))],.0011,3,(.32,.52,.20));T(m,'leafm',[(p[0]+l*.5*np.cos(e),p[1]+l*.3,p[2]+l*.5*np.sin(e)),(p[0]+l*np.cos(e+.7),p[1]+l*.75,p[2]+l*np.sin(e+.7))],.0009,3,(.32,.52,.20))
    A=(basil,chive,pars,lambda *p:rose(*p),mint,thyme,lambda *p:mint(*p,C=(.42,.50,.40),w=.028,l=.066),dill,lambda *p:rose(*p,C=(.40,.44,.44),h=.24,n=7,l=.024))
    for k in range(3):
        y=.14+.64*k;b8(m,'pine',_W6,.03,_D6-.02,0,y,0,CD8,r=.006);_lt6(m,y+.57)
        for i in range(4):
            for s in(-1,1):
                if s<0 and i==3:continue
                x=(-.48+.32*i) if s>0 else (-.32+.32*i);C=((.72,.38,.24),(.66,.34,.22),(.78,.46,.32))[(i+k)%3];o=m;m=M();A[(i+(4 if s<0 else 0)+k*7)%len(A)](0,pot(0,0,0,C),0);[[w[0].__imul__(1.32 if s>0 else 1.5) for w in l] for l in m.p.values()];o.merge(m,(x,y+.016,.12*s));m=o
    return m
def gcuc6(bean=False):   # climbing a net: cucumbers with yellow flowers, or beans in long pods
    def f():
        m=M();g=rnd(766 if bean else 765);_fr6(m,2.06);b8(m,'gloss',_W6,.26,.34,0,.15,0,WHT5,r=.014);b8(m,'soil',_W6-.05,.006,.29,0,.282,0,SO8);_lt6(m,2.03)
        for i in range(8):T(m,'cotton',[(-.6+1.2*i/7,.28,0),(-.6+1.2*i/7,2.02,0)],.0016,3,(.86,.84,.76))
        for i in range(10):T(m,'cotton',[(-.63,.42+.17*i,0),(.63,.42+.17*i,0)],.0016,3,(.86,.84,.76))
        N=6 if bean else 5
        for i in range(N):
            x0=-.52+1.04*i/(N-1);P=[(x0+.05*np.sin(t*7+i*1.7),.28+1.66*t,.012*np.cos(t*9)) for t in np.linspace(0,1,14)];T(m,'leafm',P,.0045 if not bean else .0032,4,(.34,.50,.18),k=2)
            for j in range(15 if not bean else 17):
                q=(j+.5)/(15 if not bean else 17);p=[np.interp(q,np.linspace(0,1,14),[c[a] for c in P]) for a in range(3)];s=1 if j%3 else -1;a=s*1.57+g.uniform(-1.,1.);r=.07;e=(p[0]+r*np.cos(a),p[1]+.03,p[2]+r*np.sin(a));T(m,'leafm',[tuple(p),e],.0025,3,(.34,.50,.18))
                if bean:[lf8(m,e,a+d,.10,.085,.062,(.13+.05*g.rand(),.40,.08),1.0,'oval',3,.12,ns=2) for d in(0,1.9,-1.9)]
                else:lf8(m,e,a,.10,.150,.165,(.16+.05*g.rand(),.38+.05*g.rand(),.09),1.1,'fiddle',4,.12,ns=2)
            for j in range(3 if not bean else 6):
                y=(.60+.42*j+.10*(i%2)) if not bean else (.55+.22*j+.06*(i%2));x=x0+(.06,-.05,.05)[j%3];z=.085
                if bean:
                    for d in(-.012,.012):T(m,'leafm',[(x,y+.02,z-.05),(x+d,y,z),(x+d*1.6,y-.08,z+.010),(x+d*2.2,y-.17,z+.004)],.0052,5,(.30,.56,.14) if (i+j)%3 else (.36,.10,.34),k=2)
                else:
                    T(m,'leafm',[(x,y+.05,.02),(x,y+.03,z),(x,y,z)],.003,4,(.34,.50,.18));L6(m,'enamel',[(0,-.215),(.012,-.210),(.021,-.19),(.0235,-.12),(.020,-.03),(.010,-.004),(0,0)],(x,y,z),(.09,.28,.06),n=10)
                    if j<2:q=(x+.10,y+.09,.07);[lf8(m,q,a,.55,.030,.022,(.96,.78,.10),.6,'oval',3,.1,ns=2,mat='petal') for a in np.arange(5)*1.257]
        return m
    return f
def gmic6():   # shallow trays of sprouts, cut when they are a week old
    m=M();g=rnd(767);_fr6(m,2.0);Q=(((.30,.58,.14),(.86,.88,.74)),((.46,.10,.30),(.80,.30,.52)),((.52,.70,.16),(.90,.92,.80)),((.20,.46,.16),(.62,.16,.26)),((.74,.76,.20),(.92,.92,.80)),((.26,.40,.30),(.56,.20,.44)))
    for k in range(6):
        y=.12+.325*k;b8(m,'steel',_W6,.014,_D6-.02,0,y,0,STL);_lt6(m,y+.28)
        for i in range(3):
            x=-.425+.425*i;c,st=Q[(k*2+i+k//3)%6];b8(m,'black',.40,.040,.46,x,y+.028,0,(.06,.065,.07),r=.006);b8(m,'soil',.375,.005,.435,x,y+.049,0,SO8);h=(.055,.085,.07)[(i+k)%3]
            V=[];F=[];K=[];st_=np.array(st)
            for u in range(10):
                for v in range(11):
                    q=np.array((x-.175+.35*(u+.5)/10+g.uniform(-.014,.014),y+.05,-.205+.41*(v+.5)/11+g.uniform(-.014,.014)));t=q+np.array((g.uniform(-.008,.008),h*g.uniform(.8,1.15),g.uniform(-.008,.008)));a=g.uniform(0,6.28);d=np.array((np.cos(a),0,np.sin(a)));w=np.array((-d[2],0,d[0]));cc=np.array(c)*g.uniform(.8,1.25);b=len(V)
                    V+=[q-w*.0016,q+w*.0016,t];K+=[st_]*3;F+=[[b,b+1,b+2]]
                    for e in(-1,1):b=len(V);V+=[t,t+d*e*.012-w*.0095+np.array((0,.007,0)),t+d*e*.012+w*.0095+np.array((0,.007,0)),t+d*e*.023+np.array((0,.005,0))];K+=[cc*.85,cc,cc,cc*1.1];F+=[[b,b+1,b+2],[b+1,b+3,b+2]]
            V=np.array(V);F=np.array(F);n=len(V);N=np.tile((0,1.,0),(n,1));m.add('leafm',np.r_[V,V],np.r_[F,F[:,::-1]+n],np.zeros((2*n,2)),np.r_[np.array(K),np.array(K)],np.r_[N,N])
    return m
def gmus6():   # mushrooms on blocks and logs: grey oysters, golden oysters, brown caps, a white mane
    m=M();g=rnd(768);_fr6(m,2.0)
    def cap(x,y,z,r,C,st,ry=0,tilt=0,cone=.45):o=M();L6(o,'matte',[(0,cone*r),(r*.6,cone*r*.75),(r,0),(r*.2,-.08*r)],(0,0,0),C,n=10);cY(o,'matte',r*.22,r*1.1,0,-r*1.1,0,st,n=5);m.merge(o,(x,y,z),ry,tilt)
    for k in range(4):
        y=.14+.48*k;b8(m,'gloss',_W6,.020,_D6-.02,0,y,0,WHT5)
        for i in range(4):
            x=-.47+.313*i;t=(i+k)%4
            if t==2:   # a log, brown caps along it
                o=M();cZ(o,'bark',.085,.40,0,.09,0,(.50,.38,.28),n=14);[cZ(o,'pine',.078,.402,0,.09,0,(.86,.70,.50),n=14)];m.merge(o,(x,y+.01,0))
                for j in range(12):a=g.uniform(.15,2.99);z=g.uniform(-.17,.20);r=g.uniform(.020,.034);d=np.array((np.cos(a),np.sin(a)));cap(x+d[0]*(.085+r*.9),y+.10+d[1]*(.085+r*.9),z,r,(.36,.21,.11),(.86,.78,.64),0,0)
            else:
                L(m,'matte',[(0,0),(.112,0),(.125,.02),(.125,.235),(.105,.262),(0,.262)],(x,y+.012,-.045),(.78,.66,.48),n=16);[S(m,'matte',.012,(x+g.uniform(-.05,.05),y+.14+g.uniform(-.10,.10),.070),(.93,.91,.85),.6,n=5) for _ in range(5)]
                if t==3:   # a round white mane of soft needles
                    S(m,'matte',.075,(x,y+.16,.12),(.95,.93,.86),1.,n=14)
                    for j in range(44):a,e=g.uniform(-1.7,1.7),g.uniform(-.7,1.2);d=np.array((np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)));p=np.array((x,y+.16,.12))+d*.073;T(m,'matte',[tuple(p),tuple(p+d*.010+np.array((0,-.012,0))),tuple(p+d*.010+np.array((0,-.040,0)))],.0030,3,(.96,.94,.88))
                else:
                    C,D_=((.58,.57,.58),(.92,.90,.85)) if t==0 else ((.95,.76,.22),(.96,.90,.66))
                    for c in range(2):
                        cx_,cy_=x+(-.045,.05)[c],y+(.20,.10)[c]
                        for j in range(9):
                            a=-1.35+2.7*j/8;r=.030+.016*g.rand();l=.05+.035*(j%3);q=np.array((cx_+l*np.sin(a)*1.0,cy_+.035*(j%3)-.01,.095+l*np.cos(a)*.75));T(m,'matte',[(cx_,cy_-.03,.075),tuple(q-np.array((0,.012,0)))],[.008,.010] if 0 else .009,5,D_)
                            o=M();L6(o,'matte',[(0,-.004),(r*.7,.007),(r,0),(r*.2,-.018)],(0,0,0),tuple(np.array(C)*g.uniform(.88,1.10)),n=10);m.merge(o,tuple(q),rx=.35*np.cos(a),rz=-.35*np.sin(a))
    b8(m,'gloss',_W6,.02,_D6-.02,0,1.985,0,WHT5);cY(m,'steel',.012,.05,0,1.93,.1,STL,n=8);cX(m,'steel',.010,1.1,0,1.925,.1,STL,n=8);return m
def groo6():   # deep tubs behind glass, so the roots show: carrots, beets, radishes, potatoes
    m=M();g=rnd(769);_fr6(m,2.0)
    for lv,y0 in enumerate((.10,1.08)):
        h=.40;b8(m,'gloss',_W6,.03,_D6-.02,0,y0,0,WHT5);b8(m,'gloss',_W6,h,.02,0,y0+h/2,-_D6/2+.02,WHT5);[b8(m,'gloss',.02,h,_D6-.04,s*(_W6/2-.01),y0+h/2,0,WHT5) for s in(-1,1)];b8(m,'soil',_W6-.05,h-.05,_D6-.10,0,y0+h/2,-.015,(.19,.13,.09),r=.01);zf=_D6/2-.070
        b8(m,'clear',_W6-.04,h,.006,0,y0+h/2+.005,_D6/2-.022,(.94,.98,1.),r=.002);b8(m,'steel',_W6,.02,.03,0,y0+h+.005,_D6/2-.02,STL);yt=y0+h-.025;_lt6(m,y0+.86)
        if lv:
            for i in range(9):   # carrots in five colors
                x=-.54+.135*i;c=((.90,.40,.06),(.90,.40,.06),(.52,.14,.32),(.93,.80,.32),(.90,.34,.05))[i%5];l=.17+.05*(i%3);L6(m,'enamel',[(0,-l),(.005,-l*.8),(.015,-l*.35),(.021,-.02),(.016,0),(0,.004)],(x,yt,zf),c,n=10);_carr8(m,x,yt+.008,zf-.01,g,c)
                if i%2:_carr8(m,x+.05,yt+.008,-.10,g,c)
        else:
            for i in range(4):   # beets, their red-veined leaves above
                x=-.55+.13*i;S(m,'enamel',.042,(x,yt-.035,zf),(.40,.04,.14),.95,n=12);L6(m,'enamel',[(0,-.17),(.004,-.12),(.012,-.075),(0,-.06)],(x,yt,zf),(.40,.04,.14),n=7)
                for z in(zf-.02,-.10):
                    for j in range(6):a=j*2.4+i;T(m,'leafm',[(x,yt,z),(x+.05*np.cos(a),yt+.13,z+.05*np.sin(a))],.0035,3,(.62,.06,.18));lf8(m,(x+.03*np.cos(a),yt+.08,z+.03*np.sin(a)),a,1.0,.13,.062,(.14,.32,.09),.9,'oval',4,.2,ns=2)
            for i in range(3):   # radishes
                x=-.04+.10*i;S(m,'enamel',.024,(x,yt-.018,zf),(.80,.07,.20),1.,n=10);L6(m,'enamel',[(0,-.10),(.003,-.07),(.008,-.042),(0,-.03)],(x,yt,zf),(.94,.90,.86),n=6);[lf8(m,(x,yt,z),j*1.57+i,1.0,.12,.045,(.24,.48,.10),.8,'fiddle',3,.2,ns=2) for j in range(4) for z in(zf-.01,-.08)]
            for i in range(3):   # potato plants: tubers below, flowers on top
                x=.32+.11*i;[S(m,'matte',.030+.010*((i+j)%2),(x+(-1)**j*.028,yt-.10-.075*j,zf-.004),((.78,.60,.36),(.62,.26,.24))[i%2],.78,n=11) for j in range(3)]
                for z in(zf-.05,-.10):
                    for j in range(9):a=j*2.4;hh=.10+.02*j;lf8(m,(x+.03*np.cos(a),yt+hh,z+.03*np.sin(a)),a,.5,.085,.055,(.14,.34,.09),.9,'oval',3,.12,ns=2)
                    T(m,'leafm',[(x,yt,z),(x,yt+.31,z)],.005,4,(.28,.42,.14))
                q=(x,yt+.32,zf-.05);[lf8(m,q,a,.35,.020,.018,(.92,.88,.96),0,'oval',2,0,ns=2,mat='petal') for a in np.arange(5)*1.257];S(m,'petal',.005,(q[0],q[1]+.004,q[2]),(.95,.75,.10),1.,n=5)
    return m
def gtow6():   # white columns with pockets all the way up: rainbow chard, kale, red and green lettuce, nasturtiums
    m=M();g=rnd(770);cY(m,'gloss',.30,.22,0,0,0,WHT5,n=30);cY(m,'gloss',.31,.02,0,.22,0,(.80,.80,.78),n=30);cY(m,'gloss',.085,1.42,0,.24,0,WHT5,n=22);L6(m,'gloss',[(0,1.72),(.05,1.71),(.10,1.66),(.10,1.65),(0,1.65)],(0,0,0),WHT5,n=22);[ring(m,'gloss',.087,.006,(0,.24+.235*k,0),(.78,.78,.76),n=22,q=5) for k in range(1,6)]
    ch=((.86,.10,.24),(.95,.62,.08),(.92,.30,.50),(.94,.92,.84),(.90,.38,.06))
    for k in range(6):
        for i in range(6):
            a=i*1.047+.52*(k%2);y=.36+.225*k;d=np.array((np.cos(a),0,np.sin(a)));c=M();L6(c,'gloss',[(0,0),(.022,.0),(.036,.05),(.040,.05),(.026,-.006),(0,-.006)],(0,0,0),WHT5,n=10);m.merge(c,tuple(d*.105+np.array((0,y-.02,0))),rz=0);p=tuple(d*.120+np.array((0,y+.025,0)));t=(k+i//2)%4
            if t==0:   # chard
                for j in range(5):b=a+(-1.+.5*j)*.9;s=ch[(i+j+k)%5];l=.16;q=(p[0]+.06*np.cos(b),p[1]+.085,p[2]+.06*np.sin(b));T(m,'leafm',[p,q],.0055,4,s);lf8(m,q,b,.95,l,.075,(.10,.32,.08),1.1,'oval',5,.22,ns=3)
            elif t==1:_lett8(m,p[0]+d[0]*.02,p[1],p[2]+d[2]*.02,.78,(.42,.13,.13),g,11)
            elif t==2:_lett8(m,p[0]+d[0]*.02,p[1],p[2]+d[2]*.02,.80,GL8,g,11)
            else:   # nasturtiums: round leaves, orange flowers
                for j in range(8):b=a+g.uniform(-1.2,1.2);r=.05+.05*g.rand();q=(p[0]+r*np.cos(b),p[1]+.02+.07*g.rand(),p[2]+r*np.sin(b));T(m,'leafm',[p,q],.0018,3,(.40,.56,.20));lf8(m,q,b,.35,.055,.060,(.28,.50,.14),.2,'oval',3,-.05,ns=2)
                for j in range(3):b=a-.7+.7*j;q=(p[0]+.10*np.cos(b),p[1]+.09,p[2]+.10*np.sin(b));[lf8(m,q,b+e,.55,.030,.028,((.95,.36,.03),(.96,.62,.05),(.85,.10,.05))[(i+j)%3],.4,'oval',2,0,ns=2,mat='petal') for e in np.arange(5)*1.257]
    return m
_n='indoor farm'
add12('Underground','Garden',[('bk_gtm','Tomato vines on strings','tomatoes fruit '+_k6,gtom6()),('bk_gty','Yellow tomato vines on strings','tomatoes fruit '+_k6,gtom6((.95,.66,.06),(.96,.72,.10))),('bk_gpp','Rack of peppers and eggplants','aubergine bell pepper '+_k6,gpep6),('bk_gst','Gutters of strawberries','berries fruit '+_k6,gstr6),('bk_ghb','Herb shelf in clay pots','basil chives parsley rosemary mint thyme sage dill kitchen '+_k6,gherb6),('bk_gcu','Cucumbers climbing a net','trellis '+_k6,gcuc6()),('bk_gbn','Beans climbing a net','trellis pole '+_k6,gcuc6(True)),('bk_gmc','Trays of sprouts and microgreens','salad seedlings '+_k6,gmic6),('bk_gmu','Mushroom rack','oyster shiitake lion mane fungus logs '+_k6,gmus6),('bk_grt','Root vegetables behind glass','carrots beets radishes potatoes '+_k6,groo6),('bk_gtw','Tower garden','rainbow chard lettuce nasturtium vertical column '+_k6,gtow6)])
LAMP.update({i:(1.2,.4) for i in 'bk_gtm bk_gty bk_gpp bk_gst bk_ghb bk_gcu bk_gbn bk_gmc bk_grt'.split()})
KM76={};KIT2+=KIT12[K76:]
