"""For the A-frame cabin: things cut to a slanting wall, low pine seats with wool cushions, ski racks, a boot dryer, firewood stacked in a triangle. All our own drawing."""
from math import sin,cos,pi,hypot,atan2
K98=len(KIT12);_k='a-frame cabin ski mountain pine 1960s '
P_=(1.0,.93,.78);PD=(.80,.66,.48);IR=(.10,.10,.11);BR_=(.84,.62,.26);WH=(.95,.93,.88);OR=(.86,.40,.16);TE=(.18,.42,.44);MU=(.86,.66,.24)
_T0=T;_S0=S
def S(m,mat,r,c,C=(1,1,1),n=12):return _S0(m,mat,r,c,C,n=n)
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=P_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)   # foot at y
def bar(m,a,b,w,d,C=P_,mat='oak',r=.004):   # a squared stick from a to b in the plane of the front (x,y)
    a,b=np.array(a,float),np.array(b,float);v=b-a;l=hypot(v[0],v[1]);u=M();bx6(u,mat,w,l,d,0,0,0,C,r=r);m.merge(u,tuple(a),rz=-atan2(v[0],v[1]))
def bk(m,x,y,z,h,t,d,C):pbx(m,'card',t,h,d,(x,y+h/2,z),C)
SL=1.75;KN=.42
def _shelf(sg):   # sg +1: the slant is on the right
    m=M();W,H,D=1.64,2.16,.30;t=.030;top=W-(H-KN)/SL;xs=lambda y:W-max(0,(y-KN))/SL;X=lambda x:sg*(x-W/2)
    upr(m,'oak',np.array([(X(0),0),(X(W),0),(X(W),KN),(X(top),H),(X(0),H)][::sg]),-D/2+.004,.010,PD,r=.0)
    bx6(m,'oak',t,H,D,X(t/2),0,0,P_,r=.004);bx6(m,'oak',t,KN,D,X(W-t/2),0,0,P_,r=.004);bar(m,(X(W-t/2),KN-.01,0),(X(top-t/2),H,0),t,D);bx6(m,'oak',top,t,D,X(top/2),H-t,0,P_,r=.004);bx6(m,'oak',W-.04,.05,D-.03,X(W/2),0,-.005,PD)
    ys=[.05,.40,.76,1.10,1.44,1.78];g=rnd(7);cols=[TE,OR,MU,(.32,.36,.30),(.62,.24,.18),WH,(.30,.40,.52),(.50,.40,.30)]
    for i,y in enumerate(ys):
        e=xs(y+.02)-t;bx6(m,'oak',e-t,.026,D-.02,X((e+t)/2),y,-.005,P_,r=.003);y1=(ys+[H-t])[i+1];lim=xs(y1)-t-.02;x=t+.012
        if i in(1,3):bx6(m,'oak',.024,y1-y-.02,D-.03,X(.70 if i==1 else .52),y+.022,-.005,P_,r=.003)
        while x<lim-.06:
            if i==1 and .66<x<.76 or i==3 and .47<x<.56:x=.725 if i==1 else .545
            if g.rand()<.10:x+=.10;continue
            t_=g.uniform(.018,.044);h=min(g.uniform(.19,.28),y1-y-.05);bk(m,X(x+t_/2),y+.026,-.02,h,t_,g.uniform(.17,.22),cols[g.randint(8)]);x+=t_+.002
            if x>lim*.72 and i in(0,2,4):break
    [L(m,'ceramic',[(0,0),(.04,0),(.065,.05),(.06,.11),(.03,.15),(.032,.17),(.025,.17),(0,.16)],(X(xs(y+.24)-.14),y+.026,0),c,n=18) for y,c in((.76,OR),(1.44,TE))]
    return m
def aflow():   # a long low cabinet, its back slanting with the wall
    m=M();W,H,D=1.80,.78,.62;t=.03;k=(H-KN)/SL;zb=-D/2;Q=lambda e=0:np.array([(zb+e,0),(D/2,0),(D/2,H),(zb+k,H),(zb+e,KN)])
    for s in(-1,1):u=M();upr(u,'oak',np.array([(-a,b) for a,b in Q()]),0,t,P_,r=.0);m.merge(u,(s*(W/2-t/2)-(0),0,0),ry=pi/2)
    ob(m,W-.02,.05,D-.10,0,0,.03,PD);bx6(m,'oak',W+.03,.032,D-k+.03,0,H,k/2,P_,r=.005);bx6(m,'oak',W-.06,KN,.012,0,0,zb+.01,PD);bx6(m,'oak',W-.06,.60,.012,0,.10,D/2-.05,(.30,.24,.18))
    for i in range(3):   # sliding doors with finger holes
        w=(W-2*t)/3+.012;x=(i-1)*(W-2*t)/3;z=D/2-.012-.018*(i%2);bx6(m,'oak',w,H-.09,.014,x,.055,z,P_,r=.003);o=M();L(o,'oak',[(0,0),(.034,0),(.034,.003),(.0,.003)],(0,0,0),(.22,.16,.10),n=24);m.merge(o,(x+(.20 if i<2 else -.20),.46,z+.0075),rx=pi/2)
    return m
def aftri():   # an open triangle to hang on the wall, with two shelves
    m=M();W,H,D=.92,.80,.17;a,b,c=(-W/2,0),(W/2,0),(0,H);t=.026
    bx6(m,'oak',W+.02,t,D,0,0,0,P_);[bar(m,(s*W/2,.006,0),(s*.006,H,0),t,D) for s in(-1,1)]
    for y in(.26,.50):bx6(m,'oak',W*(1-y/H)-.02,.020,D-.01,0,y,0,P_)
    g=rnd(3);x=-.30
    for i in range(6):t_=g.uniform(.02,.04);bk(m,x,.027,0,g.uniform(.15,.20),t_,.12,[TE,OR,MU,WH,(.32,.36,.30)][i%5]);x+=t_+.003
    L(m,'ceramic',[(0,0),(.05,0),(.055,.07),(.048,.075),(.044,.02),(0,.02)],(.20,.026,0),WH,n=20);[S(m,'leafA' if 0 else 'leafm',.028,(.20+.035*cos(q),.12+.02*sin(q*3),.035*sin(q)),(.44,.60,.36),7) for q in np.linspace(0,5.4,7)];cy(m,'wax' if 0 else 'matte',.022,.09,(-.10,.28,0),WH);S(m,'steel',.045,(.12,.325,0),(.8,.8,.82),16) if 0 else L(m,'enamel',[(0,0),(.035,0),(.04,.075),(.036,.075),(.033,.006),(0,.006)],(.10,.28,0),OR,n=20);return m
def afsof():   # a long low seat of pine boards with loose wool cushions
    m=M();W,D=2.12,.86;[ob(m,W,.12,.035,0,.17,z) for z in(D/2-.02,-D/2+.02)];[ob(m,.035,.12,D-.07,s*(W/2-.018),.17,0) for s in(-1,1)];[ob(m,W-.10,.018,.09,0,.262,-D/2+.10+.11*i,PD) for i in range(7)]
    for s in(-1,1):   # A-shaped ends
        x=s*(W/2+.018);u=M()
        for q in(-1,1):bar(u,(q*(D/2-.03),0,0),(q*.13,.60,0),.075,.034,PD)
        bx6(u,'oak',.50,.045,.09,0,.59,0,P_,r=.012);bx6(u,'oak',.62,.05,.030,0,.22,0,PD);m.merge(u,(x,0,0),ry=pi/2)
    [bar(m,(x,.28,-D/2+.02),(x,.80,-D/2+.02),.05,.03) for x in(-W/2+.08,0,W/2-.08)];u=M();[bx6(u,'oak',W-.04,.055,.022,0,y,0,P_) for y in(.10,.26,.42)];m.merge(u,(0,.32,-D/2+.045),rx=-.20)
    for i in(-1,0,1):
        x=i*(W-.05)/3;BW(m,'wool',(W-.08)/3,.15,D-.08,(x,.36,.02),(1,1,1),r=.045,seg=.10,puff=.02,wr=.004);o=M();BW(o,'wool',(W-.08)/3-.01,.44,.15,(0,0,0),(1,1,1),r=.05,seg=.10,puff=.03,wr=.004);m.merge(o,(x,.625,-D/2+.16),rx=-.22)
    for x,c,mt in((-.72,(1,1,1),'plaid'),(.74,MU,'wool')):o=M();BW(o,mt,.42,.40,.12,(0,0,0),c,r=.05,seg=.09,puff=.05,wr=.004);m.merge(o,(x,.60,-.10),rx=-.30,rz=.06 if x<0 else -.08)
    return m
def _sling(m,mat,P,w,C=(1,1,1)):   # cloth hung between two bars, following the line P=(y,z)
    P=np.array(P,float);n=len(P);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];nm=np.c_[d[:,1],-d[:,0]];nx=7;xs=np.linspace(-w/2,w/2,nx);v=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for s in(1,-1):
        V=[];N=[];Q=[];F=[]
        for i in range(n):
            for j,x in enumerate(xs):V.append((x,P[i,0]+s*nm[i,0]*.003-.012*(1-(2*x/w)**2)*sin(pi*i/(n-1)),P[i,1]+s*nm[i,1]*.003));N.append((0,s*nm[i,0],s*nm[i,1]));Q.append((x,v[i]))
        for i in range(n-1):
            for j in range(nx-1):a=i*nx+j;F+=[(a,a+1,a+nx+1),(a,a+nx+1,a+nx)]
        V=np.array(V);F=np.array(F);N=np.array(N);k=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])@N[0];m.add(mat,V,F if k>0 else F[:,::-1],np.array(Q),C,N)
def afsng():   # a sling chair: canvas between two bars, on a frame of two leaning A's
    m=M();w=.62
    for s in(-1,1):
        x=s*(w/2+.035);u=M();bar(u,(-.40,0,0),(.12,.60,0),.05,.028);bar(u,(.36,0,0),(-.06,.60,0),.05,.028);bar(u,(-.12,.30,0),(.40,.97,0),.05,.028) if 0 else bar(u,(.02,.20,0),(.42,.96,0),.05,.028,PD);bx6(u,'oak',.62,.028,.062,-.10,.585,0,P_,r=.012);bar(u,(-.27,.15,0),(.27,.13,0),.035,.024,PD);m.merge(u,(x,0,0),ry=pi/2)
    # after turning: x of the profile runs to -z
    [T(m,'oak',[(-w/2-.05,y,z),(w/2+.05,y,z)],.016,PD,10) for y,z in((.44,.345),(.93,-.405),(.14,.0))]
    t=np.linspace(0,1,17);A,B,C_,D_=np.array((.945,-.400)),np.array((.42,-.235)),np.array((.10,.02)),np.array((.455,.355));P=[(1-q)**3*A+3*(1-q)**2*q*B+3*(1-q)*q*q*C_+q**3*D_ for q in t];_sling(m,'canvas',P,w-.05)
    o=M();BW(o,'canvas',.46,.13,.11,(0,0,0),(1,1,1),r=.045,seg=.08,puff=.03,wr=.003);m.merge(o,(0,.875,-.325),rx=.32);return m
def _ski(m,x,y,z,l,C,lean=0.):   # one wooden ski, standing on its tail, tip curling forward
    u=M();n=18;ys=np.linspace(0,l,n);zz=np.where(ys>l-.24,((ys-l+.24)/.24)**2*.10,0.);w=.040+.012*np.abs(ys/l-.5)*2;w=np.where(ys>l-.12,w*np.sqrt(np.clip((l-ys)/.12,.02,1)),w)
    for s in(1,-1):V=np.concatenate([np.c_[e*w,ys,zz+s*.006] for e in(-1,1)]);i=np.arange(n-1);F=np.r_[np.c_[i,n+i,n+i+1],np.c_[i,n+i+1,i+1]];F=F if s>0 else F[:,::-1];u.add('gloss' if s>0 else 'oak',V,F,V[:,:2],C if s>0 else P_,np.tile((0,0,float(s)),(2*n,1)))
    for e in(-1,1):V=np.concatenate([np.c_[e*w,ys,zz+s*.006] for s in(-1,1)]);i=np.arange(n-1);F=np.r_[np.c_[i,n+i,n+i+1],np.c_[i,n+i+1,i+1]];F=F if e<0 else F[:,::-1];u.add('oak',V,F,V[:,1:],P_,np.tile((float(e),0,0),(2*n,1)))
    bx6(u,'black',.062,.13,.016,0,l*.44,.012,IR);bx6(u,'steel',.066,.05,.030,0,l*.44+.12,.014,(.75,.75,.78));T(u,'black',[(-.034,l*.44+.03,.018),(0,l*.44+.03,.045),(.034,l*.44+.03,.018)],.006,(.45,.24,.12));m.merge(u,(x,y,z),rx=lean)
def _pole(m,x,y,z,l,C):T(m,'steel',[(x,y,z),(x,y+l,z)],.007,(.82,.82,.84),8);T(m,'leather',[(x,y+l-.14,z),(x,y+l+.01,z)],.014,C,8);[T(m,'black',[(x+.05*cos(a),y+.07,z+.05*sin(a)) for a in np.linspace(0,2*pi,17)],.004,IR,5)];[T(m,'black',[(x,y+.075,z),(x+.05*cos(a),y+.07,z+.05*sin(a))],.0025,IR,4) for a in(0,pi/2,pi,3*pi/2)];T(m,'leather',[(x,y+l,z),(x+.03,y+l-.06,z+.02),(x+.02,y+l-.12,z+.02),(x,y+l-.02,z)],.003,C,4)
def afskr():   # a standing rack: three pairs of wooden skis with their poles
    m=M();W=1.24
    for s in(-1,1):u=M();bar(u,(-.21,0,0),(0,1.34,0),.06,.03);bar(u,(.21,0,0),(0,1.34,0),.06,.03);bx6(u,'oak',.36,.05,.03,0,.18,0,PD);m.merge(u,(s*W/2,0,0),ry=pi/2)
    ob(m,W+.06,.08,.03,0,1.20,.045);ob(m,W+.06,.08,.03,0,.18,.165);ob(m,W+.02,.025,.16,0,.155,.085,PD);ob(m,W-.03,.05,.03,0,.18,-.13,PD)
    for i,(c,l) in enumerate((((.72,.20,.14),1.86),(TE,1.72),(MU,1.92))):
        x=-.40+.40*i;[_ski(m,x+q*.052,.185,.092,l,c,.02) for q in(-1,1)];[_pole(m,x+.145+.05*q,.185,.095,1.16,(.30,.18,.10)) for q in(0,1)];[T(m,'oak',[(x+e,1.24,.05),(x+e,1.25,.17)],.011,PD,8) for e in(-.115,.11)]
    return m
def _boot(m,x,y,z,C,ry=0.,rx=0.):   # a lace-up leather ski boot
    u=M();P=[(-.115,0),(.150,0),(.155,.012),(-.12,.012)];bx6(u,'black',.085,.022,.285,0,0,.02,IR,r=.008);BW(u,'leather',.088,.085,.27,(0,.062,.02),C,r=.036,seg=.05,puff=.008,wr=0);BW(u,'leather',.092,.185,.125,(0,.160,-.048),C,r=.034,seg=.05,puff=.006,wr=0);[T(u,'cotton',[(-.026,.115+.027*i,.030-.0085*i),(.026,.115+.027*i,.030-.0085*i)],.004,(.80,.22,.14),5) for i in range(5)];T(u,'velvet',[(.044*cos(a),.250,-.048+.060*sin(a)) for a in np.linspace(0,2*pi,17)],.012,WH,7);m.merge(u,(x,y,z),ry=ry,rx=rx)
def afdry():   # a dryer for boots and mittens: upright pegs over a warm grille
    m=M();W,D=.96,.36;bx6(m,'oak',W,.16,D,0,.03,0,P_,r=.006);bx6(m,'oak',W-.06,.03,D-.06,0,0,0,PD);[bx6(m,'black',W-.12,.006,.012,0,.191,-.13+.029*i,IR) for i in range(10)];bx6(m,'black',W-.10,.004,D-.05,0,.188,0,(.05,.05,.05));[bx6(m,'black',.10,.010,.004,x,.08+.022*i,D/2,IR) for i in range(3) for x in(-.30,0,.30)]
    for i,c in enumerate(((.42,.24,.12),(.42,.24,.12),(.16,.15,.15),(.16,.15,.15))):
        x=-.36+.24*i;T(m,'oak',[(x,.18,.03),(x,.50,.06)],.013,PD,10);_boot(m,x,.46,.075,c,rx=.35) if 0 else _boot(m,x,.42,.10,c,rx=-.62)
    [T(m,'oak',[(s*(W/2-.04),.18,-.13),(s*(W/2-.04),.98,-.13)],.016,P_,10) for s in(-1,1)];[T(m,'oak',[(-W/2+.03,y,-.13),(W/2-.03,y,-.13)],.013,P_,10) for y in(.97,.80)]
    for x,c in((-.28,(.72,.20,.14)),(-.16,(.72,.20,.14)),(.10,TE),(.22,TE)):u=M();BW(u,'wool',.085,.17,.030,(0,-.10,0),c,r=.014,seg=.05,puff=.012,wr=.003);BW(u,'wool',.032,.075,.026,(.050,-.085,0),c,r=.012,seg=.05,puff=.006,wr=.0);bx6(u,'wool',.070,.04,.032,0,-.05,0,WH,r=.012);bx6(u,'oak',.012,.05,.022,0,-.030,0,PD);m.merge(u,(x,.985,-.112))
    return m
def afwod():   # firewood stacked in a steel triangle
    m=M();W,H,D=1.10,1.06,.34;s3=[(-W/2,.03),(W/2,.03),(0,.03+H)]
    for z in(-D/2,D/2):T(m,'black',[(*s3[0],z),(*s3[1],z),(*s3[2],z),(*s3[0],z),(*s3[1],z)],.014,IR,8)
    for x,y in s3:T(m,'black',[(x,y,-D/2),(x,y,D/2)],.014,IR,8)
    [S(m,'black',.024,(x*.98,.024,z),IR,10) for x in(-W/2,W/2) for z in(-D/2,D/2)];g=rnd(8);r=.062;y=.03+.02+r;row=0
    while y<H-.10:
        w=W*(1-(y+r*.6)/H)-.10;n=max(1,int(w/(2*r)+.6));
        for i in range(n):
            x=(i-(n-1)/2)*2*r;q=r*g.uniform(.90,.99);a=g.uniform(0,6);l=D+g.uniform(.02,.08);z0=g.uniform(-.02,.02);u=M();k=9 if g.rand()<.5 else 5;split=k==5
            P=np.array([(q*cos(a+t),q*sin(a+t)) for t in np.linspace(0,2*pi,k,endpoint=False)]);C=(.52,.40,.30);
            for j in range(k):
                p,e=P[j],P[(j+1)%k];nn=np.r_[(p+e)/2,0];nn/=np.linalg.norm(nn);V=np.array([(*p,-l/2),(*e,-l/2),(*e,l/2),(*p,l/2)]);bark=not split or j in(0,1);u.add('bark' if bark else 'oak',V,np.array([[0,1,2],[0,2,3]]),np.c_[V[:,2],V[:,0]+V[:,1]],(1,1,1) if bark else P_,np.tile(nn,(4,1)))
            for s in(-1,1):V=np.c_[np.r_[[(0,0)],P],np.full(k+1,s*l/2)];F=np.array([[0,1+j,1+(j+1)%k] for j in range(k)]);u.add('oak',V,F if s>0 else F[:,::-1],V[:,:2],(1.,.90,.72),np.tile((0,0,float(s)),(k+1,1)))
            m.merge(u,(x,y,z0))
        y+=r*1.74;row+=1
    return m
def afcoc():   # a tray with an enamel pot of cocoa and three mugs with marshmallows
    m=M();bx6(m,'oak',.44,.016,.30,0,0,0,P_,r=.006);[bx6(m,'oak',.44,.030,.012,0,.010,s*.146,PD) for s in(-1,1)];[bx6(m,'oak',.012,.045,.30,s*.216,.010,0,PD) for s in(-1,1)]
    L(m,'enamel',[(0,0),(.062,0),(.068,.02),(.060,.11),(.046,.145),(.048,.155),(.040,.155),(0,.150)],(-.10,.017,-.03),OR,n=28);L(m,'enamel',[(.048,0),(.030,.018),(.006,.026),(.012,.036),(.010,.046),(0,.050)],(-.10,.172,-.03),OR,n=24);T(m,'enamel',[(-.155,.055,-.03),(-.195,.10,-.03),(-.215,.155,-.03)],.011,OR,10);T(m,'black',[(-.050,.145,-.03),(-.010,.145,-.03),(-.002,.10,-.03),(-.038,.055,-.03)],.008,IR,8)
    for x,z,c in((.06,-.07,TE),(.145,.02,MU),(.03,.075,(.72,.20,.14))):
        L(m,'enamel',[(0,0),(.034,0),(.038,.008),(.038,.074),(.035,.074),(.034,.012),(0,.012)],(x,.017,z),c,n=24);cy(m,'gloss',.034,.004,(x,.075,z),(.30,.17,.10),n=24);T(m,'enamel',[(x+.037,.075,z),(x+.062,.070,z),(x+.060,.038,z),(x+.037,.032,z)],.0055,c,7);[cy(m,'matte',.0085,.012,(x+.017*cos(a),.078,z+.017*sin(a)),(1,.98,.95),n=10) for a in(.4,2.4,4.4)]
    return m
def aflmp():   # a floor lamp: a tall A of pine with a paper shade held inside
    m=M();H=1.62;w=.44
    for s in(-1,1):bar(m,(s*w/2,0,0),(s*.012,H,0),.034,.034)
    bar(m,(0,H-.02,-.01),(0,H-.02+.001,-.01),.05,.05) if 0 else None;T(m,'oak',[(0,H-.05,-.012),(0,.0,-.34)],.015,PD,10);[bx6(m,'oak',x,.022,.022,0,y,0,PD) for x,y in((.345,.34),(.13,1.18))]
    a,b=.60,1.16;q=lambda y:w/2*(1-y/H)-.024
    for s in(-1,1):   # the shade: paper on four sides of a slim pyramid
        V=np.array([(-q(a),a,s*q(a)*.9),(q(a),a,s*q(a)*.9),(q(b),b,s*q(b)*.9),(-q(b),b,s*q(b)*.9)]);F=np.array([[0,1,2],[0,2,3]]);m.add('shade',V,F if s>0 else F[:,::-1],V[:,:2],(1,.95,.84),np.tile((0,.2*1,s*.98),(4,1)));V=np.array([(s*q(a),a,q(a)*.9),(s*q(a),a,-q(a)*.9),(s*q(b),b,-q(b)*.9),(s*q(b),b,q(b)*.9)]);m.add('shade',V,F if s>0 else F[:,::-1],V[:,[2,1]],(1,.95,.84),np.tile((s*.98,.2,0),(4,1)))
        [T(m,'oak',[(s*q(a),a,e*q(a)*.9),(s*q(b),b,e*q(b)*.9)],.006,PD,6) for e in(-1,1)]
    for y in(a,b):[T(m,'oak',[(-q(y),y,e*q(y)*.9),(q(y),y,e*q(y)*.9)],.006,PD,6) for e in(-1,1)];[T(m,'oak',[(e*q(y),y,-q(y)*.9),(e*q(y),y,q(y)*.9)],.006,PD,6) for e in(-1,1)]
    S(m,'glow',.035,(0,.84,0),(1,.86,.62),12);return m
def afpnd():return afpnd_()
def afpnd_(cord=.61):   # a hanging lamp: a cone of thin pine slats
    m=M();n=22;h=.30
    for i in range(n):
        a=2*pi*i/n;u=M();V=[(.030*.5,h),(-.030*.5,h),(-.062*.5,0),(.062*.5,0)];upr(u,'oak',np.array([(x,y) for x,y in V][::-1]),0,.006,P_ if i%2 else PD,r=.0);o=M();o.merge(u,(0,0,0),rx=-atan2(.17,h));m.merge(o,(.245*sin(a),0,.245*cos(a)),ry=a)
    for r,y in((.245,.01),(.165,.15),(.078,.295)):T(m,'brass',[(r*sin(a),y,r*cos(a)) for a in np.linspace(0,2*pi,33)],.004,BR_,6)
    S(m,'glow',.050,(0,.12,0),(1,.86,.62),14);cy(m,'brass',.020,.07,(0,.17,0),BR_,n=14);cy(m,'oak',.080,.018,(0,.295,0),PD,n=24);T(m,'black',[(0,.31,0),(0,.31+cord,0)],.004,IR,6);L(m,'brass',[(0,0),(.012,0),(.055,.022),(.055,.028),(0,.028)],(0,.29+cord,0),BR_,n=20);return m
def afpn3():   # three of the cones, on long cords from the peak of a high roof
    m=M()
    for x,z,l,k in((-.30,.12,2.35,.95),(.26,.20,2.85,1.0),(.06,-.28,3.35,.90)):
        u=afpnd_(l);m.merge(u,(x,3.42-l-.31,z))
    cy(m,'oak',.26,.03,(0,3.40,0),PD,n=30);return m
def afbed():   # a low pine bed, the headboard a peak of slanting boards, a plaid blanket
    m=M();W,Lb=1.62,2.08;zb=-Lb/2+.03;ob(m,W+.06,.16,.035,0,.13,Lb/2-.02);[ob(m,.035,.16,Lb-.02,s*(W/2+.012),.13,0) for s in(-1,1)];[ob(m,.09,.13,.09,s*(W/2-.10),0,z,PD) for s in(-1,1) for z in(-Lb/2+.20,Lb/2-.14)]
    ob(m,W+.06,.50,.03,0,.05,zb,PD);n=7;k=.55
    for s in(-1,1):   # boards that climb to the middle, side by side
        for i in range(n):
            y0=.42+i*.092;a=(s*(W/2+.02),y0);b=(s*.004,y0+k*(W/2+.016));q=[a,(a[0],a[1]+.088),(b[0],b[1]+.088),b];upr(m,'oak',np.array(q if s<0 else q[::-1])[::-1],zb+.002*(i%2),.024,P_ if i%2 else (.94,.84,.66),r=.0)
        ob(m,.06,1.10,.05,s*(W/2+.02),0,zb+.004,PD)
    ob(m,.06,1.58,.04,0,0,zb+.010,PD);[bar(m,(s*(W/2+.05),1.06,zb+.012),(0,1.06+k*(W/2+.05),zb+.012),.05,.05,PD) for s in(-1,1)]
    q_=lambda mt,w_,h_,d_,c_,C:BW(m,mt,w_,h_,d_,c_,C,r=min(.045,h_*.42),seg=.16,puff=.012,wr=.004);q_('linen',W-.04,.20,Lb-.10,(0,.38,.02),WH);q_('plaid',W+.04,.085,1.34,(0,.485,.33),(1,1,1));q_('linen',W-.01,.03,.28,(0,.525,-.33),WH)
    for s in(-1,1):o=M();BW(o,'cotton',.68,.16,.44,(0,0,0),WH,r=.06,seg=.09,puff=.05,wr=.004);m.merge(o,(s*.38,.61,-.70),rx=-.42)
    return m
def aftab():   # a pine table on two A's
    m=M();W,D,H=1.86,.88,.75
    for i in range(5):ob(m,W,.042,D/5-.004,0,H-.042,-D/2+D/5*(i+.5),P_ if i%2 else (.95,.86,.70),r=.004)
    for s in(-1,1):u=M();[bar(u,(q*.36,0,0),(q*.10,H-.045,0),.085,.045,PD) for q in(-1,1)];bx6(u,'oak',.72,.05,.05,0,H-.093,0,PD);bx6(u,'oak',.52,.05,.036,0,.24,0,PD);m.merge(u,(s*.66,0,0),ry=pi/2)
    ob(m,1.46,.075,.035,0,.225,0,PD);[bx6(m,'oak',.03,.13,.05,s*.725,.20,0,P_) for s in(-1,1)];return m
def afbnc():   # its bench
    m=M();W,D,H=1.62,.32,.45;[ob(m,W,.036,D/2-.003,0,H-.036,s*D/4) for s in(-1,1)]
    for s in(-1,1):u=M();[bar(u,(q*.15,0,0),(q*.05,H-.038,0),.06,.036,PD) for q in(-1,1)];bx6(u,'oak',.26,.04,.04,0,H-.078,0,PD);m.merge(u,(s*.58,0,0),ry=pi/2)
    ob(m,1.20,.055,.03,0,.17,0,PD);return m
def afmap():   # a painted picture of a mountain with its ski runs, framed
    m=M();W,H=1.10,.74;[bx6(m,'oak',W,.05,.03,0,y,0,PD) for y in(0,H-.05)];[bx6(m,'oak',.05,H,.03,s*(W/2-.025),0,0,PD) for s in(-1,1)];w,h=W/2-.05,H-.10;y0=.05
    def q(P,k,C):p=np.array(P,float);n=len(p);A=.5*(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]).sum();p=p if A>0 else p[::-1];m.add('paper',np.c_[p,np.full(n,-.006+.0011*k)],np.array([[0,i,i+1] for i in range(1,n-1)]),p,C,np.tile((0,0,1.),(n,1)))
    q([(-w,y0),(w,y0),(w,y0+h),(-w,y0+h)],0,(.62,.79,.86));q([(.36+.04*cos(t),y0+h*.86+.04*sin(t)) for t in np.linspace(0,2*pi,24,endpoint=False)],.4,(1.,.86,.44))
    for x,b,t,c in((-.36,.30,.66,(.80,.87,.91)),(.33,.34,.60,(.80,.87,.91)),(.0,.52,.90,(.97,.98,.99))):p=(x,y0+h*t);q([(max(x-b,-w),y0),(min(x+b,w),y0),p],1 if b<.5 else 2,c);q([(x,y0),(min(x+b,w),y0),p],1.4 if b<.5 else 2.4,tuple(k*.92 for k in c))
    f=lambda u,v:(u*(1-v)*.50,y0+h*.90*v)   # u from -1 to 1 across the mountain, v up it
    for k,(P,C) in enumerate((([(-.05,.92),(-.35,.74),(-.05,.58),(-.42,.40),(-.30,.10)],(.80,.24,.16)),([(.04,.93),(.32,.76),(.10,.60),(.45,.40),(.40,.08)],(.14,.36,.56)),([(.0,.92),(.12,.70),(-.10,.46),(.12,.26),(.04,.06)],(.22,.52,.32)))):
        t=np.linspace(0,len(P)-1,40);x=np.interp(t,range(len(P)),[p[0] for p in P]);x=np.convolve(np.pad(x,4,'edge'),np.ones(9)/9,'valid');y=np.interp(t,range(len(P)),[p[1] for p in P]);z=np.array([f(a,b) for a,b in zip(x,y)])
        for a,b in zip(z,z[1:]):d=b-a;e=np.array((-d[1],d[0]))/(hypot(*d)+1e-9)*.0065;q([a-e,b-e,b+e,a+e],3+.2*k,C)
    a,b=np.array((.30,y0+.035)),np.array((.045,y0+h*.80));q([a-(.0015,0),a+(.0015,0),b+(.0015,0),b-(.0015,0)],4,(.2,.2,.22))   # the lift
    for i in range(6):c=a+(b-a)*(i+.5)/6;q([c+(-.007,-.022),c+(.007,-.022),c+(.007,-.010),c+(-.007,-.010)],4.2,OR)
    g=rnd(5)
    for i in range(54):
        u,v=g.uniform(-.98,.98),g.uniform(.0,.50);x,y=f(u,v);s=.030*(1-.5*v)*g.uniform(.8,1.2);[q([(x-s*(.55-.13*j),y+s*(.2+.55*j)),(x+s*(.55-.13*j),y+s*(.2+.55*j)),(x,y+s*(1.15+.55*j))],5+.15*j,((.16,.34,.28),(.22,.42,.32))[i%2]) for j in range(2)]
    q([(-.075,y0+.02),(.075,y0+.02),(0,y0+.125)],6,(.45,.26,.15));q([(-.045,y0+.02),(.045,y0+.02),(0,y0+.083)],6.3,(1.,.84,.48));q([(-.003,y0+.02),(.003,y0+.02),(.003,y0+.083),(-.003,y0+.083)],6.5,(.45,.26,.15));return m
_WO=['#c8643c','#3f6f6d','#d9a441','#6f7f5a','#7a3b32','#d8cfbd','#ffffff'];_CA=['#d9a441','#3f6f6d','#c8643c','#e7dfcd','#5a6b4a','#2f3a48']
add12('A-frame cabin','Seating',[('af_sof','Low pine sofa with wool cushions','couch three seat living '+_k,afsof,_WO),('af_sng','Canvas sling chair','lounge chair armchair '+_k,afsng,_CA),('af_bnc','Pine bench on two A shapes','dining bench '+_k,afbnc)])
add12('A-frame cabin','Tables',[('af_tab','Pine table on two A shapes','dining table trestle '+_k,aftab)])
add12('A-frame cabin','Storage',[('af_shr','Bookcase cut to a slope on the right','shelf books slanted wall attic '+_k,lambda:_shelf(1)),('af_shl','Bookcase cut to a slope on the left','shelf books slanted wall attic '+_k,lambda:_shelf(-1)),('af_low','Low cabinet for under a slanting wall','sideboard eaves attic sliding doors '+_k,aflow),('af_skr','Rack with three pairs of wooden skis','ski stand poles hall '+_k,afskr),('af_dry','Boot and mitten dryer','ski boots drying rack hall '+_k,afdry),('af_wod','Triangle of firewood','log holder wood stack fireplace '+_k,afwod)])
add12('A-frame cabin','Storage',[('af_tri','Triangle wall shelf','shelf books hanging '+_k,aftri)],'w')
add12('A-frame cabin','Beds',[('af_bed','Low pine bed with a peaked headboard','double queen bed plaid '+_k,afbed)])
add12('A-frame cabin','Lamps',[('af_lmp','Pine A lamp with a paper shade','floor lamp light '+_k,aflmp)])
add12('A-frame cabin','Lamps',[('af_pnd','Hanging cone of pine slats','pendant ceiling light '+_k,afpnd),('af_pn3','Three pine cones on long cords','pendant chandelier ceiling light high '+_k,afpn3)],'c')
add12('A-frame cabin','Wall art',[('af_map','Painted map of the ski runs','picture framed mountain '+_k,afmap)],'w')
add12('A-frame cabin','Little things',[('af_coc','Tray of hot cocoa','mugs marshmallows pot '+_k,afcoc)])
LAMP.update(af_lmp=(2,1.4),af_pnd=(2,1.9),af_pn3=(2,2.6))
KIT2+=KIT12[K98:]
