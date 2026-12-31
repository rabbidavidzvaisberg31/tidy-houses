"""For the container house in Berlin: a concrete table-tennis table for the yard, the city's two street foods, the little heat station that brings hot water in from the street, and a big painted wall. Our own designs, no brands."""
from math import pi,sin,cos
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
K135=len(KIT12);_k='berlin germany city '
CO=(.60,.59,.56);ST=(.42,.44,.46);BK=(.02,.02,.022);WH=(.88,.87,.84);RDX=(.55,.03,.02);CU=(.62,.30,.16)
def pingc():   # a slab of cast concrete on two thick feet, with a net of steel plate
    m=M();L_,W_=2.74,1.525;b_(m,'concr',W_,.09,L_,0,.715,0,CO,.012)
    for s in(-1,1):b_(m,'concr',.98,.67,.17,0,.335,s*.80,CO,.015);b_(m,'concr',1.10,.05,.30,0,.025,s*.80,CO,.01)
    for s in(-1,1):b_(m,'gloss',.02,.002,L_-.02,s*(W_/2-.016),.7612,0,WH,0);b_(m,'gloss',W_-.05,.002,.02,0,.7612,s*(L_/2-.016),WH,0)
    b_(m,'gloss',.006,.002,L_-.06,0,.7612,0,WH,0)
    b_(m,'steel',W_+.02,.012,.012,0,.905,0,ST,.002);b_(m,'steel',W_+.02,.012,.012,0,.775,0,ST,.002)
    for i in range(37):b_(m,'steel',.010,.13,.006,-W_/2+.02+i*(W_-.04)/36,.84,0,ST,0)
    for s in(-1,1):b_(m,'steel',.05,.16,.012,s*(W_/2-.02),.835,0,ST,.002)
    for x,z,a,C in((.42,.92,.5,RDX),(-.38,-.86,2.4,BK)):   # two bats and a ball
        o=M();cy(o,'gloss',.074,.008,(0,.0045,0),(.5,.32,.17),22);cy(o,'gloss',.076,.005,(0,.0110,0),C,22);b_(o,'gloss',.030,.018,.10,0,.010,.115,(.50,.30,.15),.004);m.merge(o,(x,.762,z),a)
    S(m,'gloss',.020,(.14,.782,.60),(.86,.42,.05),n=10);return m
def curry():   # a paper tray with sliced sausage in red sauce under yellow powder, fries and a wooden fork
    m=M();PA=(.86,.82,.72);w,d,h=.19,.115,.032
    b_(m,'paint',w-.03,.004,d-.03,0,.004,0,PA,0)
    P=[(-w/2,h,-d/2),(w/2,h,-d/2),(w/2,h,d/2),(-w/2,h,d/2)];q=[(-w/2+.015,.003,-d/2+.015),(w/2-.015,.003,-d/2+.015),(w/2-.015,.003,d/2-.015),(-w/2+.015,.003,d/2-.015)]
    import numpy as np
    for i in range(4):
        a,b,c,e=(np.array(v,float) for v in(q[i],q[(i+1)%4],P[(i+1)%4],P[i]));n=np.cross(b-a,e-a);n/=np.linalg.norm(n)
        for s,F in((1,[[0,1,2],[0,2,3]]),(-1,[[0,2,1],[0,3,2]])):m.add('paint',np.array([a,b,c,e])+n*.0007*s,np.array(F),np.zeros((4,2)),np.tile(PA,(4,1)),np.tile(n*s,(4,1)))
    r=np.random.RandomState(4)
    for i in range(9):x,z=-.062+.022*(i%4)+r.uniform(-.004,.004),-.030+.026*(i//4);o=M();cy(o,'gloss',.0135,.018,(0,0,0),(.40,.13,.05),14);cy(o,'gloss',.0128,.0008,(0,.0094,0),(.66,.33,.20),14);m.merge(o,(x,.016+.003*(i%3),z),r.uniform(0,3),1.,r.uniform(-.35,.35),r.uniform(-.35,.35))
    for x,z,R in((-.055,-.022,.026),(-.028,-.006,.030),(-.006,-.026,.022),(-.045,.012,.020),(-.012,.014,.019)):S(m,'gloss',R,(x,.026,z),(.42,.028,.012),.36,14)
    for i in range(70):x,z=r.normal(-.03,.018),r.normal(-.006,.014);b_(m,'paint',.0022,.0012,.0022,x,.0375+.001*r.rand()-abs(x+.03)*.10,z,(.80,.50,.05),0)
    for i in range(22):o=M();b_(o,'gloss',.0085,.0085,r.uniform(.045,.070),0,0,0,(.80,.52,.14),.001);m.merge(o,(.050+r.uniform(-.022,.022),.012+.0016*i*.9,r.uniform(-.018,.018)),r.uniform(0,3.1),1.,r.uniform(-.2,.2),0)
    o=M();b_(o,'oak',.012,.002,.075,0,0,0,(.72,.54,.32),0);[b_(o,'oak',.0028,.002,.022,x,0,-.046,(.72,.54,.32),0) for x in(-.0045,0,.0045)];m.merge(o,(-.075,.045,.022),.9,1.,.45,0);return m
def doner():   # a quarter of a round flat loaf, toasted, full of sliced meat and salad, in a paper bag
    m=M();import numpy as np;r=np.random.RandomState(7);BR=(.66,.40,.17);A=pi/2;R=.125
    def wedge(y0,y1,C,b=.010):
        n=12;top=[(0,0)]+[(R*sin(A*i/n),R*cos(A*i/n)) for i in range(n+1)];P=[];N=[];F=[]
        for (y,s) in((y1,1),(y0,-1)):
            k=len(P);P+=[(x,y-(b if j else 0)*0,z) for j,(x,z) in enumerate(top)];N+=[(0,s,0)]*len(top);F+=[[k,k+i,k+i+1] if s>0 else [k,k+i+1,k+i] for i in range(1,len(top)-1)]
        for i in range(len(top)):
            a,c=top[i],top[(i+1)%len(top)];d=np.array([c[0]-a[0],0,c[1]-a[1]]);q=np.array([-d[2],0,d[0]]);q=q/(np.linalg.norm(q)+1e-9);mid=np.array([(a[0]+c[0])/2,0,(a[1]+c[1])/2]);q=q if q@(mid-np.array([R*.42,0,R*.42]))>0 else -q;k=len(P);P+=[(a[0],y0,a[1]),(c[0],y0,c[1]),(c[0],y1,c[1]),(a[0],y1,a[1])];N+=[tuple(q)]*4
            t=np.cross(np.array(P[k+1])-P[k],np.array(P[k+2])-P[k]);F+=[[k,k+1,k+2],[k,k+2,k+3]] if t@q>0 else [[k,k+2,k+1],[k,k+3,k+2]]
        m.add('paint',np.array(P,float),np.array(F),np.zeros((len(P),2)),np.tile(C,(len(P),1)),np.array(N,float))
    wedge(.004,.020,BR);wedge(.056,.074,BR)
    for i in range(46):x,z=r.uniform(.006,.09),r.uniform(.006,.09);a=np.hypot(x,z);x,z=(x,z) if a<R-.008 else (x*.8,z*.8);C=[(.30,.13,.06),(.36,.17,.08),(.55,.66,.24),(.50,.06,.04),(.78,.74,.66),(.38,.07,.20)][i%6];o=M();b_(o,'gloss',r.uniform(.018,.034),.004,r.uniform(.010,.018),0,0,0,C,.001);m.merge(o,(x,r.uniform(.024,.054),z),r.uniform(0,3),1.,r.uniform(-.6,.6),r.uniform(-.6,.6))
    for i in range(16):x,z=r.uniform(.012,.075),r.uniform(.012,.075);b_(m,'paint',.0028,.0014,.0018,x,.0747,z,(.90,.82,.60),0)   # sesame
    for i in range(5):S(m,'gloss',.010,(.004,.030+.006*(i%2),.014+.018*i),(.86,.84,.76),.7,8);S(m,'gloss',.010,(.014+.018*i,.032+.006*(i%2),.004),(.86,.84,.76),.7,8)
    wedge(.0005,.003,(.90,.89,.85));o=M()
    n=12   # the paper round the outside of the curve
    P=[];N=[];F=[]
    for i in range(n+1):t=A*i/n;s_,c_=sin(t),cos(t);P+=[((R+.004)*s_,.0005,(R+.004)*c_),((R+.007)*s_,.062+.004*(i%2),(R+.007)*c_)];N+=[(s_,0,c_)]*2
    for i in range(n):a=2*i;F+=[[a,a+2,a+3],[a,a+3,a+1]]
    P=np.array(P);N=np.array(N,float);F=np.array(F);m.add('paint',P,F,np.zeros((len(P),2)),np.tile((.90,.89,.85),(len(P),1)),N);m.add('paint',P-N*.0012,F[:,::-1],np.zeros((len(P),2)),np.tile((.82,.81,.77),(len(P),1)),-N)
    o.merge(m,(0,0,.06),pi*1.25);return o
def heatst():   # hot water comes in from the street, warms the water of the house and goes back
    m=M();b_(m,'steel',.98,1.28,.025,0,0,.0125,(.62,.64,.65),.004)
    b_(m,'gloss',.24,.62,.20,-.22,.06,.155,(.10,.12,.13),.02);[b_(m,'steel',.245,.010,.205,-.22,-.21+.09*i,.155,ST,0) for i in range(7)]   # the plates where the heat crosses over
    def pipe(pts,C,r=.021):
        for a,b in zip(pts,pts[1:]):rod(m,'gloss',a,b,r,C,10)
        for p in pts[1:-1]:S(m,'gloss',r*1.25,p,C,1.,10)
    HOT,RET=(.50,.045,.03),(.05,.14,.36);z=.10
    pipe([(-.40,1.05,z),(-.40,.31,z),(-.33,.31,z)],HOT);pipe([(-.40,-.56,.01),(-.40,-.56,z),(-.40,-.19,z),(-.33,-.19,z)],RET)
    pipe([(-.11,.31,z),(.10,.31,z),(.10,1.05,z)],HOT);pipe([(-.11,-.19,z),(.26,-.19,z),(.26,1.05,z)],RET)
    pipe([(.26,-.02,z),(.40,-.02,z),(.40,1.05,z)],(.45,.24,.12),.016)
    for x,y in((-.40,.48),(-.40,-.42),(.10,.48),(.26,.46)):   # a valve with a lever, and a dial above some
        S(m,'brass',.034,(x,y,z),(.55,.38,.14),1.,12);b_(m,'gloss',.085,.014,.020,x+.03,y,z+.040,(.50,.04,.03),.003)
    for x,y in((-.10,.45),(.40,.20),(.10,.40)):
        cy(m,'steel',.040,.030,(x,y,z+.012),ST,20,rx=pi/2);cy(m,'gloss',.035,.002,(x,y,z+.0285),WH,20,rx=pi/2);b_(m,'gloss',.004,.026,.002,x+.004,y+.006,z+.031,BK,0)
    rod(m,'gloss',(-.10,.45,z),(-.10,.31,z),.008,HOT,8)
    cy(m,'gloss',.066,.13,(.26,.16,z+.035),(.10,.26,.16),18,rx=pi/2);cy(m,'gloss',.050,.03,(.26,.16,z+.115),BK,18,rx=pi/2)   # the pump
    b_(m,'gloss',.22,.15,.06,.33,-.40,.055,(.80,.80,.78),.012);b_(m,'gloss',.10,.045,.004,.30,-.375,.086,(.10,.20,.14),0);[cy(m,'gloss',.009,.005,(.39,-.365-.03*i,.087),(.2,.2,.21),10,rx=pi/2) for i in range(3)]   # the controller
    b_(m,'gloss',.13,.09,.07,-.40,-.31,z+.02,(.78,.77,.73),.01);b_(m,'gloss',.085,.030,.003,-.40,-.295,z+.0565,(.55,.60,.55),0);return m   # the meter
def mural(w=3.0,h=1.7):   # big simple shapes that run over the edge, painted straight on boards
    m=M();import numpy as np;b_(m,'paint',w,h,.03,0,0,.015,(.86,.74,.52),0);z=[.0305]
    def poly(pts,C):
        q=[(min(w/2,max(-w/2,x)),min(h/2,max(-h/2,y))) for x,y in pts];P=np.array([(x,y,z[0]) for x,y in q]);A=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]));P=P if A>0 else P[::-1];n=len(P)
        m.add('paint',P,np.array([[0,i,i+1] for i in range(1,n-1)]),np.zeros((n,2)),np.tile(C,(n,1)),np.tile((0,0,1.),(n,1)));z[0]+=.0014
    def disc(x,y,r,C,a0=0,a1=2*pi,n=48):poly([(x+r*cos(a0+(a1-a0)*i/n),y+r*sin(a0+(a1-a0)*i/n)) for i in range(n+(a1-a0<6))]+([(x,y)] if a1-a0<3 else []),C)
    def arch(x,y,r,t,C,C2):disc(x,y,r,C,0,pi);disc(x,y,r-t,C2,0,pi)
    BG=(.86,.74,.52);poly([(-1.5,-.85),(-.35,-.85),(.35,.85),(-1.5,.85)],(.06,.30,.32));poly([(.35,-.85),(1.5,-.85),(1.5,.15)],(.62,.10,.05));disc(.62,.28,.44,(.86,.44,.05));disc(-.80,-.85,.92,(.88,.82,.70),0,pi);disc(-.80,-.85,.70,(.62,.10,.05),0,pi);disc(-.80,-.85,.48,(.88,.82,.70),0,pi);disc(-.80,-.85,.26,(.03,.05,.12),0,pi)
    for i in range(6):poly([(-.05+.13*i,-.85),(.02+.13*i,-.85),(.32+.13*i,-.20),(.25+.13*i,-.20)],(.03,.05,.12))
    disc(1.5,.85,.62,(.03,.05,.12),pi,1.5*pi);disc(1.5,.85,.40,(.62,.34,.42),pi,1.5*pi);disc(-1.02,.44,.20,(.86,.44,.05));disc(-1.02,.44,.20,(.88,.82,.70),pi/2,1.5*pi);return m
def board():   # the same painted boards out of doors, on two posts set in the ground
    m=M();m.merge(mural(),(0,1.12,-.015),0);b_(m,'paint',3.0,1.7,.02,0,1.12,-.026,(.42,.36,.28),0)
    for s in(-1,1):b_(m,'steel',.08,2.05,.08,s*1.05,1.025,-.08,BK,.004)
    for y in(.50,1.74):b_(m,'steel',2.6,.06,.04,0,y,-.055,BK,.004)
    return m
_n='Upcycled';_1=['#ffffff']
add12(_n,'Outdoors',[('bl_ttp','Concrete table-tennis table','ping pong park yard game bats ball '+_k,pingc,_1),('bl_brd','Painted board wall on two posts','mural abstract painting colorful street yard fence screen '+_k,board,_1)])
add12(_n,'Food',[('bl_cur','Sliced sausage with curry sauce and fries','currywurst street snack lunch '+_k,curry,_1),('bl_don','Döner in toasted flat bread','doner kebab sandwich turkish street snack lunch salad '+_k,doner,_1)])
add12(_n,'Heating and cooling',[('bl_hst','Heat station for hot water from the street','district heating heat exchanger pipes pump meter mechanical boiler plumbing '+_k,heatst,_1)],'w')
add12(_n,'Wall art',[('bl_mur','Big painted wall of simple shapes','mural abstract mural painting colorful street '+_k,mural,_1)],'w')
KIT2+=KIT12[K135:]
