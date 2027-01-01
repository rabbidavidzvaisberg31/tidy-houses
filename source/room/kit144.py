"""Furniture and things for a Scottish tower house: dark carved oak, thick checked wool, wrought iron and stone. Our own designs; the checks belong to no family, and nobody`s arms are on anything."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K144=len(KIT12);_cy0=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=24,rx=0,rz=0):return _cy0(m,mat,r,h,(c[0],c[1]+h/2,c[2]),C,n=n,rx=rx,rz=rz)   # stands on its height
def f_(m,mat,w,h,d,x,y,z,C,r=0):   # a plain box, without rounded edges; wide faces in small squares, so that shade gathers in the corners only
    V=np.array([(a,b,c) for a in(-w/2,w/2) for b in(-h/2,h/2) for c in(-d/2,d/2)])+(x,y,z)
    for q,n in(((0,1,3,2),(-1,0,0)),((4,6,7,5),(1,0,0)),((0,4,5,1),(0,-1,0)),((2,3,7,6),(0,1,0)),((1,5,7,3),(0,0,1)),((0,2,6,4),(0,0,-1))):
        P=V[list(q)];u,v=P[1]-P[0],P[3]-P[0];lu,lv=np.linalg.norm(u),np.linalg.norm(v);nu,nv=[max(1,min(9,round(l/.13))) if min(lu,lv)>.11 and mat!='wool' else 1 for l in(lu,lv)]   # cloth: the bands lie on it and would shade it black
        G=np.array([(a/nu,b/nv) for b in range(nv+1) for a in range(nu+1)],float);F=np.array([t for b in range(nv) for a in range(nu) for k in(b*(nu+1)+a,) for t in((k,k+1,k+nu+2),(k,k+nu+2,k+nu+1))]);m.add(mat,P[0]+G[:,:1]*u+G[:,1:]*v,F,G,C,np.tile(np.array(n,float),(len(G),1)))
_b0=bowl
_v=open(__file__.replace('kit2.py','kit118.py')).read();exec(_v[_v.index('def bowl('):_v.index('def cnpan(')]);_sb=bowl;bowl=_b0
OA=(.235,.135,.070);OD=(.285,.165,.090);ID=(.045,.045,.050);SB=(.56,.53,.48);SD=(.42,.40,.365);BZ=(.62,.42,.14);CR=(.84,.80,.70);LG=(1,.84,.58);ST_=(.72,.73,.74);FC=(.90,.89,.85)
GR,MA,NV,OC,HE=(.085,.17,.105),(.33,.055,.050),(.060,.085,.17),(.62,.40,.10),(.30,.20,.34)
def turned(m,x,z,y0,y1,r=.045,C=OA,mat='oak'):   # a turned leg: a square block at each end, a fat vase between
    h=y1-y0;q=r*1.9;b_(m,mat,q,h*.16,q,x,y0+h*.08,z,C,.004);b_(m,mat,q,h*.20,q,x,y1-h*.10,z,C,.004)
    L(m,mat,[(0,0),(r*.72,0),(r*.95,h*.03),(r*.55,h*.07),(r*.62,h*.10),(r*1.12,h*.34),(r*1.05,h*.42),(r*.58,h*.54),(r*.92,h*.58),(r*.70,h*.64),(0,h*.64)],(x,y0+h*.16,z),C,22)
def carve(m,w,h,x,y,z,k=0,C=OA,D=OD):   # a carved panel: a sunk field with an arch, a rosette or a lozenge; faces +z
    f_(m,'oak',w,h,.006,x,y,z,D)
    for s in(-1,1):f_(m,'oak',.018,h,.016,x+s*(w/2-.009),y,z+.004,C);f_(m,'oak',w-.036,.018,.016,x,y+s*(h/2-.009),z+.004,C)
    r=min(w,h)*.30
    if k==0:
        for i in range(6):a=pi*i/3;S(m,'oak',r*.30,(x+r*.62*cos(a),y+r*.62*sin(a),z+.004),C,1,9)
        S(m,'oak',r*.24,(x,y,z+.006),C,1,9);o=M();ring(o,'oak',r*1.12,.008,(0,0,0),C,26,0,6);m.merge(o,(x,y,z+.004),0,1,pi/2)
    elif k==1:
        for e in(1.,.55):P=[(x-w*.36*e,y),(x,y+h*.38*e),(x+w*.36*e,y),(x,y-h*.38*e)];[rod(m,'oak',(*P[i],z+.004),(*P[(i+1)%4],z+.004),.007,C,6) for i in range(4)]
        S(m,'oak',.018,(x,y,z+.004),C,1,8)
    else:
        w_=w*.34;yb=y-h/2+.03;ys=y+h/2-.045-w_;[f_(m,'oak',.022,ys-yb,.014,x+s*w_,(yb+ys)/2,z+.005,C) for s in(-1,1)];T(m,'oak',[(x+w_*cos(a),ys+w_*sin(a),z+.005) for a in np.linspace(0,pi,13)],.011,6,C)
        for a in np.linspace(.35,pi-.35,5):rod(m,'oak',(x,ys,z+.004),(x+w_*.8*cos(a),ys+w_*.8*sin(a),z+.004),.006,C,5)
        for i in range(3):S(m,'oak',.016,(x,yb+.03+(ys-yb-.04)*i/2,z+.004),C,1,7)
def wool(m,W,H,x,y,z,ax,C,t=.010,rep=.30,mat='wool'):   # thick checked wool, one sheet of cloth: a ground, broad bands and thin lines both ways. ax 0 lies flat, 1 hangs facing z, 2 hangs facing x
    A,B,E=C;put=lambda a,b,c,d,k,col:(f_(m,mat,a,k,b,x+c,y,z+d,col) if ax==0 else f_(m,mat,a,b,k,x+c,y+d,z,col) if ax==1 else f_(m,mat,k,b,a,x,y+d,z+c,col))
    put(W,H,0,0,t,A)
    for f0,n,L_,f in((1,max(1,round(W/rep)),W,lambda c,w,k,col:put(w,H-.004,c,0,k,col)),(0,max(1,round(H/rep)),H,lambda c,w,k,col:put(W-.004,w,0,c,k,col))):
        for i in range(n):
            c=-L_/2+L_*(i+.5)/n;q=L_/n
            e=.0028 if f0 else .0056;f(c,q*.34,t+e,tuple(a*.55+b*.45 for a,b in zip(A,B)));f(c,q*.045,t+e+.0056,E);[f(c+s*q*.27,q*.035,t+e+.0056,B) for s in(-1,1)]
def cushw(m,W,D,x,y,z,C,h=.07):BW(m,'wool',W,h,D,(x,y+h/2,z),C[0],r=.026,seg=1.1,puff=.014)
CK=(GR,NV,OC);CT=((.80,.80,.80),(.42,.42,.42),(1,1,1))   # CT: checks in shades of whatever color is chosen
def chr_(arm=1):   # a tall narrow carved back, a seat that widens to the front, arms that curve round whoever sits
    m=M();ys=.45;wf,wb,D=(.62,.30,.46) if arm else (.46,.40,.42)
    for s in(-1,1):turned(m,s*(wf/2-.04),D/2-.04,0,.70 if arm else ys-.02,.030);b_(m,'oak',.045,ys,.045,s*(wb/2-.02),ys/2,-D/2+.03,OA,.004)
    P=[(-wf/2,D/2),(wf/2,D/2),(wb/2+.02,-D/2),(-wb/2-.02,-D/2)]
    for y0,y1,e in((ys-.03,ys,0),(ys-.10,ys-.03,-.035)):
        q=np.array([(a+np.sign(a)*e,b+np.sign(b)*e) for a,b in P]);n=len(q)
        t_=np.array([(a,y1,b) for a,b in q]);u_=np.array([(a,y0,b) for a,b in q]);m.add('oak',t_,np.array([[0,1,2],[0,2,3]]),t_[:,[0,2]],OA,np.tile((0,1.,0),(4,1)));m.add('oak',u_,np.array([[0,2,1],[0,3,2]]),u_[:,[0,2]],OA,np.tile((0,-1.,0),(4,1)))
        for i in range(n):j=(i+1)%n;v=np.array([t_[i],t_[j],u_[j],u_[i]]);nn=np.cross(v[2]-v[0],v[1]-v[0]);nn/=np.linalg.norm(nn);c_=v.mean(0);ot=nn@np.array([c_[0],0,c_[2]])>0;nn=nn if ot else -nn;F_=np.array([[0,2,1],[0,3,2]]) if ot else np.array([[0,1,2],[0,2,3]]);m.add('oak',v,F_,v[:,:2],OA,np.tile(nn,(4,1)))
    H=1.22 if arm else 1.02;b=M();h=H-ys;w=wb+.02
    for s in(-1,1):b_(b,'oak',.045,h,.035,s*(w/2-.022),h/2,0,OA,.004)
    b_(b,'oak',w-.04,h-.06,.016,0,h/2,-.004,OD,0);carve(b,w-.10,h*.52,0,h*.60,.008,2 if arm else 1);carve(b,w-.10,h*.20,0,h*.19,.008,1 if arm else 0);b_(b,'oak',w+.05,.035,.055,0,h,0,OA,.006);T(b,'oak',[((w/2-.01)*cos(a),h+.015+.085*sin(a),0) for a in np.linspace(0,pi,11)],.016,8,OA);f_(b,'oak',w-.06,.05,.016,0,h+.035,0,OD);m.merge(b,(0,ys-.02,-D/2+.03),0,1,-.13)
    if arm:
        for s in(-1,1):T(m,'oak',[(s*(wb/2-.005),.80,-D/2-.01),(s*(wb/2+.05),.775,-D/2+.16),(s*(wf/2+.01),.735,D/2-.16),(s*(wf/2-.035),.72,D/2+.0)],.022,9,OA);S(m,'oak',.030,(s*(wf/2-.035),.718,D/2+.005),OA,1,10)
    for s in(-1,1):rod(m,'oak',(s*(wf/2-.04),.07,D/2-.04),(s*(wb/2-.02),.07,-D/2+.03),.015,OA,8)
    rod(m,'oak',(-wf/2+.04,.07,D/2-.04),(wf/2-.04,.07,D/2-.04),.015,OA,8);cushw(m,(wf+wb)/2-.06,D-.10,0,ys,.01,(MA,),.045);return m
def settle(W=1.70):   # a high-backed oak settle with checked cushions, out of the draft
    m=M();D,ys,H=.56,.40,1.18
    for s in(-1,1):b_(m,'oak',.045,ys+.24,D,s*(W/2-.022),(ys+.24)/2,0,OA,.005);b_(m,'oak',.045,H,.07,s*(W/2-.022),H/2,-D/2+.02,OA,.005);b_(m,'oak',.075,.035,D+.02,s*(W/2-.025),ys+.255,.01,OA,.008)
    b_(m,'oak',W-.08,.035,D-.03,0,ys-.018,.01,OA,.005);b_(m,'oak',W-.09,ys-.09,.020,0,(ys-.09)/2+.05,D/2-.03,OD,.002);n=4;q=(W-.10)/n
    for i in range(n):carve(m,q-.02,ys-.13,-W/2+.05+q*(i+.5),.225,D/2-.017,i%2)
    b=M();h=H-ys;b_(b,'oak',W-.09,h,.022,0,h/2,0,OD,0)
    for i in range(n):carve(b,q-.02,h*.42,-W/2+.05+q*(i+.5),h*.74,.014,2 if i%2==0 else 0)
    b_(b,'oak',W+.06,.045,.07,0,h+.01,.01,OA,.008);m.merge(b,(0,ys,-D/2+.045),0,1,-.10)
    for i in range(2):
        x=(W-.10)/4*(2*i-1);BW(m,'wool',W/2-.07,.10,D-.07,(x,ys+.05,.015),(1,1,1),r=.035,seg=1.2,puff=.014);o=M();BW(o,'wool',.44,.40,.12,(0,.20,0),(1,1,1),r=.05,seg=1.1,puff=.02);m.merge(o,(x+(.12 if i else -.12),ys+.09,-D/2+.18),0,1,-.22)
    return m
def sofa(W):   # a deep sofa in thick wool, with turned feet and round arms
    m=M();D,ys=.92,.43
    for a in(-1,1):
        for b in(-1,1):L(m,'oak',[(0,0),(.028,0),(.042,.03),(.030,.06),(.036,.10),(0,.10)],(a*(W/2-.09),0,b*(D/2-.09)),OA,18)
    BW(m,'wool',W-.06,.20,D-.08,(0,.20,0),(.92,.92,.92),r=.04,seg=1.1,puff=.006);k=max(1,round((W-.44)/.72));w=(W-.44)/k
    for s in(-1,1):BW(m,'wool',.20,.42,D-.06,(s*(W/2-.12),.33,.0),(1,1,1),r=.06,seg=1.1,puff=.008);o=M();cy(o,'wool',.125,D-.03,(0,-(D-.03)/2,0),(1,1,1),n=26);m.merge(o,(s*(W/2-.12),.60,.0),0,1,pi/2);o=M();cy(o,'oak',.050,.014,(0,0,0),OA,n=20);m.merge(o,(s*(W/2-.12),.60,D/2-.016),0,1,pi/2)
    o=M();BW(o,'wool',W-.10,.66,.20,(0,.33,0),(.96,.96,.96),r=.08,seg=1.1,puff=.01);m.merge(o,(0,.28,-D/2+.14),0,1,-.14)
    for i in range(k):
        x=-W/2+.22+w*(i+.5);BW(m,'wool',w-.01,.16,D-.26,(x,ys-.06,.09),(1,1,1),r=.05,seg=1.2,puff=.016);o=M();BW(o,'wool',w-.02,.46,.17,(0,.23,0),(1,1,1),r=.06,seg=1.2,puff=.02);m.merge(o,(x,ys+.01,-D/2+.30),0,1,-.20)
    for s in((-1,1) if k>1 else ()):
        o=M();BW(o,'wool',.42,.42,.11,(0,.21,0),GR,r=.045,seg=1.1,puff=.02);wool(o,.26,.26,0,.21,.060,1,CK,.004,.26);m.merge(o,(s*(W/2-.42),ys+.03,-D/2+.47),-s*.25,1,-.24)
    return m
def table(W=2.5,D=.92):   # a long table: six turned legs and a rail near the floor
    m=M();h=.755;n=5
    for i in range(n):b_(m,'oak',W,.045,D/n-.003,0,h-.0225,-D/2+D/n*(i+.5),tuple(c*(.94+.05*(i%3)) for c in OA),.004)
    X=(-W/2+.20,0,W/2-.20) if W>1.8 else (-W/2+.16,W/2-.16)
    for z in(-1,1):b_(m,'oak',W-.32,.10,.030,0,h-.095,z*(D/2-.11),OA,.003);b_(m,'oak',W-.34,.045,.05,0,.10,z*(D/2-.11),OA,.004);[turned(m,x,z*(D/2-.11),0,h-.045,.050) for x in X];[S(m,'oak',.018,(-W/2+.28+(W-.56)*i/12,h-.095,z*(D/2-.092)),OA,1,7) for i in range(13)]
    for x in(X[0],X[-1]):b_(m,'oak',.030,.10,D-.26,x,h-.095,0,OA,.003);b_(m,'oak',.05,.045,D-.26,x,.10,0,OA,.004)
    return m
def small(W,D,h,dr=0):   # a side table, a coffee table, a desk
    m=M();b_(m,'oak',W,.032,D,0,h-.016,0,OA,.007)
    for a in(-1,1):
        b_(m,'oak',W-.14,.11 if dr else .07,.022,0,h-.032-(.055 if dr else .035),a*(D/2-.055),OA,.002);b_(m,'oak',.022,.11 if dr else .07,D-.12,a*(W/2-.055),h-.032-(.055 if dr else .035),0,OA,.002);b_(m,'oak',W-.12,.028,.030,0,.085,a*(D/2-.055),OA,.003);b_(m,'oak',.030,.028,D-.12,a*(W/2-.055),.085,0,OA,.003);[turned(m,a*(W/2-.055),b*(D/2-.055),0,h-.032,.030) for b in(-1,1)]
    if dr:
        for i in range(dr):x=-W/2+.08+(W-.16)*(i+.5)/dr;w=(W-.16)/dr-.02;carve(m,w,.095,x,h-.088,D/2-.040,1);o=M();ring(o,'black',.022,.0035,(0,0,0),ID,16,0,6);m.merge(o,(x,h-.102,D/2-.020),0,1,pi/2)
    return m
def sheetb(m,W,y0,y1,z0,z1,C,pw=2):   # mattress, sheet, checked blanket folded at the foot, pillows; head at z0
    L_=z1-z0;BW(m,'linen',W,y1-y0,L_,(0,(y0+y1)/2,(z0+z1)/2),(.93,.92,.88),r=.05,seg=1.1,puff=.008);BW(m,'wool',W+.05,.07,L_*.66,(0,y1+.005,z1-L_*.33+.012),(1,1,1),r=.03,seg=1.2,puff=.006)
    wool(m,W+.062,.52,0,y1+.040,z1-.32,0,C,.016,.26);[wool(m,.52,.26,s*(W/2+.030),y1-.085,z1-.32,2,C,.010,.26) for s in(-1,1)]
    for i in range(pw):x=(W/pw)*(i+.5)-W/2;o=M();BW(o,'linen',min(.70,W/pw-.05),.17,.44,(0,.085,0),(.96,.95,.92),r=.07,seg=1.1,puff=.02);m.merge(o,(x,y1+.005,z0+.27),0,1,.16)
def four(W=1.62):   # a four-post bed with a carved oak head, a roof of oak and checked wool curtains tied back
    m=M();D,H,h=2.12,2.28,.50
    for a in(-1,1):
        b_(m,'oak',.085,H-.10,.085,a*(W/2+.01),(H-.10)/2,-D/2+.01,OA,.005);z=D/2-.01;b_(m,'oak',.10,.60,.10,a*(W/2+.01),.30,z,OA,.006);L(m,'oak',[(0,0),(.042,0),(.052,.05),(.030,.10),(.034,.16),(.070,.42),(.066,.50),(.032,.64),(.050,.68),(.036,.74),(.032,H-.80),(.048,H-.76),(.040,H-.70),(0,H-.70)],(a*(W/2+.01),.60,z),OA,24)
        b_(m,'oak',.035,.20,D-.10,a*(W/2+.01),.34,0,OA,.004)
    b_(m,'oak',W,.20,.035,0,.34,D/2-.01,OA,.004);n=4;q=W/n;[carve(m,q-.03,.17,-W/2+q*(i+.5),.34,D/2+.010,1) for i in range(n)];b_(m,'oak',W,H-.40,.025,0,.30+(H-.40)/2,-D/2+.01,OD,0);n=3;q=(W-.06)/n
    for i in range(n):carve(m,q-.03,.62,-W/2+.03+q*(i+.5),1.16,-D/2+.026,2 if i!=1 else 0);carve(m,q-.03,.30,-W/2+.03+q*(i+.5),1.70,-D/2+.026,1)
    for a in(-1,1):b_(m,'oak',.07,.15,D+.10,a*(W/2+.01),H-.05,0,OA,.006);b_(m,'oak',W+.10,.15,.07,0,H-.05,a*(D/2-.01),OA,.006)
    b_(m,'oak',W+.20,.035,D+.18,0,H+.035,0,OA,.010);n=4
    for i in range(1,n):b_(m,'oak',W,.05,.05,0,H-.005,-D/2+D*i/n,OD,.003)
    sheetb(m,W-.06,.36,h+.09,-D/2+.04,D/2-.07,CT)
    for a in(-1,1):   # curtains: folds of cloth gathered at the posts
        for zc,wd in((-D/2+.22,.34),(D/2-.26,.30)):
            n=7
            for i in range(n):
                z=zc-wd/2+wd*(i+.5)/n;x=a*(W/2+.045+(.014 if i%2 else -.012));tt=lambda y:1-.45*(1-min(1,abs(y-1.0)/.55))
                P=[(x,H-.14,z),(x,1.55,zc+(z-zc)*.9),(x+a*.004,1.02,zc+(z-zc)*.52),(x,.55,zc+(z-zc)*.95),(x,.16,z)];T(m,'wool',P,.030,7,((1,1,1),(1,1,1),(.70,.70,.70))[i%3])
            b_(m,'wool',.10,.05,wd*.66,a*(W/2+.045),1.02,zc,OC,.012)
    for a in(-1,1):wool(m,D-.02,.22,a*(W/2+.055),H-.20,0,2,CT,.008,.24)
    wool(m,W+.08,.22,0,H-.20,D/2+.045,1,CK,.008,.24);return m
def box(o=0):   # a bed shut in like a cupboard: two carved doors, a shelf, a chest in front to climb in by
    m=M();W,D,H=2.10,1.24,2.06;t=.035
    for s in(-1,1):b_(m,'oak',t,H-.05,D,s*(W/2-t/2),(H-.05)/2,0,OA,.003)
    b_(m,'oak',W-.06,H-.08,.016,0,H/2,-D/2+.01,OD,0);b_(m,'oak',W+.08,.06,D+.07,0,H-.02,.015,OA,.010);b_(m,'oak',W-.06,.025,D-.03,0,H-.065,0,OD,0);b_(m,'oak',W-.06,.03,D-.05,0,.42,-.01,OA,0);b_(m,'oak',W-.07,.40,.030,0,.22,D/2-.02,OA,.003);n=4;q=(W-.10)/n
    for i in range(n):carve(m,q-.03,.32,-W/2+.05+q*(i+.5),.22,D/2-.003,(0,1)[i%2])
    b_(m,'oak',W-.07,.10,.030,0,H-.12,D/2-.02,OA,.003);b_(m,'oak',W-.07,.022,.24,0,1.52,-D/2+.14,OA,.003)
    for i,(x,c) in enumerate(((-.78,MA),(-.72,GR),(-.66,OC),(-.60,NV))):b_(m,'leather',.04,.20,.14,x,1.632,-D/2+.13,c,.004)
    L(m,'gloss',[(0,0),(.05,0),(.055,.10),(.048,.10),(.044,.01),(0,.01)],(.62,1.532,-D/2+.14),CR,22)
    L_=W-.12;BW(m,'linen',L_,.16,D-.14,(0,.52,0),(.93,.92,.88),r=.05,seg=1.1,puff=.008);BW(m,'wool',L_*.66,.06,D-.12,(L_*.16,.605,0),(1,1,1),r=.028,seg=1.2,puff=.006);wool(m,.50,D-.118,L_/2-.30,.638,0,0,CK,.014,.25);c=M();BW(c,'linen',.44,.17,.72,(0,.085,0),(.96,.95,.92),r=.07,seg=1.1,puff=.02);m.merge(c,(-L_/2+.27,.60,0),0,1,0,-.14)
    h=H-.17-.44;w=(W-.07)/2
    for s in(-1,1):
        d=M();b_(d,'oak',w-.006,h-.01,.022,0,h/2,0,OA,.003);carve(d,w-.12,h*.50,0,h*.68,.014,2);carve(d,w-.12,h*.30,0,h*.22,.014,0);S(d,'black',.016,(-s*(w/2-.05),h*.46,.030),ID,1,10);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.035),.43,D/2-.010),s*(1.9 if o else 0))
    return m
def lids(m,W,D,H,o,C=OA):   # a lid with iron straps, and folded wool under it
    l=M();b_(l,'oak',W+.04,.035,D+.04,0,.0175,D/2+.02,C,.008);[b_(l,'black',.035,.006,D+.02,s*W*.32,.037,D/2+.02,ID,.002) for s in(-1,1)];b_(l,'black',.06,.09,.008,0,-.035,D+.044,ID,.003);m.merge(l,(0,H-.035,-D/2-.01),0,1,-1.25 if o else 0)
def kist(o=0,W=1.16,D=.50,H=.56):   # a big oak chest
    m=M()
    for s in(-1,1):b_(m,'oak',W,H-.12,.026,0,.08+(H-.12)/2,s*(D/2-.014),OA,.003);b_(m,'oak',.026,H-.12,D-.05,s*(W/2-.014),.08+(H-.12)/2,0,OA,.003);[b_(m,'oak',.07,H-.035,.07,s*(W/2-.022),(H-.035)/2,q*(D/2-.022),OA,.005) for q in(-1,1)]
    b_(m,'oak',W-.03,.02,D-.03,0,.10,0,OD,0);[carve(m,(W-.16)/3-.02,H-.20,-W/2+.08+(W-.16)/3*(i+.5),.08+(H-.12)/2,D/2+.002,(1,0,1)[i]) for i in range(3)];lids(m,W,D,H,o)
    if o:
        for i,C in enumerate(((GR,NV,OC),(MA,OC,CR),(NV,CR,MA))):x=-W/2+.21+i*.37;BW(m,'wool',.33,.16,D-.13,(x,H-.17,0),C[0],r=.03);wool(m,.30,D-.17,x,H-.092,0,0,C,.008,.2)
    return m
def cup(o=0,W=1.20,H=2.02,D=.50,kind=0):   # a carved cupboard of four doors; kind 1: a wardrobe with two tall ones
    m=M();t=.032
    for s in(-1,1):b_(m,'oak',t,H-.08,D,s*(W/2-t/2),(H-.08)/2+.03,0,OA,.003);[L(m,'oak',[(0,0),(.035,0),(.045,.025),(.035,.06),(0,.06)],(s*(W/2-.05),0,q*(D/2-.06)),OA,18) for q in(-1,1)]
    b_(m,'oak',W-.05,H-.13,.016,0,H/2,-D/2+.01,OD,0);b_(m,'oak',W-.05,.028,D-.02,0,.085,0,OA,0);b_(m,'oak',W+.10,.055,D+.08,0,H-.027,.012,OA,.012);b_(m,'oak',W+.02,.09,D+.02,0,H-.10,0,OA,.004);n=round(W/.09)
    for i in range(n):S(m,'oak',.018,(-W/2+W*(i+.5)/n,H-.10,D/2+.010),OA,1,7)
    ym=.86;rows=[(.10,H-.15)] if kind else [(.10,ym-.03),(ym+.03,H-.15)]
    if not kind:b_(m,'oak',W+.02,.06,D+.03,0,ym,.005,OA,.005)
    w=W/2-t-.004
    for j,(a,b) in enumerate(rows):
        h=b-a
        if not kind:b_(m,'oak',W-.06,.022,D-.06,0,a+h*.5,-.02,OA,0)
        for s in(-1,1):
            d=M();b_(d,'oak',w-.004,h-.008,.024,0,h/2,0,OA,.003)
            if kind:carve(d,w-.09,h*.50,0,h*.70,.015,2);carve(d,w-.09,h*.16,0,h*.34,.015,0);carve(d,w-.09,h*.17,0,h*.13,.015,1)
            else:carve(d,w-.09,h-.10,0,h/2,.015,(1,2)[j])
            x=-s*(w/2-.030);b_(d,'black',.014,.10,.012,x,h*.5,.020,ID,.004);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-t),a,D/2-.012),s*(1.75 if o else 0))
    if o and kind:
        rod(m,'black',(-W/2+.04,1.66,0),(W/2-.04,1.66,0),.012,ID,8);b_(m,'oak',W-.06,.022,D-.06,0,1.74,-.02,OA,0)
        for i,C in enumerate((CR,GR,MA,NV,HE,OC)):x=-.44+.175*i;BW(m,'wool',.065,.86+.08*(i%3),.40,(x,1.59-.42-.04*(i%3),0),C,r=.022,seg=1.1,puff=.01);T(m,'black',[(x,1.58,0),(x,1.66,0),(x+.01,1.68,0)],.003,5,ID)
        for i in range(3):BW(m,'leather',.11,.09,.28,(-.34+.32*i,.145,.02),(OA,ID,MA)[i],r=.035)
    elif o:
        y=.10+(ym-.13)*.5+.011
        for i in range(3):L(m,'steel',[(0,0),(.085,0),(.090,.012),(.088,.11),(.080,.11),(.078,.014),(0,.014)],(-.36+.34*i,y,0),(.60,.61,.60),24)
        for i in range(2):BW(m,'linen',.38,.18,.32,(-.26+.52*i,.19,-.01),(CR,(.93,.92,.88))[i],r=.03)
        for i in range(5):L(m,'gloss',[(0,0),(.045,0),(.075,.06),(.070,.06),(.042,.008),(0,.008)],(-.42+.21*i,.91,-.02),(CR,(.16,.25,.42))[i%2],22)
        y=.89+(H-.15-.89)*.5+.011
        for i in range(4):o_=M();L(o_,'gloss',[(0,0),(.11,0),(.135,.02),(.13,.02),(.105,.006),(0,.006)],(0,0,0),CR,28);m.merge(o_,(-.39+.26*i,y+.14,-D/2+.06),0,1,pi/2-.15)
    return m
def books(o=0):   # tall open shelves with a carved top
    return None
def fire(m,w,y,z,r=.05):   # logs and coals
    for i in range(3):o=M();cy(o,'bark',r,w*.8,(0,-w*.4,0),(.16,.10,.06),n=12);m.merge(o,(0,y+.05,z-.12+.12*i),0,1,0,pi/2)
    o=M();cy(o,'bark',r*.9,w*.66,(0,-w*.33,0),(.12,.08,.05),n=12);m.merge(o,(.02,y+.14,z-.02),.25,1,0,pi/2);rs=np.random.RandomState(4)
    for i in range(16):S(m,'glow',.022+.012*rs.rand(),(w*.72*(rs.rand()-.5),y+.05+.05*rs.rand(),z-.02+.24*(rs.rand()-.5)),(1,.30+.18*rs.rand(),.06),.7,7)
def hfire(W=2.50,H=2.36,D=.92):   # the great fireplace of a hall: clustered stone columns, one long stone across, a carved row of leaves and a straight hood to the ceiling
    m=M();j=.34;h=1.36;f_(m,'limest',W+.24,.09,D+.34,0,.045,.17,SB);f_(m,'black',W-2*j+.04,h-.06,.03,0,h/2+.04,-D/2+.02,(.10,.09,.085))
    for s in(-1,1):
        f_(m,'limest',j,h-.09,D-.16,s*(W/2-j/2),(h+.09)/2,-.08,SD);f_(m,'black',.02,h-.10,D-.20,s*(W/2-j-.008),(h+.09)/2,-.09,(.14,.12,.11))
        for i,(x,z) in enumerate(((W/2-.25,D/2-.10),(W/2-.10,D/2-.10),(W/2-.175,D/2-.03))):L(m,'limest',[(0,0),(.075,0),(.075,.05),(.055,.09),(.050,.12),(.050,h-.24),(.064,h-.22),(.052,h-.19),(.085,h-.12),(.085,h-.09),(0,h-.09)],(s*x,.09,z),SB,18)
    f_(m,'limest',W+.04,.36,D-.02,0,h+.18,.02,SB);f_(m,'limest',W+.14,.09,D+.10,0,h+.405,.05,SB);f_(m,'limest',W+.08,.05,D+.04,0,h+.02,.03,SB);n=9
    for i in range(n):
        x=-W/2+.16+(W-.32)*i/(n-1)
        for k in range(6):a=pi*k/3+.5;S(m,'limest',.034,(x+.050*cos(a),h+.20+.050*sin(a),D/2+.014),SB,1,8)
        S(m,'limest',.024,(x,h+.20,D/2+.022),SB,1,8)
    f_(m,'limest',W-.10,H-h-.45,D-.26,0,(H+h+.45)/2,-.12,SD);f_(m,'limest',W+.0,.10,D-.14,0,H-.05,-.06,SB)
    for s in(-1,1):   # firedogs
        x=s*.46;b_(m,'black',.03,.03,.56,x,.20,.06,ID,.003);b_(m,'black',.035,.44,.035,x,.31,.34,ID,.004);S(m,'black',.045,(x,.56,.34),ID,1,12);[rod(m,'black',(x,.16,.34),(x+q*.10,.09,.36),.014,ID,7) for q in(-1,1)];rod(m,'black',(x,.20,-.20),(x,.09,-.22),.013,ID,7)
    fire(m,1.15,.215,.04);return m
def sfire(W=1.56,H=1.34,D=.52):   # a smaller one for bedrooms: a plain rounded stone edge and a shelf
    m=M();j=.24;h=1.02;f_(m,'limest',W+.18,.06,D+.26,0,.03,.13,SB);f_(m,'black',W-2*j+.04,h-.04,.03,0,h/2+.02,-D/2+.02,(.10,.09,.085))
    for s in(-1,1):f_(m,'limest',j,h-.06,D-.04,s*(W/2-j/2),(h+.06)/2,0,SD);f_(m,'black',.02,h-.08,D-.10,s*(W/2-j-.008),(h+.06)/2,-.03,(.14,.12,.11));rod(m,'limest',(s*(W/2-j+.03),.06,D/2-.01),(s*(W/2-j+.03),h+.0,D/2-.01),.045,SB,14)
    f_(m,'limest',W,.24,D-.02,0,h+.12,.01,SB);o=(W/2-j+.03);rod(m,'limest',(-o,h,D/2-.01),(o,h,D/2-.01),.045,SB,14);f_(m,'limest',W+.14,.07,D+.12,0,h+.275,.05,SB);P=[(-.34,0),(0,.07),(.34,0),(0,-.07)];[rod(m,'limest',(a[0],h+.15+a[1],D/2+.004),(b[0],h+.15+b[1],D/2+.004),.012,SB,6) for a,b in zip(P,P[1:]+P[:1])]
    for s in(-1,1):b_(m,'black',.02,.20,.02,s*.32,.16,.20,ID,.002);S(m,'black',.022,(s*.32,.27,.20),ID,1,10)
    for i in range(6):b_(m,'black',.66,.012,.012,0,.10+.024*i,.20,ID,0) if i in(0,3,5) else None
    f_(m,'black',.62,.016,.30,0,.13,.05,ID);fire(m,.62,.13,.04,.036);return m
def kfire(W=3.0,H=2.20,D=1.05):   # the kitchen hearth: one broad low arch of big stones, a swinging iron arm with a pot, a flat iron plate for baking, a salt box in the wall
    m=M();j=.34;ys=1.10;a=W/2-j;rise=.46;n=13;f_(m,'limest',W+.06,.10,D+.10,0,.05,.05,SD);f_(m,'black',W-2*j+.04,H-.30,.03,0,(H-.30)/2+.05,-D/2+.02,(.10,.09,.085))
    zf=D/2-.20;arch=lambda u:ys+rise*sqrt(max(0,1-(u/a)**2))
    for s in(-1,1):f_(m,'limest',j,ys-.10,D-.20,s*(W/2-j/2),(ys+.10)/2,-.10,SB);f_(m,'black',.02,ys-.06,D-.24,s*(a+.008),ys/2+.06,-.11,(.14,.12,.11))
    for i in range(n):   # the arch stones
        t0,t1=pi*i/n,pi*(i+1)/n;q=lambda t,k:(a*cos(t)*(1 if k==0 else 1)+(0 if k==0 else .30*cos(t)),ys+rise*sin(t)+(0 if k==0 else .30*sin(t)));A=[q(t0+.012,0),q(t0+.012,1),q(t1-.012,1),q(t1-.012,0)];c=tuple(v*(.92+.10*((i*7)%3)/2) for v in SB)
        f=np.array([(x,y,zf+.03) for x,y in A]);b=np.array([(x,y,-D/2+.04) for x,y in A]);m.add('limest',f,np.array([[0,1,2],[0,2,3]]),f[:,:2],c,np.tile((0,0,1.),(4,1)))
        g=np.array([(x,y,zf+.018) for x,y in(q(t0,0),q(t0,1),q(t1,1),q(t1,0))]);m.add('limest',g,np.array([[0,1,2],[0,2,3]]),g[:,:2],(.26,.24,.21),np.tile((0,0,1.),(4,1)))   # mortar
        u=np.array([b[0],b[3],f[3],f[0]]);nn=np.array([-cos((t0+t1)/2),-sin((t0+t1)/2),0]);F_=np.array([[0,1,2],[0,2,3]]);F_=F_ if np.cross(u[1]-u[0],u[2]-u[0])@nn>0 else F_[:,::-1];m.add('black',u,F_,u[:,[0,2]],(.16,.14,.12),np.tile(nn,(4,1)))
    k=24   # the wall above the arch, in strips that follow it
    for i in range(k):
        x0=-W/2+W*i/k;x1=x0+W/k;y0,y1=[max(ys-.0,(ys+(rise+.30)*sqrt(max(0,1-(x/(a+.30))**2)))-.02) if abs(x)<a+.30 else ys for x in(x0,x1)];v=np.array([(x0,y0,zf),(x1,y1,zf),(x1,H,zf),(x0,H,zf)]);m.add('limest',v,np.array([[0,1,2],[0,2,3]]),v[:,:2],SD,np.tile((0,0,1.),(4,1)))
    for s in(-1,1):v=np.array([(s*W/2,ys,zf),(s*W/2,ys,-D/2),(s*W/2,H,-D/2),(s*W/2,H,zf)]);F_=np.array([[0,1,2],[0,2,3]]);m.add('limest',v,F_ if s>0 else F_[:,::-1],v[:,[2,1]],SD,np.tile((s,0,0.),(4,1)))
    f_(m,'limest',W+.14,.10,D-.06,0,H+.05,-.07,SB);f_(m,'black',W-.1,.02,D-.26,0,H-.02,-.12,(.10,.09,.085))
    x=-a+.10;rod(m,'black',(x,.10,-.22),(x,1.34,-.22),.018,ID,9);rod(m,'black',(x,1.24,-.22),(.20,1.24,-.10),.014,ID,8);rod(m,'black',(x,.86,-.22),(x+.55,1.24,-.17),.011,ID,7)   # the swinging arm
    for px,dy in((.10,.40),(-.45,.50)):[ring(m,'black',.016,.0035,(px,1.235-.030*q,-.12),ID,10,0,5) if q%2 else rod(m,'black',(px,1.25-.030*q,-.12),(px,1.21-.030*q,-.12),.004,ID,5) for q in range(int(dy/.03))]
    L(m,'black',[(0,0),(.10,.0),(.165,.07),(.175,.15),(.150,.22),(.165,.24),(.157,.24),(.142,.215),(.165,.15),(.155,.075),(.09,.012),(0,.012)],(.10,.56,-.12),ID,30);T(m,'black',[(.10-.155,.79,-.12),(.10-.10,.86,-.12),(.10+.10,.86,-.12),(.10+.155,.79,-.12)],.007,6,ID);cy(m,'matte',.148,.012,(.10,.755,-.12),(.46,.30,.12),n=28)
    cy(m,'black',.19,.014,(-.45,.70,-.12),ID,n=34);T(m,'black',[(-.45-.18,.714,-.12),(-.45-.15,.76,-.12),(-.45+.15,.76,-.12),(-.45+.18,.714,-.12)],.007,6,ID)
    for i in range(4):b_(m,'matte',.10,.012,.10,-.45+(-.055 if i%2 else .055),.720,-.12+(-.055 if i<2 else .055),(.66,.47,.24),.003)
    for s in(-1,1):b_(m,'black',.03,.03,.52,s*.40,.19,-.10,ID,.002);b_(m,'black',.03,.28,.03,s*.40,.24,.16,ID,.002)
    fire(m,1.0,.205,-.12,.045);b_(m,'oak',.20,.24,.15,a-.16,.22,.12,OA,.005)
    for i in range(7):o=M();cy(o,'bark',.045,.40,(0,-.2,0),(.22,.14,.08),n=10);m.merge(o,(a-.30+.095*(i%3)+.045*(i//3%2),.15+.08*(i//3),-.28),0,1,pi/2)
    return m
def kitb(k,o=0):   # oak kitchen cabinets with a stone top; 0 two doors, 1 a deep white sink in front
    m=M();W,H,D=(1.0,.90)[k],.90,.62
    for s in(-1,1):b_(m,'oak',.032,H-.04,D-.02,s*(W/2-.016),(H-.04)/2,-.01,OA,.002)
    b_(m,'oak',W-.05,H-.12,.014,0,(H-.12)/2+.08,-D/2+.012,OD,0);b_(m,'oak',W-.05,.09,.02,0,.045,D/2-.07,OD,0);b_(m,'oak',W-.05,.018,D-.05,0,.10,-.01,OA,0);C=(.20,.20,.215)
    top=.0 if k==0 else .27
    if k==0:
        b_(m,'slate',W,.038,D+.03,0,H-.019,.015,C,.005);b_(m,'oak',W-.05,.016,D-.08,0,.44,-.02,OA,0)
        for s in(-1,1):b_(m,'oak',W/2-.040,.125,.022,s*(W/4-.012),H-.115,D/2-.010,OA,.003);b_(m,'black',.09,.012,.014,s*(W/4-.012),H-.115,D/2+.010,ID,.004);b_(m,'oak',W/2-.08,.10,.40,s*(W/4-.012),H-.118,D/2-.23,OD,0)
        b_(m,'oak',W-.05,.022,.022,0,H-.190,D/2-.022,OA,0);h=H-.305
    else:
        a,b=.345,.205;zb=.055;y1=H-.004
        for x0,x1,z0,z1 in((-W/2,-.37,-D/2,D/2+.03),(.37,W/2,-D/2,D/2+.03),(-.37,.37,-D/2,zb-b-.03)):b_(m,'slate',x1-x0,.038,z1-z0,(x0+x1)/2,H-.019,(z0+z1)/2,C,0)
        f_(m,'ceramic',.74,.245,.022,0,y1-.1225,D/2+.035,FC)
        for s in(-1,1):f_(m,'ceramic',.022,.245,2*b+.08,s*.359,y1-.1225,zb+.01,FC)
        K_=(a-.0,b-.0);_sb(m,'ceramic',a,b,zb,y1,.20,FC)
        for z0,z1 in((zb+b,D/2+.046),):f_(m,'ceramic',.74,.010,z1-z0,0,y1-.005,(z0+z1)/2,FC)
        f_(m,'ceramic',.74,.010,.030,0,y1-.005,zb-b-.015,FC);[f_(m,'ceramic',.025,.010,2*b,s*.3575,y1-.005,zb,FC) for s in(-1,1)]
        z=-D/2+.065
        for s in(-1,1):cy(m,'brass',.022,.016,(s*.095,H,z),BZ,n=16);rod(m,'brass',(s*.095,H,z),(s*.095,H+.10,z),.011,BZ,10);[rod(m,'brass',(s*.095-.035*cos(q),H+.108,z-.035*sin(q)),(s*.095+.035*cos(q),H+.108,z+.035*sin(q)),.006,BZ,7) for q in(0,pi/2)]
        rod(m,'brass',(-.095,H+.065,z),(.095,H+.065,z),.010,BZ,9);T(m,'brass',[(0,H+.065,z),(0,H+.27,z),(0,H+.335,z+.07),(0,H+.30,z+.155),(0,H+.235,z+.17)],.011,9,BZ);b_(m,'oak',W-.05,.022,.022,0,H-.268,D/2-.022,OA,0);h=H-.385
    for s in(-1,1):
        d=M();w=W/2-.036;b_(d,'oak',w,h-.006,.022,0,h/2,0,OA,.003);carve(d,w-.08,h-.09,0,h/2,.013,1);x=-s*(w/2-.026);b_(d,'black',.012,.09,.012,x,h*.62,.018,ID,.003);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.034),.108,D/2-.010),s*(1.75 if o else 0))
    if o:
        if k==0:
            for i,(x,r,C_) in enumerate(((-.30,.11,ID),(.0,.12,(.60,.34,.20)),(.30,.10,ID))):cy(m,'steel',r,.12,(x,.448,-.05),C_,n=26);cy(m,'steel',r+.006,.008,(x,.568,-.05),C_,n=26);S(m,'black',.015,(x,.588,-.05),ID,1,9)
            for i in range(3):cy(m,'gloss',.085,.16,(-.28+.28*i,.11,-.04),(CR,(.42,.27,.14),CR)[i],n=24)
        else:
            T(m,'plas',[(0,.67,.05),(0,.50,.05),(.03,.42,-.02),(0,.40,-.14),(0,.40,-.29)],.021,8,(.86,.86,.84));cy(m,'plas',.13,.22,(-.28,.11,-.05),(.20,.42,.34),n=24);b_(m,'plas',.18,.20,.16,.28,.21,0,(.20,.42,.70),.02)
    return m
def rng(o=0):   # a cast iron range cooker: two round lids, four doors, a brass rail
    m=M();W,H,D=1.18,.90,.66;C=(.14,.17,.15);b_(m,'gloss',W,H-.13,D,0,(H-.13)/2+.07,0,C,.012);b_(m,'black',W-.04,.07,D-.05,0,.035,-.01,ID,0);b_(m,'gloss',W+.02,.055,D+.02,0,H-.028,0,ID,.012)
    for s in(-1,1):
        x=s*.29;cy(m,'black',.175,.010,(x,H,-.01),ID,n=40);L(m,'steel',[(0,0),(.172,0),(.172,.020),(.150,.042),(.06,.056),(0,.058)],(x,H+.010,-.01),ST_,40);T(m,'steel',[(x-.03,H+.066,.05),(x-.03,H+.10,.08),(x+.03,H+.10,.08),(x+.03,H+.066,.05)],.007,7,ST_)
    for i,(x,y,w,h) in enumerate(((-.37,.545,.34,.30),(.16,.545,.66,.30),(-.37,.215,.34,.26),(.16,.215,.66,.26))):
        d=M();b_(d,'gloss',w,h,.035,0,0,0,tuple(c*1.25 for c in C),.014);b_(d,'black',.05,.016,.03,-w/2+.05 if i%2 else w/2-.05,h/2-.07,.030,ID,.004);S(d,'steel',.016,(-w/2+.05 if i%2 else w/2-.05,h/2-.07,.050),ST_,1,10)
        if o and i==1:
            f_(m,'black',w-.03,h-.03,.004,x,y,D/2+.002,(.05,.05,.05));[rod(m,'steel',(x-w/2+.05,y-.05+.04*q,D/2+.006),(x+w/2-.05,y-.05+.04*q,D/2+.006),.004,ST_,5) for q in range(2)];e=M();e.merge(d,(w/2,0,0));m.merge(e,(x-w/2,y,D/2+.014),-1.7)
        else:m.merge(d,(x,y,D/2+.014))
    rod(m,'brass',(-W/2+.06,H-.06,D/2+.065),(W/2-.06,H-.06,D/2+.065),.013,BZ,12);[rod(m,'brass',(s*(W/2-.10),H-.06,D/2),(s*(W/2-.10),H-.06,D/2+.065),.010,BZ,8) for s in(-1,1)];cy(m,'brass',.040,.012,(0,.70,D/2+.02),BZ,n=4) if 0 else None
    o_=M();cy(o_,'brass',.036,.012,(0,0,0),BZ,n=26);cy(o_,'white',.030,.002,(0,.012,0),(.92,.91,.87),n=26);rod(o_,'black',(0,.015,0),(.015,.015,-.014),.0016,ID,4);m.merge(o_,(-.19,.72,D/2),0,1,pi/2);b_(m,'gloss',W,.055,.03,0,H+.018,-D/2+.015,C,.008);cy(m,'black',.07,.32,(-.44,H,-D/2+.09),ID,n=24);rod(m,'black',(-.44,H+.30,-D/2+.09),(-.44,H+.30,-D/2),.068,ID,20);return m
def stone_(m,x,z,C,h=(.30,.30,.29),y=0):   # a curling stone: round polished granite with a paler band, a bent handle
    L(m,'granite',[(0,0),(.060,0),(.070,.006),(.128,.030),(.141,.050),(.1415,.052)],(x,y,z),h,40);L(m,'limest',[(.1415,.052),(.143,.060),(.1415,.068)],(x,y,z),(.50,.49,.47),40);L(m,'granite',[(.1415,.068),(.137,.085),(.10,.108),(.062,.114),(.055,.110),(0,.108)],(x,y,z),h,40)
    cy(m,'steel',.016,.012,(x,y+.108,z),ST_,n=14);T(m,'plas',[(x,y+.112,z),(x,y+.145,z),(x+.03,y+.158,z),(x+.115,y+.160,z)],.0135,9,C)
def broom(m,a,b,C=(.62,.46,.22)):   # a corn broom: a pole and a bunch of straw; b is the straw end
    a,b=np.array(a,float),np.array(b,float);u=(b-a)/np.linalg.norm(b-a);c=b-u*.38;rod(m,'oak',tuple(a),tuple(c+u*.06),.013,(.50,.36,.20),9);p=np.cross(u,(0,0,1.) if abs(u[2])<.9 else (1.,0,0));p/=np.linalg.norm(p);q=np.cross(u,p)
    for i in range(22):
        t=2*pi*i/22;r=.012+.010*(i%3);e=c+p*cos(t)*r+q*sin(t)*r;f=b+p*cos(t)*(.075+.01*(i%4))+q*sin(t)*.030-u*.015*(i%3);rod(m,'rattan',tuple(e),tuple(f),.006,tuple(v*(.85+.1*(i%3)) for v in C),5)
    for k in(.05,.11):o=c+u*k;rod(m,'cord',tuple(o-u*.006),tuple(o+u*.006),.030+.08*k,MA,14)
def curl():   # a rack with six curling stones below and four brooms hanging above
    m=M();W,D=1.16,.36
    for s in(-1,1):b_(m,'oak',.035,1.52,.06,s*(W/2-.018),.76,-D/2+.03,OA,.004);b_(m,'oak',.035,.05,D,s*(W/2-.018),.025,0,OA,.004);b_(m,'oak',.035,.05,D,s*(W/2-.018),.345,0,OA,.004);b_(m,'oak',.035,.36,.05,s*(W/2-.018),.18,D/2-.025,OA,.004)
    for y in(.07,.39):b_(m,'oak',W-.06,.028,D-.03,0,y,0,OA,.003);b_(m,'oak',W-.06,.05,.018,0,y+.035,D/2-.014,OA,.003)
    for y in(1.05,1.47):b_(m,'oak',W,.07,.025,0,y,-D/2+.015,OA,.004)
    for i in range(6):stone_(m,-.36+.36*(i%3),.0,((.62,.08,.06),(.90,.72,.16))[(i%3+i//3)%2],y=.084 if i<3 else .404)
    for i in range(4):x=-.42+.28*i;rod(m,'oak',(x,1.47,-D/2+.02),(x,1.49,-D/2+.11),.011,OD,7);broom(m,(x,1.44,-D/2+.10),(x,.66,-D/2+.11),((.62,.46,.22),(.56,.42,.20))[i%2])
    return m
def ston2():m=M();stone_(m,-.19,0,(.62,.08,.06));stone_(m,.19,.03,(.90,.72,.16));return m
def brm():m=M();broom(m,(0,1.22,-.02),(0,.0,.0));return m
def pipes():   # bagpipes on an oak stand: bag of checked wool, three drones, a chanter
    m=M();cy(m,'oak',.16,.025,(0,0,0),OA,n=30);rod(m,'oak',(0,.02,0),(0,.62,0),.017,OA,10);T(m,'oak',[(-.13,.68,0),(-.05,.61,0),(.05,.61,0),(.13,.68,0)],.012,8,OA)
    o=M();BW(o,'wool',.50,.20,.17,(0,0,0),GR,r=.08,seg=1.3,puff=.02);m.merge(o,(0,.74,0),0,1,0,.12);wool(m,.20,.10,.0,.745,.092,1,CK,.006,.12);B_=(.045,.035,.030);IV=(.90,.86,.74)
    def dr(x,z,h,lean):
        y=.82;q=lambda t:(x+lean*t,y+h*t,z);rod(m,'oak',q(0),q(.30),.017,B_,12);rod(m,'oak',q(.30),q(.97),.011,B_,12);[rod(m,'oak',q(a),q(a+.035),.021,IV,14) for a in(.03,.30,.64,.965)];rod(m,'oak',q(.66),q(.97),.015,B_,12)
    dr(-.13,-.03,.92,-.20);dr(-.06,.0,.56,-.06);dr(.0,.03,.54,.02);rod(m,'oak',(.22,.72,.02),(.36,.34,.06),.011,B_,10);rod(m,'oak',(.36,.34,.06),(.372,.308,.064),.022,IV,14);[S(m,'black',.004,(.24+.022*i,.68-.058*i,.034+.006*i),(0,0,0),1,5) for i in range(6)];rod(m,'oak',(.16,.82,.0),(.24,1.06,.03),.010,B_,10);rod(m,'oak',(.24,1.06,.03),(.246,1.08,.033),.013,IV,12)
    T(m,'cord',[(-.20,1.15,-.03),(-.13,1.03,.0),(-.06,1.13,.0),(.0,1.03,.03),(.01,1.12,.03)],.006,6,MA);S(m,'cord',.020,(-.20,1.12,-.03),MA,1.2,9);return m
def harp():   # a small harp for the lap or a stool
    m=M();N=(0,.10);a=(.0,.06);pts=[(0,.05),(.05,.50),(.02,.80),(-.02,.86)]
    b=M();b_(b,'oak',.15,.74,.10,0,.37,0,OA,.018);[S(b,'oak',.008,(0,.10+.045*i,.052),BZ,1,6) for i in range(13)];m.merge(b,(0,.03,-.16),0,1,.42)
    T(m,'oak',[(0,.06,.20),(0,.36,.33),(0,.66,.33),(0,.88,.24)],.026,10,OA);T(m,'oak',[(0,.71,.14),(0,.80,.17),(0,.86,.16),(0,.88,.25)],.030,10,OA) if 0 else None
    T(m,'oak',[(0,.70,.13),(0,.78,.16),(0,.79,.22),(0,.90,.27)],.026,10,OA);b_(m,'oak',.17,.05,.42,0,.03,.0,OA,.012)
    for i in range(13):t=i/12;y0=.13+.52*t;z0=-.16+.045+ (y0-.03)*.445;zt=.145+.12*(1-t)+.0;yt=.885-.17*t;rod(m,'brass',(0,y0,z0),(0,yt,zt),.0016,BZ,4)
    return m
def dial():   # a tall stone sundial in the shape of an obelisk, with a face on every side; each tells the time on its own
    m=M()
    for i in range(3):f_(m,'stone',1.10-.24*i,.14,1.10-.24*i,0,.07+.14*i,0,SB)
    f_(m,'stone',.40,.62,.40,0,.73,0,SB);y=1.04
    def face(x,yy,z,ry,w=.24,rx=0,k=0):
        o=M();f_(o,'slate',w,w,.010,0,0,0,(.30,.31,.33));[rod(o,'stone',(.0,w*.30,.007),(w*.46*sin(t),w*.30-w*.72*cos(t),.007),.0025,CR,4) for t in np.linspace(-1.15,1.15,9)]
        v=np.array([(0,w*.32,.006),(0,-w*.16,.006),(0,-w*.16,w*.34)]);[m_ for m_ in()];o.add('brass',np.concatenate([v,v]),np.array([[0,1,2],[3,5,4]]),np.zeros((6,2)),BZ,np.array([(-1.,0,0)]*3+[(1.,0,0)]*3));m.merge(o,(x,yy,z),ry,1,rx)
    for i in range(4):a=i*pi/2;face(.205*sin(a),.80,.205*cos(a),a)
    r0,r1=.20,.36;K8=8   # an eight-sided capital that leans out below and in above, a hollow or a face on each side
    for ya,yb,ra,rb in((1.04,1.24,.24,.38),(1.24,1.44,.38,.38),(1.44,1.64,.38,.20)):
        for i in range(8):
            t0,t1=pi/4*i-pi/8,pi/4*i+pi/8;v=np.array([(ra*sin(t0),ya,ra*cos(t0)),(ra*sin(t1),ya,ra*cos(t1)),(rb*sin(t1),yb,rb*cos(t1)),(rb*sin(t0),yb,rb*cos(t0))]);nn=np.cross(v[1]-v[0],v[2]-v[0]);nn/=np.linalg.norm(nn);m.add('stone',v,np.array([[0,1,2],[0,2,3]]),v[:,:2],SB,np.tile(nn,(4,1)))
            if ya==1.24:c=pi/4*i;q=.38*cos(pi/8)+.004;face(q*sin(c),1.34,q*cos(c),c,.17) if i%2==0 else (lambda o:(ring(o,'stone',.062,.010,(0,0,0),SD,20,0,6),cy(o,'black',.060,.002,(0,-.001,0),(.20,.19,.18),n=20),m.merge(o,(q*sin(c),1.34,q*cos(c)),c,1,pi/2)))(M())
    for i in range(4):   # the long spire
        t0,t1=pi/2*i-pi/4,pi/2*i+pi/4;ra,rb=.185,.06;v=np.array([(ra*sin(t0),1.62,ra*cos(t0)),(ra*sin(t1),1.62,ra*cos(t1)),(rb*sin(t1),2.72,rb*cos(t1)),(rb*sin(t0),2.72,rb*cos(t0))]);nn=np.cross(v[1]-v[0],v[2]-v[0]);nn/=np.linalg.norm(nn);m.add('stone',v,np.array([[0,1,2],[0,2,3]]),v[:,:2],SB,np.tile(nn,(4,1)))
        c=pi/2*i
        for k in range(4):q=(.185-.125*(.16+.22*k))*cos(pi/4)+.003;face(q*sin(c),1.62+1.1*(.16+.22*k),q*cos(c),c,.145-.022*k,-.08)
    S(m,'stone',.062,(0,2.77,0),SB,1,14);rod(m,'black',(0,2.80,0),(0,3.02,0),.006,ID,6);return m
def doo():   # a beehive-shaped dovecote of stone: rings that step in, a ledge all round, little doors for the birds
    m=M();rs=np.random.RandomState(5);P=[(0,0),(1.42,0),(1.40,1.10),(1.52,1.12),(1.52,1.20),(1.34,1.22),(1.28,2.00),(1.40,2.02),(1.40,2.10),(1.20,2.12),(1.02,2.80),(.72,3.22),(.50,3.36),(.50,3.42),(0,3.42)];L(m,'stone',P,(0,0,0),SB,44)
    for i in range(130):
        y=.10+2.55*rs.rand();a=2*pi*rs.rand();r=np.interp(y,[0,1.10,1.22,2.0,2.12,2.8],[1.42,1.40,1.34,1.28,1.20,1.02])
        if abs(y-1.16)<.12 or abs(y-2.06)<.12 or (abs(a)<.34 or a>2*pi-.34) and y<1.05:continue
        o=M();kk=.78+.36*rs.rand();f_(o,'stone',.22+.16*rs.rand(),.10+.05*rs.rand(),.045,0,0,0,tuple(c*kk for c in SB));m.merge(o,(r*.997*sin(a),y,r*.997*cos(a)),a)
    b_(m,'oak',.62,.96,.07,0,.50,1.40,OD,.006);[b_(m,'black',.50,.030,.012,0,y,1.442,ID,.002) for y in(.24,.78)];b_(m,'stone',.84,.12,.16,0,1.04,1.38,SD,.010);[b_(m,'stone',.12,.98,.16,s*.37,.49,1.38,SD,.010) for s in(-1,1)]
    for k in range(7):
        a=2*pi*k/7;r=1.06;o=M();f_(o,'black',.13,.16,.02,0,0,0,(.03,.03,.03));[f_(o,'stone',.03,.20,.05,s*.08,0,.01,SD) for s in(-1,1)];f_(o,'stone',.20,.035,.14,0,-.095,.05,SD);m.merge(o,(r*1.06*sin(a),2.50,r*1.06*cos(a)),a,1,-.24)
    cy(m,'slate',.60,.05,(0,3.42,0),(.26,.27,.29),n=30)
    for a,y,r in((.7,2.10,1.33),(2.2,2.10,1.33),(-.9,1.20,1.45),(.1,3.47,.3)):   # a few doves
        c=(r*sin(a),y,r*cos(a));S(m,'matte',.075,(c[0],c[1]+.075,c[2]),(.86,.86,.86),.85,10);S(m,'matte',.038,(c[0]+.05*cos(a),c[1]+.165,c[2]-.05*sin(a)),(.80,.81,.84),1,9);rod(m,'matte',(c[0]-.05*cos(a),c[1]+.07,c[2]+.05*sin(a)),(c[0]-.16*cos(a),c[1]+.055,c[2]+.16*sin(a)),.022,(.70,.71,.75),7)
    return m
def skep():   # a straw beehive on a stone slab
    m=M();f_(m,'limest',.56,.07,.52,0,.035,0,SB);n=11
    for i in range(n):y=.095+.034*i;r=.205*sqrt(max(.02,1-(i/(n+.2))**2.4));ring(m,'rattan',r,.021,(0,y,0),tuple(c*(.9+.08*(i%2)) for c in (.64,.48,.24)),34,0,7)
    S(m,'rattan',.045,(0,.095+.034*n,0),(.60,.45,.22),.8,12);o=M();f_(o,'black',.07,.05,.02,0,0,0,(.03,.02,.02));m.merge(o,(0,.10,.214));return m
def hoops(m,R,y,n,C=ID,candle=1,w=.05):   # an iron band with candle lamps round it
    k=40
    for i in range(k):a=2*pi*(i+.5)/k;o=M();f_(o,'black',2*pi*R/k+.004,w,.008,0,0,0,C);m.merge(o,(R*sin(a),y,R*cos(a)),a)
    for i in range(n):a=2*pi*i/n;x,z=(R+.035)*sin(a),(R+.035)*cos(a);cy(m,'black',.038,.008,(x,y+.012,z),C,n=16);cy(m,'paper',.014,.10,(x,y+.020,z),(.93,.90,.80),n=12);S(m,'glow',.017,(x,y+.145,z),LG,1.5,9)
def chd():   # a wide ring of iron with twelve candle lamps on chains. origin at the ceiling
    m=M();cy(m,'black',.07,.03,(0,-.03,0),ID,n=24);rod(m,'black',(0,-.03,0),(0,-.50,0),.008,ID,8);S(m,'black',.035,(0,-.52,0),ID,1,12);R,y=.52,-1.02;hoops(m,R,y,12)
    for i in range(4):a=pi/2*i+pi/4;rod(m,'black',(0,-.52,0),(R*sin(a),y+.02,R*cos(a)),.006,ID,6);rod(m,'black',(0,y,0),(R*sin(a),y,R*cos(a)),.008,ID,6)
    hoops(m,.24,y+.02,4,candle=1);return m
def lan(L_=.62):   # an iron and glass lantern
    m=M();cy(m,'black',.05,.022,(0,-.022,0),ID,n=20);n=max(1,int((L_-.32)/.04));[rod(m,'black',(0,-.022-.04*i,0),(0,-.056-.04*i,0),.005,ID,6) for i in range(n)];y=-.022-.04*n;L(m,'black',[(.115,-.10),(.05,-.03),(.018,0),(0,0)],(0,y,0),ID,6);b=y-.10
    for i in range(6):a=pi/3*i;rod(m,'black',(.105*sin(a),b,.105*cos(a)),(.085*sin(a),b-.24,.085*cos(a)),.006,ID,6)
    for yy,r in((b,.110),(b-.24,.090)):ring(m,'black',r,.007,(0,yy,0),ID,6,0,6)
    cy(m,'black',.09,.008,(0,b-.25,0),ID,n=6);cy(m,'paper',.016,.11,(0,b-.24,0),(.93,.90,.80),n=12);S(m,'glow',.026,(0,b-.095,0),LG,1.3,12);return m
def cei():   # close to the ceiling: a shallow bowl of old glass in an iron band
    m=M();cy(m,'black',.15,.022,(0,-.022,0),ID,n=32);L(m,'glow',[(0,-.115),(.07,-.105),(.125,-.07),(.145,-.022)],(0,0,0),LG,32);ring(m,'black',.148,.009,(0,-.026,0),ID,32,0,6);return m
def sco():   # a wall lamp: an iron arm with one candle lamp and a round plate that throws the light back
    m=M();o=M();cy(o,'brass',.085,.010,(0,0,0),BZ,n=28);m.merge(o,(0,.02,.0),0,1,pi/2);T(m,'black',[(0,-.06,.01),(0,-.10,.06),(0,-.085,.12),(0,-.055,.125)],.007,7,ID);cy(m,'black',.040,.008,(0,-.055,.125),ID,n=18);cy(m,'paper',.015,.09,(0,-.047,.125),(.93,.90,.80),n=12);S(m,'glow',.019,(0,.075,.125),LG,1.5,10);return m
def owl():   # a big lantern on a bracket for outdoors. origin at the wall
    m=M();b_(m,'black',.07,.30,.012,0,0,.006,ID,.003);T(m,'black',[(0,.10,.01),(0,.20,.08),(0,.20,.18),(0,.155,.20)],.009,7,ID);z=.20;L(m,'black',[(.115,0),(.05,.07),(.015,.10),(0,.10)],(0,.05,z),ID,4)
    for i in range(4):a=pi/2*i;rod(m,'black',(.105*sin(a),.05,z+.105*cos(a)),(.075*sin(a),-.19,z+.075*cos(a)),.006,ID,6)
    cy(m,'black',.080,.010,(0,-.20,z),ID,n=4);ring(m,'black',.108,.007,(0,.05,z),ID,4,0,6);cy(m,'paper',.016,.10,(0,-.19,z),(.93,.90,.80),n=12);S(m,'glow',.030,(0,-.05,z),LG,1.3,12);return m
def flo():   # a floor lamp: a twisted iron post on three feet and a wool shade
    m=M()
    for k in range(3):a=2*pi*k/3;T(m,'black',[(0,.16,0),(.10*sin(a),.13,.10*cos(a)),(.19*sin(a),.03,.19*cos(a)),(.23*sin(a),.012,.23*cos(a))],.010,7,ID)
    for s in(0,pi):T(m,'black',[(.011*cos(s+t*9),.14+1.26*t,.011*sin(s+t*9)) for t in np.linspace(0,1,30)],.010,6,ID)
    S(m,'black',.028,(0,1.41,0),ID,1,12);S(m,'glow',.040,(0,1.50,0),LG,1.1,14);L(m,'shade',[(.235,1.38),(.150,1.68),(.148,1.68),(.233,1.38)],(0,0,0),(.90,.82,.66),40);ring(m,'wool',.235,.006,(0,1.38,0),MA,40,0,6);ring(m,'wool',.150,.006,(0,1.68,0),MA,40,0,6);return m
def tab():   # a table lamp on a turned oak post
    m=M();L(m,'oak',[(0,0),(.080,0),(.085,.015),(.040,.035),(.026,.060),(.045,.12),(.040,.17),(.020,.22),(.028,.24),(.016,.27),(0,.27)],(0,0,0),OA,28);S(m,'glow',.030,(0,.33,0),LG,1.1,12);L(m,'shade',[(.155,.25),(.095,.43),(.093,.43),(.153,.25)],(0,0,0),(.90,.82,.66),36);ring(m,'wool',.155,.005,(0,.25,0),GR,36,0,6);ring(m,'wool',.095,.005,(0,.43,0),GR,36,0,6);return m
def rug(W=2.9,D=1.95,C=(GR,NV,OC)):m=M();wool(m,W,D,0,.006,0,0,C,.012,.48);[[rod(m,'wool',(s*W/2,.005,-D/2+D*(i+.5)/48),(s*(W/2+.055),.004,-D/2+D*(i+.5)/48),.004,CR,4) for i in range(48)] for s in(-1,1)];return m
def thr(C):m=M();wool(m,.50,.40,0,.020,0,0,C,.040,.25);wool(m,.492,.392,0,.058,0,0,C,.030,.25);return m
def hang():   # three checked cloths over a wall rod
    m=M();rod(m,'oak',(-.78,0,.035),(.78,0,.035),.016,OA,10);[S(m,'oak',.030,(s*.80,0,.035),OA,1,10) for s in(-1,1)];[wool(m,.46,1.16-.10*(i%2),-.51+.51*i,-.57+.05*(i%2),.046,1,C,.008,.23) for i,C in enumerate(((GR,NV,OC),(MA,CR,NV),(HE,GR,CR)))];[wool(m,.46,.30,-.51+.51*i,-.14,.022,1,C,.006,.23) for i,C in enumerate(((GR,NV,OC),(MA,CR,NV),(HE,GR,CR)))];return m
def oats():   # oatcakes, cheese, butter and a jar of marmalade on a board
    m=M();b_(m,'oak',.44,.020,.26,0,.010,0,OA,.006)
    for i in range(7):a=2.4*i;cy(m,'matte',.040,.007,(-.12+.03*cos(a),.020+.0065*i,.0+.03*sin(a)),(.60,.43,.22),n=18)
    L(m,'matte',[(0,0),(.055,0),(.058,.045),(0,.045)],(.04,.020,-.05),(.86,.72,.36),26);b_(m,'matte',.07,.03,.045,.06,.035,.07,(.93,.84,.48),.005);cy(m,'glass' if 0 else 'gloss',.032,.065,(.15,.020,-.03),(.78,.34,.05),n=22);cy(m,'linen',.035,.012,(.15,.085,-.03),CR,n=22);b_(m,'steel',.15,.003,.015,.13,.022,.085,ST_,0);return m
def broth():   # two bowls of soup with barley and bread
    m=M()
    for s in(-1,1):
        L(m,'gloss',[(0,0),(.045,0),(.085,.055),(.080,.055),(.042,.006),(0,.006)],(s*.15,0,0),CR,28);cy(m,'matte',.072,.004,(s*.15,.038,0),(.62,.42,.14),n=26);rs=np.random.RandomState(3+s)
        for i in range(16):a,r=2*pi*rs.rand(),.062*sqrt(rs.rand());S(m,'matte',.006+.004*rs.rand(),(s*.15+r*cos(a),.043,r*sin(a)),((.84,.38,.08),(.25,.45,.12),(.90,.86,.70))[i%3],.7,6)
    BW(m,'matte',.14,.09,.10,(0,.046,-.13),(.50,.29,.11),r=.035);return m
def cran():   # a deep dish of cream, oats and raspberries
    m=M()
    for s in(-1,1):
        x=s*.075;L(m,'clear',[(0,0),(.034,0),(.034,.004),(.007,.012),(.007,.045),(.040,.075),(.046,.155),(.044,.155),(.038,.078),(0,.050)],(x,0,0),(.92,.95,.95),26);L(m,'matte',[(0,.052),(.035,.078),(.041,.135),(.030,.155),(0,.165)],(x,0,0),(.94,.90,.84),24);ring(m,'matte',.0395,.005,(x,.100,0),(.62,.07,.14),22,0,6)
        for i in range(5):a=2*pi*i/4;S(m,'matte',.012,(x+(.018*cos(a) if i<4 else 0),.160+(.0 if i<4 else .012),.018*sin(a) if i<4 else 0),(.66,.07,.15),1,8)
    return m
def kettle():   # oak bookrest? a copper kettle
    m=M();C=(.72,.36,.20);L(m,'brass',[(0,0),(.095,0),(.115,.03),(.110,.09),(.070,.14),(.050,.15),(0,.15)],(0,0,0),C,34);L(m,'brass',[(0,0),(.048,0),(.030,.018),(0,.022)],(0,.15,0),C,24);S(m,'black',.012,(0,.182,0),ID,1,9);T(m,'brass',[(.10,.06,0),(.16,.085,0),(.185,.14,0)],.015,9,C);T(m,'brass',[(-.085,.12,0),(-.07,.23,0),(.07,.23,0),(.085,.12,0)],.008,7,C);return m
def hides():   # a folding screen? draft screen: three oak frames filled with checked wool
    m=M();w,h=.56,1.66
    for i,(x,z,a) in enumerate(((-.50,.10,.42),(0,0,-.0),(.50,.10,-.42))):
        o=M();[b_(o,'oak',.045,h,.030,s*(w/2-.022),h/2,0,OA,.004) for s in(-1,1)];[b_(o,'oak',w-.08,.06,.028,0,y,0,OA,.004) for y in(.12,.86,h-.03)];wool(o,w-.085,.66,0,.49,0,1,CK,.010,.24);wool(o,w-.085,.68,0,1.25,0,1,CK,.010,.24);m.merge(o,(x,0,z),a)
    return m
def turntop():   # a tall clock? a stand for boots and sticks
    m=M();W,D=.92,.34;[b_(m,'oak',.035,.50,D,s*(W/2-.018),.25,0,OA,.004) for s in(-1,1)];b_(m,'oak',W+.03,.035,D+.03,0,.49,0,OA,.006);b_(m,'oak',W-.05,.022,D-.02,0,.08,0,OA,.003);cushw(m,W-.06,D-.02,0,.508,0,(GR,),.05)
    for i in range(3):
        for s in(-1,1):x=-.28+.28*i+s*.055;C=((.10,.22,.13),ID,(.35,.07,.05))[i];BW(m,'plas',.085,.07,.25,(x,.126,.02),C,r=.032);cy(m,'plas',.048,.235,(x,.145,-.055),C,n=18)
    return m
S_='Scottish tower house';_h='scottish castle tower scotland oak carved stone wool check plaid';_ok=['#ffffff','#c9a078','#8a6a50','#5a4a40','#d8c0a0'];_cs=['#4a6350','#7c2f2a','#33415e','#a58a4a','#5f4a68','#8a8578'];_1=['#ffffff']
add12(S_,'Seating',[('ab_arm','Oak armchair with a tall narrow back','gossip chair carved dining head hall '+_h,chr_,_ok),('ab_chr','Carved oak side chair','dining kitchen desk '+_h,lambda:chr_(0),_ok),('ab_set','High-backed oak settle','bench hall fireside draft '+_h,settle,_cs),('ab_sof','Deep wool sofa with checked cushions','couch seat living '+_h,lambda:sofa(2.10),_cs),('ab_eas','Deep wool armchair','easy chair reading fireside '+_h,lambda:sofa(1.04),_cs)])
add12(S_,'Tables',[('ab_tab','Long oak table with turned legs','dining banquet hall refectory '+_h,table,_ok),('ab_tb2','Small oak table with turned legs','kitchen dining breakfast '+_h,lambda:table(1.4,.80),_ok),('ab_low','Low oak table','coffee sofa fireside '+_h,lambda:small(1.16,.62,.44),_ok),('ab_sid','Oak side table with a carved drawer','bedside nightstand '+_h,lambda:small(.52,.44,.62,1),_ok),('ab_dsk','Oak writing table with two drawers','desk study '+_h,lambda:small(1.36,.66,.76,2),_ok)])
add12(S_,'Beds',[('ab_bed','Four-post bed with checked curtains','double canopy bedroom '+_h,four,_cs),('ab_box','Box bed with carved doors','cupboard bed closed single cozy sleep '+_h,box,_cs)])
add12(S_,'Storage',[('ab_kst','Big oak chest','kist trunk blanket hope lid '+_h,kist,_ok),('ab_cup','Carved oak cupboard with four doors','press aumbry sideboard dishes linen '+_h,cup,_ok),('ab_war','Carved oak wardrobe','closet clothes armoire '+_h,lambda:cup(0,1.26,2.10,.60,1),_ok),('ab_boo','Bench for boots','mudroom entry rain boots shoes '+_h,turntop,_1)])
add12(S_,'Heating and cooling',[('ab_fir','Great hall fireplace of carved stone','wood fire mantel hearth '+_h,hfire,_1),('ab_fi2','Stone bedroom fireplace','wood fire mantel grate '+_h,sfire,_1),('ab_khe','Kitchen hearth under a stone arch','cooking fire pot swinging arm griddle bake '+_h,kfire,_1)])
add12(S_,'Kitchen',[('ab_kit','Oak kitchen cabinet with a slate top','counter base drawers '+_h,lambda:kitb(0),_ok),('ab_snk','Oak sink cabinet with a deep white sink','kitchen farmhouse sink brass tap '+_h,lambda:kitb(1),_ok),('ab_rng','Cast iron range with two lids','cooker stove oven '+_h,rng,_1),('ab_ket','Copper kettle','tea boil water '+_h,kettle,_1)])
add12(S_,'Outdoor sports',[('ab_crk','Rack of curling stones and brooms','curling ice winter sport '+_h,curl,_1),('ab_cst','Two curling stones','curling ice winter sport granite '+_h,ston2,_1),('ab_brm','Corn broom for curling','sweep ice winter sport '+_h,brm,_1)])
add12(S_,'Music',[('ab_pip','Bagpipes on a stand','pipes drones chanter instrument '+_h,pipes,_1),('ab_hrp','Small oak harp','clarsach strings instrument '+_h,harp,_ok)])
add12(S_,'Outdoors',[('ab_dia','Obelisk sundial','garden time clock stone sun learning '+_h,dial,_1),('ab_doo','Beehive-shaped dovecote','doocot pigeon house birds garden stone '+_h,doo,_1),('ab_skp','Straw beehive on a stone','bee skep honey garden '+_h,skep,_1)])
add12(S_,'Food',[('ab_oat','Oatcakes, cheese and marmalade','breakfast snack board '+_h,oats,_1),('ab_bro','Barley soup for two','broth lunch dinner bowl '+_h,broth,_1),('ab_crn','Raspberry, oat and cream desserts','cranachan pudding sweet '+_h,cran,_1)])
add12(S_,'Little things',[('ab_rug','Checked wool rug','carpet floor fringe '+_h,rug,_1),('ab_rg2','Small checked wool rug','carpet floor fringe red '+_h,lambda:rug(1.7,1.1,(MA,NV,CR)),_1),('ab_thr','Folded checked blanket, green','throw wool '+_h,lambda:thr((GR,NV,OC)),_1),('ab_th2','Folded checked blanket, purple','throw wool '+_h,lambda:thr((HE,GR,CR)),_1),('ab_scr','Draft screen of checked wool','folding screen divider '+_h,hides,_1)])
add12(S_,'Wall art',[('ab_hng','Three checked cloths on a rod','textile weaving wool hanging '+_h,hang,_1)],'w')
add12(S_,'Lamps',[('ab_chd','Iron ring with sixteen candle lamps','chandelier hall great room '+_h,chd,_1),('ab_lan','Iron and glass lantern','pendant hanging hall '+_h,lan,_1),('ab_cei','Flat ceiling lamp in an iron band','flush close to the ceiling '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('ab_flo','Twisted iron floor lamp','standing reading '+_h,flo,_1),('ab_lmp','Lamp on a turned oak post','table bedside desk '+_h,tab,_1)])
add12(S_,'Lamps',[('ab_sco','Iron wall lamp with a brass plate','sconce candle '+_h,sco,_1),('ab_owl','Iron wall lantern','outdoor porch sconce gate '+_h,owl,_1)],'w')
LAMP.update(ab_chd=(-.90,2.2),ab_lan=(-.50,1.3),ab_cei=(-.10,1.2),ab_flo=(.89,1.2),ab_lmp=(.77,.8),ab_sco=(.80,.7),ab_owl=(.5,.9))
KIT2+=KIT12[K144:]
import opener
for _i,_f in dict(ab_box=box,ab_kst=kist,ab_cup=cup,ab_war=lambda o:cup(o,1.26,2.10,.60,1),ab_kit=lambda o:kitb(0,o),ab_snk=lambda o:kitb(1,o),ab_rng=rng).items():opener.OWN[_i]=lambda _f=_f:_f(1)
