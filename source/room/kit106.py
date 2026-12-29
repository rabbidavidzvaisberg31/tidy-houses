"""For the turf farmhouse: beds built into the wall with carved boards, a painted settle and cupboard, an upright loom with hanging stones, pullovers with patterned yokes, lidded wooden bowls, a tub of skyr, fish drying on a rack, turf-cutting tools, a forge with its bellows, an anvil, a hot-spring pool and a rhubarb patch. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,sqrt
K106=len(KIT12);_k='turf farm iceland north farmhouse country '
W1=(1,1,1);O_=(1.0,.90,.72);OD=(.60,.43,.28);IR=(.12,.12,.13);BR=(.90,.70,.36);WH=(.95,.94,.90);PN=(1.02,.90,.70);ST=(.50,.49,.47);LG=(.80,.78,.74);DG=(.24,.23,.23);CO=(.95,.92,.85);RD=(.56,.12,.12);BL=(.16,.27,.46)
_T0=T;_S0=S
def S(m,mat,r,c,C=W1,n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=W1,n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=O_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)
def ring_(r,y,n=24,a0=0,a1=2*pi,x=0,z=0):return [(x+r*cos(a),y,z+r*sin(a)) for a in np.linspace(a0,a1,n+1)]
def saw(m,mat,Q,z,t,C=W1,c=(0,0,0)):upr(m,mat,np.array(Q,float),z,t,C,.003,c=c)
def vine(m,mat,x0,x1,y,z,h,C,r=.006,k=None):   # a wave with a curl in every bend, carved work
    n=k or max(2,round((x1-x0)/.20));W=(x1-x0)/n;T(m,mat,[(x0+(x1-x0)*t,y+h*.30*sin(t*n*pi),z) for t in np.linspace(0,1,n*8+1)],r,C,5)
    for i in range(n):
        s=1 if i%2==0 else -1;cx=x0+W*(i+.5);T(m,mat,[(cx+s*0+.36*h*(1-t*.80)*cos(a),y-s*.10*h+s*.36*h*(1-t*.80)*sin(a),z) for t in np.linspace(0,1,15) for a in (pi*.1+t*4.6,)],r*.85,C,5);S(m,mat,r*1.9,(cx,y-s*.10*h,z),C,8,.9)
def tfbed(W=1.42,HB=1.30):   # a bed closed in by boards on three sides, a carved board in front, a striped wool blanket
    m=M();L_=2.0;C=W1;w=W+.10
    ob(m,w,HB,.04,0,0,-L_/2-.03,C,'white');ob(m,w,.055,.075,0,HB,-L_/2-.02,C,'white',.010);n=round(w/.16)
    for i in range(1,n):pbx(m,'white',.008,HB-.20,.004,(-w/2+w*i/n,HB/2+.05,-L_/2-.008),(.62,.62,.62))
    for s in(-1,1):
        x=s*(w/2-.022);ob(m,.044,.62,L_+.02,x,0,0,C,'white');ob(m,.06,.035,L_+.04,x,.62,0,C,'white',.010)
        if HB<1:continue
        saw_=M();saw(saw_,'white',[(0,0),(.62,0),(.55,.10),(.40,.18),(.20,.30),(.10,.52),(0,.66)],0,.040,C);m.merge(saw_,(x-.020 if s>0 else x-.020,.64,-L_/2),ry=-pi/2) if 0 else m.merge(saw_,(x,.64,-L_/2),ry=-pi/2)
    z=L_/2+.005;ob(m,w,.50,.036,0,.06,z,C,'white');ob(m,w+.02,.05,.055,0,.55,z,C,'white',.010);ob(m,w,.05,.050,0,.05,z,C,'white');vine(m,'oak',-w/2+.10,w/2-.10,.335,z+.022,.26,PN,.010)
    BW(m,'linen',W-.06,.24,L_-.04,(0,.44,0),(.92,.90,.86),r=.05,seg=.2)
    BW(m,'wool',W-.02,.30,L_-.46,(0,.455,.20),(.40,.38,.35),r=.05,puff=0,seg=.3)
    for z0,z1,c in((-.40,-.36,RD),(-.33,-.29,BL),(-.26,-.22,RD),(.78,.82,RD),(.85,.89,BL),(.92,.955,RD),(.22,.27,CO),(.30,.35,CO),(-.19,-.17,CO),(.71,.73,CO)):BW(m,'wool',W-.014,.304,z1-z0,(0,.457,(z0+z1)/2),c,r=.004,seg=.4)
    BW(m,'linen',W-.03,.060,.17,(0,.585,-.40),(.97,.96,.92),r=.025,puff=.008,seg=.1)
    for s in((-1,1) if W>1.2 else (0,)):BW(m,'linen',.58,.17,.44,(s*W*.245,.655,-.70),(.97,.96,.93),r=.07,puff=.05,seg=.10)
    return m
def tfset():   # a painted settle with a paneled back and a striped cushion
    m=M();W,D=1.70,.62;C=W1
    for s in(-1,1):
        x=s*(W/2-.035);ob(m,.06,.62,.06,x,0,D/2-.04,C,'white');ob(m,.07,.035,D-.02,x,.62,-.01,C,'white',.012);[ob(m,.028,.30,.07,x,.33,z,C,'white') for z in(-.13,.05)]
        u=M();X(u,'white',.06,1.10,.05,(0,.55,0),C);m.merge(u,(x,0,-D/2+.09),rx=-.12)
    ob(m,W-.02,.24,.028,0,.14,D/2-.05,C,'white');ob(m,W-.10,.03,D-.08,0,.36,0,C,'white');vine(m,'oak',-W/2+.16,W/2-.16,.255,D/2-.030,.13,PN,.007);ob(m,W-.02,.20,.028,0,.14,-D/2+.08,C,'white')
    b=M()
    for a,e,p,q in((W-.12,.07,0,.03),(W-.12,.09,0,.60),(W-.12,.05,0,.30)):X(b,'white',a,e,.032,(p,q,0),C)
    for i in range(5):X(b,'white',.06,.52,.030,(-W/2+.09+(W-.18)*i/4,.31,0),C)
    pbx(b,'white',W-.14,.56,.012,(0,.31,-.004),(.84,.86,.86));saw(b,'white',[(-W/2+.05,0),(W/2-.05,0),(W/2-.05,.02),(W/2-.30,.05),(.30,.09),(0,.14),(-.30,.09),(-W/2+.30,.05),(-W/2+.05,.02)],0,.032,C,(0,.64,-.016));m.merge(b,(0,.44,-D/2+.135),rx=-.12)
    BW(m,'wool',W-.12,.09,D-.14,(0,.435,.02),(.46,.44,.41),r=.035,puff=.015,seg=.1)
    for i in range(5):BW(m,'wool',.05,.091,D-.138,(-.62+.31*i,.436,.02),(RD,BL)[i%2],r=.034,puff=.015,seg=.1)
    for s,c in((-1,(.30,.38,.42)),(1,(.55,.30,.24))):
        u=M();BW(u,'wool',.42,.11,.42,(0,0,0),c,r=.045,puff=.05,seg=.08);m.merge(u,(s*.56,.70,-.10),rx=pi/2-.40)
    return m
def tfcup():   # a cupboard in two colors: doors below, a counter, plates and bowls behind open shelves above
    m=M();W,D,H=1.06,.46,1.98;C=W1;E=(.55,.60,.62);ob(m,W-.04,.08,D-.05,0,0,-.01,(.45,.47,.48),'white');ob(m,W,.76,D-.02,0,.08,-.01,C,'white');ob(m,W+.05,.034,D+.03,0,.84,0,O_,r=.010);zf=D/2-.02
    for s in(-1,1):
        x=s*.258
        for a,b,p,q in((.49,.07,0,.12),(.49,.07,0,.74),(.07,.69,-.21,.12),(.07,.69,.21,.12)):ob(m,a,b,.022,x+p,q,zf,C,'white',.004)
        pbx(m,'white',.36,.56,.006,(x,.465,zf+.004),E);vine(m,'white',x-.13,x+.13,.465,zf+.008,.15,W1,.006,2);S(m,'brass',.012,(s*.040,.47,zf+.034),BR,10)
        ob(m,.030,1.02,.28,s*(W/2-.015),.874,-.08,C,'white')
    ob(m,W-.04,1.02,.016,0,.874,-D/2+.02,E,'white')
    for y in(1.20,1.52):ob(m,W-.05,.022,.25,0,y,-.085,C,'white');ob(m,W-.05,.012,.012,0,y+.05,.035,C,'white')
    ob(m,W+.03,.05,.33,0,1.89,-.07,C,'white',.010);saw(m,'white',[(-W/2,0),(W/2,0),(W/2,.02),(.30,.045),(.12,.10),(0,.12),(-.12,.10),(-.30,.045),(-W/2,.02)],0,.026,C,(0,1.94,.055))
    for j,y in enumerate((1.222,1.542)):
        for i in range(4):
            u=M();L(u,'ceramic',[(0,0),(.055,0),(.095,.012),(.108,.018),(.095,.016),(.055,.006),(0,.006)],C=WH,n=26);T(u,'ceramic',ring_(.100,.0175,26),.0030,BL if j else RD,4);m.merge(u,(-.37+.247*i,y+.108,-.165),rx=pi/2-.20)
    for i in range(3):L(m,'ceramic',[(0,0),(.040,0),(.065,.040),(.075,.075),(.070,.075),(.055,.036),(0,.010)],(-.32+.25*i,.876,-.02),WH,n=24);T(m,'ceramic',ring_(.0735,.941,24,x=-.32+.25*i,z=-.02),.0030,BL,4)
    L(m,'ceramic',[(0,0),(.060,0),(.085,.06),(.080,.13),(.052,.18),(.060,.215),(.054,.215),(.045,.18),(0,.17)],(.40,.876,-.03),(.36,.45,.52),n=26);T(m,'ceramic',[(.455,1.06,-.03),(.50,1.03,-.03),(.50,.97,-.03),(.470,.935,-.03)],.009,(.36,.45,.52),7);return m
def tfchs():   # a small chest with a rounded lid, carved vines, iron corners
    m=M();W,D,H=.78,.42,.34;C=(.80,.50,.36);ob(m,W,H,D,0,.03,0,C,r=.004);[ob(m,.06,.03,D+.02,s*(W/2-.06),0,0,OD) for s in(-1,1)]
    n=14;P=[(D/2*cos(a),H+.03+.145*sin(a)) for a in np.linspace(0,pi,n+1)]
    for i in range(n):
        a,b=P[i],P[i+1];q=hypot(b[0]-a[0],b[1]-a[1]);u=M();X(u,'oak',W+.03,.022,q+.004,(0,0,0),C if i%2 else tuple(v*.94 for v in C),r=.002);m.merge(u,(0,(a[1]+b[1])/2,(a[0]+b[0])/2),rx=atan2(b[1]-a[1],-(b[0]-a[0])) if 0 else -atan2(b[1]-a[1],b[0]-a[0]))
    for s in(-1,1):saw_=M();saw(saw_,'oak',[(-D/2+.005,0)]+[((D/2-.012)*cos(a),.137*sin(a)) for a in np.linspace(pi,0,13)][0:]+[(D/2-.005,0)],0,.02,C);m.merge(saw_,(s*(W/2-.01),H+.03,0),ry=pi/2)
    vine(m,'oak',-W/2+.09,W/2-.09,.20,D/2+.004,.20,(1.0,.80,.52),.007)
    for x in(-W/2+.02,W/2-.02):ob(m,.045,H,.006,x,.03,D/2,IR,'black',.001)
    for x in(-.22,.22):T(m,'black',[(x,H+.03+.156*sin(a),D/2*1.045*cos(a)) for a in np.linspace(0,pi,13)],.007,IR,5);ob(m,.028,.12,.005,x,H-.08,D/2+.001,IR,'black',.001)
    ob(m,.075,.095,.008,0,H-.075,D/2+.001,IR,'black',.002);S(m,'black',.008,(0,H-.03,D/2+.010),(.02,.02,.02),8)
    for s in(-1,1):T(m,'black',[(s*(W/2+.002),.24,-.06),(s*(W/2+.030),.215,-.05),(s*(W/2+.034),.205,0),(s*(W/2+.030),.215,.05),(s*(W/2+.002),.24,.06)],.007,IR)
    return m
def tflom():   # an upright loom leaning on the wall: threads pulled straight by stones, a cloth growing from the top down
    m=M();W,H=1.50,1.96;t=.13;zz=lambda y:.20-y*sin(t);g=rnd(5)
    for s in(-1,1):
        u=M();X(u,'oak',.075,H,.085,(0,H/2,0),OD);m.merge(u,(s*W/2,0,.20),rx=-t);T(m,'oak',[(s*W/2,H-.10,zz(H-.10)+.03),(s*W/2,H-.085,zz(H)+.12),(s*W/2,H-.045,zz(H)+.14)],.020,OD,7)
        T(m,'oak',[(s*W/2,.92,zz(.92)+.03),(s*W/2,.92,zz(.92)+.26)],.018,OD,7)
    u=M();L(u,'oak',[(0,-W/2-.12),(.042,-W/2-.12),(.042,W/2+.12),(0,W/2+.12)],C=O_,n=16);yb=H-.055;zb=zz(H)+.085;m.merge(u,(0,yb,zb),rz=pi/2);[T(m,'oak',[(s*(W/2+.09),yb-.12,zb),(s*(W/2+.09),yb+.12,zb)],.011,OD) for s in(-1,1)]
    w=1.24;y1=1.20;zc=zb+.045
    def pl(y):return zc+.004-(yb-y)*.04
    k=26
    for i in range(k):   # the woven part in stripes
        a,b=yb-(yb-y1)*i/k,yb-(yb-y1)*(i+1)/k;c=(LG,LG,LG,(.44,.40,.37),(.44,.40,.37),LG,LG,RD,LG,BL,LG,RD,LG)[i%13];pbx(m,'wool',w,a-b+.0005,.007,(0,(a+b)/2,(pl(a)+pl(b))/2),c)
    n=44
    for i in range(n):
        x=-w/2+.012+(w-.024)*i/(n-1);f=i%2;zf=pl(y1);T(m,'cord',[(x,y1+.004,zf),(x,.86,zf+(.055 if f else -.015)),(x,.34,zf+(.030 if f else -.06))],.0021,CO,3)
    for f in(0,1):
        for i in range(11):
            x=-w/2+.06+(w-.12)*i/10+.03*(f-.5);z=pl(y1)+(.030 if f else -.06);r=.047*g.uniform(.85,1.12);u=M();S(u,'stone',r,(0,0,0),tuple(np.array(ST)*g.uniform(.72,1.18)),9,1.15);m.merge(u,(x,.27-.02*f,z),ry=g.uniform(0,3));T(m,'cord',[(x,.345,z),(x,.27+r*.9,z)],.004,CO,4)
    for y,z in((.92,.24),(.72,.05)):u=M();L(u,'oak',[(0,-W/2-.05),(.014,-W/2-.05),(.014,W/2+.05),(0,W/2+.05)],C=O_,n=10);m.merge(u,(0,y,zz(y)+z),rz=pi/2)
    T(m,'cord',[(x_,.925+(.012 if j%2 else -.012),zz(.92)+.24+(.012 if j%2 else -.006)) for j,x_ in enumerate(np.linspace(-w/2,w/2,89))],.0024,CO,3)
    u=M();saw(u,'bone' if 0 else 'oak',[(-.34,0),(-.30,-.03),(.30,-.03),(.40,0),(.30,.03),(-.30,.03)],0,.012,PN);m.merge(u,(.18,y1-.055,pl(y1)+.05),rz=.03);return m
def sweater(m,x,y,z,C,Y,seed=0):   # a thick pullover on a peg: a soft body, two sleeves hanging, a round yoke in rows of pattern
    def soft(P,W_,D_,c,n=14,y0=None):   # rings laid along a line, flat in depth
        V=[];N=[];F=[];P=[np.array(p,float) for p in P]
        for j,p in enumerate(P):
            d=P[min(j+1,len(P)-1)]-P[max(j-1,0)];d/=np.linalg.norm(d);s_=np.array((-d[1],d[0],0))
            for i in range(n+1):a=2*pi*i/n;e=np.sign(cos(a))*abs(cos(a))**.8;o=s_*W_[j]*e+np.array((0,0,1))*D_[j]*sin(a);V.append(p+o);q=s_*cos(a)/W_[j]+np.array((0,0,1))*sin(a)/D_[j];N.append(q/np.linalg.norm(q))
        for j in range(len(P)-1):
            for i in range(n):a=j*(n+1)+i;b=a+n+1;F+=[(a,a+1,b+1),(a,b+1,b)]
        V=np.array(V);N=np.array(N);F=np.array(F);fl=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1];m.add('wool',V+np.array((x,y,z)),F,V[:,[0,1]],c,N)
    soft([(0,-.70,0),(0,-.66,0),(0,-.645,0),(0,-.40,0),(0,-.20,0),(0,-.11,0),(0,-.055,0),(0,-.02,0)],[.165,.178,.186,.192,.186,.165,.115,.078],[.030,.040,.046,.050,.048,.044,.036,.026],C);soft([(0,-.705,0),(0,-.645,0)],[.180,.190],[.043,.049],Y[0])
    for s in(-1,1):
        soft([(s*.105,-.065,0),(s*.155,-.12,-.002),(s*.200,-.24,-.004),(s*.222,-.40,-.004),(s*.232,-.545,0)],[.050,.062,.056,.048,.040],[.030,.036,.034,.032,.030],tuple(v*.95 for v in C),10);soft([(s*.231,-.540,0),(s*.236,-.600,0)],[.043,.038],[.033,.030],Y[0],10)
    f=lambda r,a:(r*1.02*cos(a),r*sin(a)*.92+.045,.0)
    def dep(u,v):w=np.interp(-v,[.02,.055,.11,.20,.40],[.078,.115,.165,.186,.192]);d=np.interp(-v,[.02,.055,.11,.20,.40],[.026,.036,.044,.048,.050]);return d*sqrt(max(.10,1-min(1,abs(u)/w)**2.4))+.004
    for j,(r0,r1,c) in enumerate(((.078,.100,Y[0]),(.103,.132,Y[1]),(.135,.153,Y[0]),(.158,.190,C),(.193,.208,Y[1]))):
        P=[];F=[];n=18
        for i in range(n+1):
            a=pi*(1.19+.62*i/n)
            for r in(r0,r1):q=f(r,a);P.append((x+q[0],y+q[1],z+dep(q[0],q[1])+.0004*j))
        for i in range(n):a=2*i;F+=[(a,a+1,a+2),(a+1,a+3,a+2)]
        P=np.array(P);F=np.array(F)
        if np.cross(P[1]-P[0],P[2]-P[0])[2]<0:F=F[:,::-1]
        m.add('wool',P,F,P[:,:2],c,np.tile((0,.15,.99),(len(P),1)))
        if j in(1,3):
            k=11+j*2
            for i in range(k):
                v=pi*(1.20+.60*(i+.5)/k);r=(r0+r1)/2;q=f(r,v);d=.0085;u=M();saw(u,'wool',[(-d,0),(0,-d*1.3),(d,0),(0,d*1.3)],0,.003,Y[2] if j==1 else Y[0]);m.merge(u,(x+q[0],y+q[1],z+dep(q[0],q[1])+.0015),rz=v+pi/2)
    T(m,'wool',[(x+.074*cos(a),y-.020+.012*sin(a)*0,z+.026*sin(a)) for a in np.linspace(0,2*pi,19)],.016,Y[0],7)
def tfswt():   # wall: three pullovers on wooden pegs
    m=M();X(m,'pine',1.56,.11,.024,(0,0,.012),PN,r=.004);[T(m,'oak',[(x,.0,.02),(x,.012,.095)],.011,O_,7) for x in(-.54,0,.54)]
    for i,(c,y) in enumerate((((.52,.50,.47),(DG,CO,RD)),((.20,.19,.19),(CO,(.50,.48,.46),CO)),((.93,.90,.83),((.36,.25,.18),(.60,.46,.33),(.20,.14,.11))))):sweater(m,-.54+.54*i,-.012,.068,c,y,i)
    return m
def tfask():   # three wooden bowls built like little barrels, each with a hinged lid
    m=M()
    def one(x,z,r,h,C,op=0,ry=0):
        u=M();n=14
        for i in range(n):a=2*pi*(i+.5)/n;v=M();X(v,'oak',2*pi*r/n+.0008,h,.010,(0,h/2,0),tuple(q*(1+.07*((i*5)%3-1)) for q in C),r=.001);u.merge(v,(r*sin(a),0,r*cos(a)),ry=a)
        cy(u,'oak',r-.004,.012,(0,.012,0),C,n=22);[L(u,'pine',[(r+.004,y),(r+.0075,y+.001),(r+.0075,y+.012),(r+.004,y+.013)],C=(.80,.62,.40),n=26) for y in(h*.12,h*.36,h*.80)]
        for s in(-1,1):v=M();saw(v,'oak',[(-.022,-.01),(.022,-.01),(.028,.03),(0,.045),(-.028,.03)] if s<0 else [(-.024,-h*.35),(.024,-h*.35),(.030,.0),(.014,.05),(-.014,.05),(-.030,.0)],-.006,.012,C);u.merge(v,(0,h-.005,s*(r+.010)),ry=0)
        l=M();L(l,'oak',[(0,0),(r+.012,0),(r+.016,.006),(r+.010,.014),(r*.70,.024),(r*.62,.022),(0,.030)],C=C,n=30)
        for k in range(6):v=M();a=k*pi/3;T(v,'oak',[(.012,.031,0),(r*.30,.0295,.016),(r*.55,.0245,0),(r*.30,.0295,-.016),(.012,.031,0)],.0022,(1.0,.80,.52),4);l.merge(v,(0,0,0),ry=a)
        S(l,'oak',.008,(0,.031,0),(1.0,.80,.52),10,.7);v=M();X(v,'oak',.030,.016,.085,(0,.008,r+.035),C,r=.004);l.merge(v,(0,0,0))
        if op:q=M();q.merge(l,(0,0,-(r+.008)));u.merge(q,(0,h+.004,r+.008),rx=1.9) if 0 else u.merge(l,(0,h+.002,0))
        else:u.merge(l,(0,h+.002,0))
        m.merge(u,(x,0,z),ry=ry)
    one(-.135,-.02,.088,.095,(.86,.58,.36),0,.5);one(.075,-.055,.075,.085,(.70,.46,.29),0,-.4);one(.055,.115,.064,.070,(1.0,.74,.48),0,2.5);return m
def tfsky():   # a wide low vat of skyr, a wooden ladle, a bowl with cream and berries on a lid across it
    m=M();n=24;r,h=.30,.42;C=O_
    for i in range(n):a=2*pi*(i+.5)/n;v=M();k=h+(.09 if i in(0,12) else 0);X(v,'oak',2*pi*(r+.01)/n+.001,k,.018,(0,k/2,0),tuple(q*(1+.06*((i*5)%3-1)) for q in C),r=.002);m.merge(v,((r+.01)*sin(a),0,(r+.01)*cos(a)),ry=a)
    [L(m,'pine',[(r+.018,y),(r+.026,y+.002),(r+.026,y+.030),(r+.018,y+.032)],C=(.78,.60,.40),n=34) for y in(.05,.15,.30)];cy(m,'oak',r-.004,.02,(0,.03,0),C,n=24)
    L(m,'matte',[(r+.002,.352),(.25,.349),(.19,.357),(.12,.350),(.06,.358),(0,.352)],C=(.97,.96,.93),n=36)
    u=M();saw(u,'pine',[((r+.035)*cos(a),(r+.035)*sin(a)) for a in np.linspace(pi*.62,pi*1.38,17)],0,.020,PN);m.merge(u,(.0,.448,0),rx=-pi/2)
    L(m,'oak',[(0,0),(.030,0),(.055,.030),(.063,.052),(.058,.052),(.048,.028),(0,.010)],(-.215,.449,.03),OD,n=24);L(m,'matte',[(.056,.040),(.030,.045),(0,.046)],(-.215,.449,.03),(.97,.96,.93),n=20);g=rnd(3)
    for i in range(16):a,q=g.uniform(0,2*pi),.040*sqrt(g.uniform(0,1));S(m,'gloss',.0075,(-.215+q*cos(a),.499+.004*g.uniform(0,1),.03+q*sin(a)),(.10,.09,.20) if i%4 else (.55,.06,.10),7)
    T(m,'oak',[(.10,.36,.05),(.17,.50,.10),(.25,.66,.155)],.011,OD,8);S(m,'oak',.052,(.085,.352,.04),OD,12,.55);return m
def tffsh():   # a frame of poles with split fish hung by the tail in pairs
    m=M();W,H=1.90,1.72;PC=(.62,.57,.50)
    for s in(-1,1):
        for z in(-1,1):T(m,'bark',[(s*W/2,0,z*.42),(s*(W/2-.02),H+.10,-z*.05)],.030,PC,8)
        T(m,'bark',[(s*(W/2-.012),.62,-.30),(s*(W/2-.012),.62,.30)],.020,PC,7);T(m,'cord',ring_(.036,H-.02,10,x=s*(W/2-.02)),.008,CO,5)
    P=[(0,H+.02,0),(0,H-.34,.18),(0,H-.34,-.18)]
    for _,y,z in P:T(m,'bark',[(-W/2-.10,y,z),(0,y-.008,z),(W/2+.10,y,z)],.022,PC,8)
    g=rnd(8)
    for j,(_,y,z) in enumerate(P):
        k=11
        for i in range(k):
            x=-W/2+.13+(W-.26)*(i+.5*(j%2)*0+.0)/(k-1);l=g.uniform(.40,.56);w=l*.17;c=np.array((.80,.70,.52))*g.uniform(.82,1.08)
            for q in(-1,1):
                u=M();Q=[(0,.03),(.018,.0),(w*.45,-l*.22),(w*.62,-l*.55),(w*.55,-l*.82),(w*.18,-l),(-w*.12,-l*.97),(-w*.40,-l*.80),(-w*.46,-l*.50),(-w*.30,-l*.20),(-.016,.0)];saw(u,'matte',Q,-.004,.009,tuple(c*(1 if q>0 else .90)))
                T(u,'matte',[(0,-.02,.007),(w*.08,-l*.5,.008),(0,-l*.9,.007)],.0035,tuple(c*.72),4);m.merge(u,(x+q*.012,y+.004,z+q*.026),ry=pi/2+g.uniform(-.25,.25)+(.0 if q>0 else pi),rz=0)
            T(m,'cord',[(x,y-.01,z-.026),(x,y+.026,z),(x,y-.01,z+.026)],.0035,CO,4)
    return m
def tftls():   # wall: what a turf cutter works with, a long two-handed blade, a spade shod with iron, a wooden rake
    m=M();X(m,'pine',1.30,.10,.024,(0,0,.012),PN,r=.004);[T(m,'black',[(x,-.0,.02),(x,-.012,.075),(x,.022,.082)],.006,IR,6) for x in(-.46,-.38,.0,.08,.42,.50)]
    T(m,'oak',[(-.42,.16,.055),(-.42,-.60,.055)],.016,O_,8);T(m,'oak',[(-.54,.16,.055),(-.30,.16,.055)],.014,O_,8);u=M();saw(u,'steel',[(-.045,0),(.045,0),(.050,-.30),(.030,-.62),(.0,-.72),(-.030,-.62),(-.050,-.30)],-.004,.008,(.62,.63,.64));m.merge(u,(-.42,-.58,.055));L(m,'black',[(.018,-.64),(.024,-.64),(.022,-.54),(.018,-.54)],(-.42,0,.055),IR,n=12)
    T(m,'oak',[(.04,.18,.055),(.04,-.72,.055)],.017,O_,8);u=M();saw(u,'oak',[(-.020,0),(.020,0),(.085,-.10),(.085,-.36),(-.085,-.36),(-.085,-.10)],-.012,.024,O_);m.merge(u,(.04,-.68,.055));u=M();saw(u,'steel',[(-.09,.10),(-.075,.10),(-.072,.0),(.072,.0),(.075,.10),(.09,.10),(.088,-.10),(0,-.15),(-.088,-.10)],-.014,.028,(.50,.50,.51));m.merge(u,(.04,-1.04,.055));T(m,'oak',[(.04,-.70,.055),(-.10,-.68,.075)],.014,O_,7)
    T(m,'oak',[(.46,.16,.055),(.46,-1.12,.055)],.013,O_,8);X(m,'oak',.56,.040,.036,(.46,-1.13,.055),O_,r=.004);[T(m,'oak',[(.46-.25+.0555*i,-1.13,.055),(.46-.25+.0555*i,-1.205,.060)],.0065,PN,5) for i in range(10)];[T(m,'oak',[(.46,-.92,.055),(.46+s*.17,-1.115,.055)],.007,O_,6) for s in(-1,1)];return m
def tffrg():   # a stone hearth with a bed of coals, a big leather bellows on a frame behind, a hood with its pipe
    m=M();W,D,H=1.14,.86,.78;g=rnd(6)
    for j in range(5):
        y=j*.148
        for (x0,x1,ax,o) in((-W/2,W/2,0,D/2-.06),(-D/2+.12,D/2-.12,1,W/2-.06),(-D/2+.12,D/2-.12,1,-W/2+.06),(-W/2,W/2,0,-D/2+.06)):
            u=x0;k=0
            while u<x1-.02:
                w=min(g.uniform(.20,.34),x1-u);w=x1-u if x1-u-w<.10 else w;c=tuple(np.array(ST)*g.uniform(.72,1.12));q=(u+w/2,y+.072,o) if ax==0 else (o,y+.072,u+w/2);X(m,'stone',w-.012 if ax==0 else .13,.138,.13 if ax==0 else w-.012,q,c,r=.022);u+=w;k+=1
    pbx(m,'stone',W-.10,.70,D-.10,(0,.36,0),(.20,.19,.18));X(m,'stone',W+.06,.06,D+.06,(0,.765,0),(.42,.41,.40),r=.015);y=.795
    for a,b,p,q in((.62,.09,0,.27),(.62,.09,0,-.27),(.09,.45,-.265,0),(.09,.45,.265,0)):X(m,'stone',a,.09,b,(p,y+.045,q),(.56,.32,.26),r=.008)
    for i in range(46):x,z=g.uniform(-.20,.20),g.uniform(-.20,.20);h=.065*(1-(x*x+z*z)/.10);S(m,'matte',.026*g.uniform(.7,1.2),(x,y+.015+max(0,h),z),(.055,.05,.05),6,.8)
    for i in range(16):x,z=g.uniform(-.11,.11),g.uniform(-.11,.11);S(m,'glow',.021*g.uniform(.7,1.1),(x,y+.074-(x*x+z*z)*1.2,z),(1.0,.38,.08),6,.8)
    T(m,'steel',[(-.02,y+.095,.02),(.30,y+.105,.26),(.44,y+.10,.38)],.010,(.36,.36,.38),6)
    # the hood
    z0=-.02;b,t=(.52,.40),(.13,.13);P=[(-b[0],1.62,z0-b[1]),(b[0],1.62,z0-b[1]),(b[0],1.62,z0+b[1]),(-b[0],1.62,z0+b[1]),(-t[0],2.08,-.22-t[1]),(t[0],2.08,-.22-t[1]),(t[0],2.08,-.22+t[1]),(-t[0],2.08,-.22+t[1])]
    for q in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
        V=np.array([P[i] for i in q],float);n=np.cross(V[1]-V[0],V[2]-V[0]);n/=np.linalg.norm(n);c=V.mean(0)-np.array((0,1.8,-.1));n=n if n@c>0 else -n
        for s in(1,-1):F=np.array([(0,1,2),(0,2,3)]);nn=np.cross(V[1]-V[0],V[2]-V[0])@(n*s);F=F if nn>0 else F[:,::-1];m.add('black',V+n*s*.003,F,V[:,[0,1]],tuple(v*1.25 for v in IR),np.tile(n*s,(4,1)))
    T(m,'black',[P[0],P[1],P[2],P[3],P[0]],.012,IR,5);cy(m,'black',.105,.62,(0,2.06,-.22),IR,n=22);[T(m,'black',[(s*.50,.795,-.38),(s*.50,1.62,-.40)],.014,IR,6) for s in(-1,1)]
    # the bellows at the side
    for s in(-1,1):ob(m,.06,1.02,.06,W/2+.16+(.38 if s>0 else 0),0,-.12,OD)
    ob(m,.50,.05,.06,W/2+.35,.98,-.12,OD)
    for k,(yy,q) in enumerate(((.52,0),(.80,.13))):u=M();saw(u,'oak',[(-.30,-.05),(-.24,-.17),(0,-.24),(.22,-.20),(.34,-.05),(.34,.05),(.22,.20),(0,.24),(-.24,.17),(-.30,.05)],0,.028,O_);v=M();v.merge(u,(0,0,0),rx=-pi/2);m.merge(v,(W/2+.36,yy,.02),rz=q)
    n=28;A=[(x,z) for x,z in [(-.28,-.05),(-.23,-.16),(0,-.225),(.21,-.19),(.325,-.05),(.325,.05),(.21,.19),(0,.225),(-.23,.16),(-.28,.05)]];A=np.array(A+[A[0]])
    for j in range(4):   # folds of leather
        for (h0,s0),(h1,s1) in((((j)/4,1.0),((j+.5)/4,.86)),(((j+.5)/4,.86),((j+1)/4,1.0))):
            V=[];N=[]
            for x,z in A:
                f=lambda h,s:(x*s,.548+h*(.255+x*.125),z*s);V+=[f(h0,s0),f(h1,s1)];l=hypot(x,z)+1e-6;N+=[(x/l,.4*(1 if s1<s0 else -1),z/l)]*2
            V=np.array(V);N=np.array(N);F=[]
            for i in range(len(A)-1):a=2*i;F+=[(a,a+1,a+2),(a+1,a+3,a+2)]
            F=np.array(F);fl=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1];m.add('leather',V+np.array((W/2+.36,0,.02)),F,V[:,[0,1]],(.42,.25,.15),N/np.linalg.norm(N,axis=1)[:,None])
    T(m,'black',[(W/2+.08,.56,.02),(W/2-.02,.66,.02),(.30,y+.05,.02)],.022,IR,8);T(m,'oak',[(W/2+.35,1.06,.36),(W/2+.35,1.05,-.12),(W/2+.35,1.06,-.40)],.016,O_,7);T(m,'cord',[(W/2+.35,1.05,.02),(W/2+.40,.86,.02)],.006,CO,5);return m
def tfanv():   # an anvil on a wide block, a hammer on its face, tongs hung on a hoop
    m=M();L(m,'bark',[(0,0),(.255,0),(.250,.03),(.235,.25),(.240,.46),(0,.46)],C=(.62,.52,.42),n=20);cy(m,'pine',.232,.006,(0,.458,0),(.86,.70,.50),n=20);[T(m,'pine',ring_(r,.465,22),.0018,(.60,.45,.30),4) for r in(.06,.12,.18)];L(m,'black',[(.240,.36),(.247,.361),(.247,.40),(.240,.401)],C=IR,n=28)
    A=(.30,.30,.32);y=.462;ob(m,.27,.050,.19,0,y,0,A,'steel',.010);ob(m,.17,.11,.10,0,y+.045,0,A,'steel',.020);saw(m,'steel',[(-.19,.150),(-.10,.120),(.14,.120),(.185,.165),(.185,.225),(-.19,.225)],-.058,.116,A,(0,y,0));pbx(m,'steel',.36,.006,.112,(0,y+.227,0),(.62,.63,.65))
    L(m,'steel',[(0,0),(.006,.0),(.028,.08),(.046,.19),(.050,.22),(0,.22)],C=A,n=16) if 0 else None;u=M();L(u,'steel',[(0,.0),(.046,.0),(.042,.09),(.024,.19),(.004,.235),(0,.235)],C=A,n=18);m.merge(u,(-.185,y+.190,0),rz=pi/2)
    u=M();X(u,'steel',.052,.052,.13,(0,.026,0),(.36,.36,.38),r=.008);m.merge(u,(.07,y+.231,.0),ry=.5);T(m,'oak',[(.085,y+.257,.03),(.215,y+.262,.265)] if 0 else [(.07,y+.257,0),(.07+.30*cos(.5),y+.255,-.30*sin(.5))],.0125,O_,8)
    for s in(-1,1):T(m,'black',[(s*.012,.52,.262),(s*.030,.36,.268),(-s*.004,.24,.268),(-s*.030,.16,.268),(-s*.014,.09,.272)],.0075,IR,6)
    S(m,'black',.012,(0,.25,.276),IR,8);T(m,'black',[(-.05,.44,.244),(-.05,.44,.272),(.05,.44,.272),(.05,.44,.244)],.006,IR,5);return m
def tfsgs():   # wall: a shelf of old books bound in leather, a horn cup and a candle stub between them
    m=M();X(m,'pine',1.10,.026,.24,(0,.013,.12),PN,r=.004)
    for s in(-1,1):u=M();saw(u,'pine',[(0,0),(.20,0),(.19,-.03),(.12,-.05),(.06,-.12),(.0,-.17)],0,.024,PN);m.merge(u,(s*.42+.012,0,0),ry=-pi/2)
    x=-.52;g=rnd(12);CL=((.36,.20,.12),(.24,.14,.10),(.46,.30,.18),(.30,.16,.11),(.18,.20,.16),(.40,.16,.12))
    for i in range(17):
        w,h,d=g.uniform(.026,.052),g.uniform(.20,.29),g.uniform(.15,.19);
        if i==9:
            L(m,'bone' if 0 else 'ceramic',[(0,0),(.034,0),(.030,.010),(.024,.02),(.036,.075),(.040,.11),(.036,.11),(0,.03)],(x+.05,.026,.12),(.78,.70,.56),n=20);x+=.105;continue
        if x+w>.53:break
        c=CL[g.randint(6)];X(m,'leather',w,h,d,(x+w/2,.026+h/2,d/2+.012),c,r=.005);pbx(m,'matte',w-.010,.004,d-.012,(x+w/2,.026+h+.0003,d/2+.008),(.86,.80,.66));[pbx(m,'leather',w+.003,.008,.006,(x+w/2,.026+h*q,d+.012),tuple(v*1.5 for v in c)) for q in(.18,.42,.66,.88)];x+=w+.002
    return m
def tflmp():   # a brass oil lamp hung on a chain and hoop under a white glass shade
    m=M();y=-.86;L(m,'brass',[(0,.0),(.055,.0),(.06,-.012),(.012,-.022),(0,-.022)],C=BR,n=22);T(m,'brass',[(0,-.02,0),(0,-.33,0)],.004,BR,5)
    for i in range(9):T(m,'brass',ring_(.009,0,7),.002,BR,3) if 0 else None
    for s in(-1,1):T(m,'brass',[(0,-.33,0),(s*.05,-.35,0),(s*.105,-.46,0),(s*.115,-.66,0),(s*.085,y+.09,0)],.0055,BR,6)
    L(m,'gloss',[(.030,-.500),(.045,-.506),(.150,-.575),(.205,-.640),(.208,-.652),(.200,-.650),(.146,-.585),(.042,-.518)],C=(1.0,.98,.93),n=36);L(m,'brass',[(.208,-.655),(.214,-.652),(.214,-.640),(.207,-.638)],C=BR,n=36)
    L(m,'brass',[(0,y),(.020,y),(.030,y+.012),(.075,y+.035),(.092,y+.070),(.088,y+.095),(.050,y+.115),(.030,y+.125),(.034,y+.145),(0,y+.145)],C=BR,n=30);L(m,'clear',[(.026,y+.145),(.040,y+.175),(.038,y+.215),(.024,y+.26),(.021,y+.37),(.019,y+.37),(.022,y+.26),(.036,y+.21),(.038,y+.175),(.024,y+.147)],C=W1,n=22);L(m,'glow',[(0,y+.155),(.014,y+.165),(.016,y+.185),(.007,y+.215),(0,y+.235)],C=(1.0,.72,.34),n=12);return m
def tfbrd():   # a dark loaf cut open, butter with a knife, a plate of smoked trout
    m=M();ob(m,.46,.022,.30,0,0,0,O_,r=.008);BW(m,'crumb' if 0 else 'matte',.17,.115,.135,(-.10,.080,-.03),(.20,.105,.055),r=.030,seg=.03)
    for i in range(3):u=M();BW(u,'matte',.014,.110,.128,(0,0,0),(.27,.15,.085),r=.004,seg=.05);m.merge(u,(.012+.030*i,.034+.012*i*0,-.03+.004*i),rz=pi/2-.0) if 0 else m.merge(u,(.022+.034*i,.074-.013*i,-.03),rz=-.45-.32*i)
    L(m,'ceramic',[(0,0),(.055,0),(.075,.014),(.070,.014),(.050,.005),(0,.005)],(.155,.022,-.075),WH,n=24);BW(m,'matte',.075,.036,.045,(.150,.046,-.075),(.98,.90,.62),r=.006,seg=.03);T(m,'steel',[(.17,.070,-.10),(.20,.052,-.02)],.005,(.8,.8,.8),5);T(m,'oak',[(.20,.052,-.02),(.215,.043,.03)],.007,OD,6)
    L(m,'ceramic',[(0,0),(.070,0),(.100,.013),(.094,.013),(.066,.005),(0,.005)],(.03,.022,.085),(.45,.55,.60),n=28)
    for i in range(6):u=M();BW(u,'gloss',.085,.006,.034,(0,0,0),(.90,.42,.26) if i%2 else (.95,.50,.32),r=.002,puff=.006,seg=.02);m.merge(u,(-.012+.017*i,.032+.002*(i%2),.085),ry=.5,rz=.22)
    return m
def tfspr(R=1.25):   # a pool of hot water sunk into the grass, ringed with flat stones, steps of stone going in, a pipe that keeps it running over
    m=M();o=oval(R,R*.86,44,.06,5);g=rnd(5);n=len(o);b=o*.86;P=[(x,.04,z) for x,z in o]+[(x,-.55,z) for x,z in b]+[(0,-.60,0)];F=[]
    for i in range(n):j=(i+1)%n;F+=[[i,j,n+i],[j,n+j,n+i],[n+i,n+j,2*n]]
    P=np.array(P);F=np.array(F);c=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);V=P[F].mean(1);want=np.stack([-V[:,0],np.full(len(V),.6),-V[:,2]],1);fl=(c*want).sum(1)<0;F[fl]=F[fl][:,::-1];m.add('stone',P,F,P[:,[0,2]],np.where(P[:,1:2]>-.1,np.array([[.34,.34,.33]]),np.array([[.20,.34,.36]])),smooth(P,F));gon(m,'water',o*.985,-.060,-.055)
    for rr,k_,y,sz,sq in((1.10,17,.055,.215,.42),(1.30,20,.020,.20,.38)):
        for i in range(k_):a=2*pi*(i+.3*g.rand()+(.5 if rr>1.2 else 0))/k_;x,z=np.interp(a%(2*pi),np.linspace(0,2*pi,n+1),np.r_[o[:,0],o[0,0]]),np.interp(a%(2*pi),np.linspace(0,2*pi,n+1),np.r_[o[:,1],o[0,1]]);rock(m,(x*rr,y,z*rr),sz*g.uniform(.86,1.12),700+i+k_,(.30,.29,.29) if i%3 else (.40,.39,.38),sq)
    for i in range(2):ob(m,.70-.1*i,.10,.30,0,-.30-.20*i+.08,R*.86*.80-.28*i,(.38,.37,.36),'stone',.03)
    T(m,'black',[(-R*1.42,-.05,-.55),(-R*1.36,.20,-.50),(-R*1.18,.27,-.42),(-R*.94,.25,-.32),(-R*.90,.20,-.31)],.030,(.24,.23,.23),9);L(m,'water',[(.020,-.06),(.017,.10),(.015,.20)],(-R*.885,0,-.305),n=8)
    for i in range(5):a=i*1.26+.4;x,z=R*1.52*cos(a),R*1.36*sin(a);[leaf(m,(x+.06*g.randn(),0,z+.06*g.randn()),g.rand()*6,1.3,.22+.14*g.rand(),.012,G[j%4],.6,'grass',4,.3,ns=2) for j in range(12)]
    return m
def tfrhu():   # a bed of rhubarb: thick red stalks and leaves as wide as a hat, a little stone edge
    m=M();g=rnd(9);W,D=2.0,1.0;ob(m,W-.10,.05,D-.10,0,0,0,(.16,.11,.08),'matte',.02)
    for i in range(18):a=2*pi*i/18;q=max(abs(cos(a))/(W/2),abs(sin(a))/(D/2));rock(m,(cos(a)/q,.04,sin(a)/q),.105*g.uniform(.85,1.2),300+i,(.40,.39,.38) if i%3 else (.31,.30,.30),.60)
    for k,(x,z) in enumerate(((-.62,.05),(.02,-.10),(.62,.08))):
        for i in range(11):
            a=i*2.4+k;e=g.uniform(.95,1.30);l=g.uniform(.30,.46);d=np.array((cos(a)*cos(e),sin(e),sin(a)*cos(e)));p=np.array((x+.05*cos(a),.03,z+.05*sin(a)));q=p+d*l;T(m,'gloss',[tuple(p),tuple(p+d*l*.55+(0,.01,0)),tuple(q)],.0125,(.55,.07,.10) if i%3 else (.45,.22,.10),6)
            leaf(m,tuple(q),atan2(cos(a),sin(a)) if 0 else a,.18,g.uniform(.34,.46),g.uniform(.27,.36),G[i%4],1.15,'heart',8,.22,ns=5)
    T(m,'smooth',[(.02,.05,-.10),(.03,.60,-.10),(.05,.98,-.08)],.014,(.36,.46,.20),7)
    for i in range(70):y=.55+.42*g.rand();r=.075*(1-(y-.55)/.55)+.02;a=g.rand()*6.28;S(m,'petal',.016,(.045+r*cos(a),y+.05,-.085+r*sin(a)),(.95,.92,.78),5)
    return m
def tfwod():   # driftwood: long gray logs washed smooth, stacked between stakes, some already split
    m=M();g=rnd(4)
    for j in range(3):
        for i in range(5-j):
            r=.105*g.uniform(.80,1.15);x=-.44+.22*i+.11*j;y=.10+.185*j;l=2.2*g.uniform(.84,1.0);z=g.uniform(-.10,.10);c=tuple(np.array((.74,.71,.66))*g.uniform(.84,1.10));T(m,'bark' if 0 else 'oak',[(x,y,z-l/2),(x+.02*g.randn(),y+.012*g.randn(),z-l*.15),(x+.015*g.randn(),y+.01*g.randn(),z+l*.2),(x,y,z+l/2)],r,c,11)
            for s in(-1,1):u=M();cy(u,'pine',r*1.0,.006,(0,-.003,0),(.80,.70,.56),n=11);m.merge(u,(x,y,z+s*l/2),rx=pi/2)
    for s in(-1,1):
        for z in(-.66,.66):T(m,'oak',[(s*.60,0,z),(s*.585,.74,z)],.030,(.66,.62,.56),8)
    for i in range(4):T(m,'oak',[(.35-.09*i,.66+.01*i,-.55+.08*i),(.10-.05*i,.665+.02*i,.50+.05*i)],.030,(.70,.67,.62),6)
    return m
def tfchm():   # the chimney on its way up through the loft: limewashed brick, a little uneven, a ledge at the foot, an iron door for the soot
    m=M();C=(.94,.92,.87);ob(m,.60,.10,.60,0,0,0,C,'matte',.008);X(m,'matte',.52,1.90,.52,(0,1.02,0),C,r=.012)
    for j in range(1,24):   # the joints show faintly through the lime
        y=.10+j*.078
        for s in(-1,1):pbx(m,'matte',.500,.005,.003,(0,y,s*.2610),(.84,.81,.75));pbx(m,'matte',.003,.005,.500,(s*.2610,y,0),(.84,.81,.75))
    X(m,'black',.17,.21,.014,(0,.42,.266),IR,r=.004);X(m,'black',.14,.18,.012,(0,.42,.275),tuple(v*1.3 for v in IR),r=.004);T(m,'black',[(.045,.42,.282),(.045,.42,.300),(.045,.385,.300)],.005,IR,6)
    return m
def tfhex():   # where hot water from the ground comes in: a pipe with a filter, a steel plate exchanger, pumps, gauges, a rail with a valve for every room, an insulated tank
    m=M();W=1.30;WT=(.86,.87,.88);RP=(.62,.16,.12);BP=(.16,.30,.52);cu=lambda P,r=.014,C=(.82,.44,.27),mt='brass':T(m,mt,P,r,C,8)
    ob(m,W,.035,.44,0,0,0,(.40,.40,.41),'stone');X(m,'white',W,1.50,.022,(0,.86,-.205),(.93,.93,.92),r=.004)
    x=-.36;cy(m,'white',.205,1.26,(x,.075,.0),WT,n=30);L(m,'white',[(.205,1.335),(.17,1.39),(.06,1.42),(0,1.42)],(x,0,0),WT,n=30);[T(m,'steel',ring_(.2065,y,30,x=x),.004,(.6,.6,.62),4) for y in(.20,1.20)];[cy(m,'black',.022,.05,(x+a*.13,.030,b*.13),IR,n=10) for a in(-1,1) for b in(-1,1)]
    L(m,'steel',[(0,0),(.034,0),(.038,.006),(.038,.02),(0,.022)],(x,0,0),(.75,.76,.77),n=20) if 0 else None;u=M();L(u,'steel',[(0,0),(.040,0),(.042,.016),(0,.018)],C=(.8,.8,.82),n=22);L(u,'white',[(0,.0185),(.035,.0185)][::-1],C=W1,n=20);T(u,'black',[(0,.020,0),(.016,.020,-.018)],.0025,IR,4);m.merge(u,(x,.95,.205),rx=pi/2)
    for i in range(16):X(m,'steel',.20,.42,.009,(.16,.62,-.16+.0125*i),(.72,.74,.76),r=.001)
    for z in(-.172,.045):X(m,'steel',.235,.47,.016,(.16,.62,z),(.30,.42,.50),r=.004)
    [T(m,'steel',[(.16+a*.105,.62+b*.19,-.18),(.16+a*.105,.62+b*.19,.075)],.006,(.7,.7,.72),6) for a in(-1,1) for b in(-1,0,1)]
    cu([(.085,.79,.05),(.085,.79,.12),(.085,1.02,.12),(.085,1.02,-.19)],.017,RP,'gloss');cu([(.235,.79,.05),(.235,.79,.12),(.235,1.18,.12),(-.10,1.18,.12),(-.155,1.18,.10)],.015);cu([(.235,.45,.05),(.235,.45,.12),(.235,.22,.12),(-.10,.22,.12),(-.155,.22,.10)],.015);cu([(.085,.45,.05),(.085,.45,.12),(.085,.30,.12),(.085,.30,-.19)],.017,BP,'gloss')
    for px,py,a in((.235,.98,0),(.02,.22,1)):   # pumps
        u=M();cy(u,'gloss',.052,.105,(0,-.02,0),(.66,.12,.10),n=20);cy(u,'black',.040,.030,(0,.085,0),IR,n=18);X(u,'black',.07,.05,.05,(.055,.045,0),IR,r=.006);m.merge(u,(px,py,.135),rx=pi/2)
    for y,c in((1.40,RP),(1.18,BP)):
        T(m,'gloss',[(.30,y,-.12),(.62,y,-.12)],.024,c,12);k=5
        for i in range(k):q=.335+.063*i;T(m,'white',[(q,y,-.12),(q,y+.055,-.12)],.010,WT,8);cy(m,'gloss',.018,.034,(q,y+.045,-.12),c if y>1.3 else WT,n=12);T(m,'white',[(q,y,-.12),(q,y,-.155),(q,y-.09,-.17),(q,y-.09,-.20)],.008,WT,6)
    cu([(.235,1.18,.12),(.235,1.40,.05),(.235,1.40,-.12),(.30,1.40,-.12)],.013);cu([(.30,1.18,-.12),(.27,1.18,-.10),(.27,.45,-.10),(.235,.45,.0)],.013)
    cy(m,'gloss',.115,.23,(.50,.30,-.04),(.64,.12,.10),n=26);T(m,'gloss',ring_(.116,.415,26,x=.50,z=-.04),.006,(.50,.09,.08),5);cu([(.50,.53,-.04),(.50,.62,-.04),(.30,.62,-.10),(.27,.62,-.10)],.009);X(m,'steel',.26,.02,.20,(.50,.29,-.04),(.5,.5,.52),r=.003);[X(m,'steel',.02,.02,.17,(.50+s*.11,.28,-.12),(.5,.5,.52),r=.002) for s in(-1,1)]
    X(m,'white',.17,.13,.05,(.50,.86,-.17),WT,r=.010);pbx(m,'screen' if 0 else 'black',.085,.040,.004,(.50,.88,-.143),(.10,.14,.12));[S(m,'gloss',.006,(.455+.03*i,.825,-.143),((.2,.6,.3),(.8,.7,.2),(.7,.2,.2),(.5,.5,.5))[i],7) for i in range(4)]
    for gx,gy in((.085,.93),(.235,.33)):u=M();L(u,'brass',[(0,0),(.030,0),(.032,.012),(0,.014)],C=BR,n=18);L(u,'white',[(.026,.0143),(0,.0143)],C=W1,n=16);T(u,'black',[(0,.016,0),(.012,.016,-.014)],.002,IR,4);m.merge(u,(gx,gy,.142),rx=pi/2)
    return m
PT=['#8ba3a6','#7f97b5','#a8a08c','#8f5a48','#e9e4d8'];_n='Turf farm'
add12(_n,'Beds',[('tf_bed','Bed closed in by boards, with a carved front','built in double box bed wool blanket stripes '+_k,tfbed,PT),('tf_be1','Narrow bed closed in by boards, with a carved front','built in single twin box bed wool blanket stripes '+_k,O(tfbed,W=.86),PT),('tf_lo1','Low bed closed in by boards, for under a slope','built in single twin attic loft wool blanket stripes '+_k,O(tfbed,W=.86,HB=.74),PT)])
add12(_n,'Heating and cooling',[('tf_hex','Heating station for water from a hot spring','geothermal hot water exchanger pumps tank manifold mechanical room '+_k,tfhex),('tf_chm','Limewashed chimney passing through a room','brick flue stack attic loft pillar '+_k,tfchm)])
add12(_n,'Seating',[('tf_set','Painted settle with a striped wool cushion','sofa bench couch carved '+_k,tfset,PT)])
add12(_n,'Storage',[('tf_cup','Painted farm cupboard with plates and bowls','dresser hutch dishes kitchen carved '+_k,tfcup,PT),('tf_chs','Small carved chest with a rounded lid','trunk box vines iron '+_k,tfchs),('tf_sgs','Shelf of old books bound in leather','sagas library horn cup '+_k,tfsgs)][:2])
add12(_n,'Little things',[('tf_sgs','Shelf of old books bound in leather','sagas library horn cup '+_k,tfsgs),('tf_swt','Three knitted pullovers with patterned yokes','wool sweater pegs hall clothes winter '+_k,tfswt),('tf_tls','Turf-cutting tools on a rail','spade blade rake farm workshop '+_k,tftls)],'w')
add12(_n,'Art studio',[('tf_lom','Upright loom with hanging stones','weaving wool craft warp cloth '+_k,tflom)])
add12(_n,'Workshop',[('tf_frg','Forge with leather bellows and a hood','smithy blacksmith coal fire iron '+_k,tffrg),('tf_anv','Anvil on a block, with hammer and tongs','smithy blacksmith iron '+_k,tfanv)])
add12(_n,'Dishes',[('tf_ask','Lidded wooden bowls','carved food wood coopered '+_k,tfask)])
add12(_n,'Food',[('tf_sky','Vat of skyr with a ladle','dairy yogurt milk berries larder '+_k,tfsky),('tf_brd','Dark rye bread, butter and smoked trout','board fish supper '+_k,tfbrd)])
add12(_n,'Lamps',[('tf_lmp','Hanging brass oil lamp with a white shade','ceiling pendant light table '+_k,tflmp)],'c')
add12(_n,'Garden',[('tf_fsh','Rack of fish drying in the wind','dried cod stockfish yard frame '+_k,tffsh),('tf_rhu','Rhubarb patch','garden vegetable leaves red stalks yard '+_k,tfrhu),('tf_wod','Stack of driftwood logs','lumber beach timber yard '+_k,tfwod)])
add12(_n,'Water',[('tf_spr','Hot-spring pool ringed with stones','hot tub geothermal bath yard garden '+_k,tfspr)])
LAMP.update(tf_lmp=(2,2.0));SINK|={'tf_spr'};YARD7['tf_spr']='s';KEEP7.add('tf_spr')
KIT2+=KIT12[K106:]
