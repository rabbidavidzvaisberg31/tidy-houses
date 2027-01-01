"""Neoclassical: the great library's own things and a few pieces of pale stone."""
K87=len(KIT12);_k='neoclassical classical mansion library'
MAH=(.40,.20,.12);BRS=(.84,.66,.32);STN=(.93,.92,.89)
def lad8(H=5.35,L_=1.05,W=.48,n=17):   # reaches past the second row of shelves
    m=M();zt,zb=-L_/2,L_/2-.05;pt=lambda q:(zb+(zt-zb)*q,.10+(H-.10)*q);z1,y1=pt(0);z2,y2=pt(1);l=np.hypot(z2-z1,y2-y1);a=np.arctan2(z2-z1,y2-y1);at=lambda q,o:(pt(q)[1]-np.sin(a)*o*0,pt(q)[0]+o)
    for s in(-1,1):
        o=M();b8(o,'oak',.036,l,.095,0,l/2,0,MAH,r=.008);m.merge(o,(s*W/2,y1,z1),rx=a);T(m,'brass',[(s*W/2,y2-.05,z2+.01),(s*W/2,y2+.02,z2-.015),(s*W/2,y2+.032,z2-.045),(s*W/2,y2+.005,z2-.070)],.010,8,BRS,k=5)
        cX(m,'black',.060,.030,s*(W/2+.036),.060,z1+.018,DK4,n=26);cX(m,'brass',.030,.034,s*(W/2+.036),.060,z1+.018,BRS,n=18);b8(m,'brass',.012,.16,.050,s*(W/2+.014),.11,z1+.010,BRS,r=.003)
        Q=[(pt(q)[1],pt(q)[0]) for q in(.17,.18,.55,.92,.93)];T(m,'brass',[(s*(W/2+.03),y,z+(.05 if i in(0,4) else .13)) for i,(y,z) in enumerate(Q)],.012,9,BRS,k=3)
        for q in(.36,.55,.74):z,y=pt(q);b8(m,'brass',.010,.010,.11,s*(W/2+.03),y,z+.075,BRS,r=.002)
    for i in range(n):q=(.295*(i+1)-.02)/(H-.10);z,y=pt(q);b8(m,'oak',W-.03,.028,.125,0,y,z+.012,MAH,r=.006);b8(m,'brass',W-.10,.004,.020,0,y+.0155,z+.055,BRS,r=.001)
    return m
def drum():   # a round table with drawers all round, a leather top and three splayed legs
    m=M();R=.60;cy(m,'oak',R,.035,(0,.715,0),MAH,n=56);cy(m,'leather',R-.07,.004,(0,.750,0),(.22,.36,.28),n=56);ring(m,'brass',R-.066,.004,(0,.752,0),BRS,n=56,q=6);cy(m,'oak',R-.035,.135,(0,.580,0),MAH,n=56);cy(m,'oak',R-.02,.014,(0,.572,0),(.32,.16,.10),n=56)
    for i in range(8):
        a=2*pi*i/8;o=M()
        for x in(-.165,.165):b8(o,'brass',.004,.10,.004,x,0,.003,BRS,r=.001)
        for y in(-.05,.05):b8(o,'brass',.334,.004,.004,0,y,.003,BRS,r=.001)
        S(o,'brass',.013,(0,0,.016),BRS,n=10);m.merge(o,((R-.040)*np.sin(a),.648,(R-.040)*np.cos(a)),ry=a)
    L(m,'oak',[(0,.22),(.085,.22),(.10,.25),(.075,.29),(.055,.34),(.072,.42),(.085,.47),(.060,.52),(.12,.575),(0,.575)],(0,0,0),MAH,n=26)
    for i in range(3):
        a=2*pi*i/3+pi/6;p=lambda r,y:(r*np.sin(a),y,r*np.cos(a));lmb6(m,'oak',[p(.05,.27),p(.17,.26),p(.33,.15),p(.47,.055)],[.070,.062,.050,.040],[.045]*4,MAH,up=(np.cos(a),0,-np.sin(a)));L(m,'brass',[(0,0),(.022,0),(.022,.03),(.030,.05),(0,.055)],p(.48,0),BRS,n=14)
    return m
def pedc(H=1.05):   # a short fluted column to stand something on
    m=M();b8(m,'stone',.40,.07,.40,0,.035,0,STN,r=.006);L(m,'stone',[(0,.07),(.185,.07),(.19,.10),(.165,.12),(.16,.14),(.175,.16),(.155,.18),(0,.18)],(0,0,0),STN,n=40);n=16;a=np.linspace(0,2*pi,n*4+1);f=1-.07*np.sin((a*n/2)%pi)**.8;Y=np.linspace(.17,H-.13,5);P=[];
    P=np.array([[(r*q*np.cos(t),y,r*q*np.sin(t)) for t,q in zip(a,f)] for y,r in zip(Y,(.150,.149,.146,.141,.135))]);k,w=P.shape[:2];i=np.arange(k*w).reshape(k,w);A,B_,C_,D_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();V=P.reshape(-1,3);F=np.r_[np.c_[A,C_,B_],np.c_[A,D_,C_]];m.add('stone',V,F,V[:,:2],STN)
    L(m,'stone',[(0,H-.14),(.14,H-.14),(.15,H-.12),(.142,H-.105),(.18,H-.07),(.18,H-.06),(0,H-.06)],(0,0,0),STN,n=40);b8(m,'stone',.40,.06,.40,0,H-.03,0,STN,r=.005);return m
def urn8():   # a stone urn with two handles
    m=M();b8(m,'stone',.20,.05,.20,0,.025,0,STN,r=.004);L(m,'stone',[(0,.05),(.085,.05),(.08,.07),(.035,.11),(.032,.15),(.05,.17),(.13,.24),(.185,.36),(.19,.44),(.15,.50),(.125,.54),(.13,.58),(.175,.615),(.17,.63),(.13,.625),(.10,.60),(0,.56)],(0,0,0),STN,n=36)
    for s in(-1,1):T(m,'stone',[(s*.175,.42,0),(s*.245,.45,0),(s*.255,.55,0),(s*.19,.60,0),(s*.135,.575,0)],.014,9,STN,k=6)
    for i in range(18):a=2*pi*i/18;T(m,'stone',[(.055*np.cos(a),.175,.055*np.sin(a)),(.136*np.cos(a),.245,.136*np.sin(a)),(.180*np.cos(a),.33,.180*np.sin(a))],.008,5,STN,k=3)
    return m
def atl8():   # a big atlas lying open on a sloping stand
    m=M()
    for x in(-.36,.36):
        for z in(-.20,.20):b8(m,'oak',.045,.90 if z<0 else .80,.045,x,.45 if z<0 else .40,z,MAH,r=.005)
        b8(m,'oak',.03,.05,.36,x,.16,0,MAH,r=.004)
    b8(m,'oak',.70,.035,.38,0,.17,0,MAH,r=.004);[b8(m,'paper',.60,.045,.30,0,.21+.047*i,0,((.45,.18,.16),(.20,.32,.40),(.34,.36,.20))[i],r=.004,ry=.03*(i-1)) for i in range(3)]
    o=M();b8(o,'oak',.84,.03,.56,0,0,0,MAH,r=.006);b8(o,'oak',.84,.035,.022,0,.025,.27,MAH,r=.004);b8(o,'leather',.74,.012,.47,0,.021,0,(.36,.16,.12),r=.003)
    for s in(-1,1):
        x=np.linspace(0,.35,12);y=.030+.030*np.sin(np.clip(x/.35,0,1)*pi)**.7*(1-x/.5);z=np.array([-.22,.22]);P=np.array([[(s*q,h,w) for q,h in zip(x,y)] for w in z]);V=P.reshape(-1,3);i=np.arange(24).reshape(2,12);A,B_,C_,D_=i[0,:-1],i[0,1:],i[1,1:],i[1,:-1];F=np.r_[np.c_[A,B_,C_],np.c_[A,C_,D_]];F=F if np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])[1]>0 else F[:,::-1];o.add('paper',V,F,V[:,[0,2]],(.94,.90,.80))
        g=np.random.default_rng(3+s)
        for (cx,cz,r),c in zip(((.10,-.09,.050),(.21,-.05,.065),(.14,.09,.045),(.26,.10,.035)),((.62,.72,.50),(.86,.70,.46),(.80,.56,.48),(.60,.68,.76))):   # made-up islands
            t=np.linspace(0,2*pi,15)[:-1];rr=r*(1+.28*g.uniform(-1,1,14));h=np.interp(cx,x,y)+.004;Vv=np.array([(s*cx,h,cz)]+[(s*(cx+q*np.cos(u)),np.interp(cx+q*np.cos(u),x,y)+.0035,cz+q*np.sin(u)*.9) for q,u in zip(rr,t)]);Ff=np.array([[0,j+1,(j+1)%14+1] for j in range(14)]);Ff=Ff if np.cross(Vv[1]-Vv[0],Vv[2]-Vv[0])[1]>0 else Ff[:,::-1];o.add('paper',Vv,Ff,Vv[:,[0,2]],c)
    m.merge(o,(0,.89,0),rx=.24);return m
def stp8():   # library steps with a pole to hold on to
    m=M()
    for i in range(4):
        y=.24*(i+1);z=.30-.20*i;b8(m,'oak',.50,.030,.25,0,y,z,MAH,r=.007);b8(m,'leather',.40,.005,.17,0,y+.0165,z,(.22,.36,.28),r=.002)
        if i<3:b8(m,'oak',.44,.21,.016,0,y+.12,z-.10,(.44,.23,.14),r=.003)
    for s in(-1,1):
        o=M();b8(o,'oak',.030,1.16,.075,0,.58,0,MAH,r=.006);m.merge(o,(s*.235,.0,.385),rx=-.69);b8(m,'oak',.034,.96,.045,s*.235,.48,-.36,MAH,r=.005)
    L(m,'oak',[(0,0),(.024,0),(.020,.05),(.017,.40),(.022,.46),(.017,.52),(.017,1.05),(.026,1.10),(.032,1.14),(.022,1.18),(0,1.19)],(.235,.95,-.36),MAH,n=16);b8(m,'brass',.45,.012,.012,0,.45,-.36,BRS,r=.002);return m
def cry8(R=.46):   # strings of cut glass falling from a small crown to a wide ring, and gathered again below
    m=M();C=(.95,.97,1.);cy(m,'brass',.07,.025,(0,-.025,0),BRS);cy(m,'brass',.007,.32,(0,-.34,0),BRS,n=8);ring(m,'brass',.13,.010,(0,-.36,0),BRS,n=30,q=6);cy(m,'brass',.13,.004,(0,-.364,0),BRS,n=30);ring(m,'brass',R,.016,(0,-.98,0),BRS,n=54,q=7);ring(m,'brass',R-.02,.008,(0,-1.02,0),BRS,n=54,q=6)
    for i in range(4):a=pi*i/2+pi/4;T(m,'brass',[(.13*np.cos(a),-.36,.13*np.sin(a)),(R*np.cos(a),-.98,R*np.sin(a))],.005,6,BRS,k=2)
    n=36
    for i in range(n):
        a=2*pi*i/n;c,s=np.cos(a),np.sin(a);q=[(.13,-.37),(.17,-.56),(.27,-.80),(R,-.985)];T(m,'clear',[(r*c,y,r*s) for r,y in q],.0065,4,C,k=3)
        if i%2==0:q=[(R-.01,-1.03),(R*.86,-1.16),(R*.52,-1.28),(.03,-1.335)];T(m,'clear',[(r*c,y,r*s) for r,y in q],.0070,4,C,k=3);L(m,'clear',[(0,-.075),(.013,-.055),(.005,-.004),(0,0)],((R+.012)*c,-1.0,(R+.012)*s),C,n=6)
    for i in range(12):
        a=2*pi*i/12;x,z=(R+.075)*np.cos(a),(R+.075)*np.sin(a);T(m,'brass',[(R*np.cos(a),-.98,R*np.sin(a)),((R+.05)*np.cos(a),-1.01,(R+.05)*np.sin(a)),(x,-.965,z)],.006,6,BRS,k=4);L(m,'brass',[(0,0),(.014,0),(.030,.014),(.030,.018),(.012,.012),(0,.012)],(x,-.965,z),BRS,n=12);cy(m,'white',.011,.085,(x,-.952,z),(.97,.94,.86),n=9);S(m,'glow',.013,(x,-.845,z),sy=2.,n=9)
    L(m,'clear',[(0,-1.46),(.024,-1.43),(.040,-1.39),(.020,-1.35),(0,-1.34)],(0,0,0),C,n=14);return m
def map8():   # a chest with wide flat drawers for maps and prints
    m=M();W,H,D=1.24,.94,.86;b8(m,'oak',W,.06,D,0,.03,0,(.32,.16,.10),r=.006);b8(m,'oak',W-.02,H-.10,D-.03,0,.06+(H-.10)/2,-.005,MAH,r=.004);b8(m,'oak',W+.04,.035,D+.03,0,H-.018,0,MAH,r=.008);n=8;h=(H-.13)/n
    for i in range(n):
        y=.075+h*(i+.5);b8(m,'oak',W-.09,h-.014,.018,0,y,D/2-.012,(.44,.23,.14),r=.003)
        for s in(-1,1):b8(m,'brass',.13,.040,.006,s*.36,y,D/2+.002,BRS,r=.002);b8(m,'paper',.10,.024,.003,s*.36,y+.003,D/2+.006,(.94,.92,.85),r=.0005);T(m,'brass',[(s*.36-.045,y-.022,D/2+.003),(s*.36,y-.026,D/2+.026),(s*.36+.045,y-.022,D/2+.003)],.004,6,BRS,k=4)
    return m
def rou8():   # a plaster round with a wreath, for the wall
    m=M();C=(.95,.94,.90);L(m,'plas',[(0,0),(.36,0),(.36,.022),(.33,.035),(.30,.022),(.285,.012),(0,.012)],(0,0,0),C,n=56,rx=pi/2)
    for i in range(30):
        a=2*pi*i/30
        for s,r in((-1,.185),(1,.225)):o=M();u=np.linspace(-1,1,5);b8(o,'plas',.024,.070,.016,0,0,0,C,r=.007);m.merge(o,(r*np.sin(a),r*np.cos(a),.020),rz=-a-1.15 if s<0 else -a-1.9)
    ring(m,'plas',.205,.009,(0,0,.018),C,n=48,rx=pi/2,q=6);[S(m,'plas',.013,(.205*np.sin(a),.205*np.cos(a),.030),C,n=8) for a in np.linspace(0,2*pi,13)[:-1]];o=M();[leaf(o,(0,0,0),2*pi*i/8,.12,.10,.045,C,.6,'oval',4,ns=2,mat='plas') for i in range(8)];m.merge(o,(0,0,.016),rx=pi/2);S(m,'plas',.022,(0,0,.020),C,n=12);return m
_w=['#ffffff','#c98f60','#5a3524','#2b2523','#e9e4d6'];_s='Neoclassical'
add12(_s,'Storage',[('ne_lad','Tall rolling ladder for two rows of shelves','wheels brass books '+_k,lad8,_w),('ne_stp','Library steps with a pole','step stool books '+_k,stp8,_w),('ne_mch','Map chest with flat drawers','flat file prints drawings '+_k,map8,_w)])
add12(_s,'Tables',[('ne_drm','Round drum table with drawers','leather top '+_k,drum,_w),('ne_ped','Short stone column to stand things on','pedestal plinth marble '+_k,pedc)])
add12(_s,'Little things',[('ne_urn','Stone urn with two handles','vase marble '+_k,urn8,None)],'f')
add12(_s,'Tables',[('ne_atl','Atlas open on a stand','maps geography book lectern '+_k,atl8,None)])
add12(_s,'Lamps',[('ne_chd','Crystal chandelier with a crown and a basket','cut glass candles '+_k,cry8,None)],'c')
add12(_s,'Wall art',[('ne_rou','Plaster round with a wreath','relief medallion '+_k,rou8,None)],'w')
LAMP.update(ne_chd=(0,1.9))
KIT2+=KIT12[K87:]
