"""Furniture and things for a 1930s flat in Tel Aviv: light wood with round corners, painted tube, terrazzo and enamel, things for the beach and the roof. Our own plain designs; no designer's piece is copied and nothing carries writing."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K145=len(KIT12);_cy0=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=24,rx=0,rz=0):return _cy0(m,mat,r,h,(c[0],c[1]+h/2,c[2]),C,n=n,rx=rx,rz=rz)   # stands on its height
_v=open(__file__.replace('kit2.py','kit144.py')).read();exec(_v[_v.index('def f_('):_v.index('_b0=bowl')]);_b0=bowl
_v=open(__file__.replace('kit2.py','kit118.py')).read();exec(_v[_v.index('def bowl('):_v.index('def cnpan(')]);_sb=bowl;bowl=_b0
WA=(.52,.34,.19);WD=(.36,.22,.12);WL=(.70,.52,.33);GN=(.10,.19,.16);CR=(.88,.85,.77);SN=(.045,.05,.05);ST_=(.72,.73,.74);BZ=(.62,.42,.14);TZ_=(.80,.77,.71);SA=(.66,.60,.47);BL=(.16,.30,.40);RU=(.58,.24,.13);OC=(.74,.52,.20);GS=(.34,.42,.30)
def rb(m,mat,W,D,y0,y1,r=.06,x=0,z=0,C=WA,c=(1,1,1,1),e=.006,n=7):   # a board or a body with round corners (front right, front left, back left, back right), its edges softened
    def line(k):
        P=[]
        for i,(sx,sz,a) in enumerate(((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,3*pi/2))):
            q=r if c[i] else .004
            for t in np.linspace(a,a+pi/2,n if c[i] else 2):P.append((x+sx*(W/2-q)+(q-k)*cos(t),z+sz*(D/2-q)+(q-k)*sin(t),cos(t),sin(t)))
        return np.array(P)
    R_=[];e=min(e,(y1-y0)*.45);o,i=line(0),line(e);N=len(o)
    for L_,y,up in((i,y0,-1),(o,y0+e,0),(o,y1-e,0),(i,y1,1)):R_.append((np.c_[L_[:,0],np.full(N,y),L_[:,1]],np.c_[L_[:,2]*(1 if up==0 else .7),np.full(N,up*.7),L_[:,3]*(1 if up==0 else .7)]))
    def put(P,Nn,F):
        F=np.array(F);a,b,d=P[F[:,0]],P[F[:,1]],P[F[:,2]];bad=(np.cross(b-a,d-a)*Nn[F].mean(1)).sum(1)<0;F[bad]=F[bad][:,::-1];m.add(mat,P,F,np.c_[P[:,0]+P[:,1]*.6,P[:,2]+P[:,1]*.6],C,Nn)
    for (P,a),(Q,b) in zip(R_,R_[1:]):put(np.r_[P,Q],np.r_[a,b],[t for k in range(N) for t in((k,(k+1)%N,N+(k+1)%N),(k,N+(k+1)%N,N+k))])
    for (P,_),s in((R_[0],-1),(R_[-1],1)):put(np.r_[P,[[x,P[0][1],z]]],np.tile([0.,s,0],(N+1,1)),[(k,(k+1)%N,N) for k in range(N)])
def leg(m,x,z,h,r=.017,sp=.0,C=WA,mat='oak',sz=None):   # a leg that tapers and leans out a little
    s=1 if x>0 else -1;t=1 if z>0 else -1;a=np.array([(x+s*sp,0,z+t*(sp if sz is None else sz)),(x,h,z)],float)
    for i in range(1):T(m,mat,[tuple(a[0]),tuple(a.mean(0)),tuple(a[1])],[r*.62,r*.82,r] if 0 else r*.85,10,C)
def door(m,w,h,x,y,z,s,op,C=WA,mat='oak',kn='steel',t=.020,ang=1.75,gl=0):   # a flat door; s: which side its hinge is (-1 left); x the hinge, y the lower edge
    d=M()
    if gl:
        for q in(-1,1):b_(d,mat,.04,h,t,-s*w/2+q*(w/2-.02),h/2,0,C,.004);b_(d,mat,w-.08,.04,t,-s*w/2,h/2+q*(h/2-.02),0,C,.004)
        b_(d,'clear',w-.07,h-.07,.004,-s*w/2,h/2,0,(.9,.95,.94),0)
    else:b_(d,mat,w,h,t,-s*w/2,h/2,0,C,.005)
    k=-s*(w-.035);b_(d,kn,.012,.11,.010,k,h*(.72 if y<.6 else .30),t/2+.020,ST_ if kn=='steel' else SN,.004);[b_(d,kn,.010,.010,.020,k,h*(.72 if y<.6 else .30)+q*.04,t/2+.008,ST_ if kn=='steel' else SN,0) for q in(-1,1)]
    m.merge(d,(x,y,z),s*ang if op else 0)
def drawr(m,w,h,x,y,z,out=0,C=WA,mat='oak',dp=.36):
    b_(m,mat,w,h,.020,x,y,z+out,C,.005);b_(m,'steel',.12,.012,.010,x,y,z+out+.030,ST_,.004);[b_(m,'steel',.010,.010,.022,x+q*.045,y,z+out+.016,ST_,0) for q in(-1,1)]
    if out:
        for q in(-1,1):f_(m,mat,.012,h-.04,dp,x+q*(w/2-.02),y,z+out-dp/2-.01,WL)
        f_(m,mat,w-.04,.010,dp,x,y-h/2+.02,z+out-dp/2-.01,WL)
def chair(wd=1):   # an easy chair or a sofa: flat wooden arms that run round into the legs, loose cushions
    m=M();W=.66 if wd==1 else .62*wd+.10;D=.78
    for s in(-1,1):
        x=s*(W/2-.028);P=[(x,.0,.33),(x,.30,.335),(x,.50,.33),(x,.565,.27),(x,.575,.10),(x,.565,-.18),(x,.50,-.33),(x,.25,-.37),(x,0,-.38)]
        P=np.array(P,float);t=np.linspace(0,8,33);Q=np.stack([np.interp(t,range(9),P[:,k]) for k in range(3)],1)
        for _ in range(3):Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
        dQ=np.gradient(Q,axis=0);dQ/=np.linalg.norm(dQ,axis=1)[:,None];nn=np.cross(dQ,[1,0,0]);w=.027;h=.0125
        co=[(-w,-h),(w,-h),(w,h),(-w,h)]
        for i,(a,b) in enumerate(zip(co,co[1:]+co[:1])):
            A_=Q+np.array([1,0,0])*a[0]+nn*a[1];B_=Q+np.array([1,0,0])*b[0]+nn*b[1];V=np.r_[A_,B_];n=((a[0]+b[0])/2*np.array([1,0,0])/w+nn*(a[1]+b[1])/2/h);N=np.r_[n,n];k=len(Q)
            F=np.array([f for j in range(k-1) for f in((j,j+1,k+j+1),(j,k+j+1,k+j))]);u,v,q=V[F[:,0]],V[F[:,1]],V[F[:,2]];bad=(np.cross(v-u,q-u)*N[F].mean(1)).sum(1)<0;F[bad]=F[bad][:,::-1];m.add('oak',V,F,np.c_[V[:,2]+V[:,1],V[:,0]*3+i*.1],WA,N)
    for y,z in((.265,.30),(.225,-.30)):b_(m,'oak',W-.10,.05,.024,0,y,z,WA,.004)
    for i in range(3 if wd>1 else 1):
        if wd>1:b_(m,'oak',.03,.04,.60,(i-1)*(W/2-.10),.235,0,WA,.003)
    n=wd;cw=(W-.11)/n
    for i in range(n):
        x=-(W-.11)/2+cw*(i+.5);o=M();BW(o,'wool',cw-.012,.125,.60,(0,.0625,0),(1,1,1),r=.045,seg=1.1,puff=.016);m.merge(o,(x,.262,.03),0,1,.07)
        o=M();BW(o,'wool',cw-.012,.50,.125,(0,.25,0),(1,1,1),r=.045,seg=1.1,puff=.016);m.merge(o,(x,.345,-.235),0,1,-.28)
    for y in(.44,.66):b_(m,'oak',W-.10,.045,.018,0,y,-.345-(y-.44)*.27,WA,.004)
    for s in(-1,1):
        o=M();b_(o,'oak',.03,.52,.02,0,.26,0,WA,.004);m.merge(o,(s*(W/2-.07),.22,-.30),0,1,-.28)
    return m
def din():   # a dining chair with a curved back board
    m=M();h=.45;rb(m,'oak',.42,.40,h-.016,h,.09,0,0,WL,(1,1,0,0))
    for s in(-1,1):leg(m,s*.155,.14,h-.012,.018,.025);T(m,'oak',[(s*.19,0,-.215),(s*.165,h,-.165),(s*.160,.80,-.225)],.0155,10,WA,k=8)
    for z in(.14,-.165):b_(m,'oak',.30,.04,.018,0,h-.04,z,WA,.003)
    for s in(-1,1):b_(m,'oak',.018,.04,.29,s*.158,h-.04,-.01,WA,.003)
    for y0,hh in((.66,.13),):
        a=np.linspace(-1,1,13)
        for u,v in zip(a[:-1],a[1:]):
            c=(u+v)/2;o=M();b_(o,'oak',.0335,hh,.012,0,0,0,WL,.002);m.merge(o,(c*.19,y0+hh/2,-.246+c*c*.042),-atan2(2*c*.042,.19))
    return m
def stool():
    m=M();h=.45;L(m,'oak',[(0,h-.030),(.150,h-.030),(.165,h-.018),(.165,h-.008),(.158,h),(0,h)],(0,0,0),WL,36)
    for i in range(3):a=2*pi*i/3+.5;T(m,'oak',[(.175*cos(a),0,.175*sin(a)),(.115*cos(a),h-.028,.115*sin(a))],.0145,10,WA)
    ring(m,'oak',.147,.008,(0,.17,0),WA,30,0,7);return m
def bch():   # a folding beach chair: two wooden frames and a sling of striped canvas
    m=M();W=.56
    for s in(-1,1):rod(m,'oak',(s*W/2,.02,.42),(s*W/2,.92,-.52),.0155,WL,9);rod(m,'oak',(s*(W/2-.035),.02,-.40),(s*(W/2-.035),.42,.40),.0155,WL,9);rod(m,'oak',(s*(W/2+.022),.02,-.62),(s*(W/2+.022),.62,-.20),.012,WL,8)
    for y,z,w in((.02,.42,W),(.92,-.52,W),(.02,-.40,W-.07),(.42,.40,W-.07),(.02,-.62,W+.05)):rod(m,'oak',(-w/2,y,z),(w/2,y,z),.0145,WL,9)
    t=np.linspace(0,1,15);P=np.stack([0*t,.935+(.435-.935)*t-.30*np.sin(pi*t)**1.1*(.55+.45*t),-.535+(.415+.535)*t],1);n=9;w=(W-.10)/n
    for i in range(n):
        x=-(W-.10)/2+w*i;V=np.r_[P+[x,0,0],P+[x+w,0,0]];k=len(P);d=np.gradient(P,axis=0);N=np.cross(d,[1,0,0]);N/=np.linalg.norm(N,axis=1)[:,None];N*=np.sign(N[:,1:2]);F=np.array([f for j in range(k-1) for f in((j,j+1,k+j+1),(j,k+j+1,k+j))]);a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];NN=np.r_[N,N];bad=(np.cross(b-a,c-a)*NN[F].mean(1)).sum(1)<0;F[bad]=F[bad][:,::-1]
        mt,C=(('canvas',(1,1,1)) if i%2==0 else ('linen',(.93,.90,.83)));m.add(mt,V,F,V[:,[0,2]],C,NN);m.add(mt,V-NN*.004,F[:,::-1],V[:,[0,2]],C,-NN)
    return m
def tab(W=1.40,D=.84,h=.75):   # a dining table with round corners; its leaves pull out from under the top
    m=M();rb(m,'oak',W,D,h-.026,h,.10,0,0,WL);rb(m,'oak',W-.05,D-.05,h-.048,h-.028,.09,0,0,WA)
    for s in(-1,1):b_(m,'oak',W-.30,.07,.02,0,h-.083,s*(D/2-.11),WA,.003);b_(m,'oak',.02,.07,D-.26,s*(W/2-.13),h-.083,0,WA,.003);[leg(m,s*(W/2-.13),t*(D/2-.11),h-.05,.029,.03) for t in(-1,1)]
    return m
def low():
    m=M();h=.42;L(m,'oak',[(0,h-.024),(.40,h-.024),(.42,h-.012),(.412,h),(0,h)],(0,0,0),WL,48);L(m,'oak',[(0,.17),(.27,.17),(.275,.178),(.27,.186),(0,.186)],(0,0,0),WA,40)
    for i in range(4):a=pi/2*i+pi/4;T(m,'oak',[(.35*cos(a),0,.35*sin(a)),(.27*cos(a),h-.022,.27*sin(a))],.019,10,WA)
    return m
def nst(o=0):
    m=M();W,D,h=.46,.36,.54
    for y0,y1 in((h-.022,h),(.16,.18)):rb(m,'oak',W,D,y0,y1,.07,0,0,WL,(1,1,0,0))
    for s in(-1,1):b_(m,'oak',.018,h-.20,D-.10,s*(W/2-.012),(h+.16)/2,-.04,WA,.003);[leg(m,s*(W/2-.06),t*(D/2-.06),.165,.015,.015) for t in(-1,1)]
    b_(m,'oak',W-.03,h-.20,.010,0,(h+.16)/2,-D/2+.006,WD,0);b_(m,'oak',W-.04,.012,D-.04,0,h-.155,0,WA,0);drawr(m,W-.05,.115,0,h-.088,D/2-.020,.20 if o else 0,WL,dp=.26);return m
def sid(o=0,W=1.60,h=.84,D=.45):   # a sideboard whose ends are round: open shelves in the curves, doors and drawers between
    m=M();r=.20
    for y0,y1,C in((h-.030,h,WL),(.10,.128,WA)):rb(m,'oak',W,D,y0,y1,r,0,0,C,(1,1,0,0))
    rb(m,'oak',W-.06,D-.05,.0,.10,r-.03,0,-.02,SN,(1,1,0,0));i=W/2-.24
    for s in(-1,1):b_(m,'oak',.022,h-.155,D-.02,s*i,(h-.03+.128)/2,0,WA,.002);[rb(m,'oak',.24,D-.04,y,y+.016,.16,s*(W/2-.13),-.01,WL,(1,0,0,0) if s>0 else (0,1,0,0)) for y in(.35,.57)]
    b_(m,'oak',W-.04,h-.155,.012,0,(h+.10)/2,-D/2+.008,WD,0);zf=D/2-.016;w=(2*i-.022)/3;y0,y1=.134,h-.036
    for k in(-1,1):b_(m,'oak',.018,y1-y0,D-.06,k*w/2,(y0+y1)/2,-.02,WA,0);door(m,w-.014,y1-y0,k*(i-.016),y0,zf,-1 if k<0 else 1,o,WL);b_(m,'oak',w-.02,.014,D-.08,k*w,.44,-.03,WA,0)
    n=4;dh=(y1-y0)/n
    for q in range(n):drawr(m,w-.010,dh-.006,0,y0+dh*(q+.5),zf,.26 if o and q==n-1 else 0,WL)
    if o:
        for k in(-1,1):
            for j in range(3):cy(m,'ceramic',.085-.012*j,.012,(k*w,.136+.013*j,0),CR,n=26)
            for j in range(4):L(m,'clear',[(0,0),(.028,0),(.033,.10),(.031,.10),(.026,.004),(0,.004)],(k*w-.15+.10*j,.448,-.02),(.85,.93,.92),16)
    return m
def war(o=0,W=1.20,h=1.98,D=.58):
    m=M();r=.12;rb(m,'oak',W,D,h-.030,h,r,0,0,WL,(1,1,0,0));rb(m,'oak',W,D,.08,.108,r,0,0,WA,(1,1,0,0));rb(m,'oak',W-.06,D-.05,0,.08,r-.02,0,-.02,SN,(1,1,0,0))
    for s in(-1,1):b_(m,'oak',.022,h-.13,D-.13,s*(W/2-.012),(h+.08)/2,-.06,WA,.002);a=np.linspace(0,pi/2,7);[b_(m,'oak',.028,h-.138,.014,0,0,0,WA,0) for _ in()]
    for s in(-1,1):   # the round front corners: narrow staves
        for k in range(6):
            a=(k+.5)*pi/12;o_=M();b_(o_,'oak',r*pi/12+.002,h-.138,.016,0,0,0,WL,0);m.merge(o_,(s*(W/2-r+(r-.009)*sin(a)),(h+.078)/2,D/2-r+(r-.009)*cos(a)),s*a)
    b_(m,'oak',W-.03,h-.14,.012,0,(h+.08)/2,-D/2+.008,WD,0);w=(W-2*r)/2
    for s in(-1,1):door(m,w-.004,h-.142,s*w,.110,D/2-.012,s,o,WL)
    if o:
        rod(m,'steel',(-W/2+.03,h-.22,-.02),(W/2-.03,h-.22,-.02),.011,ST_,10);b_(m,'oak',W-.05,.016,D-.12,0,h-.13,-.05,WA,0);b_(m,'oak',W-.05,.016,D-.12,0,.36,-.05,WA,0)
        for i,C in enumerate((CR,BL,(.80,.72,.58),RU,(.42,.50,.44),CR,(.22,.25,.33))):
            x=-.40+.13*i;T(m,'steel',[(x,h-.205,-.02),(x,h-.245,-.02)],.003,5,ST_);e=M();hh=.92 if i%3 else 1.16;BW(e,'linen',.40,hh,.055,(0,-hh/2,0),C,r=.025,seg=.8,puff=.005);m.merge(e,(x,h-.25,-.02),pi/2-.12)
        for i in range(3):BW(m,'wool',.28,.10+.03*(i%2),.34,(-.34+.34*i,.368+.05+.015*(i%2),-.05),(OC,CR,GS)[i],r=.025)
    return m
def gls(o=0,W=.92,h=1.72,D=.36):   # a small display cabinet: glass doors above, drawers below
    m=M();b_(m,'oak',W,.026,D,0,h-.013,0,WL,.006);b_(m,'oak',W-.03,.012,D-.02,0,(h+.16)/2,0,WA,0) if 0 else None
    for s in(-1,1):b_(m,'oak',.020,h-.18,D-.01,s*(W/2-.012),(h+.14)/2,0,WA,.003);[leg(m,s*(W/2-.07),t*(D/2-.06),.165,.017,.02) for t in(-1,1)]
    b_(m,'oak',W-.02,.022,D-.01,0,.165,0,WA,.003);b_(m,'oak',W-.03,h-.19,.010,0,(h+.15)/2,-D/2+.008,WD,0);b_(m,'oak',W-.03,.018,D-.02,0,.60,0,WA,0)
    for y in(.96,1.32):b_(m,'oak',W-.04,.014,D-.07,0,y,-.02,WL,0)
    for q in range(2):drawr(m,W-.035,.205,0,.280+.212*q,D/2-.010,.20 if o and q else 0,WL,dp=.26)
    w=(W-.030)/2
    for s in(-1,1):door(m,w-.004,h-.645,s*(w+.0),.612,D/2-.010,s,o,WL,gl=1)
    for j in range(4):cy(m,'ceramic',.095,.010,(-.24,.610+.011*j,-.02),(CR,BL,CR,CR)[j],n=28)
    for j in range(5):x=.05+.085*j;L(m,'ceramic',[(0,0),(.022,0),(.036,.05),(.034,.05),(.021,.006),(0,.006)],(x,.611,-.03+.05*(j%2)),(CR,OC)[j%2],18)
    for j in range(6):L(m,'clear',[(0,0),(.026,0),(.031,.11),(.029,.11),(.024,.004),(0,.004)],(-.34+.085*j,.969,-.03+.05*(j%2)),(.82,.92,.90),16)
    L(m,'ceramic',[(0,0),(.05,0),(.085,.06),(.075,.13),(.035,.17),(.040,.19),(.030,.19),(0,.18)],(.28,.969,-.02),BL,28)
    L(m,'ceramic',[(0,0),(.045,0),(.13,.075),(.125,.078),(.045,.010),(0,.010)],(-.22,1.329,-.02),RU,32);L(m,'ceramic',[(0,0),(.04,0),(.055,.09),(.022,.16),(.026,.20),(.018,.20),(0,.18)],(.06,1.329,-.02),CR,24);L(m,'brass',[(0,0),(.03,0),(.04,.05),(.028,.10),(.032,.11),(0,.10)],(.27,1.329,-.02),BZ,24);return m
def dsk(o=0,W=1.20,D=.62,h=.755):
    m=M();rb(m,'oak',W,D,h-.026,h,.16,0,0,WL,(0,1,0,0));x=W/2-.20
    b_(m,'oak',.020,h-.15,D-.05,x-.17,(h+.10)/2,-.01,WA,.002);b_(m,'oak',.020,h-.15,D-.05,x+.17,(h+.10)/2,-.01,WA,.002);b_(m,'oak',.36,.018,D-.05,x,.12,-.01,WA,0);b_(m,'oak',.34,h-.15,.010,x,(h+.10)/2,-D/2+.03,WD,0);[leg(m,x+a*.14,b*(D/2-.08),.115,.015,.01) for a in(-1,1) for b in(-1,1)]
    for q in range(4):drawr(m,.316,.142,x,.205+.147*q,D/2-.046,.24 if o and q==3 else 0,WL)
    for t in(-1,1):T(m,'oak',[(-W/2+.10,0,t*(D/2-.07)),(-W/2+.14,h-.025,t*(D/2-.11))],.021,10,WA)
    b_(m,'oak',W-.50,.05,.018,-.16,h-.052,-D/2+.06,WA,.003);return m
def bed(W=1.50,L_=2.02):
    m=M()
    for z,h in((-L_/2-.015,.86),(L_/2+.015,.44)):o=M();rb(o,'oak',W+.10,h,0,.030,.14,0,0,WL,(0,0,1,1));m.merge(o,(0,h/2+.10,z-.015),0,1,pi/2)
    for s in(-1,1):b_(m,'oak',.026,.16,L_,s*(W/2+.02),.30,0,WA,.004);[b_(m,'oak',.045,.34,.045,s*(W/2-.02),.17,t*(L_/2-.01),WA,.006) for t in(-1,1)]
    BW(m,'linen',W,.20,L_-.03,(0,.40,0),(.93,.91,.86),r=.05,seg=1.1,puff=.008);BW(m,'linen',W+.05,.05,L_*.66,(0,.505,L_*.17-.01),(1,1,1),r=.022,seg=1.2,puff=.006);BW(m,'linen',W+.052,.055,.20,(0,.507,-L_*.17+.03),(.94,.92,.87),r=.022,seg=1.2,puff=.004)
    for s in(-1,1):o=M();BW(o,'linen',W/2-.08,.12,.42,(0,0,0),(.95,.93,.88),r=.055,puff=.03);m.merge(o,(s*W/4,.565,-L_/2+.27),0,1,-.16)
    return m
def day(W=1.95,D=.80):   # a couch by day, a bed by night: a low wooden frame, a mattress, a roll and two cushions
    m=M();rb(m,'oak',W,D,.20,.245,.08,0,0,WA)
    for s in(-1,1):[leg(m,s*(W/2-.14),t*(D/2-.12),.21,.021,.02) for t in(-1,1)]
    BW(m,'wool',W-.04,.17,D-.03,(0,.333,0),(1,1,1),r=.045,seg=1.1,puff=.010)
    for i,C in enumerate((CR,OC,BL)):o=M();BW(o,'linen',.56,.42,.15,(0,.21,0),C,r=.06,puff=.03);m.merge(o,(-.60+.60*i,.425,-D/2+.13),0,1,-.22)
    return m
def kitu(k,o=0):   # kitchen cabinets, painted, with a terrazzo top; 0 drawers and a door, 1 a deep sink
    m=M();W,H,D=(.90,.90)[k],.90,.60;C=(1,1,1);P='gloss'
    b_(m,'black',W-.02,.09,D-.08,0,.045,-.03,SN,0);[b_(m,P,.020,H-.13,D-.02,s*(W/2-.010),(H-.13)/2+.09,-.01,C,.002) for s in(-1,1)];b_(m,P,W-.03,.016,D-.03,0,.10,-.01,CR,0);b_(m,P,W-.03,H-.14,.010,0,(H+.05)/2,-D/2+.010,CR,0);zf=D/2-.010;w=W/2
    if k==0:
        b_(m,'limest',W,.040,D+.03,0,H-.020,.015,TZ_,.006);[b_(m,'limest',.014,.0012,.010,-W/2+.03+((i*.377)%1)*(W-.06),H+.0002,-D/2+.03+((i*.618)%1)*(D-.03),((.42,.36,.30),(.62,.40,.28),(.35,.40,.38))[i%3],0) for i in range(60)]
        b_(m,P,.016,H-.14,D-.04,0,(H+.05)/2,-.02,CR,0);b_(m,P,w-.02,.012,D-.06,-w/2,.46,-.03,CR,0)
        for q,(y,h) in enumerate(((.235,.24),(.480,.235),(.725,.235))):drawr(m,w-.010,h,w/2,y,zf,.24 if o and q==2 else 0,C,P)
        door(m,w-.008,H-.160,-W/2+.006,.108,zf,-1,o,C,P)
        if o:cy(m,'enamel',.11,.13,(-.24,.468,-.04),CR,n=28);cy(m,'enamel',.115,.008,(-.24,.598,-.04),BL,n=28);S(m,'black',.014,(-.24,.618,-.04),SN,1,8);cy(m,'enamel',.13,.10,(-.24,.112,-.04),CR,n=28)
    else:
        a,b=.27,.19;zb=.045;y1=H;_sb(m,'limest',a,b,zb,y1,.20,TZ_)
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2+.03),(a,W/2,-D/2,D/2+.03),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2+.03)):b_(m,'limest',x1-x0,.040,z1-z0,(x0+x1)/2,H-.020,(z0+z1)/2,TZ_,0)
        for i in range(44):
            x,z=-W/2+.03+((i*.377)%1)*(W-.06),-D/2+.03+((i*.618)%1)*(D-.03)
            if abs(x)>a+.012 or abs(z-zb)>b+.012:b_(m,'limest',.014,.0012,.010,x,H+.0002,z,((.42,.36,.30),(.62,.40,.28),(.35,.40,.38))[i%3],0)
        b_(m,P,W-.03,.16,.016,0,H-.125,zf,C,.003);z=-D/2+.06
        for s in(-1,1):cy(m,'steel',.019,.045,(s*.085,H,z),ST_,n=16);[rod(m,'steel',(s*.085-.030*cos(q),H+.052,z-.030*sin(q)),(s*.085+.030*cos(q),H+.052,z+.030*sin(q)),.006,ST_,7) for q in(0,pi/2)]
        cy(m,'steel',.024,.03,(0,H,z),ST_,n=18);T(m,'steel',[(0,H+.02,z),(0,H+.20,z),(0,H+.265,z+.05),(0,H+.255,z+.15),(0,H+.205,z+.175)],.0105,9,ST_)
        for s in(-1,1):door(m,w-.008,H-.325,s*(W/2-.006),.108,zf,s,o,C,P)
        if o:T(m,'plas',[(0,.69,.04),(0,.50,.04),(.03,.42,-.02),(0,.40,-.14),(0,.40,-.27)],.020,8,(.86,.86,.84));cy(m,'enamel',.12,.22,(-.26,.112,-.05),BL,n=26);b_(m,'plas',.16,.20,.15,.25,.212,0,OC,.02)
    return m
def stv(o=0):   # a gas cooker on legs: cream enamel, four burners, an oven
    m=M();W,D,H=.58,.56,.90;E='enamel'
    b_(m,E,W,.50,D,0,.56,0,CR,.014);b_(m,E,W+.02,.035,D+.02,0,H-.040,0,GN,.008);b_(m,'black',W-.03,.010,D-.03,0,H-.020,0,SN,.002)
    for s in(-1,1):[T(m,E,[(s*(W/2-.04),0,t*(D/2-.05)),(s*(W/2-.05),.33,t*(D/2-.06))],.019,10,GN) for t in(-1,1)]
    b_(m,'steel',W-.08,.010,D-.10,0,.16,0,ST_,.002)
    for s in(-1,1):
        for t in(-1,1):
            x,z=s*.135,t*.125;cy(m,'black',.042,.016,(x,H-.016,z),SN,n=24);cy(m,'steel',.026,.006,(x,H,z),ST_,n=20);[rod(m,'black',(x+.035*cos(a),H+.012,z+.035*sin(a)),(x+.105*cos(a),H+.012,z+.105*sin(a)),.005,SN,6) for a in np.arange(4)*pi/2+pi/4];[rod(m,'black',(x+.100*cos(a),H-.012,z+.100*sin(a)),(x+.100*cos(a),H+.012,z+.100*sin(a)),.005,SN,6) for a in np.arange(4)*pi/2+pi/4]
    for i in range(5):o_=M();cy(o_,'black',.018,.022,(0,0,0),SN,n=16);b_(o_,'steel',.004,.003,.016,0,.023,-.008,ST_,0);m.merge(o_,(-.20+.10*i,.775,D/2),0,1,pi/2)
    f_(m,'black',W-.10,.34,.006,0,.54,D/2+.001,(.05,.05,.05));d=M();b_(d,E,W-.06,.38,.026,0,.19,0,CR,.010);b_(d,'black',.26,.16,.004,0,.20,.014,(.04,.045,.05),.01);rod(d,'steel',(-.18,.335,.045),(.18,.335,.045),.009,ST_,10);[rod(d,'steel',(s*.16,.335,.01),(s*.16,.335,.045),.007,ST_,8) for s in(-1,1)];m.merge(d,(0,.350,D/2+.016),0,1,1.45 if o else 0)
    if o:[rod(m,'steel',(-.20+.05*i,.52,D/2+.008),(-.20+.05*i,.52,D/2+.16),.003,ST_,5) for i in range(9)];rod(m,'steel',(-.21,.52,D/2+.16),(.21,.52,D/2+.16),.005,ST_,6)
    b_(m,E,W,.16,.014,0,H+.06,-D/2+.01,CR,.006);return m
def wick():   # a small kerosene burner with a pot on it
    m=M();L(m,'enamel',[(0,0),(.115,0),(.125,.012),(.125,.055),(.105,.075),(0,.075)],(0,0,0),GS,36);L(m,'steel',[(0,.075),(.055,.075),(.055,.175),(.062,.18),(0,.18)],(0,0,0),ST_,28)
    for i in range(3):a=2*pi*i/3+.4;T(m,'black',[(.115*cos(a),.05,.115*sin(a)),(.118*cos(a),.19,.118*sin(a)),(.03*cos(a),.198,.03*sin(a))],.005,7,SN)
    rod(m,'brass',(.05,.105,0),(.14,.105,0),.005,BZ,8);cy(m,'brass',.014,.010,(.145,.100,0),BZ,n=14);L(m,'enamel',[(0,.203),(.105,.203),(.115,.215),(.115,.325),(.121,.330),(.110,.333),(.108,.325),(0,.326)],(0,0,0),CR,36);L(m,'enamel',[(0,.352),(.04,.348),(.112,.334),(.112,.330),(0,.330)],(0,0,0),CR,36);S(m,'black',.014,(0,.366,0),SN,1,9)
    for s in(-1,1):T(m,'black',[(s*.113,.29,.03),(s*.148,.295,.02),(s*.148,.295,-.02),(s*.113,.29,-.03)],.006,7,SN)
    return m
def pen(r=.20,dr=.62):   # hanging lamp: an enamel shade on a cord
    m=M();cy(m,'white',.050,.022,(0,-.022,0),(.93,.92,.88),n=24);rod(m,'black',(0,-dr+.16,0),(0,-.02,0),.0035,SN,6);L(m,'enamel',[(r,-dr),(r*.72,-dr+.055),(.06,-dr+.095),(.036,-dr+.11),(.030,-dr+.17),(0,-dr+.172)],(0,0,0),(1,1,1),44);L(m,'white',[(0,-dr+.09),(.055,-dr+.088),(r*.71,-dr+.051),(r-.003,-dr+.001)],(0,0,0),(.95,.94,.90),44);S(m,'glow',.038,(0,-dr+.045,0),(1,.90,.72),1.15,18);return m
def cei():   # a flat lamp: a milky glass drum in a thin ring
    m=M();cy(m,'white',.16,.018,(0,-.018,0),(.93,.92,.88),n=40);L(m,'glow',[(0,-.105),(.11,-.103),(.140,-.085),(.145,-.018),(0,-.018)],(0,0,0),(1,.93,.80),40);ring(m,'steel',.147,.006,(0,-.030,0),ST_,44,0,7);return m
def flo():   # a floor lamp: a slim bent tube, a cone that can turn
    m=M();L(m,'black',[(0,0),(.145,0),(.145,.016),(.11,.026),(0,.028)],(0,0,0),SN,36);T(m,'steel',[(0,.02,0),(0,1.30,0),(0,1.48,.05),(0,1.555,.18),(0,1.53,.30)],.0095,10,ST_);o=M();L(o,'gloss',[(.135,0),(.040,.11),(.030,.158),(0,.16)],(0,0,0),(1,1,1),36);L(o,'white',[(0,.106),(.038,.104),(.132,.001)],(0,0,0),(.95,.94,.90),36);S(o,'glow',.032,(0,.035,0),(1,.88,.68),1.1,16);m.merge(o,(0,1.375,.33),0,1,.25);return m
def lmp():
    m=M();L(m,'gloss',[(0,0),(.085,0),(.085,.012),(.05,.022),(0,.024)],(0,0,0),(1,1,1),32);T(m,'steel',[(0,.02,0),(0,.27,0),(0,.335,.03),(0,.35,.09)],.007,9,ST_);o=M();L(o,'gloss',[(.098,0),(.085,.045),(.03,.092),(0,.095)],(0,0,0),(1,1,1),32);L(o,'white',[(0,.087),(.03,.086),(.082,.042),(.095,.001)],(0,0,0),(.95,.94,.90),32);S(o,'glow',.026,(0,.022,0),(1,.88,.68),1.1,14);m.merge(o,(0,.265,.10),0,1,.2);return m
def bulk():   # an outdoor wall lamp: a round ship-like glass behind two bars
    m=M();o=M();cy(o,'white',.120,.030,(0,0,0),(.86,.85,.81),n=36);L(o,'glow',[(.092,.030),(.092,.060),(.065,.088),(0,.098)],(0,0,0),(1,.90,.72),32);ring(o,'white',.098,.011,(0,.036,0),(.86,.85,.81),36,0,8);[rod(o,'white',(-.10*(1-k)-.03*k,.04,-.10*k),(.10*(1-k)-.03*k,.04,.10*k),.001,CR,5) for k in()]
    for a in(0,pi/2):P=[(.108*cos(t)*cos(a),.036+.072*sin(t),.108*cos(t)*sin(a)) for t in np.linspace(0,pi,9)];T(o,'white',P,.005,7,(.86,.85,.81))
    m.merge(o,(0,0,0),0,1,pi/2);return m
def sco():   # an indoor wall lamp: a milky globe on a short arm
    m=M();o=M();cy(o,'steel',.045,.014,(0,0,0),ST_,n=26);m.merge(o,(0,0,0),0,1,pi/2);T(m,'steel',[(0,0,.01),(0,-.005,.07),(0,.02,.105)],.008,9,ST_);L(m,'steel',[(0,0),(.034,0),(.038,.022),(0,.022)],(0,.018,.105),ST_,24);S(m,'glow',.072,(0,.105,.105),(1,.92,.78),1,24);return m
def pad():   # two wooden beach paddles and a small rubber ball
    m=M()
    for i,(x,z,a) in enumerate(((-.10,.02,.35),(.13,-.02,-.5))):
        o=M();L(o,'oak',[(0,0),(.092,0),(.095,.004),(.092,.009),(0,.009)],(0,0,0),WL,36);rb(o,'oak',.034,.15,-.002,.012,.010,0,.150,WA);rb(o,'cord',.038,.095,-.004,.014,.012,0,.172,(RU,BL)[i]);m.merge(o,(x,.004+.014*i,z-.04),a)
    S(m,'matte',.021,(.02,.021,.15),SN,1,16);return m
def tiles(rk=1):   # the number-tile game: two racks of tiles facing each other and sets laid out between them
    m=M();CC=((.62,.10,.07),SN,(.10,.24,.52),(.80,.50,.08));SG=dict(zip('0123456789',('abcdef','bc','abged','abgcd','fgbc','afgcd','afgedc','abc','abcdefg','abcdfg')))
    def tile(o,n,C):
        b_(o,'gloss',.024,.008,.034,0,.004,0,(.90,.86,.75),.0025);s=str(n)
        for j,ch in enumerate(s):
            cx=(j-(len(s)-1)/2)*.0085
            for g in SG[ch]:
                w,hh,dx,dz=dict(a=(.0055,.0014,0,-.0050),g=(.0055,.0014,0,0),d=(.0055,.0014,0,.0050),f=(.0014,.0055,-.0025,-.0025),b=(.0014,.0055,.0025,-.0025),e=(.0014,.0055,-.0025,.0025),c=(.0014,.0055,.0025,.0025))[g];b_(o,'matte',w,.0006,hh,cx+dx,.0083,-.005+dz,C,0)
    for s in(-1,1):
        o=M();b_(o,'oak',.40,.010,.055,0,.005,0,WA,.003);b_(o,'oak',.40,.040,.008,0,.022,-.022,WA,.002);b_(o,'oak',.40,.010,.008,0,.014,.022,WA,.002)
        for i in range(14):e=M();tile(e,(i*5+3*s)%13+1,CC[(i*3)%4]);o.merge(e,(-.178+.0265*i,.020,.008),0,1,1.15)
        m.merge(o,(0,0,s*.27),0 if s>0 else pi)
    for r,(n0,c,z,k) in enumerate(((3,0,-.13,5),(7,2,-.06,4),(9,1,.02,3),(1,3,.10,6))):
        for i in range(k):e=M();tile(e,n0+i,CC[c]);m.merge(e,(-.15+.030*i+.02*r,0,z),.03*sin(i*3+r))
    for i in range(3):e=M();tile(e,11,CC[i]);m.merge(e,(.13+.03*i,0,.03),0)
    for i in range(5):b_(m,'gloss',.024,.008,.034,.17,.004+.0082*i,-.10,(.90,.86,.75),.0025)
    return m
def sal():   # chopped tomato and cucumber salad, bread, a lemon
    m=M();L(m,'ceramic',[(0,0),(.055,0),(.060,.008),(.125,.070),(.121,.072),(.054,.014),(0,.014)],(0,0,0),BL,40);L(m,'salad' if 0 else 'matte',[(0,.030),(.085,.045),(.108,.060),(.07,.074),(0,.080)],(0,0,0),(.52,.13,.06),30);r=np.random.RandomState(4)
    for i in range(110):
        a=r.rand()*2*pi;q=.104*sqrt(r.rand());y=.078-.018*(q/.104)**2;C=((.72,.10,.05),(.72,.12,.05),(.42,.62,.24),(.62,.76,.46),(.86,.82,.74))[i%5];o=M();b_(o,'gloss',.012,.010,.012,0,0,0,C,.001);m.merge(o,(q*cos(a),y,q*sin(a)),r.rand()*3,1,r.rand())
    for i in range(3):o=M();BW(o,'matte',.085,.012,.11,(0,0,0),(.70,.46,.20),r=.005,puff=.002);BW(o,'matte',.073,.0125,.098,(0,.0005,0),(.86,.76,.56),r=.005);m.merge(o,(.215+.015*i,.012+.015*i,.02-.01*i),.3+.15*i,1,.06*i)
    S(m,'matte',.027,(-.17,.026,.05),(.90,.70,.10),1.0,18);S(m,'matte',.012,(-.196,.027,.05),(.88,.68,.10),1,8);b_(m,'steel',.016,.002,.19,-.165,.002,-.06,ST_,.0005);return m
def mel():   # watermelon and white cheese, a summer supper
    m=M();L(m,'ceramic',[(0,0),(.09,0),(.155,.016),(.153,.020),(.09,.007),(0,.007)],(0,0,0),CR,44)
    for i in range(4):
        a=i*pi/2+.3;o=M();n=12;R_=.085;t=np.linspace(0,pi,n+1)
        for k0,k1,C in((0,.80,(.80,.10,.10)),(.80,.90,(.86,.88,.72)),(.90,1.,(.10,.30,.10))):
            for s in(-1,1):
                V=np.array([(R_*q*cos(u),R_*q*sin(u),s*.011) for q in(k0,k1) for u in t]);N=n+1;F=np.array([f for j in range(n) for f in((j,j+1,N+j+1),(j,N+j+1,N+j))]);F=F if s<0 else F[:,::-1];o.add('matte',V,F,V[:,:2],C,np.tile([0,0,float(s)],(len(V),1)))
        V=np.array([(R_*cos(u),R_*sin(u),z) for z in(-.011,.011) for u in t]);N=n+1;o.add('gloss',V,np.array([f for j in range(n) for f in((j,j+1,N+j+1),(j,N+j+1,N+j))]),V[:,:2],(.07,.25,.08),np.c_[V[:,0]/R_,V[:,1]/R_,0*V[:,0]]);f_(o,'matte',2*R_*.8,.001,.022,0,.0005,0,(.80,.10,.10))
        for j in range(7):[S(o,'gloss',.0032,(.05*sin(j*2.4)*.9,.018+.0065*j,s*.011),SN,1.5,6) for s in(-1,1)]
        m.merge(o,(.088*cos(a),.014,.088*sin(a)),pi/2-a,1,.22)
    for i in range(9):b_(m,'matte',.026,.020,.026,.040*cos(i*2.4)*((i%3)/2),.017+.019*(i//5),.040*sin(i*2.4)*((i%3)/2),(.93,.91,.85),.003)
    return m
def jug():   # an unglazed clay jug that keeps water cool, two glasses
    m=M();Cj=(.72,.50,.36);L(m,'clay' if 0 else 'matte',[(0,0),(.055,0),(.095,.05),(.108,.12),(.085,.19),(.040,.235),(.034,.27),(.044,.295),(.038,.297),(.028,.27),(0,.26)],(0,0,0),Cj,36);T(m,'matte',[(.036,.275,0),(.085,.285,0),(.120,.235,0),(.096,.165,0)],.010,9,Cj,k=10);T(m,'matte',[(-.070,.205,0),(-.105,.235,0),(-.120,.262,0)],.011,9,Cj)
    for x,z in((-.14,.10),(.02,.165)):L(m,'clear',[(0,0),(.027,0),(.033,.10),(.031,.10),(.025,.005),(0,.005)],(x,0,z),(.85,.93,.92),20);cy(m,'clear',.027,.06,(x,.006,z),(.70,.88,.92),n=18)
    return m
def prs():   # pressing wildflowers: a wooden press with four screws, and a page of dried flowers
    m=M()
    for y in(.0,.052):rb(m,'oak',.22,.28,y,y+.014,.012,-.16,0,WL)
    for i in range(6):b_(m,'paper',.19,.0052,.25,-.16,.0172+.0062*i,0,((.88,.85,.76),(.72,.62,.46))[i%2],0)
    for a in(-1,1):
        for b in(-1,1):x,z=-.16+a*.088,b*.118;cy(m,'brass',.004,.075,(x,.010,z),BZ,n=8);cy(m,'brass',.010,.006,(x,.070,z),BZ,n=14);b_(m,'brass',.034,.007,.006,x,.078,z,BZ,.002)
    b_(m,'paper',.26,.003,.34,.12,.0015,0,(.92,.89,.81),0)
    for i,(x,z,C) in enumerate(((.05,-.05,(.72,.10,.08)),(.13,-.08,(.50,.34,.62)),(.20,-.04,(.86,.66,.12)),(.08,.09,(.88,.84,.80)),(.17,.09,(.70,.30,.44)))):
        T(m,'matte',[(x,.0045,z+.07),(x+.006*sin(i),.0045,z+.03),(x,.0045,z)],.0012,5,(.30,.38,.18));[b_(m,'matte',.010,.0008,.020,x+s*.009,.0042,z+.045+.012*s,(.32,.42,.20),0) for s in(-1,1)]
        n=5+i%3
        for k in range(n):a=2*pi*k/n;o=M();b_(o,'matte',.012,.0010,.017,0,0,.010,C,0);m.merge(o,(x,.0046,z),a)
        cy(m,'matte',.0035,.002,(x,.0046,z),(SN,OC)[i%2],n=9)
    return m
def enl():   # a photo enlarger: a board, a column, a lamp house with a lens
    m=M();b_(m,'oak',.42,.022,.48,0,.011,0,WD,.005);T(m,'steel',[(0,.02,-.19),(0,.74,-.19)],.017,14,ST_);b_(m,'black',.06,.07,.13,0,.50,-.15,SN,.008);L(m,'gloss',[(0,0),(.045,0),(.075,.06),(.080,.19),(.055,.26),(.022,.285),(0,.285)],(0,.47,-.02),(.10,.11,.11),32)
    for i in range(5):b_(m,'black',.105-.010*(4-i)*.6,.012,.105-.010*(4-i)*.6,0,.385+.016*i,-.02,(.03,.03,.03),.002)
    cy(m,'black',.027,.045,(0,.340,-.02),SN,n=24);ring(m,'steel',.027,.003,(0,.345,-.02),ST_,24,0,6);cy(m,'black',.02,.03,(.045,.49,-.15),SN,n=16,rz=pi/2);b_(m,'steel',.26,.004,.31,0,.024,.05,ST_,.001);b_(m,'paper',.235,.002,.285,0,.027,.05,(.90,.90,.88),0);return m
def trays():
    m=M()
    for i,(C,W_) in enumerate((((.90,.88,.82),(.55,.60,.58)),((.55,.13,.08),(.62,.58,.50)),((.90,.88,.82),(.58,.62,.62)))):
        x=-.34+.34*i;b_(m,'enamel',.28,.006,.36,x,.003,0,C,0)
        for s in(-1,1):b_(m,'enamel',.008,.052,.37,x+s*.142,.029,0,C,.002);b_(m,'enamel',.28,.052,.008,x,.029,s*.181,C,.002)
        b_(m,'gloss',.274,.003,.354,x,.024,0,W_,0);b_(m,'paper',.16,.001,.20,x+.01,.0264,.02,(.86,.86,.84),0);b_(m,'matte',.13,.0008,.09,x+.01,.0272,-.01,(.40,.42,.43)if i else(.70,.70,.69),0);b_(m,'matte',.07,.0008,.07,x+.02,.0278,.05,(.20,.21,.22) if i else(.60,.60,.60),0)
    rod(m,'oak',(.40,.060,-.10),(.30,.045,.12),.005,WL,7);return m
def line_():   # prints hung up to dry: pictures of white houses, palms and the shore in gray
    m=M();W=1.5;T(m,'cord',[(-W/2,.15,.02),(-W/4,.125,.02),(0,.117,.02),(W/4,.125,.02),(W/2,.15,.02)],.0022,5,CR);[cy(m,'steel',.006,.020,(s*W/2,.150,.01),ST_,n=10,rx=pi/2) for s in(-1,1)]
    for i in range(6):
        x=-.60+.24*i;y=.124+.02*(x/.75)**2;w,h=(.17,.22) if i%2 else(.19,.15);o=M();b_(o,'paper',w,h,.002,0,-h/2,0,(.90,.90,.88),0);b_(o,'matte',w-.02,h-.02,.0008,0,-h/2,.0015,((.66,.67,.68),(.74,.75,.76),(.58,.60,.61))[i%3],0);q=w-.02;z=.0024
        if i%3==0:b_(o,'matte',q,.045,.0008,0,-h+.0325,.0021,(.30,.31,.32),0);b_(o,'matte',q*.5,.07,.0008,-.01,-h+.065,z+.0006,(.88,.88,.87),0);[b_(o,'matte',q*.36,.008,.0006,-.01,-h+.050+.022*k,z+.0015,(.30,.31,.33),0) for k in range(3)]
        elif i%3==1:b_(o,'matte',q,.05,.0008,0,-h+.035,.0021,(.44,.45,.46),0);b_(o,'matte',.006,.09,.0008,.02,-h+.09,z+.0006,(.16,.17,.17),0);[(lambda e:o.merge(e,(.02,-h+.135,z+.0012),0,1,0,a))(_lf()) for a in(.2,1.1,2.0,2.9,3.6,-.4)]
        else:b_(o,'matte',q,.055,.0008,0,-h+.037,.0021,(.36,.38,.40),0);[b_(o,'matte',q*.8,.003,.0006,.01*(-1)**k,-h+.025+.013*k,z+.0012,(.80,.81,.82),0) for k in range(3)];cy(o,'matte',.014,.0008,(.03,-.045,.002),(.90,.90,.89),n=18,rx=pi/2)
        b_(o,'oak',.010,.032,.010,0,.004,.002,WL,.002);m.merge(o,(x,y,.022),0,1,0,.04*sin(i*2.1))
    return m
def _lf():o=M();b_(o,'matte',.045,.005,.0006,.022,0,0,(.14,.15,.15),0);return o
def ldy():   # washing lines on two iron posts, with sheets, towels and a striped beach towel
    m=M();W=2.6;H=1.85
    for s in(-1,1):rod(m,'gloss',(s*W/2,0,0),(s*W/2,H,0),.021,GN,12);rod(m,'gloss',(s*W/2,H-.03,-.45),(s*W/2,H-.03,.45),.015,GN,10);cy(m,'limest',.17,.10,(s*W/2,0,0),TZ_,n=28);[rod(m,'gloss',(s*W/2,H-.32,0),(s*W/2,H-.03,t*.28),.010,GN,8) for t in(-1,1)]
    for z in(-.42,0,.42):T(m,'cord',[(-W/2,H-.015,z),(0,H-.05,z),(W/2,H-.015,z)],.003,5,CR,k=10)
    def cl(x0,x1,z,L_,C,st=None):
        n=18;k=7;u=np.linspace(0,1,n+1);v=np.linspace(0,1,k+1)
        for s in(-1,1):
            P=[];N=[];K=[]
            for a in v:
                for b in u:
                    x=x0+(x1-x0)*b;f=.018*a*sin(b*19+z*9)+.03*a*a*sin(b*5+x0);P.append((x,H-.045-L_*a,z+f+s*.002));d=(.018*a*19*cos(b*19+z*9)+.15*a*a*cos(b*5+x0))/(x1-x0);q=np.array([-d*s,0,s]);N.append(q/np.linalg.norm(q));K.append(C if not st or int(a*13)%2 else st)
            m.add('linen',np.array(P),np.array([t for j in range(k) for i in range(n) for p in(j*(n+1)+i,) for t in(((p,p+n+1,p+1),(p+1,p+n+1,p+n+2)) if s>0 else((p,p+1,p+n+1),(p+1,p+n+2,p+n+1)))]),np.array(P)[:,:2],C,np.array(N)) if not st else [m.add('linen',np.array(P)[j*(n+1):(j+2)*(n+1)],np.array([t for i in range(n) for p in(i,) for t in(((p,p+n+1,p+1),(p+1,p+n+1,p+n+2)) if s>0 else((p,p+1,p+n+1),(p+1,p+n+2,p+n+1)))]),np.array(P)[j*(n+1):(j+2)*(n+1),:2],C if j%2 else st,np.array(N)[j*(n+1):(j+2)*(n+1)]) for j in range(k)]
        for x in np.linspace(x0+.03,x1-.03,max(2,round((x1-x0)/.35))):b_(m,'oak',.011,.06,.014,x,H-.038,z,WL,.002)
    cl(-1.15,.30,-.42,1.30,(.94,.93,.89));cl(.40,1.10,-.42,1.02,CR,BL);cl(-1.05,-.45,0,.72,OC);cl(-.35,.20,0,.72,(.50,.64,.58));cl(.35,1.12,0,1.12,(.94,.93,.89));cl(-1.10,-.10,.42,.95,(.80,.86,.86));cl(.05,.55,.42,.62,RU,CR);cl(.68,1.08,.42,.58,(.92,.90,.84));return m
def pla():   # a plant stand with round shelves for the curve of a balcony
    m=M()
    for i in range(3):a=2*pi*i/3+pi/2;T(m,'steel',[(.20*cos(a),0,.20*sin(a)),(.16*cos(a),.95,.16*sin(a))],.008,9,(.20,.30,.26))
    r=np.random.RandomState(7)
    for j,(y,R_) in enumerate(((.20,.20),(.55,.185),(.92,.17))):
        L(m,'gloss',[(0,0),(R_,0),(R_+.004,.006),(R_,.012),(0,.012)],(0,y,0),GN,36);L(m,'matte',[(0,0),(.060,0),(.085,.13),(.092,.13),(.092,.15),(.080,.15),(.076,.135),(0,.135)],(0,y+.012,0),(.60,.27,.15),28);P=[];D_=[];N_=[];c_=[]
        for k in range(70):a=r.rand()*2*pi;t=.25+1.15*r.rand();d=np.array([cos(a)*cos(t),sin(t)*.9+.1,sin(a)*cos(t)]);p=np.array([0,y+.15,0])+d*(.05+.13*r.rand());n=np.array([cos(a)*.3,1,sin(a)*.3]);n/=np.linalg.norm(n);P.append(p);D_.append(d);N_.append(n);c_.append(tuple(np.array(((.14,.30,.10),(.20,.36,.22),(.12,.27,.13))[j])*(.8+.5*r.rand())))
        leaf_(m,P,D_,N_,(.085,.10,.08)[j],(.050,.022,.060)[j],c_)
        if j!=1:
            for k in range(7):a=r.rand()*6.3;q=.06+.06*r.rand();h_=y+.27+.06*r.rand();rod(m,'matte',(q*.4*cos(a),y+.16,q*.4*sin(a)),(q*cos(a),h_,q*sin(a)),.0022,(.25,.38,.16),5);[S(m,'matte',.013,(q*cos(a)+.014*cos(b),h_+.006*(b>3),q*sin(a)+.014*sin(b)),((.78,.10,.08),0,(.90,.86,.84))[j],1,7) for b in(0,1.6,3.1,4.7)]
    return m
def art():   # a picture of plain shapes: a white house with long balconies, an orange sun, a palm, the sea
    m=M();W,H=.72,.96;[b_(m,'oak',.022,H,.022,s*(W/2-.011),0,.011,WA,.002) for s in(-1,1)];[b_(m,'oak',W,.022,.022,0,s*(H/2-.011),.011,WA,.002) for s in(-1,1)];z=.010
    def r_(w,h,x,y,C,k):b_(m,'matte',w,h,.0012,x,y,z+.0014*k,C,0)
    r_(W-.04,H-.04,0,0,(.90,.84,.70),0);o=M();cy(o,'matte',.13,.0012,(0,0,0),(.84,.40,.12),n=44);m.merge(o,(.15,.24,z+.0012),0,1,pi/2);r_(W-.04,.17,0,-.16,(.16,.38,.46),1.9);r_(W-.04,.22,0,-.35,(.80,.68,.46),2.4)
    for k in range(4):r_(.16,.006,-.20+.13*k,-.11-.03*(k%2),(.60,.74,.74),3+k%2*.0)
    r_(.34,.46,-.10,-.06,(.95,.93,.87),4);[(r_(.28,.045,-.13,.07-.13*k,(.20,.26,.26),5),r_(.40,.030,-.07,.015-.13*k,(.98,.96,.91),6),r_(.40,.008,-.07,-.004-.13*k,(.70,.66,.58),7)) for k in range(3)];r_(.045,.40,.045,-.05,(.34,.44,.42),8);[r_(.045,.006,.045,-.22+.05*k,(.95,.93,.87),9) for k in range(8)]
    T(m,'matte',[(.24,-.36,z+.016),(.225,-.15,z+.016),(.25,.06,z+.016)],.008,6,(.34,.22,.13))
    for a in(-.5,.15,.8,1.6,2.4,3.0,3.7):T(m,'matte',[(.25,.06,z+.016),(.25+.07*cos(a),.06+.07*sin(a)+.01,z+.017),(.25+.12*cos(a),.06+.11*sin(a)-.035,z+.016)],.0065,5,(.16,.32,.18),k=6)
    return m
S_='Tel Aviv 1930s';_h='tel aviv israel 1930s modern white city mediterranean flat';_w=['#ffffff','#d8b890','#a87a52','#6f4c34','#b9a68a'];_c=['#4f6f78','#a8553a','#c9a557','#6b7d5c','#8a8579','#d8cfbb','#33475a'];_p=['#a9c6bd','#efe6d0','#d9b25e','#7fa3b5','#c98a6a','#ffffff'];_1=['#ffffff']
add12(S_,'Seating',[('tb_arm','Easy chair with round wooden arms','armchair cushion reading living '+_h,chair,_c),('tb_sof','Sofa with round wooden arms','couch three seat living '+_h,lambda:chair(3),_c),('tb_din','Dining chair with a curved back','kitchen desk side '+_h,din,_w),('tb_stl','Round three-legged stool','kitchen plant seat '+_h,stool,_w),('tb_bch','Striped folding beach chair','deck sling canvas balcony roof '+_h,bch,_c)])
add12(S_,'Tables',[('tb_tab','Dining table with pull-out leaves','extending kitchen '+_h,tab,_w),('tb_low','Round coffee table with a shelf','low sofa '+_h,low,_w),('tb_nst','Nightstand with one drawer','bedside table '+_h,nst,_w),('tb_dsk','Desk with one round corner','writing study homework drawers '+_h,dsk,_w)])
add12(S_,'Beds',[('tb_bed','Double bed with rounded boards','bedroom '+_h,bed,_p),('tb_day','Daybed with three cushions','couch single guest bed '+_h,day,_c)])
add12(S_,'Storage',[('tb_sid','Sideboard with round ends','buffet credenza dining dishes drawers '+_h,sid,_w),('tb_war','Wardrobe with round corners','closet clothes armoire '+_h,war,_w),('tb_gls','Display cabinet with glass doors','china dishes vitrine '+_h,gls,_w)])
add12(S_,'Kitchen',[('tb_kit','Kitchen cabinet with a terrazzo top','counter base drawers '+_h,lambda:kitu(0),_p),('tb_snk','Terrazzo sink cabinet','kitchen sink tap '+_h,lambda:kitu(1),_p),('tb_stv','Enamel gas cooker on legs','stove range oven burners '+_h,stv,_1),('tb_wck','Small kerosene burner with a pot','wick stove cooking stew '+_h,wick,_1)])
add12(S_,'Lamps',[('tb_pen','Enamel hanging lamp','pendant kitchen dining '+_h,pen,_p),('tb_cei','Flat milk-glass ceiling lamp','flush drum hall '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('tb_flo','Bent-tube floor lamp','standing reading '+_h,flo,_p),('tb_lmp','Desk lamp with a small shade','table bedside reading '+_h,lmp,_p)])
add12(S_,'Lamps',[('tb_owl','Round outdoor wall lamp with a guard','porch balcony roof bulkhead '+_h,bulk,_1),('tb_sco','Milk-glass globe wall lamp','sconce hall bathroom '+_h,sco,_1)],'w')
add12(S_,'Outdoor sports',[('tb_pad','Beach paddles and a ball','matkot racket game sand '+_h,pad,_1)])
add12(S_,'Play',[('tb_til','Number-tile game','family board game racks numbers table '+_h,tiles,_1)])
add12(S_,'Food',[('tb_sal','Chopped salad with bread','tomato cucumber breakfast supper '+_h,sal,_1),('tb_mel','Watermelon with white cheese','summer fruit snack supper '+_h,mel,_1)])
add12(S_,'Little things',[('tb_jug','Clay water jug and two glasses','cool water pitcher '+_h,jug,_1),('tb_prs','Flower press and a page of wildflowers','nature learning botany pressed hobby '+_h,prs,_1)])
add12(S_,'Workshop',[('tb_enl','Photo enlarger','darkroom photography film prints hobby '+_h,enl,_1),('tb_try','Three developing trays','darkroom photography prints hobby '+_h,trays,_1)])
add12(S_,'Wall art',[('tb_lin','Prints hung up to dry','darkroom photography line black and white pictures '+_h,line_,_1),('tb_art','Picture of a white house by the sea','poster print orange sun palm shore '+_h,art,_1)],'w')
add12(S_,'Outdoors',[('tb_ldy','Washing lines full of laundry','clothesline drying roof sheets towels '+_h,ldy,_1)])
add12(S_,'Plants',[('tb_pla','Three pots on a round stand','plant stand balcony geranium herbs '+_h,pla,_1)])
LAMP.update(tb_pen=(-.58,1.5),tb_cei=(-.10,1.2),tb_flo=(.88,1.2),tb_lmp=(.72,.7),tb_owl=(.5,.9),tb_sco=(.72,.7))
KIT2+=KIT12[K145:]
import opener
for _i,_f in dict(tb_nst=nst,tb_dsk=dsk,tb_sid=sid,tb_war=war,tb_gls=gls,tb_kit=lambda o:kitu(0,o),tb_snk=lambda o:kitu(1,o),tb_stv=stv).items():opener.OWN[_i]=lambda _f=_f:_f(1)
