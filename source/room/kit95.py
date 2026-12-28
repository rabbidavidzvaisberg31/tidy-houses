"""For the geodesic dome: seats that follow a circle, a bowl chair, lamps on long cords, shelves and glass in triangles."""
from math import sin,cos,pi
_T0=T;_S0=S
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def S(m,mat,c,r,C=(1,1,1),n=16):return _S0(m,mat,r,c,C,n=n)
K95=len(KIT12);_k='geodesic dome triangle 1970s seventies '
_WK=(.80,.58,.36);_WD=(.62,.42,.26);_CH=(.86,.86,.86)
def _swp(m,mat,prof,a0,a1,n,C,wob=0,per=.28,Rm=2.2,caps=1):   # a closed outline (radius, height) swept round the y axis; wob: soft channels across it
    P0=np.array(prof,float);k=len(P0);A=np.linspace(a0,a1,n);c=P0.mean(0);V=[]
    for a in A:
        f=1-wob*abs(cos(pi*(a-a0)*Rm/per))**6 if wob else 1.;q=c+(P0-c)*f;V+=[(r*sin(a),y,-r*cos(a)) for r,y in q]
    V=np.array(V);F=[]
    for i in range(n-1):
        for j in range(k):p,q=i*k+j,i*k+(j+1)%k;F+=[[p,q,q+k],[p,q+k,p+k]]
    F=np.array(F);T0=V[F];nn=np.cross(T0[:,1]-T0[:,0],T0[:,2]-T0[:,0]);am=(a0+a1)/2;j=np.array([V[i*k:(i+1)*k].mean(0) for i in range(n)]);o=T0.mean(1)-j[np.minimum(F.min(1)//k,n-1)]
    if (nn*o).sum()<0:F=F[:,::-1]
    N=smooth(V,F);U=np.stack([np.repeat(A*Rm,k),np.tile(np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))],n)],1);m.add(mat,V,F,U,C,N)
    if caps:
        for i,s in((0,-1),(n-1,1)):
            R_=V[i*k:(i+1)*k];cc=R_.mean(0);Q=np.vstack([R_,cc]);a=A[i];nr=np.array([cos(a),0,sin(a)])*s;G=np.array([[k,j,(j+1)%k] for j in range(k)]);t=np.cross(Q[G[0][1]]-Q[G[0][0]],Q[G[0][2]]-Q[G[0][0]]);G=G if t@nr>0 else G[:,::-1];m.add(mat,Q,G,Q[:,:2],C,np.tile(nr,(k+1,1)))
def _rr(r0,r1,y0,y1,q=.05,n=4):   # an outline with round corners
    O=[]
    for cx_,cy_,a in((r1-q,y1-q,0),(r0+q,y1-q,90),(r0+q,y0+q,180),(r1-q,y0+q,270)):O+=[(cx_+q*cos((a+90*i/n)*pi/180),cy_+q*sin((a+90*i/n)*pi/180)) for i in range(n+1)]
    return O
def dmsof(h=44):   # a long sofa that follows a circle: put it round a fire
    m=M();o=M();a=h*pi/180;R=1.72;_swp(o,'oak',_rr(R+.10,R+.80,0,.09,.012,1),-a+.03,a-.03,28,(.17,.11,.08));_swp(o,'linen',_rr(R,R+.92,.09,.24,.03,2),-a,a,40,(.90,.90,.90))
    n=max(2,round(2*a*(R+.45)/.78))
    for i in range(n):
        b=-a+2*a*i/n+.006;c_=-a+2*a*(i+1)/n-.006;_swp(o,'linen',_rr(R-.015,R+.66,.24,.44,.065,4),b,c_,34,(1,1,1),wob=.045,per=.13,Rm=R+.35);_swp(o,'linen',_rr(R+.62,R+.90,.24,.80,.10,4),b,c_,34,(.97,.97,.97),wob=.05,per=.13,Rm=R+.75)
    for s,c_ in((-.62,(.95,.70,.28)),(-.36,(.42,.25,.16)),(.55,(.80,.38,.20))):
        g=s*a/(44*pi/180);cush(o,.42,.42,.13,(0,0,0),C=c_,puff=.05) if 0 else (lambda q:(cush(q,.42,.42,.13,(0,0,0),C=c_,puff=.05),o.merge((lambda t:(t.merge(q,(0,0,0),rx=-.34),t)[1])(M()),((R+.55)*sin(g),.655,-(R+.55)*cos(g)),ry=-g)))(M())
    z=(R+.92+R*cos(a))/2;m.merge(o,(0,0,z));return m
def dmpap():   # a deep round cushion in a bowl of cane
    m=M();o=M();b=M();n=30;R=.50;f=lambda r:.02+.30*(r/R)**2   # height of the bowl at radius r
    for i in range(20):a=2*pi*i/20;T(b,'bamboo',[(r*cos(a),f(r),r*sin(a)) for r in np.linspace(.07,R,7)],.007,_WK)
    for r,t in((R,.017),(R-.015,.010),(.36,.009),(.21,.009),(.07,.012)):T(b,'bamboo',[(r*cos(2*pi*i/n),f(r),r*sin(2*pi*i/n)) for i in range(n+1)],t,_WK)
    q=[(r,f(r)+.012) for r in np.linspace(0,R-.02,9)]+[(R+.015,f(R)+.045),(R+.01,f(R)+.10),(R-.045,f(R)+.13)]+[(r,f(r)+.135-.02*abs(cos(r*17))) for r in np.linspace(R-.10,.03,14)]+[(0,.135)];L(b,'velvet',q,n=44)
    for i in range(10):
        a=2*pi*i/10
        for r in(.18,.33):S(b,'velvet',(r*cos(a+r),f(r)+.128,r*sin(a+r)),.012,(.80,.80,.80)) if 0 else None
    m.merge(b,(0,.33,.02),rx=.42)
    for r0,r1,y0,y1 in((.33,.20,.012,.20),(.20,.30,.20,.355)):   # the foot: a waist of cane
        for i in range(16):a=2*pi*i/16;d=.32;T(m,'bamboo',[(r0*cos(a),y0,r0*sin(a)),(r1*cos(a+d),y1,r1*sin(a+d))],.008,_WK)
    for r,y,t in((.335,.014,.014),(.20,.20,.013),(.30,.35,.014)):T(m,'bamboo',[(r*cos(2*pi*i/24),y,r*sin(2*pi*i/24)) for i in range(25)],t,_WK)
    return m
def _ball(m,x,y,z,R,C,g=(1.,.86,.62)):   # an openwork ball of thin wooden slats, a warm globe inside
    S(m,'glow',(x,y,z),R*.52,g)
    for i in range(12):a=2*pi*i/12;T(m,'oak',[(x+R*sin(t)*cos(a),y+R*cos(t),z+R*sin(t)*sin(a)) for t in np.linspace(.12,pi-.12,13)],.006,C)
    for t in(.12,.62,1.12,pi/2,pi-1.12,pi-.62,pi-.12):T(m,'oak',[(x+R*sin(t)*cos(2*pi*i/28),y+R*cos(t),z+R*sin(t)*sin(2*pi*i/28)) for i in range(29)],.006,C)
def dmpnd(l=3.2,R=.30):   # one big openwork ball on a long cord
    m=M();L(m,'black',[(0,0),(.055,0),(.05,-.03),(.012,-.045),(0,-.045)][::-1],n=20);T(m,'black',[(0,-.04,0),(0,-l+2*R-.01,0)],.004,(.2,.2,.2));L(m,'black',[(0,-l+2*R-.05),(.03,-l+2*R-.05),(.02,-l+2*R+.02),(0,-l+2*R+.02)],n=14);_ball(m,0,-l+R,0,R,_WD);return m
def dmpn3():   # three smaller ones at different heights
    m=M();L(m,'oak',[(0,0),(.16,0),(.16,-.03),(0,-.03)][::-1],n=32,C=_WD)
    for a,l,R in((.3,2.15,.17),(2.4,2.75,.21),(4.5,3.35,.15)):
        x,z=.10*cos(a),.10*sin(a);X_,Z_=.30*cos(a),.30*sin(a);T(m,'black',[(x,-.03,z),(X_,-.55,Z_),(X_,-l+2*R,Z_)],.0035,(.2,.2,.2));_ball(m,X_,-l+R,Z_,R,_WD)
    return m
def dmspl():   # a wooden cable spool laid on its side makes a table
    m=M()
    for y in(0,.44):
        L(m,'pine',[(0,y),(.47,y),(.47,y+.045),(0,y+.045)],n=44,C=(.80,.62,.42))
        for i in range(-3,4):w=2*np.sqrt(max(0,.462**2-(i*.125+.0625)**2));w>.1 and i<3 and X(m,'pine',w,.0015,.006,(0,y+.0462,i*.125+.0625),(.30,.20,.12),r=0)
    for i in range(14):a=2*pi*i/14;o=M();X(o,'pine',.082,.395,.022,(0,.2425,.205),(.72,.54,.36) if i%2 else (.80,.61,.41),r=.004);m.merge(o,(0,0,0),ry=a)
    for i in range(4):a=2*pi*i/4+.4;cy(m,'steel',.018,.010,(.31*cos(a),.485,.31*sin(a)),n=6)
    L(m,'steel',[(.045,.485),(.075,.485),(.075,.489),(.045,.489)][::-1],n=24);cy(m,'black',.045,.002,(0,.4855,0),(.10,.08,.07),n=20);return m
def _tri(m,a,b,c,z0,z1,t,C):   # an open box with three sides
    P=[np.array(q,float) for q in(a,b,c)];g=sum(P)/3
    for i in range(3):
        p,q=P[i],P[(i+1)%3];d=q-p;l=np.hypot(*d);n=np.array([-d[1],d[0]])/l;n=n if n@(g-p)>0 else -n;w=[p,q,q+(g-q)/np.linalg.norm(g-q)*t*2,p+(g-p)/np.linalg.norm(g-p)*t*2]
        for A,B,nn in((w[0],w[1],-n),(w[3],w[2],n)):
            V=np.array([(*A,z0),(*B,z0),(*B,z1),(*A,z1)]);F=np.array([[0,1,2],[0,2,3]]);N3=np.array([*nn,0]);F=F if np.cross(V[1]-V[0],V[2]-V[0])@N3>0 else F[:,::-1];m.add('oak',V,F,V[:,[0,2]] if abs(d[0])>abs(d[1]) else V[:,[1,2]],C,np.tile(N3,(4,1)))
        V=np.array([(*k,z1) for k in w]);F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(V[1]-V[0],V[2]-V[0])[2]>0 else F[:,::-1];m.add('oak',V,F,V[:,:2],C,np.tile((0,0,1.),(4,1)))
def dmshl():   # six triangles make a six-sided shelf
    m=M();R=.62;h=[(R*cos(pi*i/3),R*sin(pi*i/3)) for i in range(6)];D=.24
    for i in range(6):_tri(m,(0,0),h[i],h[(i+1)%6],.002,D,.016,_WD);V=np.array([(0,0,.004),(*h[i],.004),(*h[(i+1)%6],.004)]);m.add('oak',V,np.array([[0,1,2]]),V[:,:2],(.46,.31,.20),np.tile((0,0,1.),(3,1)))
    fl=-R*sin(pi/3)+.034   # things on the level boards: the bottom row, and the ones that hang over the middle line
    for x,w,l,c_ in((-.12,.030,.22,(.74,.30,.18)),(-.085,.036,.25,(.86,.66,.28)),(-.045,.028,.20,(.34,.42,.28)),(-.012,.034,.23,(.88,.82,.68))):X(m,'card',w,l,.16,(x,fl+l/2,.11),c_,r=.003)
    L2=M();L(L2,'ceramic',[(0,0),(.045,0),(.075,.05),(.070,.10),(.030,.14),(.036,.17),(.026,.17),(.022,.14),(0,.12)],n=28,C=(.72,.42,.26));m.merge(L2,(.10,fl,.12))
    for s in(-1,1):
        y0=.034;x=s*.31;o=M()
        if s<0:L(o,'ceramic',[(0,0),(.055,0),(.075,.075),(.066,.075),(.05,.02),(0,.02)],n=26,C=(.88,.84,.74));cy(o,'soil',.064,.01,(0,.06,0),n=20);[lf9(o,[(0,.065,0),(.07*cos(a),.15,.05*sin(a)),(.13*cos(a),.12 if k%2 else .18,.07*sin(a))],.03) if 0 else T(o,'leafm',[(0,.065,0),(.05*cos(a),.15,.04*sin(a)),(.10*cos(a),.15+.03*(k%2),.06*sin(a))],.006,(.36,.52,.26)) for k in range(9) for a in(k*.7,)]
        else:S(o,'ceramic',(0,.062,0),.062,(.84,.60,.24));S(o,'ceramic',(.115,.036,.02),.036,(.72,.34,.20)) if 0 else None
        m.merge(o,(x,y0,.12))
    return m
def dmsun():   # colored glass in triangles, hung before a window
    m=M();s=.60;h=s*sin(pi/3);Cs=[(.93,.62,.16),(.80,.30,.14),(.96,.80,.40),(.42,.58,.30),(.30,.50,.62)];n=4;P=lambda i,j:np.array([(i+j/2)/n*s-s/2,j/n*h-h/2]);k=0
    for j in range(n):
        for i in range(n-j):
            for q in([P(i,j),P(i+1,j),P(i,j+1)],[P(i+1,j),P(i+1,j+1),P(i,j+1)])[:2 if i<n-j-1 else 1]:
                g=sum(q)/3;c_=Cs[(k*2+j)%5];k+=1
                for z,nz in((.013,1),(.007,-1)):V=np.array([(*(g+(v-g)*.985),z) for v in q]);F=np.array([[0,1,2]]);F=F if nz>0 else F[:,::-1];m.add('gloss',V,F,V[:,:2],c_,np.tile((0,0,float(nz)),(3,1)))
    for a in range(n):
        for p,q in((P(0,a),P(n-a,a)),(P(a,0),P(a,n-a)),(P(n-a,0),P(0,n-a))):T(m,'black',[(*p,.010),(*q,.010)],.0045 if a else .009,(.30,.29,.28))
    t=P(0,n);T(m,'brass',[(t[0],t[1],.01),(t[0],t[1]+.16,.01)],.002);S(m,'brass',(t[0],t[1]+.165,.008),.008);return m
def dmmod():   # a model of a dome made of sticks, on a round board
    import vault as _v
    m=M();cy(m,'oak',.19,.018,(0,0,0),(.42,.28,.18),n=40);D=_v.Dome(0,0,.165,.03,.185,2,.3);E=D.edges();T_=set()
    for a,b,_ in E:
        if min(a[1],b[1])<.016:a,b=[np.array((q[0],max(q[1],.02),q[2])) for q in(a,b)]
        T(m,'pine',[tuple(a),tuple(b)],.0028,(.88,.70,.48));T_|={tuple(np.round(a,4)),tuple(np.round(b,4))}
    for q in T_:S(m,'ceramic',q,.0062,(.78,.36,.20))
    return m
def dmpln():   # a builder's drawing: the dome from the side and from above
    m=M();W,H=.92,.66;[X(m,'oak',w,h,.026,(x,y,.013),(.45,.30,.19),r=.004) for w,h,x,y in((W,.03,0,H/2-.015),(W,.03,0,-H/2+.015),(.03,H-.06,-W/2+.015,0),(.03,H-.06,W/2-.015,0))]
    X(m,'paper',W-.05,H-.05,.004,(0,0,.008),(.95,.92,.84),r=0);import vault as _v
    D=_v.Dome(0,0,.19,.02,.19,3,.31);c_=(.22,.30,.42)
    def ln(a,b,w=.0016):
        d=np.array(b)-np.array(a);l=np.hypot(*d)
        if l<.004:return
        n=np.array([-d[1],d[0]])/l*w;V=np.array([(*(np.array(a)-n),.0112),(*(np.array(b)-n),.0112),(*(np.array(b)+n),.0112),(*(np.array(a)+n),.0112)]);m.add('paper',V,np.array([[0,1,2],[0,2,3]]),V[:,:2],c_,np.tile((0,0,1.),(4,1)))
    for a,b,nn in D.edges():
        ln((a[0]+.21,a[2]*1.),(b[0]+.21,b[2]*1.))
        if nn[2]>-.05:ln((a[0]-.21,a[1]-.08),(b[0]-.21,b[1]-.08))
    ln((-.42,-.085),(0.,-.085),.0025);[ln((.21+.212*cos(2*pi*i/40),.212*sin(2*pi*i/40)),(.21+.212*cos(2*pi*(i+1)/40),.212*sin(2*pi*(i+1)/40))) for i in range(40)]
    for x in(-.40,-.02):ln((x,-.13),(x,-.15))
    ln((-.40,-.14),(-.02,-.14),.0010);return m
_F=['#c98a2c','#b5542a','#7a7a35','#5b3a26','#e6d8b8','#8c3f2a','#3f6a66','#3f5a78'];_W=['#ffffff','#e0b98c','#a87452','#6b4a38','#2f2a27']
add12('Geodesic dome','Seating',[('dm_sof','Long curved sofa','couch round conversation pit curved bend channel '+_k,dmsof,_F),('dm_so2','Short curved sofa','couch loveseat round curved bend channel '+_k,lambda:dmsof(24),_F),('dm_pap','Round bowl chair of cane','chair cushion rattan bamboo round bowl lounge '+_k,dmpap,_F)])
add12('Geodesic dome','Tables',[('dm_spl','Table from a cable spool','coffee table wooden spool reel cable upcycled '+_k,dmspl,_W)])
add12('Geodesic dome','Lamps',[('dm_pnd','Openwork ball on a long cord','pendant hanging lamp high ceiling slats globe '+_k,dmpnd,_W),('dm_pn3','Three openwork balls on long cords','pendant hanging lamp chandelier high ceiling slats globe '+_k,dmpn3,_W)],'c')
add12('Geodesic dome','Storage',[('dm_shl','Six triangles of shelves','wall shelf hexagon triangle display books '+_k,dmshl,_W)],'w')
add12('Geodesic dome','Wall art',[('dm_sun','Triangle of colored glass','stained glass suncatcher window hanging '+_k,dmsun),('dm_pln','Drawing of a dome','plan blueprint drawing builder picture '+_k,dmpln)],'w')
add12('Geodesic dome','Little things',[('dm_mod','Stick model of a dome','model toy sticks building '+_k,dmmod)])
LAMP.update(dm_pnd=(0,1.8),dm_pn3=(0,1.8))
KIT2+=KIT12[K95:]
