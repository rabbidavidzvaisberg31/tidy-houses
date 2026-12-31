"""For the turning garden tower: furniture with round corners and thin brass, and what its people make: perfume, kites, a model of a city, snow. Our own designs."""
from math import pi,sin,cos,sqrt
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K132=len(KIT12);_k='modern gulf dubai tower round curved '
WH=(.93,.92,.90);BR=(.95,.74,.36);DK=(.09,.08,.08);SN=(.96,.98,1.);ST=(.80,.74,.66);WD=(.62,.46,.32);SA=(.86,.76,.58);BL=(.16,.46,.66)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def rr(w,h,r,cx=0,cy_=0,n=5):   # outline of a rounded box
    o=[]
    for a0,sx,sy in((0,1,1),(pi/2,-1,1),(pi,-1,-1),(1.5*pi,1,-1)):
        for i in range(n+1):a=a0+pi/2*i/n;o.append((cx+sx*(w/2-r)+r*cos(a),cy_+sy*(h/2-r)+r*sin(a)))
    return o
def put(m,mat,P,F,C):   # adds a closed body and turns it the right way out
    v=(P[F[:,0]]*np.cross(P[F[:,1]],P[F[:,2]])).sum();F=F if v>0 else F[:,::-1];U=np.stack([P[:,0]+P[:,2]*.5,P[:,1]+P[:,2]*.5],1);m.add(mat,P,F,U,C)
def arc(m,mat,R,a0,a1,prof,C,Rc=0.,n=28,round_=.05):   # an outline (distance outward, height) led along a circle, its ends rounded off
    q=np.array(prof,float);k=len(q);c=q.mean(0);A=np.linspace(a0,a1,n);P=[]
    for i,a in enumerate(A):
        e=min(a-a0,a1-a)*R;s=1. if e>=round_ else .72+.28*sqrt(max(0,1-(1-e/round_)**2));o=c+(q-c)*s;P+=[((R+u)*sin(a),y,(R+u)*cos(a)-Rc) for u,y in o]
    for i in(0,n-1):o=c;P.append(((R+o[0])*sin(A[i]),o[1],(R+o[0])*cos(A[i])-Rc))
    F=[]
    for i in range(n-1):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;F+=[(a,b,b+k),(a,b+k,a+k)]
    for j in range(k):F+=[(n*k,(j+1)%k,j),(n*k+1,(n-1)*k+j,(n-1)*k+(j+1)%k)]
    put(m,mat,np.array(P),np.array(F),C)
def flute(m,mat,r,h,y,C,n=26,rb=None,x=0,z=0):   # a drum of upright round staves
    cy(m,mat,r-.012,h,(x,y+h/2,z),C,32)
    for i in range(n):a=2*pi*i/n;cy(m,mat,pi*r/n*.98,h,(x+(r-.008)*cos(a),y+h/2,z+(r-.008)*sin(a)),C,8)
def oval(a,b,y0,y1,m,mat,C,n=44,e=2.6,r=.012):
    o=[(np.sign(cos(t))*abs(cos(t))**(2/e)*a,np.sign(sin(t))*abs(sin(t))**(2/e)*b) for t in np.linspace(0,2*pi,n,endpoint=False)];P=[];F=[]
    L_=[(r,y0),(0,y0+r),(0,y1-r),(r,y1)]
    for i_,y in L_:P+=[(x*(1-i_/a),y,z*(1-i_/b)) for x,z in o]
    P+=[(0,y0,0),(0,y1,0)]
    for l in range(3):
        for j in range(n):p,q=l*n+j,l*n+(j+1)%n;F+=[(p,q,q+n),(p,q+n,p+n)]
    for j in range(n):F+=[(4*n,(j+1)%n,j),(4*n+1,3*n+j,3*n+(j+1)%n)]
    put(m,mat,np.array(P),np.array(F),C)
def sofa(R=2.15,w=1.62,arm=0):   # a long curved sofa; the back is one soft roll
    m=M();a=w/R;Rc=R*cos(a*.0)-.10
    arc(m,'black',R,-a+.06,a-.06,rr(.62,.09,.03,.02,.055),DK,Rc,30)
    arc(m,'velvet',R,-a,a,rr(.92,.22,.07,0,.20),WH,Rc,40,.09)
    for i in range(3):
        g=2*a/3;arc(m,'velvet',R-.10,-a+i*g+.004,-a+(i+1)*g-.004,rr(.70,.15,.055,0,.375),WH,Rc,16,.06)
    arc(m,'velvet',R+.36,-a+.02,a-.02,rr(.24,.46,.11,0,.50,7),WH,Rc,40,.14)
    o=M();o.merge(m,(0,0,0),pi);m=o
    for x,y_,t,c in((-1.02,.60,.5,(.93,.80,.52)),(-.70,.58,.25,(.70,.62,.50)),(1.05,.60,-.5,(.50,.62,.66))):
        q=M();BW(q,'linen',.44,.42,.13,(0,0,0),c,r=.05,seg=.1,puff=.04);m.merge(q,(x,y_+.02,-.02-(x*x)*-.10-.13),t*.5,1.,-.22)
    return m
def tub_(h=.72):   # an armchair like a cup that turns on its foot
    m=M();L(m,'brass',[(0,0),(.29,0),(.29,.012),(.05,.022),(.04,.16),(0,.16)],(0,0,0),BR,36);arc(m,'velvet',.32,-2.25,2.25,rr(.13,h-.20,.06,0,.20+(h-.20)/2-.02,6),WH,0,44,.16);o=M();o.merge(m,(0,0,0),pi);m=o
    L(m,'velvet',[(0,.16),(.30,.16),(.335,.19),(.335,.36),(.31,.42),(.22,.445),(0,.45)],(0,0,0),WH,36);o=M();BW(o,'velvet',.40,.30,.12,(0,0,0),(.92,.82,.60),r=.05,seg=.1,puff=.035);m.merge(o,(0,.58,-.16),0,1.,-.2);return m
def ctab():   # smoked round glass over a fluted brass drum, a stone disk beside it
    m=M();flute(m,'brass',.24,.31,0,BR,30);cy(m,'clear',.46,.016,(0,.328,0),(1,1,1),48);cy(m,'brass',.075,.010,(0,.341,0),BR,24);flute(m,'smooth',.13,.44,0,ST,20,x=.50,z=.26);cy(m,'stone',.25,.03,(.50,.455,.26),(1,1,1),40);return m
def dtab():
    m=M()
    for x in(-.52,.52):flute(m,'brass',.23,.70,.015,BR,28,x=x);cy(m,'brass',.27,.016,(x,.008,0),BR,36)
    oval(1.18,.54,.715,.750,m,'stone',(1,1,1),56);return m
def chair():
    m=M()
    for s in(-1,1):rod(m,'brass',(s*.17,.42,.17),(s*.21,.0,.21),.011,BR);rod(m,'brass',(s*.17,.42,-.15),(s*.20,.0,-.22),.011,BR)
    L(m,'velvet',[(0,.405),(.21,.405),(.245,.425),(.245,.455),(.20,.478),(0,.485)],(0,0,0),WH,32);arc(m,'velvet',.235,pi-1.45,pi+1.45,rr(.052,.27,.025,0,.655,5),WH,0,30,.10)
    for a in(-1.1,0,1.1):x,z=-.235*sin(a),-.235*cos(a);rod(m,'brass',(x*.93,.43,z*.93),(x,.56,z),.010,BR)
    return m
def bed(w=1.78):
    m=M();l=2.05;b_(m,'black',w-.30,.10,l-.40,0,.05,.02,DK,.01);BW(m,'velvet',w+.10,.20,l+.06,(0,.20,.02),WH,r=.07,seg=.2);BW(m,'cotton',w,.22,l-.02,(0,.40,.03),(.96,.95,.93),r=.07,seg=.16,puff=.02)
    n=11;W_=w+.50
    for i in range(n):x=-W_/2+W_*(i+.5)/n;h=1.02+.22*(1-abs(2*(i+.5)/n-1)**2.2);BW(m,'velvet',W_/n-.006,h,.12,(x,h/2+.04,-l/2-.07),WH,r=.05,seg=.2)
    BW(m,'linen',w+.05,.075,l*.62,(0,.505,.40),(.90,.86,.78),r=.035,seg=.12,puff=.014)
    for x in(-w/4-.01,w/4+.01):
        o=M();BW(o,'cotton',w/2-.08,.15,.44,(0,0,0),(.97,.96,.94),r=.06,seg=.1,puff=.04);m.merge(o,(x,.575,-l/2+.30),0,1.,.20)
    o=M();BW(o,'linen',.62,.30,.13,(0,0,0),(.86,.66,.34),r=.05,seg=.1,puff=.035);m.merge(o,(0,.66,-l/2+.56),0,1.,-.42);return m
def nst():
    m=M();flute(m,'white',.215,.44,.02,WH,30);cy(m,'brass',.205,.02,(0,.01,0),BR,32);cy(m,'brass',.232,.012,(0,.466,0),BR,40);cy(m,'stone',.228,.018,(0,.481,0),(1,1,1),40);return m
def ringl(m,R,y,x=0,z=0,t=(0,0)):   # one ring of light, tilted a little, on three wires
    f=lambda a,r=R:(x+r*cos(a),y+t[0]*r*cos(a)+t[1]*r*sin(a),z+r*sin(a));A=np.linspace(0,2*pi,49)
    for q,mt,C,w in((R,'brass',BR,.016),(R-.017,'glow',(1,.93,.80),.012)):K_ring(m,mt,[f(a,q) for a in A[:-1]],w,C)
    for a in(.3,2.4,4.5):p=f(a);rod(m,'black',p,(x*.2,1.18,z*.2),.0022,DK,4)
def K_ring(m,mat,Q,r,C,n=8):
    Q=np.array(Q);k=len(Q);c=Q.mean(0);P=[];F=[]
    for i in range(k):
        t=Q[(i+1)%k]-Q[i-1];t/=np.linalg.norm(t);o=Q[i]-c;o/=np.linalg.norm(o);u=np.cross(t,o);P+=[Q[i]+r*(o*cos(a)+u*sin(a)) for a in np.linspace(0,2*pi,n,endpoint=False)]
        for j in range(n):p,q=i*n+j,i*n+(j+1)%n;w=k*n;F+=[(p,q,(q+n)%w),(p,(q+n)%w,(p+n)%w)]
    put(m,mat,np.array(P)-0,np.array(F),C)
def chd():
    m=M();ringl(m,.52,.16,0,0,(.05,.02));ringl(m,.36,.44,.10,.05,(-.08,.05));ringl(m,.22,.68,-.06,-.05,(.10,-.08));L(m,'brass',[(0,1.16),(.10,1.16),(.11,1.18),(.11,1.20),(0,1.20)],(0,0,0),BR,28);return m
def pend():   # five glass drops
    m=M();L(m,'brass',[(0,.66),(.17,.66),(.18,.675),(.18,.70),(0,.70)],(0,0,0),BR,32)
    for i,(x,z,h) in enumerate(((0,0,.0),(.13,.05,.17),(-.10,.10,.11),(-.07,-.12,.23),(.09,-.11,.30))):rod(m,'brass',(x,h+.13,z),(x,.67,z),.004,BR,5);S(m,'clear',.062,(x,h+.065,z),(1,1,1),1.05,16);S(m,'glow',.030,(x,h+.065,z),(1,.92,.78),1.1,10);L(m,'brass',[(0,h+.112),(.026,h+.112),(.026,h+.145),(0,h+.145)],(x,0,z),BR,12)
    return m
def cons():   # a low cabinet with two rounded doors of upright staves
    m=M();w,h,d=1.62,.74,.42;b_(m,'black',w-.20,.07,d-.10,0,.035,0,DK,.006);b_(m,'white',w,h-.10,d-.03,0,.07+(h-.10)/2,-.015,WH,.02);b_(m,'stone',w+.03,.028,d+.03,0,h-.014,0,(1,1,1),.010);z=d/2-.03
    for s in(-1,1):
        W_=w/2-.03;x=s*(W_/2+.006);b_(m,'white',W_,h-.15,.018,x,.075+(h-.13)/2,z+.010,WH,.004)
        for i in range(20):cy(m,'white',.0185,h-.16,(x-W_/2+.022+(W_-.044)*i/19,.075+(h-.13)/2,z+.018),WH,10)
        b_(m,'brass',.016,.30,.024,s*.040,.40,z+.052,BR,.006)
    return m
def perf():   # a perfume maker's table: steps full of small bottles round the place where one sits
    m=M();r=rnd(132);cols=[(.92,.66,.26),(.86,.48,.30),(.72,.80,.42),(.90,.80,.56),(.56,.72,.80),(.80,.52,.66),(.62,.44,.26)];R=.95;Rc=.62
    arc(m,'oak',R-.12,pi-1.12,pi+1.12,rr(.62,.035,.012,-.0,.735),WD,-Rc,40,.03)
    for i,(o,y) in enumerate(((.0,.80),(.13,.91),(.26,1.02),(.39,1.13))):
        q=R-.16+o*.86;arc(m,'oak',q,pi-1.10,pi+1.10,rr(.125,.018,.006,0,y),WD,-Rc,36,.02);arc(m,'oak',q+.055,pi-1.10,pi+1.10,rr(.016,y-.72,.006,0,.72+(y-.72)/2),WD,-Rc,36,.02)
        n=int(2.1*q/.080)
        for k in range(n):
            a=pi-1.05+2.10*(k+.5)/n;x,z=q*sin(a),q*cos(a)+Rc;h=.052+.018*((k*7+i)%3)/2
            if (k*5+i*3)%11==0:continue
            c=cols[(k*3+i*5)%7];L(m,'gloss',[(.021,y+.009),(.021,y+.009+h),(.008,y+.012+h)],(x,0,z),c,7);L(m,'black',[(.010,y+.010+h),(.010,y+.028+h),(0,y+.028+h)],(x,0,z),DK,6)
    for a in(-1.02,-.45,.45,1.02):x,z=R*.88*sin(pi+a),R*.88*cos(pi+a)+Rc;rod(m,'brass',(x,.72,z),(x*1.03,0,z-.02),.016,BR,10)
    c0=(0,.753,-.26);L(m,'clear',[(0,0),(.045,0),(.05,.01),(.05,.06),(.018,.10),(.016,.15),(.022,.16)],(.0,.755,-.17),(1,1,1),18);cy(m,'gloss',.044,.035,(0,.777,-.17),(.93,.72,.30),16)
    for i in range(7):rod(m,'white',(-.20+.012*i,.76,-.12),(-.26+.028*i,.90,-.20),.003,(1,1,1),4)
    cy(m,'ceramic',.035,.06,(-.17,.785,-.13),(.30,.45,.50),16);return m
def kites():   # three kites hung on a wall, tails hanging
    m=M();z0=.02
    def flat(P,C,z):P=np.array([(x,y,z) for x,y in P],float);n=len(P);F=np.array([(0,i,i+1) for i in range(1,n-1)]);v=np.cross(P[1]-P[0],P[2]-P[0])[2];F=F if v>0 else F[:,::-1];m.add('paper',np.r_[P,P-[0,0,.003]],np.r_[F,F[:,::-1]+n],np.r_[P[:,:2],P[:,:2]],C)
    def dia(cx,cy_,w,h,c,rot):
        f=lambda x,y:(cx+x*cos(rot)-y*sin(rot),cy_+x*sin(rot)+y*cos(rot));T_,B_,L_,R_,O=(0,h*.36),(0,-h*.64),(-w/2,0),(w/2,0),(0,0)
        for q,C in(((T_,L_,O),c[0]),((T_,O,R_),c[1]),((L_,B_,O),c[2]),((O,B_,R_),c[0])):flat([f(*p) for p in q],C,z0)
        rod(m,'bamboo',(*f(*T_),z0+.006),(*f(*B_),z0+.006),.004,WD,5);rod(m,'bamboo',(*f(*L_),z0+.006),(*f(*R_),z0+.006),.004,WD,5);P=[]
        for i in range(9):x,y=f(*B_);P.append((x+.05*sin(i*1.1+w*9)*(i>0),y-.075*i,z0))
        T(m,'cord',P,.004,5,(.9,.9,.88))
        for i in(2,4,6,8):x,y,_=P[i];flat([(x,y),(x-.05,y+.026),(x-.05,y-.026)],c[i//2%3],z0+.002);flat([(x,y),(x+.05,y+.026),(x+.05,y-.026)],c[i//2%3],z0+.002)
    dia(-.55,.42,.62,.80,((.90,.26,.18),(.96,.66,.16),(.98,.93,.84)),.14);dia(.12,.58,.52,.66,((.10,.42,.66),(.20,.66,.70),(.98,.93,.84)),-.10);dia(.70,.36,.58,.74,((.94,.62,.10),(.62,.20,.42),(.98,.93,.84)),-.24);return m
def spool():   # a rack of string on big wooden reels, and rolled paper
    m=M();w=.95
    for s in(-1,1):b_(m,'oak',.03,.95,.30,s*(w/2-.015),.475,0,WD,.006)
    b_(m,'oak',w-.06,.025,.30,0,.10,0,WD,.004);b_(m,'oak',w-.06,.025,.30,0,.935,0,WD,.004)
    for j,y in enumerate((.40,.70)):
        rod(m,'steel',(-w/2,y,0),(w/2,y,0),.008,(.7,.7,.7),8)
        for i in range(5):
            x=-w/2+.13+(w-.26)*i/4;c=[(.90,.26,.18),(.96,.66,.16),(.10,.42,.66),(.20,.62,.42),(.94,.93,.88)][(i+j*2)%5]
            for s in(-1,1):cy(m,'oak',.085,.012,(x+s*.055,y,0),WD,20,rz=pi/2)
            cy(m,'cord',.068,.098,(x,y,0),c,20,rz=pi/2)
    for i in range(6):cy(m,'paper',.026,w-.16,((i%2)*.02-.01,.150+.05*(i//3),-.09+.075*(i%3)),[(.96,.66,.16),(.90,.26,.18),(.20,.66,.70),(.98,.95,.88),(.62,.20,.42),(.10,.42,.66)][i],12,rz=pi/2)
    return m
def city():   # a table with the model of a city by the sea, towers that light up
    m=M();r=rnd(7);w,d=1.70,1.15;b_(m,'white',w,.10,d,0,.80,0,WH,.012)
    for x in(-1,1):
        for z in(-1,1):b_(m,'brass',.045,.75,.045,x*(w/2-.08),.375,z*(d/2-.08),BR,.004)
    b_(m,'brass',w-.12,.02,.02,0,.12,d/2-.08,BR,.003);b_(m,'brass',w-.12,.02,.02,0,.12,-d/2+.08,BR,.003)
    b_(m,'gloss',w-.06,.012,.30,0,.853,d/2-.18,BL,.003);b_(m,'matte',w-.06,.016,d-.36,0,.854,-.15,SA,.003);k=0
    for i in range(12):
        for j in range(5):
            x=-w/2+.13+(w-.26)*i/11+r.uniform(-.02,.02);z=-d/2+.10+.145*j+r.uniform(-.015,.015);c=np.exp(-((x-.12)/.30)**2-((z+.18)/.26)**2);h=.05+.10*r.uniform(0,1)+.32*c*r.uniform(.5,1.)
            if (i*3+j)%7==3:cy(m,'leafm',.035,.012,(x,.868,z),(.24,.42,.20),10);continue
            k+=1;q=r.randint(0,4);t=r.uniform(.030,.048);C=[(.95,.94,.92),(.88,.84,.78),(.72,.78,.82),(.90,.80,.62)][k%4]
            if q==0:cy(m,'white',t*.8,h,(x,.862+h/2,z),C,16)
            elif q==1:
                n=max(4,int(h/.03))
                for e in range(n):
                    o=M();b_(o,'white',2*t*.8,h/n-.002,2*t*.8,0,0,0,C,.003);m.merge(o,(x,.862+h*(e+.5)/n,z),e*1.3/n,1.)
            else:b_(m,'white',2*t*.8,h*.7,2*t,x,.862+h*.35,z,C,.003);b_(m,'white',2*t*.5,h*.3,2*t*.6,x,.862+h*.85,z,C,.003)
            if k%3==0:cy(m,'glow',.006,.012,(x,.862+h+.006,z),(1,.86,.55),6)
    for i in range(5):o=M();b_(o,'white',.05,.012,.018,0,0,0,(1,1,1),.004);b_(o,'white',.020,.012,.012,-.005,.011,0,(1,1,1),.003);m.merge(o,(-.62+.30*i,.866,d/2-.13-.05*(i%2)),.4*(i%3)-.3,1.)
    return m
def scope():   # a telescope on three wooden legs
    m=M();top=(0,1.18,0)
    for i in range(3):a=pi/2+i*2*pi/3;p=(.40*cos(a),0,.40*sin(a));rod(m,'oak',(top[0]+.05*cos(a),1.16,.05*sin(a)),p,.017,WD,10);rod(m,'brass',(p[0]*1.0,.05,p[2]),(p[0]*1.02,0,p[2]*1.02),.019,BR,10);rod(m,'brass',(0,.62,0),(p[0]*.53,.62,p[2]*.53),.006,BR,6)
    cy(m,'brass',.055,.05,(0,1.17,0),BR,24);cy(m,'brass',.022,.10,(0,1.24,0),BR,16);o=M()
    cy(o,'white',.055,.62,(0,0,.10),WH,28,rx=pi/2);[cy(o,'brass',.060,.03,(0,0,z),BR,28,rx=pi/2) for z in(-.20,.10,.40)];cy(o,'brass',.064,.09,(0,0,.45),BR,28,rx=pi/2);cy(o,'black',.052,.004,(0,0,.493),DK,24,rx=pi/2);cy(o,'brass',.030,.20,(0,0,-.30),BR,20,rx=pi/2);cy(o,'black',.022,.06,(0,0,-.42),DK,16,rx=pi/2);cy(o,'brass',.014,.26,(0,.080,-.12),BR,12,rx=pi/2);[rod(o,'brass',(0,.05,z),(0,.08,z),.005,BR,6) for z in(-.20,-.04)]
    m.merge(o,(0,1.30,0),0,1.,-.42);return m
def heap(m,w,d,h,x=0,z=0,s=0,C=SN,mat='matte',n=26):   # soft lying snow
    r=rnd(40+s);k=r.uniform(0,6,6);P=[(x,h*(.92+.08*sin(k[0])),z)];F=[]
    for i in range(1,9):
        t=i/8
        for j in range(n):a=2*pi*j/n;q=t*(1+.13*sin(a*2+k[1])+.08*sin(a*3+k[2])+.04*sin(a*5+k[3]));P.append((x+w/2*q*cos(a),h*max(0,(cos(t*pi)+1)/2)*(1+.12*sin(a*3+k[4]+t*3)),z+d/2*q*sin(a)))
    for j in range(n):F.append((0,1+(j+1)%n,1+j))
    for i in range(7):
        for j in range(n):p,q=1+i*n+j,1+i*n+(j+1)%n;F+=[(p,q,q+n),(p,q+n,p+n)]
    P=np.array(P);F=np.array(F);N=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where((N[:,1]<0)[:,None],F[:,::-1],F);m.add(mat,P,F,P[:,[0,2]],C)
def snow():
    m=M();heap(m,1.62,1.20,.42,0,0,1);heap(m,.62,.50,.20,.66,.42,2)
    for x,z,q in((-.60,.50,.075),(-.44,.58,.065),(-.52,.52,.0),(-.70,.62,.055)):S(m,'matte',.07 if q==0 else q,(x,(.17 if q==0 else q),z),SN,1,14)
    o=M();rod(o,'oak',(0,0,0),(0,.86,0),.014,WD,10);rod(o,'oak',(-.07,.86,0),(.07,.86,0),.014,WD,8);b_(o,'gloss',.26,.30,.014,0,-.10,0,(.84,.22,.16),.006);m.merge(o,(.30,.40,.10),.4,1.,.10,-.16);return m
def ice():   # a bench of clear ice with a sheepskin on it
    m=M();w,d=1.35,.46
    for s in(-1,1):b_(m,'clear',.26,.36,d-.06,s*(w/2-.22),.18,0,(.86,.95,1.),.012)
    b_(m,'clear',w,.12,d,0,.42,0,(.86,.95,1.),.016)
    r=rnd(3)
    for i in range(26):S(m,'white',.006+.004*r.uniform(),(r.uniform(-w/2+.05,w/2-.05),.42+r.uniform(-.045,.045),r.uniform(-d/2+.04,d/2-.04)),(1,1,1),1,6)
    BW(m,'wool',.74,.06,d+.06,(-.06,.512,0),(.95,.93,.88),r=.03,seg=.06,puff=.02);return m
def sled():
    m=M()
    for s in(-1,1):T(m,'steel',[(s*.17,.02,-.44),(s*.17,.02,0),(s*.17,.02,.30),(s*.17,.07,.44),(s*.17,.20,.50),(s*.15,.27,.44)],.011,8,(.75,.76,.78));[rod(m,'oak',(s*.17,.02,z),(s*.17,.20,z),.012,WD,8) for z in(-.32,0,.28)]
    for i in range(5):b_(m,'oak',.072,.018,.96,-.17+.085*i,.215,0,WD,.006)
    for z in(-.32,0,.28):b_(m,'oak',.40,.024,.04,0,.195,z,WD,.004)
    T(m,'cord',[(-.15,.27,.44),(-.10,.12,.66),(.0,.02,.74),(.10,.12,.66),(.15,.27,.44)],.007,6,(.84,.22,.16));return m
def fall():   # a wall of dark stone with water running down it into a trough
    m=M();r=rnd(9);w,h=1.90,2.55;b_(m,'smooth',w,h,.10,0,h/2,-.16,(.20,.21,.22),.004)
    for j in range(15):
        x=-w/2+.02
        while x<w/2-.05:q=min(r.uniform(.22,.52),w/2-.02-x);t=r.uniform(.020,.055);b_(m,'slate',q-.004,.150,t,x+q/2,.30+.15*(j+.5)-.0,-.11+t/2-.002,tuple(np.array((.62,.62,.62))*r.uniform(.75,1.15)),.004);x+=q
    b_(m,'brass',w+.06,.05,.24,0,h+.025,-.10,BR,.006)
    for i in range(38):x=-w/2+.05+(w-.10)*i/37;q=r.uniform(.6,1.);T(m,'water',[(x,h-.0,.005),(x+.006*sin(i),h*.7,-.030),(x-.006*sin(i*2),h*.4,-.022),(x,.24,-.010)],.0075*q,5,(.9,.97,1.))
    for z,t in((-.20,.03),(.20,.03)):b_(m,'smooth',w+.10,.26,t,0,.13,z,(.24,.25,.26),.006)
    for s in(-1,1):b_(m,'smooth',.03,.26,.43,s*(w/2+.05),.13,0,(.24,.25,.26),.006)
    b_(m,'smooth',w+.06,.03,.38,0,.015,0,(.20,.21,.22),.002);b_(m,'gloss',w+.04,.012,.37,0,.205,0,(.12,.26,.30),.002)
    for i in range(22):cy(m,'smooth',r.uniform(.03,.06),.03,(r.uniform(-w/2+.05,w/2-.05),.212,r.uniform(.05,.15)),tuple(np.array((.72,.68,.62))*r.uniform(.7,1.1)),10)
    return m
def aqua():   # a round fish tank as high as a door
    m=M();r=rnd(5);R=.62;H=2.30;y0=.42;flute(m,'white',R+.02,y0-.04,.02,WH,44);cy(m,'brass',R+.045,.05,(0,y0+.005,0),BR,56);cy(m,'brass',R+.045,.05,(0,H,0),BR,56);flute(m,'white',R+.0,.20,H+.02,WH,44);cy(m,'glow',R-.05,.012,(0,H-.035,0),(.80,.94,1.),40)
    L(m,'clear',[(R,y0+.03),(R,H-.02)],(0,0,0),(1,1,1),56);L(m,'matte',[(R-.02,y0+.03),(R-.04,y0+.07),(.30,y0+.13),(0,y0+.17)],(0,0,0),(.93,.86,.70),36)
    cy(m,'brass',.03,H-y0,(0,(H+y0)/2,0),(.30,.36,.38),10);cor=[(.92,.42,.36),(.96,.70,.30),(.70,.42,.66),(.40,.66,.60),(.94,.60,.62)]
    for i in range(22):   # corals: fans of short arms, round cushions, tall weed
        a=i*2.4;q=.12+.40*((i*7)%10)/10;x,z=q*cos(a),q*sin(a);b=y0+.09+.06*(1-q/.6);c=cor[i%5]
        if i%3==0:
            for k in range(6):t=a+k*1.05;h=r.uniform(.16,.34);T(m,'matte',[(x,b,z),(x+.05*cos(t),b+h*.55,z+.05*sin(t)),(x+.08*cos(t+.4),b+h,z+.08*sin(t+.4))],.014,5,c)
        elif i%3==1:S(m,'matte',r.uniform(.06,.10),(x,b+.02,z),c,.75,9)
        else:
            for k in range(4):t=k*1.6;h=r.uniform(.5,1.05);T(m,'leafm',[(x+.02*cos(t),b,z+.02*sin(t)),(x+.05*cos(t)+.03,b+h*.35,z+.04),(x+.02,b+h*.7,z-.04+.04*sin(t)),(x+.05*sin(t),b+h,z)],.010,4,(.30,.56,.30))
    fc=[(.98,.58,.12),(.98,.86,.20),(.20,.50,.90),(.95,.95,.96),(.90,.30,.30)]
    for i in range(24):   # fish
        a=i*2.1+.3;q=.22+.30*((i*3)%7)/7;y=y0+.36+(H-y0-.60)*((i*5)%24)/24;o=M();c=fc[i%5];s=.034+.012*(i%3);S(o,'gloss',s,(0,0,0),c,1,8);P=np.array([(0,0,-s*1.3),(0,s*.8,-s*2.6),(0,-s*.8,-s*2.6)]);o.add('gloss',np.r_[P,P],np.array([(0,1,2),(3,5,4)]),np.zeros((6,2)),c,np.r_[np.tile((1.,0,0),(3,1)),np.tile((-1.,0,0),(3,1))])
        for e in(-1,1):S(o,'black',.004,(e*s*.55,s*.15,s*1.25),DK,1,4)
        P_,F_,U_,C_,N_=o.p['gloss'][0];o.p['gloss'][0]=(P_*[.48,.95,1.7],F_,U_,C_,None);m.merge(o,(q*cos(a),y,q*sin(a)),-a+(pi if i%2 else 0),1.)
    return m
def robo():   # a delivery robot: a box on wheels with a round light, no face
    m=M();BW(m,'gloss',.50,.62,.50,(0,.50,0),WH,r=.09,seg=.2);b_(m,'black',.40,.30,.012,0,.60,.252,DK,.02);cy(m,'glow',.055,.008,(0,.60,.262),(.55,.90,1.),24,rx=pi/2);b_(m,'brass',.51,.02,.51,0,.30,0,BR,.05)
    for x in(-1,1):
        for z in(-1,0,1):cy(m,'rubber',.095,.055,(x*.225,.095,z*.18),(.10,.10,.10),20,rz=pi/2);cy(m,'steel',.045,.058,(x*.225,.095,z*.18),(.7,.7,.7),16,rz=pi/2)
    rod(m,'black',(-.18,.80,-.18),(-.18,1.24,-.18),.006,DK,6);S(m,'glow',.018,(-.18,1.25,-.18),(1,.62,.20),1,10);b_(m,'steel',.36,.012,.34,0,.816,.02,(.8,.8,.8),.02);b_(m,'card',.24,.14,.20,.02,.892,.02,(.78,.62,.42),.004);return m
def vase():
    m=M()
    for x,z,P in((-.20,0,[(0,0),(.08,0),(.12,.05),(.135,.16),(.10,.28),(.045,.36),(.035,.46),(.05,.50),(.042,.50),(.028,.46),(.03,.38),(0,.38)]),(.06,.06,[(0,0),(.07,0),(.13,.07),(.13,.14),(.07,.21),(.04,.23),(.045,.25),(.035,.25),(.02,.22),(0,.22)]),(.26,-.03,[(0,0),(.05,0),(.06,.03),(.055,.30),(.075,.60),(.07,.605),(.048,.31),(0,.30)])):L(m,'brass',P,(x,0,z),BR,32)
    for i in range(5):a=i*1.3;T(m,'bamboo',[(.26,.30,-.03),(.26+.05*cos(a),.75,-.03+.05*sin(a)),(.26+.16*cos(a),1.05+.05*(i%3),-.03+.14*sin(a))],.004,5,(.86,.74,.52));[S(m,'wool',.014,(.26+(.10+.02*k)*cos(a),.90+.045*k,-.03+(.09+.02*k)*sin(a)),(.95,.88,.74),1,6) for k in range(5)]
    return m
def mirr():   # a tall mirror with a round top, light behind its rim
    m=M();w,h=.72,1.70;R=w/2;n=24;P=[(-R,0),(R,0)]+[(R*cos(a),h-R+R*sin(a)) for a in np.linspace(0,pi,n)];Q=np.array([(x,y,.030) for x,y in P]);c=np.array([[0,h*.5,.030]]);k=len(Q);F=np.array([(k,i,(i+1)%k) for i in range(k)]);m.add('mirror',np.r_[Q,c],F,np.r_[Q[:,:2],c[:,:2]],(1,1,1),np.tile((0,0,1.),(k+1,1)))
    E=[(x,y,.024) for x,y in P];
    for a,b in zip(E,E[1:]+E[:1]):rod(m,'brass',a,b,.016,BR,8)
    G_=[(x*.93,.03+(y)*.965,.006) for x,y in P]
    for a,b in zip(G_,G_[1:]+G_[:1]):rod(m,'glow',a,b,.007,(1,.92,.78),5)
    return m
_n='Gulf tower';_1=['#ffffff'];_c=['#e6ddcf','#c9a06a','#2f6f78','#7d8f6a','#b5533a','#5a5f8a','#8a4a5c']
add12(_n,'Seating',[('gy_sof','Long curved sofa','couch velvet lounge '+_k,sofa,_c),('gy_arm','Round armchair that turns','tub chair swivel velvet '+_k,tub_,_c),('gy_chr','Dining chair with a round back','kitchen chair brass velvet '+_k,chair,_c),('gy_ice','Bench of ice with a sheepskin','snow room spa cold frozen seat '+_k,ice,_1)])
add12(_n,'Tables',[('gy_tab','Glass table on a brass drum','coffee table side '+_k,ctab,_1),('gy_din','Oval stone table on brass drums','dining kitchen table marble '+_k,dtab,_1),('gy_nst','Round nightstand','bedside side table drum '+_k,nst,_c)])
add12(_n,'Beds',[('gy_bed','Bed with a tall soft headboard','double bed bedroom velvet '+_k,bed,_c)])
add12(_n,'Storage',[('gy_con','Low cabinet with rounded staves','sideboard console buffet tv '+_k,cons,_c)])
add12(_n,'Lamps',[('gy_chd','Three rings of light','ceiling lamp chandelier '+_k,chd,_1),('gy_pen','Five glass drops','ceiling lamp pendant '+_k,pend,_1)],'c')
add12(_n,'Workshop',[('gy_prf','Perfume maker’s table','bottles scents organ desk '+_k,perf,_1),('gy_spl','Rack with kite string and paper','spool reel thread craft '+_k,spool,_1)])
add12(_n,'Play',[('gy_cty','Model of a city by the sea','architecture towers table hobby '+_k,city,_1),('gy_sld','Wooden sled','snow winter toboggan '+_k,sled,_1),('gy_snw','Heap of snow with a shovel','snow room winter snowballs '+_k,snow,_1)])
add12(_n,'Electronics',[('gy_scp','Telescope on wooden legs','stars moon astronomy '+_k,scope,_1),('gy_rob','Delivery robot','parcel cart machine '+_k,robo,_1)])
add12(_n,'Little things',[('gy_vas','Three brass vases with dry grass','decor flowers '+_k,vase,_1),('gy_aqu','Tall round aquarium','fish tank coral sea '+_k,aqua,_1),('gy_fal','Wall of water','fountain waterfall stone '+_k,fall,_1)])
add12(_n,'Wall art',[('gy_kit','Three paper kites','kite toy flying '+_k,kites,_1),('gy_mir','Tall mirror with a round top','looking glass light '+_k,mirr,_1)],'w')
LAMP.update(gy_chd=(-1.0,1.5),gy_pen=(-.62,1.1),gy_aqu=(2.1,.7),gy_mir=(.9,.35))
KIT2+=KIT12[K132:]
