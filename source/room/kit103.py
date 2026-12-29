"""For the thatched cottage: a hearth to sit inside, rose-covered seats, a brass bed, boots by the door, tea laid on a small table. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,sqrt
K103=len(KIT12);_k='cottage country english '
O_=(1.0,.90,.72);OD=(.62,.44,.28);IR=(.10,.10,.11);BR=(.86,.68,.36);WH=(.95,.93,.88);CR=(.96,.92,.82);CU=(.82,.44,.27);BL=(.16,.27,.52);SG=(.50,.58,.48);W1=(1,1,1)
_T0=T;_S0=S
def S(m,mat,r,c,C=W1,n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=W1,n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=O_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)
def X_(mat,w,h,d,C):u=M();pbx(u,mat,w,h,d,(0,0,0),C);return u
def quad(m,mat,P,C=W1,s=1.,two=False):   # four corners, seen from the side they turn round to the left
    P=np.array(P,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);u=P[1]-P[0];lu=np.linalg.norm(u);u/=lu;v=np.cross(n,u);U=np.c_[(P-P[0])@u,(P-P[0])@v]*s+P[0][:2]*.7;m.add(mat,P,np.array([(0,1,2),(0,2,3)]),U,C,np.tile(n,(4,1)))
    if two:m.add(mat,P,np.array([(0,2,1),(0,3,2)]),U,C,np.tile(-n,(4,1)))
def roll(m,mat,p,r,n=18):   # a padded roll along a gently bent line, the cloth laid round it without stretching, round ends
    p=np.array(p,float);d=p[-1]-p[0];d/=np.linalg.norm(d);u=np.cross(d,(0,1.,0));u/=np.linalg.norm(u);w=np.cross(u,d);e=[(-.30*r,.80),(-.42*r,.45),(-.46*r,.0)];R=[(p[0]+d*o,k) for o,k in e[::-1]]+[(q,1.) for q in p]+[(p[-1]-d*o,k) for o,k in e];V=[];U=[];N=[];s0=0;L_=None
    for i,(c,k) in enumerate(R):
        s0+=np.linalg.norm(c-L_) if L_ is not None else 0;L_=c;s1=s0+(r*(1-k) if i>=len(R)-3 else -r*(1-k) if i<3 else 0)
        for j in range(n+1):a=j*2*pi/n;o=u*cos(a)+w*sin(a);V.append(c+o*r*k);U.append((s1,a*r));q=o*(.35+.65*k)+d*(-(1-k) if i<3 else (1-k) if i>=len(R)-3 else 0);N.append(q/np.linalg.norm(q))
    F=[];M_=n+1
    for i in range(len(R)-1):
        for j in range(n):a=i*M_+j;F+=[(a,a+1,a+M_+1),(a,a+M_+1,a+M_)]
    V,N,F=np.array(V),np.array(N),np.array(F);fl=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1];m.add(mat,V,F,np.array(U),W1,N)
def leaf_(m,c,d,l,w,C=(.30,.42,.22)):   # one pointed leaf from c toward d
    c=np.array(c,float);d=np.array(d,float);d/=np.linalg.norm(d);s=np.cross(d,(0,1,.01));s/=np.linalg.norm(s);quad(m,'leafm',[c,c+d*l*.5+s*w,c+d*l,c+d*l*.5-s*w],C,1.,True)
def ecing(fire=True):   # a hearth wide enough to sit in: brick cheeks, an oak beam, a seat either side, an iron basket, a crane, a bread oven
    m=M();W,D,H=2.60,.84,2.405;t=.30;z0=-D/2;w=W-2*t;yb=1.52
    B_=lambda a,b,c,d,mat='brick',C=(1.0,.90,.82),r=.006:ob(m,b[0]-a[0],b[1]-a[1],d-c,(a[0]+b[0])/2,a[1],(c+d)/2,C,mat,r) if r>.01 else X(m,mat,b[0]-a[0],b[1]-a[1],d-c,((a[0]+b[0])/2,(a[1]+b[1])/2,(c+d)/2),C,r=.003)
    for s in(-1,1):x=s*(W-t)/2;B_((x-t/2,0),(x+t/2,yb),z0,D/2-.04)
    B_((-w/2-.01,.05),(w/2+.01,yb+.30),z0,z0+.06,'brick',(.52,.44,.40));quad(m,'brick',[(-w/2,yb,D/2-.06),(-w/2,yb+.02,z0+.06),(w/2,yb+.02,z0+.06),(w/2,yb,D/2-.06)],(.30,.26,.24))
    B_((-w/2-.01,0),(w/2+.01,.05),z0,D/2-.02,'stone',(.62,.59,.53));B_((-W/2-.02,0),(W/2+.02,.045),D/2-.05,D/2+.26,'stone',(.66,.63,.57),.012)
    ob(m,W+.06,.32,.30,0,yb,D/2-.15,OD,'oak',.022);[T(m,'black',[(x,yb+.06,D/2+.001),(x,yb+.06,D/2+.035),(x,yb+.03,D/2+.045)],.006,IR) for x in(-.95,-.75,.72,.92)]
    ob(m,W+.14,.05,.40,0,yb+.32,D/2-.17,O_,'oak',.012);pbx(m,'wall',W-.04,H-yb-.37,D-.16,(0,(H+yb+.37)/2,-.08),(.97,.95,.90))
    for s in(-1,1):   # the seats
        x=s*(w/2-.21);ob(m,.42,.05,D-.28,x,.42,-.05,O_,'oak',.010);ob(m,.36,.37,.05,x,.05,D/2-.26,OD,'oak',.004);ob(m,.38,.045,D-.34,x,.47,-.05,(.80,.36,.36),'wool',.02)
    ob(m,.62,.62,.035,0,.12,z0+.08,IR,'black',.012);T(m,'black',[(-.22,.60,z0+.105),(0,.72,z0+.105),(.22,.60,z0+.105)],.012,(.16,.16,.17))
    # the oven's iron door in the back wall, over the seat
    q=(.70,.88);u=M();P=[(-.17,0),(.17,0)]+[(.17*cos(a),.19+.17*sin(a)) for a in np.linspace(0,pi,11)];upr(u,'black',np.array(P),0,.03,IR,.004);m.merge(u,(q[0],q[1],z0+.06));T(m,'black',[(q[0]-.10,q[1]+.17,z0+.095),(q[0]-.10,q[1]+.17,z0+.125),(q[0]+.02,q[1]+.17,z0+.125)],.009,(.2,.2,.2))
    u=M();P=[(-.21,-.03),(.21,-.03)]+[(.21*cos(a),.19+.21*sin(a)) for a in np.linspace(0,pi,11)];upr(u,'brick',np.array(P),0,.018,(.86,.70,.60),.003);m.merge(u,(q[0],q[1],z0+.058))
    # basket, dogs, logs, embers
    for x in(-.30,.30):
        ob(m,.03,.03,.46,x,.17,-.10,IR,'black');[ob(m,.03,.13,.03,x,.05,z,IR,'black') for z in(-.28,.08)];L(m,'black',[(0,0),(.022,0),(.018,.10),(.026,.12),(.016,.22),(.034,.27),(.030,.31),(0,.325)],(x,.17,.12),IR,n=10)
    for y in(.20,.27):T(m,'black',[(-.30,y,.12),(.30,y,.12)],.009,IR)
    for i in range(7):T(m,'black',[(-.27+.09*i,.17,.10),(-.27+.09*i,.17,-.30)],.007,IR)
    for i,(y,z,r,l,e) in enumerate(((.225,.03,.052,.54,.04),(.225,-.09,.055,.50,-.03),(.225,-.21,.050,.52,.02),(.315,-.03,.046,.46,-.05),(.315,-.15,.044,.44,.04))):
        o=M();cy(o,'bark',r,l,(0,-l/2,0),(.50,.38,.28),n=11);[cy(o,'paper',r*.86,.004,(0,s*l/2-.002,0),(.84,.66,.44),n=11) for s in(-1,1)];m.merge(o,(e*.5,y,z),rz=pi/2+e)
    g=rnd(7);[S(m,'glow',g.uniform(.02,.036),(g.uniform(-.23,.23),g.uniform(.20,.33),g.uniform(-.22,.06)),(1.0,.42,.12),7) for _ in range(20)]
    # the crane and its pot, tools on a hook
    T(m,'black',[(-.46,.06,z0+.13),(-.46,1.20,z0+.13)],.014,IR,8);T(m,'black',[(-.46,1.14,z0+.13),(-.10,1.14,.0),(.02,1.13,.04)],.011,IR);T(m,'black',[(-.46,.86,z0+.13),(-.20,1.13,z0+.24)],.008,IR);T(m,'black',[(-.02,1.13,.03),(-.02,.90,.03)],.006,IR)
    L(m,'black',[(0,.58),(.09,.585),(.135,.63),(.145,.70),(.120,.765),(.128,.78),(.118,.785),(.05,.80),(0,.80)],(-.02,0,.03),(.13,.13,.14),n=20);T(m,'black',[(-.02+.125*cos(a),.77+.15*sin(a),.03) for a in np.linspace(0,pi,11)],.006,IR);S(m,'black',.014,(-.02,.81,.03),IR,8)
    return m
def ecset(w=1.92,n=2):   # loose covers with roses: rolled arms, deep cushions, a pleated skirt to the floor
    m=M();d,h=.90,.45;K='chntz';e=(w-.40)/n;b_=lambda W,H,Dd,c,**k:BW(m,K,W,H,Dd,c,W1,**k)
    b_(w-.10,.20,d-.10,(0,.27,0),r=.03,seg=.12)
    for i in range(n):x=(i-(n-1)/2)*e;b_(e-.014,.16,d-.27,(x,h-.02,.09),r=.055,seg=.07,puff=.022);b_(e-.02,.46,.19,(x,h+.27,-d/2+.25),r=.07,seg=.06,puff=.035,rx=-.18)
    b_(w-.22,.58,.17,(0,h+.12,-d/2+.11),r=.07,seg=.09,rx=-.12);roll(m,K,[(-w/2+.17,h+.42,-d/2+.05),(-w/4,h+.435,-d/2+.05),(w/4,h+.435,-d/2+.05),(w/2-.17,h+.42,-d/2+.05)],.066)
    for s in(-1,1):b_(.16,.34,d-.10,(s*(w/2-.11),h-.05,.02),r=.035,seg=.09);roll(m,K,[(s*(w/2-.098),h+.165,-d/2+.12),(s*(w/2-.098),h+.158,0),(s*(w/2-.098),h+.15,d/2-.10)],.098)
    # the skirt: soft box pleats on all sides, a cord above
    p=[(-1,1),(1,1),(1,-1),(-1,-1)];x0,z0=w/2-.035,d/2-.035;V=[];U=[];Q=[]
    for (a,b),(c_,e_) in zip(p,p[1:]+p[:1]):
        l=2*(x0 if b==e_ else z0);k=max(4,round(l/.085))
        for i in range(k):t=i/k;Q.append(((a+(c_-a)*t)*x0,(b+(e_-b)*t)*z0,b*(b==e_),a*(a==c_),i))
    s_=0
    for j,(x,z,nz_,nx,i) in enumerate(Q+Q[:1]):
        o=.012*(1 if i%2 else -.3)*(i>0);V+=[(x+nx*.002,.205,z+nz_*.002),(x+nx*(o+.012),.012,z+nz_*(o+.012))];U+=[(s_,.2),(s_,0)];s_+=.085
    F=[]
    for j in range(len(Q)):k=2*j;F+=[[k,k+1,k+3],[k,k+3,k+2]]
    V=np.array(V);F=np.array(F);c=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]]);F=F if c@np.array((0,0,1.))>0 else F[:,::-1];N=np.array([(q[3],0,q[2]) for q in Q+Q[:1] for _ in(0,1)],float);N[:,1]=.0;m.add(K,V,F,np.array(U),(.97,.97,.97),N)
    T(m,'cord',[(q[0]+q[3]*.004,.208,q[1]+q[2]*.004) for q in Q[::2]]+[(Q[0][0],.2081,Q[0][1]+.004)],.006,(.62,.72,.56),5)
    BW(m,'linen',.42,.36,.13,((-w/2+.38) if n>1 else 0,h+.22,.04 if n>1 else .0),(.62,.74,.60) if n>1 else (.93,.90,.80),r=.05,seg=.06,puff=.03,rx=-.30);return m
def ecarm():return ecset(.98,1)
def _brass(m,W,z,h0,h1,mat='brass',C=BR,n=8,cr=True):   # a bed end: posts with balls, a bow on top, thin spindles
    for s in(-1,1):T(m,mat,[(s*W/2,0,z),(s*W/2,h1-.10,z)],.021,C,12);S(m,'brass',.033,(s*W/2,h1-.075,z),BR,14);L(m,mat,[(0,0),(.030,0),(.026,.03),(0,.03)],(s*W/2,0,z),C,n=12)
    f=lambda x:h1-.16+.17*sqrt(max(0,1-(2*x/W)**2))
    T(m,mat,[(W/2*sin(t),f(W/2*sin(t)),z) for t in np.linspace(-pi/2,pi/2,17)],.015,C,8);T(m,mat,[(-W/2,h0,z),(W/2,h0,z)],.013,C,8)
    for i in range(1,n):x=-W/2+W*i/n;T(m,mat,[(x,h0,z),(x,f(x),z)],.008,C,6);S(m,'brass',.015,(x,(h0+f(x))/2,z),BR,8)
def ecbed():   # brass bed, a spread of roses to the floor, pillows with a frill, a folded knitted blanket
    m=M();W,l=1.60,2.06;_brass(m,W,-l/2,.40,1.30);_brass(m,W,l/2,.34,.86);BW(m,'linen',W-.06,.26,l-.06,(0,.45,0),(.93,.91,.86),r=.05,seg=.2)
    BW(m,'chntz',W+.05,.34,1.56,(0,.475,.23),W1,r=.06,puff=.010,seg=.10);BW(m,'chntz',W+.02,.40,1.52,(0,.21,.24),(.97,.97,.97),r=.02,seg=.2);BW(m,'linen',W+.06,.030,.24,(0,.640,-.50),(.97,.95,.90),r=.012,seg=.1)
    for s in(-1,1):
        BW(m,'linen',.70,.16,.44,(s*.38,.655,-.77),(.96,.94,.90),r=.07,puff=.045,seg=.07);u=M();BW(u,'chntz',.56,.15,.40,(0,0,0),W1,r=.06,puff=.045,seg=.07);m.merge(u,(s*.37,.80,-.70),rx=.55)
    BW(m,'knit',W+.075,.055,.44,(0,.665,.74),(.62,.72,.60),r=.022,puff=.006,seg=.1);BW(m,'knit',W+.07,.045,.42,(0,.712,.735),(.66,.76,.64),r=.020,puff=.006,seg=.1);return m
PQ=[('dflor',W1),('gingm',(.62,.74,.92)),('polka',(.92,.62,.62)),('chntz',W1),('linen',(.95,.90,.78)),('dflor',(.88,.94,1.0)),('gingm',(.95,.72,.72)),('linen',(.60,.70,.58)),('polka',(.62,.70,.88))]
def ecbe2():   # a white iron bed for one under a patchwork quilt
    m=M();W,l=1.02,2.02;_brass(m,W,-l/2,.40,1.18,'white',WH,6);_brass(m,W,l/2,.34,.80,'white',WH,6);BW(m,'linen',W-.06,.24,l-.06,(0,.44,0),(.93,.91,.86),r=.05,seg=.2)
    QW,QD,yq=W+.04,1.50,.630;BW(m,'linen',QW,.32,QD,(0,.470,.25),(.93,.89,.80),r=.05,seg=.14);n,k=7,10;a,b=(QW-.09)/n,(QD-.10)/k;g=rnd(3)
    for i in range(n):
        for j in range(k):mt,C=PQ[(i*4+j*7+(i*j)%3)%9];x=-QW/2+.045+a*i;z=.25-QD/2+.05+b*j;quad(m,mt,[(x+.004,yq+.0045,z+b-.004),(x+a-.004,yq+.0045,z+b-.004),(x+a-.004,yq+.0045,z+.004),(x+.004,yq+.0045,z+.004)],C)
    for s in(-1,1):
        for r in range(2):
            for j in range(k):mt,C=PQ[(j*4+r*5+(s>0)*2)%9];z=.25-QD/2+.05+b*j;x=s*(QW/2+.0045);y=.585-.118*r;P=[(x,y-.112,z+b-.004),(x,y-.112,z+.004),(x,y,z+.004),(x,y,z+b-.004)];quad(m,mt,P if s>0 else P[::-1],C)
    for r in range(2):
        for i in range(n):mt,C=PQ[(i*5+r*4)%9];x=-QW/2+.045+a*i;y=.585-.118*r;z=.25+QD/2+.0045;quad(m,mt,[(x+.004,y-.112,z),(x+a-.004,y-.112,z),(x+a-.004,y,z),(x+.004,y,z)],C)
    BW(m,'linen',.66,.16,.42,(0,.64,-.76),(.96,.94,.90),r=.07,puff=.045,seg=.07);u=M();BW(u,'gingm',.36,.34,.12,(0,0,0),(.62,.74,.92),r=.05,puff=.03,seg=.06);m.merge(u,(.08,.79,-.62),rx=-.75);return m
def _boot(C,k=1.):   # a rubber boot, its toe forward
    u=M();L(u,'gloss',[(.046,.06),(.050,.12),(.054,.20),(.060,.30),(.062,.355),(.066,.358),(.066,.376),(.060,.378),(.055,.34),(.046,.16)],(0,0,-.055),C,n=16);BW(u,'gloss',.094,.082,.265,(0,.058,.020),C,r=.038,seg=.045,puff=.004);S(u,'gloss',.050,(0,.082,-.052),C,14,.9)
    ob(u,.100,.018,.170,0,.0,.075,(.14,.13,.12),'matte',.008);ob(u,.090,.030,.080,0,.0,-.075,(.14,.13,.12),'matte',.008);T(u,'gloss',[(.063*cos(a),.352,-.055+.063*sin(a)) for a in np.linspace(0,2*pi,17)],.004,tuple(np.array(C)*.6),5)
    v=M();v.merge(u,k=k);return v
def ecwel():   # a rack for boots: a pair drying upside down on pegs, others on the tray below, a scraper of bristles
    m=M();W,D=.92,.36;ob(m,W,.035,D,0,.03,0,O_,'oak',.006);[ob(m,.05,.03,D-.04,s*.36,0,0,OD) for s in(-1,1)]
    for s in(-1,1):ob(m,.035,.64,.06,s*(W/2-.018),.03,-.10,O_);ob(m,.035,.05,D-.02,s*(W/2-.018),.46,0,OD)
    ob(m,W-.04,.045,.04,0,.60,-.10,O_);[T(m,'oak',[(x,.60,-.08),(x+.0,.92 if 0 else .74,.10)],.014,OD,8) for x in(-.33,-.20,.20,.33)]
    G=(.16,.27,.17)
    for x in(-.33,-.20):u=M();u.merge(_boot(G),(0,-.40,0));m.merge(u,(x,.60,.055),rx=pi-.45)
    for i,(x,C,k,a) in enumerate(((-.31,(.62,.12,.11),.80,.08),(-.205,(.62,.12,.11),.80,-.05),(.0,(.82,.58,.12),.66,.10),(.09,(.82,.58,.12),.66,-.12),(.255,(.13,.19,.32),1.,.06),(.365,(.13,.19,.32),1.,-.04))):m.merge(_boot(C,k),(x,.066,.02),ry=a)
    return m
def ectru():   # a shallow garden basket of willow boards, a hazel handle, roses, lavender and daisies laid in
    m=M();W,D=.58,.32
    for i in range(7):
        a0,a1=(-1.15+2.3*i/7),(-1.15+2.3*(i+1)/7);f=lambda a:(sin(a)*D/2/sin(1.15),.115*(1-cos(a))/(1-cos(1.15)));(z0,y0),(z1,y1)=f(a0),f(a1);w=W/2-.05*abs(a0+a1)/2.3*.6
        for t,e in((0,.0),(1,.006)):P=[(-w,y0+.022+e,z0),(w,y0+.022+e,z0),(w,y1+.022+e,z1),(-w,y1+.022+e,z1)];quad(m,'oak',P[::-1] if t==0 else P,(1.02,.90,.70) if i%2 else (.94,.80,.60),1.)
        [quad(m,'oak',([(s*w,y0+.022,z0),(s*w,y1+.022,z1),(s*w,y1+.028,z1),(s*w,y0+.028,z0)])[::1 if s<0 else -1],O_) for s in(-1,1)]
    for s in(-1,1):u=M();upr(u,'oak',np.array([(D/2*1.0*sin(a)/sin(1.15),.115*(1-cos(a))/(1-cos(1.15))+.022) for a in np.linspace(-1.15,1.15,13)]),0,.012,(1.0,.88,.66),.002);m.merge(u,(s*(W/2-.012)+(-.006 if s>0 else -.006),0,0),ry=pi/2)
    T(m,'bark',[(-W/2,.137,.0)]+[(-W/2+.01+(W/2-.0)*(1-cos(t)),.0,0) for t in()]+[(x_,.137,z_) for x_,z_ in((-W/2,-.10),(-W/2+.07,-D/2-.004),(W/2-.07,-D/2-.004),(W/2,-.10),(W/2,.10),(W/2-.07,D/2+.004),(-W/2+.07,D/2+.004),(-W/2,.10),(-W/2,.012))],.009,(.62,.46,.32),6)
    T(m,'bark',[(0,.137+.22*sin(a)-.0*a,(D/2+.004)*cos(a)) for a in np.linspace(0,pi,15)],.010,(.62,.46,.32),7);[ob(m,.05,.022,D*.62,s*.15,.0,0,O_) for s in(-1,1)]
    g=rnd(12)
    for i in range(11):   # stems all one way, heads at the right
        z=-.095+.019*i;y=.052+.012*(i%3)+.05*(abs(z)/.1)**2*.6;x1=.12+.05*g.rand();a=g.uniform(-.12,.12);T(m,'leafm',[(-.24+.02*g.rand(),y,z),(0,y+.012,z+a*.1),(x1,y+.030,z+a*.2)],.0032,(.32,.44,.24),5);[leaf_(m,(-.10+.09*j,y+.010,z),(.5,.5,(-1)**(i+j)*.9),.055,.012) for j in range(2)];c=(x1+.01,y+.040,z+a*.2)
        if i%3==0:
            C=((.86,.42,.48),(.95,.80,.68),(.72,.20,.28))[(i//3)%3]
            for r,q,h in((.034,6,0.),(.024,5,.010),(.013,3,.018)):
                for j in range(q):b=j*2*pi/q+r*40;S(m,'petal',r*.52,(c[0]+h*.4,c[1]+h+r*.45*sin(b),c[2]+r*.62*cos(b)),tuple(np.array(C)*(1-.10*(j%2))),7,.9)
        elif i%3==1:[S(m,'petal',.0085,(x1-.06+.013*j,y+.028+.004*(j%2)+.0015*j,z+a*.2+.006*(-1)**j),(.50,.42,.74),6) for j in range(9)]
        else:
            for j in range(9):b=j*2*pi/9;S(m,'petal',.0095,(c[0]+.002,c[1]+.018*sin(b),c[2]+.018*cos(b)),(.97,.95,.90),6)
            S(m,'petal',.010,(c[0]+.008,c[1],c[2]),(.92,.68,.18),7)
    return m
def ectea():   # tea for two: a round table under a cloth, a pot in a knitted cover, cups, scones, jam and cream
    m=M();R=.36;H=.62;L(m,'oak',[(0,0),(.05,0),(.05,.03),(.022,.08),(.030,.30),(.020,.50),(.05,.58),(0,.58)],(0,0,0),OD,n=14)
    for i in range(3):a=pi/2+i*2*pi/3;T(m,'oak',[(.02*cos(a),.16,.02*sin(a)),(.14*cos(a),.13,.14*sin(a)),(.25*cos(a),.03,.25*sin(a)),(.28*cos(a),.012,.28*sin(a))],.014,OD,8)
    n=48;V=[(0,H,0)];U=[(0,0)];N=[(0,1.,0)];F=[];rings=[(.30,H,0,(0,1)),(R,H-.004,0,(.4,.9)),(R+.012,H-.03,.3,(1,.2)),(R+.022,H-.13,1.,(1,.05)),(R+.030,H-.24,1.5,(1,.05))]
    for r,y,k,(nr,ny) in rings:
        for i in range(n):a=i*2*pi/n;q=r+k*.011*cos(a*12);yy=y+(.02*cos(4*a) if k>1.2 else 0);V.append((q*cos(a),yy,q*sin(a)));U.append((q*cos(a)*1.3,q*sin(a)*1.3));l=hypot(nr,ny);N.append((nr/l*cos(a),ny/l,nr/l*sin(a)))
    F=[(0,1+(i+1)%n,1+i) for i in range(n)]
    for j in range(len(rings)-1):
        for i in range(n):p,q=1+j*n+i,1+j*n+(i+1)%n;F+=[(p,q,q+n),(p,q+n,p+n)]
    V,N,F=np.array(V,float),np.array(N,float),np.array(F);fl=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1];m.add('linen',V,F,np.array(U),(.97,.95,.90),N);F2=F[n:][:,::-1];m.add('linen',V,F2,np.array(U),(.80,.78,.73),-N)
    T(m,'linen',[((R+.031+.0165*cos(a*12))*cos(a),H-.24+.02*cos(4*a),(R+.031+.0165*cos(a*12))*sin(a)) for a in np.linspace(0,2*pi,97)],.004,(.80,.46,.48),4)
    y=H+.002;p=(-.10,0,-.10)   # the pot in its cover, stripes and a bobble
    for j,(C) in enumerate(((.72,.36,.38),(.95,.90,.78),(.46,.58,.48),(.95,.90,.78),(.72,.36,.38))):
        P=[(.088,.012),(.100,.05),(.098,.085),(.082,.120),(.052,.148),(.0,.160)];L(m,'knit',[(P[j][0]+.002,P[j][1]),(P[j][0]*.5+P[j+1][0]*.5+.004,(P[j][1]+P[j+1][1])/2),(P[j+1][0]+.002,P[j+1][1])],(p[0],y,p[2]),C,n=22)
    S(m,'wool',.020,(p[0],y+.172,p[2]),(.72,.36,.38),10);T(m,'gloss',[(p[0]+.09,y+.055,p[2]),(p[0]+.125,y+.070,p[2]+.01),(p[0]+.145,y+.115,p[2]+.015)],.012,WH,8);T(m,'gloss',[(p[0]-.090,y+.105,p[2]),(p[0]-.135,y+.10,p[2]),(p[0]-.140,y+.055,p[2]),(p[0]-.092,y+.035,p[2])],.007,WH,7)
    for x,z,a in((.17,-.13,.4),(-.02,.19,2.2)):   # cups on saucers
        L(m,'gloss',[(0,0),(.040,0),(.066,.010),(.068,.012),(.040,.006),(0,.006)],(x,y,z),WH,n=22);L(m,'gloss',[(0,.008),(.022,.008),(.026,.016),(.040,.040),(.043,.062),(.040,.062),(.036,.040),(.0,.050)],(x,y,z),WH,n=20);L(m,'gloss',[(0,.050),(.037,.050)],(x,y,z),(.42,.22,.10),n=18);T(m,'gloss',[(x+.041*cos(a),y+.055,z+.041*sin(a)),(x+.064*cos(a),y+.050,z+.064*sin(a)),(x+.060*cos(a),y+.028,z+.060*sin(a)),(x+.033*cos(a),y+.026,z+.033*sin(a))],.0035,WH,6);T(m,'brass',[(x+.045*cos(a+1.6),y+.013,z+.045*sin(a+1.6)),(x+.055*cos(a+2.8),y+.013,z+.055*sin(a+2.8))],.0025,BR,5)
        [S(m,'petal',.006,(x+.0415*cos(b),y+.045,z+.0415*sin(b)),(.80,.40,.46),6) for b in np.arange(0,6.2,1.05)]
    L(m,'gloss',[(0,0),(.05,0),(.105,.012),(.107,.015),(.05,.007),(0,.007)],(.17,y,.10),WH,n=26)
    for i,(x,z,h) in enumerate(((.125,.085,0),(.20,.065,0),(.185,.145,0),(.168,.10,.036))):L(m,'grain',[(0,0),(.030,0),(.034,.010),(.033,.022),(.036,.030),(.028,.037),(0,.040)],(x,y+.008+h,z),(1.05,.80,.50),n=14)
    L(m,'gloss',[(0,0),(.028,0),(.032,.01),(.032,.046),(.027,.055),(0,.055)],(-.19,y,.10),(.55,.08,.10),n=16);L(m,'gingm',[(0,.066),(.028,.064),(.036,.050),(.040,.044)],(-.19,y,.10),(.95,.72,.72),n=16);L(m,'gloss',[(0,0),(.022,0),(.034,.018),(.032,.040),(.024,.055),(.029,.070),(.025,.070),(.020,.055),(0,.045)],(-.20,y,.0),WH,n=18);return m
def ecair():   # a clothes airer on pulleys: iron ends, four pine laths, herbs and towels hung to dry
    m=M();H=1.02;W=1.50;yl=.52
    for s in(-1,1):
        x=s*.55;T(m,'black',[(x,yl,-.17),(x,yl+.045,-.085),(x,yl+.02,0),(x,yl+.045,.085),(x,yl,.17)],.009,IR,7);T(m,'black',[(x,yl+.02,0),(x,yl+.12,0)],.009,IR);[T(m,'black',[(x,yl-.018+.018*sin(a),z+.022*cos(a)) for a in np.linspace(pi*.95,2*pi+.05*pi,7)],.007,IR,5) for z in(-.17,-.057,.057,.17)];T(m,'ropeb',[(x,yl+.12,0),(x,H-.09,0)],.0055,(.95,.88,.70),6)
        ob(m,.07,.02,.07,x,H-.02,0,IR,'black');u=M();cy(u,'black',.034,.016,(0,-.008,0),IR,n=16);m.merge(u,(x,H-.055,0),rz=pi/2)
    T(m,'ropeb',[(-.55,H-.022,.0),(.55,H-.022,.0)],.0055,(.95,.88,.70),6)
    for z in(-.17,-.057,.057,.17):ob(m,W,.032,.020,0,yl-.012,z,(1.02,.92,.72),'pine' if 0 else 'oak',.006)
    g=rnd(5)
    def herb(x,z,C,k,mt='leafm'):
        T(m,'ropeb',[(x,yl+.022,z),(x,yl-.05,z)],.004,(.9,.8,.6),5)
        for i in range(11):a=i*2.4;r=.018+.05*k*g.rand();y1=yl-.05-.24*k*g.uniform(.75,1.1);T(m,'leafm',[(x,yl-.045,z),(x+r*.4*cos(a),(yl+y1)/2-.02,z+r*.4*sin(a)),(x+r*cos(a),y1,z+r*sin(a))],.0022,(.42,.46,.30),3);[leaf_(m,(x+r*(.45+.2*j)*cos(a),yl-.10-(yl-.10-y1)*(.35+.25*j),z+r*(.45+.2*j)*sin(a)),(cos(a+j*2),-.9,sin(a+j*2)),.045,.010,C) for j in range(3)]
        if mt=='petal':[S(m,'petal',.008,(x+.045*k*cos(i*2.4)*(.3+.07*(i%9)),yl-.05-.24*k+.012*(i%6),z+.045*k*sin(i*2.4)*(.3+.07*(i%9))),(.50,.42,.74),6) for i in range(26)]
    herb(-.42,.17,(.44,.52,.40),1.);herb(-.27,.17,(.32,.44,.24),.9);herb(-.12,.17,(.40,.46,.38),1.0,'petal');herb(.0,.057,(.36,.48,.26),.85)
    for x,w,z,mt,C,l in((.24,.36,.17,'gingm',(.62,.74,.92),.42),(.36,.40,-.057,'linen',(.95,.92,.84),.36),(-.34,.44,-.17,'dflor',W1,.40)):   # towels over a lath
        for e in(-1,1):
            P=[];n=9
            for i in range(n+1):x_=x-w/2+w*i/n;o=.006*sin(i*1.9+z*20);P.append([(x_,yl+.022,z+e*.004),(x_,yl-.02,z+e*.015),(x_+o,yl-l*(1. if e>0 else .8),z+e*(.017+o))])
            for i in range(n):[quad(m,mt,[P[i][j+1],P[i+1][j+1],P[i+1][j],P[i][j]][::1 if e>0 else -1],C,1.,True) for j in range(2)]
    return m
def eclam():   # a lamp on a blue and white jar, a pleated shade
    m=M();L(m,'oak',[(0,0),(.066,0),(.070,.010),(.060,.022),(0,.022)],(0,0,0),OD,n=20);L(m,'gloss',[(0,.022),(.046,.022),(.050,.035),(.070,.075),(.086,.125),(.082,.165),(.052,.195),(.036,.205),(.038,.222),(0,.222)],(0,0,0),(.94,.94,.91),n=28)
    for y,r in((.050,.0595),(.185,.0655),(.212,.038)):T(m,'gloss',[(r*cos(a),y,r*sin(a)) for a in np.linspace(0,2*pi,29)],.0028,BL,5)
    for i in range(5):   # blossoms and leaves round the jar
        a=i*2*pi/5;q=lambda da,y,r=.0855:(r*sin(a+da),y,r*cos(a+da));[S(m,'gloss',.010,q(.12*cos(b),.125+.011*sin(b)),BL,7) for b in np.arange(0,6.2,1.257)];S(m,'gloss',.006,q(0,.125,.092),(.90,.88,.70),7);[S(m,'gloss',.0085,q(d,y,.083),(.40,.52,.74),6) for d,y in((.36,.110),(.45,.128),(.55,.145))]
    cy(m,'brass',.008,.07,(0,.22,0),BR,n=10);n=44;P=[(.066+.0028*(-1)**i,.405) for i in range(n)];Q=[(.150+.0055*(-1)**i,.248) for i in range(n)]
    for i in range(n):
        j=(i+1)%n;a,b=i*2*pi/n,j*2*pi/n;A=[(Q[i][0]*cos(a),Q[i][1],Q[i][0]*sin(a)),(Q[i][0]*0+Q[j][0]*cos(b),Q[j][1],Q[j][0]*sin(b)),(P[j][0]*cos(b),P[j][1],P[j][0]*sin(b)),(P[i][0]*cos(a),P[i][1],P[i][0]*sin(a))];quad(m,'shade',A[::-1],(1.,.95,.84),1.,True)
    for r,y in((.152,.249),(.068,.404)):T(m,'cord',[(r*cos(a),y,r*sin(a)) for a in np.linspace(0,2*pi,33)],.0045,(.72,.40,.42),5)
    return m
def ecmol():   # copper jelly molds on a scrubbed board with a rail
    m=M();W,H=.98,.58;ob(m,W,H,.018,0,-H/2,.009,(1.0,.92,.76),'oak',.004);ob(m,W+.05,.030,.075,0,H/2-.012,.036,O_,'oak',.006);ob(m,W+.03,.026,.04,0,-H/2-.012,.02,O_,'oak',.006)
    def mold(x,y,R,k,sh,st=0):
        u=M()
        if sh=='ring':L(u,'brass',[(R*1.07,-.004),(R*1.07,0),(R,.0),(R*.94,.030),(R*.65,.055),(R*.36,.030),(R*.32,0)],(0,0,0),CU,n=30)
        else:L(u,'brass',[(R*1.08,-.003),(R*1.08,0),(R,.0),(R*.90,.035),(R*.62,.052),(R*.55,.070),(R*.30,.082),(0,.084)],(0,0,0),CU,n=30)
        for i in range(k):
            a=i*2*pi/k
            if sh=='ring':S(u,'brass',R*.17,(R*.66*cos(a),.045,R*.66*sin(a)),(.90,.50,.31),9,.8)
            else:T(u,'brass',[(R*.96*cos(a),.010,R*.96*sin(a)),(R*.86*cos(a),.040,R*.86*sin(a)),(R*.60*cos(a),.056,R*.60*sin(a)),(R*.34*cos(a),.082,R*.34*sin(a))],R*.085,(.90,.50,.31),6)
        m.merge(u,(x,y,.021),rx=pi/2)
    for q in((-.34,.10,.115,10,'dome'),(-.05,.12,.092,8,'ring'),(.20,.10,.108,12,'dome'),(-.18,-.12,.088,7,'dome'),(.03,-.13,.082,9,'ring'),(.40,.13,.075,8,'ring')):mold(*q)
    # a fish, bent, with scales of little bumps
    c=np.array((.31,-.13));t=np.linspace(0,1,12);sp=[(c[0]-.13+.26*a,c[1],.030) for a in t];u=M();L(u,'brass',[(0,-.145),(.020,-.135),(.042,-.10),(.052,-.04),(.046,.03),(.026,.09),(.014,.13),(0,.135)],(0,0,0),CU,n=20);v=M();v.merge(u,rz=-pi/2+.0);[m.add('brass',np.asarray(P)*(1,1,.55)+(c[0],c[1],.028),F,U,C,N) for P,F,U,C,N in v.p['brass']]
    for i in range(3,9):[S(m,'brass',.0085,(sp[i][0],sp[i][1]+o,.056-abs(o)*.5),(.92,.52,.33),6) for o in(-.018,0,.018)]
    for s in(-1,1):leaf_=T(m,'brass',[(sp[-1][0]-.01,sp[-1][1],.028),(sp[-1][0]+.035,sp[-1][1]+s*.035,.028)],.011,CU,6)
    S(m,'black',.005,(sp[2][0]+.0,sp[2][1]+.012,.054),IR,6);return m
def ecjam():   # a jam cupboard: painted doors with a heart cut in each, a row of jars on top
    m=M();W,D,H=.96,.40,1.34;C=W1;ob(m,W,.10,D-.03,0,0,-.01,(.92,.92,.92),'linen' if 0 else 'white');ob(m,W,H-.10,D-.03,0,.10,-.015,C,'white',.004);ob(m,W+.07,.035,D+.04,0,H,0,O_,'oak',.008);ob(m,W+.03,.03,D+.01,0,H-.03,0,(.94,.94,.94),'white')
    for s in(-1,1):
        x=s*.235;ob(m,.445,1.12,.022,x,.14,D/2-.012,(1.02,1.02,1.02),'white',.004)
        for a,b,p,q in((.445,.07,0,.14),(.445,.07,0,.66),(.445,.07,0,1.19),(.065,1.12,-.19,.14),(.065,1.12,.19,.14)):ob(m,a,b,.014,x+p,q,D/2+.004,C,'white',.003)
        for y in(.98,):
            h_=[(.052*16*sin(t)**3/16,.052*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))/16) for t in np.linspace(0,2*pi,25)[:-1]];u=M();V=np.array([(0,0,0)]+[(a,b,0) for a,b in h_[::-1]]);n=len(h_);F=np.array([(0,1+i,1+(i+1)%n) for i in range(n)]);F=F if np.cross(V[2]-V[1],V[1]*-1+V[0])[2]>0 else F[:,::-1];u.add('black',V,F,V[:,:2],(.05,.05,.05),np.tile((0,0,1.),(n+1,1)));m.merge(u,(x,y,D/2+.0135))
        S(m,'brass',.014,(s*.045,.74,D/2+.022),BR,12)
    g=rnd(9);J=((.55,.07,.10),(.80,.36,.08),(.30,.08,.22),(.82,.58,.14),(.45,.10,.10),(.62,.20,.10),(.86,.66,.22));LD=(('gingm',(.95,.72,.72)),('dflor',W1),('gingm',(.62,.74,.92)),('polka',(.92,.62,.62)))
    for i in range(7):x=-.40+.133*i;h=.10+.03*((i*3)%2);r=.040;L(m,'gloss',[(0,0),(r*.92,0),(r,.008),(r,h-.012),(r*.86,h),(0,h)],(x,H+.036,-.04+.05*(i%2)),J[i],n=16);mt,c=LD[i%4];L(m,mt,[(0,h+.013),(r*.88,h+.011),(r*1.02,h-.004),(r*1.22,h-.022)],(x,H+.036,-.04+.05*(i%2)),c,n=16);pbx(m,'paper',.045,.030,.002,(x,H+.036+h*.42,-.04+.05*(i%2)+r+.002),(.96,.94,.86))
    return m
def ecbun():   # wall: a string of cloth flags
    m=M();W=2.1;f=lambda x:-.16*(1-(2*x/W)**2);T(m,'cord',[(x,.14+f(x),.012) for x in np.linspace(-W/2,W/2,25)],.0045,(.95,.92,.84),5);n=11
    for i in range(n):
        x=-W/2+W*(i+.5)/n;a=.080;mt,C=PQ[(i*4)%9];y0,y1=.14+f(x-a),.14+f(x+a);P=np.array([(x-a,y0,.014),(x,(y0+y1)/2-.20,.022+.004*(i%2)),(x+a,y1,.014)]);nn=np.array((0,.03,1.));nn/=np.linalg.norm(nn);m.add(mt,P,np.array([(0,1,2)]),P[:,:2],C,np.tile(nn,(3,1)));m.add(mt,P,np.array([(0,2,1)]),P[:,:2],C,np.tile(-nn,(3,1)))
    [S(m,'brass',.009,(s*W/2,.14,.012),BR,8) for s in(-1,1)];return m
_n='English cottage'
add12(_n,'Heating and cooling',[('ec_ing','Great brick hearth with seats inside','inglenook fireplace fire bread oven chimney '+_k,ecing)])
RT=['#ffffff','#dfe9f2','#f8e3c4','#e4ecd8']
add12(_n,'Seating',[('ec_sof','Sofa covered in roses','couch chintz loose cover flowers skirt '+_k,ecset,RT),('ec_arm','Armchair covered in roses','chintz loose cover flowers skirt '+_k,ecarm,RT)])
add12(_n,'Beds',[('ec_bed','Brass bed with a spread of roses','queen double chintz flowers '+_k,ecbed,RT),('ec_be2','White iron bed with a patchwork quilt','single twin '+_k,ecbe2)])
add12(_n,'Storage',[('ec_jam','Jam cupboard with hearts in the doors','larder pantry preserves jars '+_k,ecjam,['#7f9a86','#efe6d0','#8fa9b8','#b5626a','#d9b45a']),('ec_wel','Boot rack with rubber boots','wellingtons shoes hall mud rain '+_k,ecwel)])
add12(_n,'Little things',[('ec_tru','Garden basket of cut flowers','trug roses lavender daisies '+_k,ectru)])
add12(_n,'Tables',[('ec_tea','Small table laid for tea','teapot cozy scones jam cups '+_k,ectea)])
add12(_n,'Lamps',[('ec_lam','Lamp on a blue and white jar','table lamp pleated shade '+_k,eclam)])
LAMP.update(ec_lam=(0,1.1))
add12(_n,'Little things',[('ec_air','Clothes airer on pulleys with herbs','ceiling drying rack laundry kitchen '+_k,ecair)],'c')
add12(_n,'Wall art',[('ec_mol','Copper jelly molds on a board','kitchen pans '+_k,ecmol),('ec_bun','String of cloth flags','bunting garland party '+_k,ecbun)],'w')
KIT2+=KIT12[K103:]
