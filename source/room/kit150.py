"""Furniture and things for a stone castle home in the Ethiopian highlands, lived in today: dark carved wood and woven leather strips, coiled baskets in bright bands, black clay coffee pots, string instruments. Our own designs; nothing is copied from a maker, nothing is ceremonial, no crosses in any pattern."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit146.py')).read();_a=_v.index('_v=open(');_b=_v.index('K146=len(KIT12)');_c=_v.index('_cy0=cy');_d=_v.index('# ---- printed cotton');_q=_v;exec(_q[_a:_b]);K150=len(KIT12);exec(_q[_c:_d])
WA=(.17,.085,.045);WD=(.095,.048,.028);WL=(.27,.14,.075);LE=(.40,.20,.085);LD=(.33,.16,.075);CL=(.045,.038,.035);TC=(.52,.24,.13);CO=(.90,.86,.76);ST=(.86,.70,.40);IB=(.05,.048,.046)
R_,G_,Y_,B_,P_,O_=(.55,.05,.05),(.05,.30,.14),(.88,.56,.08),(.06,.12,.42),(.42,.07,.30),(.80,.27,.05)
# ---- helpers

def PI_(m,mat,w,h,d,c,C,r=.03,seg=2,puff=.01):return BW(m,mat,w,h,d,c,C,r=min(r,h*.48),seg=2,puff=puff)
def coil(m,P,c,col,n=56,k=3,mat='rattan',inside=1,stp=.0150):   # a coiled basket: bumps run round it, colors by (turn 0-1, step 0-1)
    P=[np.array(p,float) for p in P];s=np.r_[0,np.cumsum([np.hypot(*(b-a)) for a,b in zip(P,P[1:])])];N=max(4,round(s[-1]/stp));u=np.linspace(0,s[-1],N*2+1);R=np.interp(u,s,[p[0] for p in P]);Y=np.interp(u,s,[p[1] for p in P]);dr,dy=np.gradient(R),np.gradient(Y);l=np.hypot(dr,dy)+1e-9;b=np.where(np.arange(len(u))%2,.0028,0);R0=R+dy/l*b;Y0=Y-dr/l*b
    for sg in((1,-1) if inside else (1,)):
        R1=R0 if sg>0 else R-dy/l*.004-dy/l*b*.5;Y1=Y0 if sg>0 else Y+dr/l*.004+dr/l*b*.5;V=[];C=[];U=[];F=[]
        for j in range(len(u)-1):
            for i in range(n):
                a0,a1=2*pi*i/n,2*pi*(i+1)/n;q=len(V);V+=[(R1[j]*cos(a0),Y1[j],R1[j]*sin(a0)),(R1[j]*cos(a1),Y1[j],R1[j]*sin(a1)),(R1[j+1]*cos(a1),Y1[j+1],R1[j+1]*sin(a1)),(R1[j+1]*cos(a0),Y1[j+1],R1[j+1]*sin(a0))];C+=[np.array(col((i+.5)/n,(j//2+.5)/N))*(1 if j%2 else .90)]*4;U+=[(i*.05,j*.02),(i*.05+.05,j*.02),(i*.05+.05,j*.02+.02),(i*.05,j*.02+.02)];F+=[(q,q+2,q+1),(q,q+3,q+2)] if sg>0 else [(q,q+1,q+2),(q,q+2,q+3)]
        m.add(mat,np.array(V)+np.array(c),np.array(F),np.array(U),np.array(C))
def dot(m,r,x,y,z,C,n=6):m.add('matte',np.array([(x+r*cos(2*pi*i/n),y,z+r*sin(2*pi*i/n)) for i in range(n)]),np.array([(0,i+1,i) for i in range(1,n-1)]),np.zeros((n,2)),np.tile(C,(n,1)))
def zig(a,b,c,d=ST,reps=8,lo=.15,hi=.85):   # running zigzags between two plain bands (never squares on a stem, which would read as crosses)
    def f(t,s):
        if s<lo*.5 or s>hi+(1-hi)*.5:return a
        if s<lo or s>hi:return d
        x=abs((t*reps)%1-.5)*2;y=(s-lo)/(hi-lo);v=y+.34*x-.17
        return d if v<.12 or v>.92 else b if v<.30 else d if v<.38 else a if v<.58 else d if v<.66 else c if v<.84 else d
    return f
def lweb(m,w,d,x,y,z,ax=0,C=LE,g=.034,s=.027):   # leather strips woven over and under. ax 0 flat, 1 upright facing z
    o=M();nu,nv=max(2,round(w/g)),max(2,round(d/g));gu,gv=w/nu,d/nv
    for i in range(nu):
        x0=-w/2+gu*(i+.5)
        for j in range(nv):
            z0=-d/2+gv*(j+.5);up=(i+j)%2;c=tuple(np.array(C)*(.92+.16*((i*7+j*3)%5)/5));e=tuple(np.array(C)*(.84+.14*((i*3+j*5)%5)/5))
            f_(o,'leather',s,.005,gv*1.42,x0,.0035 if up else -.0005,z0,c) if up else f_(o,'leather',gu*1.42,.005,s,x0,.0035,z0,e)
    f_(o,'leather',w,.004,d,0,-.0035,0,tuple(np.array(C)*.45));m.merge(o,(x,y,z),0,1,pi/2 if ax else 0)
def notch(m,w,x,y,z,C=WL,n=None,h=.030,t=.006):   # a carved row of small triangles on a rail facing z
    n=n or max(3,round(w/.045));p=w/n
    for i in range(n):
        x0=x-w/2+p*i;u=i%2;V=np.array([(x0+.003,y-h/2 if u else y+h/2,z),(x0+p-.003,y-h/2 if u else y+h/2,z),(x0+p/2,y+h/2 if u else y-h/2,z),(x0+p/2,y-h*.12 if u else y+h*.12,z+t)]);F=np.array([(0,1,3),(1,2,3),(2,0,3)] if u else [(1,0,3),(2,1,3),(0,2,3)]);V2=V[F].reshape(-1,3);m.add('oak',V2,np.arange(9).reshape(3,3),V2[:,:2]*2,np.tile(C,(9,1)))
def rosett(m,r,x,y,z,C=WL,D=WD,n=12):   # a carved round of petals facing z: no cross, twelve petals
    o=M();L(o,'oak',[(0,0),(r,0),(r,.006),(r*.90,.010),(r*.86,.004),(0,.004)],(0,0,0),C,36)
    for i in range(n):a=2*pi*i/n;e=M();S(e,'oak',r*.30,(0,0,0),C if i%2 else tuple(np.array(C)*.75),.16,10,.34);o.merge(e,(r*.50*cos(a),.004,-r*.50*sin(a)),a,1)
    S(o,'oak',r*.13,(0,.005,0),C,.5,12);m.merge(o,(x,y,z),0,1,pi/2)
def band(m,w,h,x,y,z,pal,n=None,d=.0015,mat='cotton',ax=1):   # a woven border: stripes and a row of stepped lozenges. ax 1 upright facing z, 0 flat
    o=M();e=h/7
    for k,c in((0,0),(6,0),(1,1),(5,1)):f_(o,mat,w,e*.94,d,0,-h/2+e*(k+.5),0,pal[c])
    f_(o,mat,w,e*3,d*.5,0,0,0,pal[2]);n=n or max(3,round(w/(h*.62)));p=w/n
    for i in range(n):
        for q,c in((1.0,1),(.62,3),(.28,0)):
            r=e*1.42*q;X=-w/2+p*(i+.5);V=np.array([(X-min(p*.48,r*1.2),0,d*(1+q*-.2)+.0011*(1.2-q)),(X,-r,d+.0011*(1.2-q)),(X+min(p*.48,r*1.2),0,d+.0011*(1.2-q)),(X,r,d+.0011*(1.2-q))]);o.add(mat,V,np.array([(0,1,2),(0,2,3)]),V[:,:2]*4,np.tile(pal[c],(4,1)))
    m.merge(o,(x,y,z),0,1,0 if ax else -pi/2)
# ---- seats
def cha(arm=0,W=.50):   # square posts, a seat and back of woven leather strips, a carved top rail
    m=M();D=.48;H=.44;t=-.13;h=1.02
    for s in(-1,1):b_(m,'oak',.048,H+(.24 if arm else .0),.048,s*(W/2-.024),(H+(.24 if arm else 0))/2,D/2-.024,WA,.006);b_(m,'oak',.046,H+.02,.050,s*(W/2-.024),(H+.02)/2,-D/2+.025,WA,.006)
    o=M()
    for s in(-1,1):b_(o,'oak',.044,h-H,.044,s*(W/2-.024),(h-H)/2,0,WA,.006);S(o,'oak',.026,(s*(W/2-.024),h-H+.012,0),WL,.9,14)
    b_(o,'oak',W-.08,.105,.030,0,h-H-.070,0,WA,.006);notch(o,W-.14,0,h-H-.070,.0155,WL,None,.050,.007);b_(o,'oak',W-.08,.040,.028,0,.13,0,WA,.005);lweb(o,W-.10,h-H-.285,0,.13+.02+(h-H-.285)/2,-.002,1);m.merge(o,(0,H,-D/2+.026),0,1,t)
    for z in(D/2-.024,-D/2+.025):b_(m,'oak',W-.06,.060,.034,0,H-.034,z,WA,.005);b_(m,'oak',W-.06,.030,.022,0,.16 if z>0 else .22,z,WA,.004)
    notch(m,W-.12,0,H-.034,D/2-.007,WL,None,.034,.006)
    for s in(-1,1):b_(m,'oak',.034,.060,D-.07,s*(W/2-.024),H-.034,0,WA,.005);b_(m,'oak',.022,.030,D-.07,s*(W/2-.024),.19,0,WA,.004)
    lweb(m,W-.05,D-.04,0,H+.001,0)
    if arm:
        for s in(-1,1):b_(m,'oak',.068,.030,D+.05,s*(W/2-.016),H+.245,.005,WA,.010);S(m,'oak',.030,(s*(W/2-.016),H+.245,D/2+.03),WL,.55,14)
    return m
def sett():   # a bench for three with a tall back of woven leather
    m=M();W,D,H=1.72,.58,.43;h=1.04;cw=(W-.05)/3
    for x in(-W/2+.027,-cw/2,cw/2,W/2-.027):
        e=abs(x)>.6;g=.23 if e else 0;b_(m,'oak',.052,H+g-(0 if e else .03),.052,x,(H+g-(0 if e else .03))/2,D/2-.026,WA,.006);b_(m,'oak',.050,H+.02,.052,x,(H+.02)/2,-D/2+.026,WA,.006)
    o=M();k=h-H
    for x in(-W/2+.027,-cw/2,cw/2,W/2-.027):b_(o,'oak',.046,k,.046,x,k/2,0,WA,.006);S(o,'oak',.027,(x,k+.012,0),WL,.9,14)
    b_(o,'oak',W-.06,.11,.030,0,k-.075,0,WA,.006);b_(o,'oak',W-.06,.040,.028,0,.13,0,WA,.005)
    for q in(-1,0,1):notch(o,cw-.10,q*cw,k-.075,.0155,WL,None,.052,.007);lweb(o,cw-.045,k-.29,q*cw,.15+(k-.29)/2,-.002,1)
    m.merge(o,(0,H,-D/2+.026),0,1,-.14)
    for z in(D/2-.026,-D/2+.026):b_(m,'oak',W-.06,.064,.036,0,H-.036,z,WA,.005);b_(m,'oak',W-.06,.032,.024,0,.15,z,WA,.004)
    notch(m,W-.14,0,H-.036,D/2-.008,WL,None,.036,.006)
    for s in(-1,1):b_(m,'oak',.036,.064,D-.07,s*(W/2-.027),H-.036,0,WA,.005);b_(m,'oak',.074,.032,D+.05,s*(W/2-.02),H+.235,.005,WA,.010);S(m,'oak',.033,(s*(W/2-.02),H+.235,D/2+.032),WL,.55,14)
    for q in(-1,0,1):b_(m,'oak',.030,.050,D-.08,q*cw/2*(1 if q else 0)+(0 if q else 0),H-.040,0,WA,.004) if q else None;lweb(m,cw-.012,D-.05,q*cw,H+.001,0)
    for q in(-1,0,1):PI_(m,'cotton',cw-.05,.085,D-.10,(q*cw,H+.050,.01),CO,.035,5,.012);band(m,cw-.09,.07,q*cw,H+.050,D/2-.030,(G_,Y_,CO,R_)) if 0 else None
    return m
def stl():   # a round stool cut from one block: a dished seat, three strong legs, a ring of carving
    m=M();H=.38;R=.19;L(m,'oak',[(0,H-.060),(R*.80,H-.060),(R*.97,H-.035),(R,H-.006),(R*.965,H),(R*.90,H-.008),(R*.5,H-.030),(0,H-.036)],(0,0,0),WA,40)
    for k in range(3):a=pi/2+2*pi*k/3;c,s=cos(a),sin(a);T(m,'oak',[(.10*c,H-.045,.10*s),(.125*c,.25,.125*s),(.135*c,.12,.135*s),(.165*c,.022,.165*s)],.030,12,WA);S(m,'oak',.040,(.167*c,.020,.167*s),WA,.5,14)
    ring(m,'oak',R*.985,.006,(0,H-.030,0),WL,40,0,6);L(m,'oak',[(0,.10),(.050,.10),(.062,.16),(.050,.24),(.085,H-.05),(0,H-.05)],(0,0,0),WD,24)
    for i in range(24):a=2*pi*i/24;S(m,'oak',.009,(R*.84*cos(a),H-.012,R*.84*sin(a)),WL,.4,7)
    return m
# ---- tables
def mes():   # a woven basket table with a tall pointed lid
    m=M();coil(m,[(.215,0),(.200,.05),(.120,.17),(.105,.24),(.130,.30),(.270,.40),(.330,.435),(.345,.475),(.338,.478)],(0,0,0),zig(R_,Y_,G_,ST,10,.10,.60),60,inside=0);coil(m,[(.001,.452),(.332,.452)],(0,0,0),lambda t,s:ST if int(s*9)%3 else R_,48,inside=0) if 0 else L(m,'rattan',[(0,.440),(.325,.440),(.325,.452),(0,.452)],(0,0,0),ST,40)
    coil(m,[(.352,.455),(.356,.480),(.345,.50),(.300,.555),(.215,.625),(.125,.690),(.060,.735),(.030,.765),(.001,.775)],(0,0,0),zig(G_,R_,Y_,ST,10,.16,.70),60,inside=0)
    T(m,'leather',[(-.030,.768,0),(-.022,.800,0),(0,.815,0),(.022,.800,0),(.030,.768,0)],.006,8,LD);ring(m,'leather',.355,.007,(0,.478,0),LD,48,0,6);ring(m,'leather',.216,.008,(0,.008,0),LD,40,0,6);return m
def rtb(R=.36,H=.42):   # a low round table of one thick slab on three curved legs
    m=M();L(m,'oak',[(0,H-.045),(R*.93,H-.045),(R,H-.030),(R,H-.006),(R*.98,H),(R*.93,H-.008),(0,H-.008)],(0,0,0),WA,48)
    for i in range(36):a=2*pi*i/36;S(m,'oak',.008,(R*.955*cos(a),H-.003,R*.955*sin(a)),WL,.35,7)
    for k in range(3):a=pi/2+2*pi*k/3;c,s=cos(a),sin(a);T(m,'oak',[(R*.62*c,H-.03,R*.62*s),(R*.72*c,.26,R*.72*s),(R*.66*c,.12,R*.66*s),(R*.82*c,.022,R*.82*s)],.026,12,WA);S(m,'oak',.034,(R*.83*c,.019,R*.83*s),WA,.5,12)
    ring(m,'oak',R*.66,.012,(0,.14,0),WA,36,0,8);return m
def tab(W=2.20,D=.95):   # a heavy long table: planks, carved rails, square legs with notched corners
    m=M();H=.75
    for i in range(5):b_(m,'oak',W,.040,D/5-.003,0,H-.020,-D/2+D/5*(i+.5),tuple(np.array(WA)*(.94+.05*(i%3))),.005)
    for s in(-1,1):
        b_(m,'oak',W-.20,.090,.030,0,H-.088,s*(D/2-.085),WA,.004);o=M();notch(o,W-.34,0,H-.088,.015,WL,None,.055,.008);m.merge(o,(0,0,s*(D/2-.085)),0 if s>0 else pi)
        for q in(-1,1):
            x,z=q*(W/2-.11),s*(D/2-.11);b_(m,'oak',.085,H-.04,.085,x,(H-.04)/2,z,WA,.010)
            for y in(.18,.34,.50):b_(m,'oak',.096,.022,.096,x,y,z,WL,.006)
        b_(m,'oak',.030,.090,D-.28,s*(W/2-.085),H-.088,0,WA,.004);b_(m,'oak',.050,.050,D-.20,s*(W/2-.11),.10,0,WA,.006)
    b_(m,'oak',W-.24,.050,.060,0,.10,0,WA,.006);return m
def dsk(o=0):   # a writing table with two drawers and a low rack at the back
    m=M();W,D,H=1.30,.64,.76;top(m,W,D,H,WA,.032)
    for s in(-1,1):
        for z in(-1,1):b_(m,'oak',.060,H-.03,.060,s*(W/2-.055),(H-.03)/2,z*(D/2-.055),WA,.008);b_(m,'oak',.070,.020,.070,s*(W/2-.055),.30,z*(D/2-.055),WL,.005)
        b_(m,'oak',.026,.13,D-.16,s*(W/2-.055),H-.105,0,WA,.003);b_(m,'oak',.030,.030,D-.14,s*(W/2-.055),.13,0,WA,.004)
    b_(m,'oak',W-.16,.13,.024,0,H-.105,-D/2+.055,WA,.003);b_(m,'oak',W-.16,.018,.030,0,H-.168,D/2-.050,WA,.003);b_(m,'oak',.030,.13,.030,0,H-.105,D/2-.050,WA,.003);b_(m,'oak',W-.14,.030,.030,0,.13,0,WA,.004);f_(m,'oak',W-.14,.010,D-.12,0,H-.176,0,WD)
    for s in(-1,1):drw(m,.545,.108,s*.290,H-.100,D/2-.050,.20 if o and s>0 else 0,WA,.34);notch(m,.40,s*.290,H-.060,D/2-.037+(.20 if o and s>0 else 0),WL,None,.016,.004) if 0 else None
    b_(m,'oak',W-.06,.020,.17,0,H+.19,-D/2+.100,WA,.004)
    for x in(-W/2+.045,-.20,.20,W/2-.045):b_(m,'oak',.020,.18,.16,x,H+.09,-D/2+.100,WA,.003)
    b_(m,'oak',W-.06,.19,.010,0,H+.095,-D/2+.022,WD,0);notch(m,W-.10,0,H+.19,-D/2+.186,WL,None,.014,.004)
    if o:b_(m,'paper',.20,.012,.28,.20,H-.118,D/2+.02,(.92,.90,.84),.001);b_(m,'leather',.14,.018,.20,.42,H-.116,D/2+.03,LD,.004)
    return m
def nst(o=0):   # a small bedside chest on short legs with one carved door
    m=M();W,D,H=.46,.38,.60;top(m,W,D,H,WA,.028);y0=.10
    for s in(-1,1):
        b_(m,'oak',.020,H-.03-y0,D-.04,s*(W/2-.022),y0+(H-.03-y0)/2,0,WA,.003)
        for z in(-1,1):b_(m,'oak',.042,H-.03,.042,s*(W/2-.028),(H-.03)/2,z*(D/2-.030),WA,.006)
    b_(m,'oak',W-.06,H-.03-y0,.012,0,y0+(H-.03-y0)/2,-D/2+.020,WD,0);b_(m,'oak',W-.06,.020,D-.05,0,y0+.01,0,WA,.003);b_(m,'oak',W-.07,.034,.020,0,H-.050,D/2-.024,WA,.003)
    d=M();w=W-.104;hh=H-.19;b_(d,'oak',w,hh,.020,w/2,hh/2,0,WA,.004);rosett(d,.125,w/2,hh/2,.010,WL);[notch(d,w-.05,w/2,y,.010,WL,None,.022,.005) for y in(.030,hh-.030)];S(d,'brass',.011,(w-.022,hh/2,.020),BZ,1,10);m.merge(d,(-w/2,y0+.024,D/2-.026),-1.75 if o else 0)
    if o:b_(m,'oak',W-.07,.012,D-.08,0,.33,-.01,IN,0);b_(m,'paper',.17,.030,.23,-.05,.352,0,(.20,.30,.42),.003);b_(m,'paper',.16,.026,.22,-.045,.381,.005,(.62,.22,.12),.003);PI_(m,'cotton',.28,.08,.20,(0,y0+.065,0),CO,.03,4,.01)
    return m
# ---- beds and cupboards
def bed(W=1.60,L_=2.04):   # a wide wooden bed frame laced with leather, piled with cushions and white cotton
    m=M();H=.34;X=W/2+.045;Z=L_/2+.045
    for s in(-1,1):
        for z,h in((-Z,1.04),(Z,.60)):b_(m,'oak',.085,h,.085,s*X,h/2,z,WA,.010);[b_(m,'oak',.098,.020,.098,s*X,y,z,WL,.006) for y in(.13,h-.10)];S(m,'oak',.046,(s*X,h+.030,z),WL,.9,16);cy(m,'oak',.022,.03,(s*X,h-.01,z),WA,14)
        b_(m,'oak',.050,.110,L_,s*X,H-.055,0,WA,.007);o=M();notch(o,L_-.20,0,0,.025,WL,None,.058,.008);m.merge(o,(s*X,H-.055,0),s*pi/2)
    b_(m,'oak',W+.02,.110,.050,0,H-.055,Z,WA,.007);notch(m,W-.14,0,H-.055,Z+.025,WL,None,.058,.008);b_(m,'oak',W+.02,.110,.050,0,H-.055,-Z,WA,.007)
    b_(m,'oak',W+.02,.13,.036,0,.925,-Z,WA,.007);n=round(W/.40);[rosett(m,.058,-W/2+W*(i+.5)/n,.925,-Z+.018,WL) for i in range(n)];b_(m,'oak',W+.02,.05,.036,0,.45,-Z,WA,.005);lweb(m,W-.02,.385,0,.667,-Z+.004,1)
    b_(m,'oak',W+.02,.05,.034,0,.505,Z,WA,.005);lweb(m,W-.02,.10,0,.428,Z,1);lweb(m,W+.02,L_,0,H-.040,0,0,LE,.085,.060)
    PI_(m,'cotton',W,.20,L_-.02,(0,H+.075,0),(.93,.91,.85),.06,6,.015);PI_(m,'cotton',W+.075,.060,L_*.70,(0,H+.170,L_*.14),CO,.026,6,.008)
    Pd=[(0,0),(.10,0),(.13,.02)]
    for s in(-1,1):o=M();band(o,L_*.66,.13,0,0,.002,(G_,Y_,(.92,.88,.78),R_),None,.0018);b_(o,'cotton',L_*.685,.19,.006,0,.010,-.002,CO,0);m.merge(o,(s*(W/2+.056),H+.085,L_*.14),s*pi/2)
    band(m,W-.02,.16,0,H+.2015,L_*.14+L_*.35-.14,(G_,Y_,(.92,.88,.78),R_),None,.0016,ax=0)
    for i,(c,d) in enumerate(((R_,Y_),(G_,CO),(B_,Y_),(O_,CO)) if W>1.3 else((R_,Y_),(G_,CO))):
        k=2 if W>1.3 else 1;x=(i%k-.5*(k-1))*.72;back=i<k;o=M();w=.60 if back else .44;h=.40 if back else .30;PI_(o,'cotton',w,h,.15 if back else .13,(0,0,0),CO if back else c,.06,6,.03);[f_(o,'cotton',w-.10,.016,.004,0,y,(.150 if back else .130)/2+.024,d if not back else c) for y in(-h*.26,-h*.14,h*.14,h*.26)];m.merge(o,(x*(1 if back else .62),H+.175+h/2+(.01 if back else .0),-L_/2+(.15 if back else .36)),0,1,-.28 if back else -.38)
    return m
def chs(o=0):   # a heavy chest bound with iron strips; the lid lifts
    m=M();W,D,H=1.12,.54,.50;t=.028;y0=.06
    for s in(-1,1):b_(m,'oak',t,H-y0,D-.02,s*(W/2-t/2),y0+(H-y0)/2,0,WA,.004);[b_(m,'oak',.09,y0+.01,.09,s*(W/2-.06),(y0+.01)/2,z*(D/2-.06),WD,.008) for z in(-1,1)]
    for z in(-1,1):b_(m,'oak',W-.01,H-y0,t,0,y0+(H-y0)/2,z*(D/2-t/2),WA,.004)
    b_(m,'oak',W-.03,.022,D-.03,0,y0+.011,0,WD,0);zf=D/2+.001
    for x in(-.40,0,.40):rosett(m,.105,x,.285,zf,WL) if x else None
    for y in(.085,H-.035):notch(m,W-.12,0,y,zf,WL,None,.030,.006)
    for x in(-W/2+.030,-.19,.19,W/2-.030):b_(m,'black',.034,H-y0,.005,x,y0+(H-y0)/2,zf+.001,IB,.001);[S(m,'black',.007,(x,y,zf+.005),IB,1,7) for y in(.11,.20,.30,.39,.46)]
    b_(m,'brass',.085,.11,.006,0,H-.10,zf+.002,BZ,.003);cy(m,'black',.010,.004,(0,H-.10,zf+.005),(.02,.02,.02),12,rx=pi/2)
    for s in(-1,1):ring(m,'black',.045,.006,(s*(W/2+.014),.30,0),IB,20,pi/2,6) if 0 else T(m,'black',[(s*(W/2),.34,-.06),(s*(W/2+.022),.325,-.055),(s*(W/2+.026),.285,-.035),(s*(W/2+.026),.285,.035),(s*(W/2+.022),.325,.055),(s*(W/2),.34,.06)],.006,8,IB)
    l=M();b_(l,'oak',W+.02,.036,D+.02,0,.018,D/2,WA,.010);b_(l,'oak',W-.06,.018,D-.08,0,.044,D/2,WA,.006)
    for x in(-W/2+.030,-.19,.19,W/2-.030):b_(l,'black',.034,.005,D+.022,x,.0385 if abs(x)>.4 else .0555,D/2,IB,0);b_(l,'black',.034,.04,.005,x,.018,D+.0125,IB,0)
    b_(l,'oak',W-.05,.010,D-.05,0,-.004,D/2,IN,0);m.merge(l,(0,H,-D/2),0,1,-1.35 if o else 0)
    if o:
        for i,(c,w) in enumerate(((CO,.44),(R_,.44),(CO,.44),(G_,.44))):PI_(m,'cotton',w,.060,.38,(-.27,y0+.055+.058*i,0),c,.024,4,.008)
        for i,c in enumerate((CO,CO,(.72,.60,.42))):PI_(m,'cotton',.42,.085,.38,(.26,y0+.065+.083*i,0),c,.034,4,.010)
        band(m,.38,.07,.26,y0+.065+.083*2+.0445,.10,(R_,Y_,CO,G_),None,.0015,ax=0)
    return m
def war(o=0):   # a tall cupboard: two doors with carved rounds over woven leather
    m=M();W,D,H=1.34,.60,2.10;y0=.10
    for s in(-1,1):b_(m,'oak',.030,H-y0-.06,D-.04,s*(W/2-.030),y0+(H-y0-.06)/2,-.01,WA,.004);[b_(m,'oak',.070,H-.05,.070,s*(W/2-.035),(H-.05)/2,z*(D/2-.035),WA,.008) for z in(-1,1)]
    b_(m,'oak',W-.06,H-y0-.06,.014,0,y0+(H-y0-.06)/2,-D/2+.022,WD,0);b_(m,'oak',W-.06,.030,D-.05,0,y0+.015,0,WA,.003);b_(m,'oak',W+.04,.050,D+.04,0,H-.035,0,WA,.012);b_(m,'oak',W+.08,.022,D+.07,0,H-.003,0,WL,.006);b_(m,'oak',W-.13,.080,.030,0,H-.10,D/2-.020,WA,.003);notch(m,W-.20,0,H-.10,D/2-.005,WL,None,.050,.008)
    w=(W-.146)/2;h=H-.14-y0-.036
    for s in(-1,1):
        d=M();c=-s*w/2
        for q in(-1,1):b_(d,'oak',.060,h,.026,c+q*(w/2-.030),h/2,0,WA,.004)
        for y in(.035,h*.40,h*.72,h-.035):b_(d,'oak',w-.115,.070,.024,c,y,0,WA,.003);notch(d,w-.17,c,y,.012,WL,None,.036,.006)
        lweb(d,w-.11,h*.40-.085,c,h*.20+.01,-.002,1);lweb(d,w-.11,h*.28-.085,c,h*.86-.006,-.002,1);b_(d,'oak',w-.11,h*.32-.06,.012,c,h*.56,-.002,WA,0);rosett(d,min(.17,w*.34),c,h*.56,.004,WL)
        k=-s*(w-.030);S(d,'brass',.013,(k,h*.52,.028),BZ,1,10);m.merge(d,(s*(W/2-.073),y0+.033,D/2-.016),s*1.85 if o else 0)
    if o:
        b_(m,'oak',W-.07,.016,D-.08,0,1.74,-.01,IN,0);rod(m,'steel',(-W/2+.04,1.66,0),(W/2-.04,1.66,0),.012,(.6,.6,.6),10)
        for i,c in enumerate((CO,(.30,.36,.42),R_,(.84,.80,.70),G_,(.20,.19,.20),CO,(.50,.34,.22))):x=-W/2+.14+.15*i;T(m,'steel',[(x,1.665,0),(x,1.63,0),(x,1.60,.0)],.003,6,(.6,.6,.6));PI_(m,'cotton',.055,.86+.12*(i%3),.42,(x,1.16-.06*(i%3),0),c,.022,4,.006)
        for x in(-.34,.0,.36):PI_(m,'cotton',.30,.13,.36,(x,1.815,0),(CO,Y_,CO)[round(x*3)+1],.04,4,.01)
    return m
def scr():   # a folding screen of carved and pierced wood, three leaves
    m=M();w,h=.54,1.76
    for k,(x,z,a) in enumerate(((-w*.96,-.06,.30),(0,-.06,-.30),(w*.96,-.06,.30))):
        d=M()
        for q in(-1,1):b_(d,'oak',.042,h,.030,q*(w/2-.021),h/2,0,WA,.005);S(d,'oak',.024,(q*(w/2-.021),h+.016,0),WL,.9,12)
        for y in(.06,.62,1.28,h-.045):b_(d,'oak',w-.08,.070,.024,0,y,0,WA,.004);[(lambda e:(notch(e,w-.13,0,0,.012,WL,None,.036,.006),d.merge(e,(0,y,0),0 if s>0 else pi)))(M()) for s in(-1,1)]
        lweb(d,w-.08,.48,0,.34,0,1);p=.078;n=round((w-.084)/p);r=round(.58/p)
        for i in range(n):
            for j in range(r):x0=-(w-.084)/2+(w-.084)*(i+.5)/n;y0=.66+.58*(j+.5)/r;e=M();ring(e,'oak',.0340,.0068,(0,0,0),WL if (i+j)%2 else WA,12,0,4);d.merge(e,(x0,y0,0),0,1,pi/2)
        b_(d,'oak',w-.085,.39,.012,0,1.515,0,WA,0);rosett(d,.165,0,1.515,.006,WL);e=M();rosett(e,.165,0,0,.006,WL);d.merge(e,(0,1.515,0),pi);m.merge(d,(x,0,z),a)
    return m
# ---- the kitchen: a bench of plastered stone with a grey stone top and wooden doors
def kitu(k,o=0):
    m=M();W,H,D=.90,.90,.60;PW=(.74,.55,.38);SG_=(.36,.35,.34);zf=D/2-.030
    for s in(-1,1):b_(m,'matte',.055,H-.045,D-.02,s*(W/2-.0275),(H-.045)/2,-.01,PW,.006)
    b_(m,'matte',W-.10,.10,D-.06,0,.05,-.02,PW,0);b_(m,'matte',W-.10,H-.05,.012,0,(H-.05)/2,-D/2+.008,PW,0);w=(W-.118)/2;b_(m,'matte',W-.10,.10,.040,0,H-.095,zf,PW,.004)
    if k==0:b_(m,'limest',W,.045,D,0,H-.0225,0,SG_,.006)
    else:
        a,b=.27,.18;zb=.04;_sb(m,'limest',a,b,zb,H,.22,(.42,.41,.40))
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2),(a,W/2,-D/2,D/2),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2)):b_(m,'limest',x1-x0,.045,z1-z0,(x0+x1)/2,H-.0225,(z0+z1)/2,SG_,0)
        z=-D/2+.065
        for s in(-1,1):cy(m,'black',.018,.045,(s*.085,H-.002,z),IB,n=16);rod(m,'black',(s*.085-.034,H+.050,z),(s*.085+.034,H+.050,z),.007,IB,8);S(m,'black',.010,(s*.085+s*.034,H+.050,z),IB,1,10)
        cy(m,'black',.023,.03,(0,H-.002,z),IB,n=18);T(m,'black',[(0,H+.02,z),(0,H+.20,z),(0,H+.265,z+.05),(0,H+.255,z+.15),(0,H+.205,z+.170)],.0105,9,IB)
    for s in(-1,1):dor(m,w,H-.268,s*(W/2-.057),.108,zf+.006,s,o,WA,D=WL)
    if o:
        if k==0:b_(m,'oak',W-.12,.016,D-.10,0,.42,-.02,IN,0);L(m,'matte',[(0,0),(.09,0),(.15,.07),(.15,.13),(.11,.18),(.10,.18),(.135,.13),(.135,.075),(.085,.012),(0,.012)],(.20,.108,-.03),CL,28);[L(m,'matte',[(0,0),(.05,0),(.11,.045),(.105,.047),(.048,.010),(0,.010)],(-.20,.110+.020*i,-.03),TC,26) for i in range(4)];[cy(m,'clear',.050,.13,(-.26+.13*i,.430,-.03),(.84,.92,.90),18) for i in range(5)];[cy(m,'matte',.045,.09,(-.26+.13*i,.433,-.03),[(.55,.08,.03),(.80,.50,.10),(.30,.13,.06),(.82,.78,.62),(.16,.10,.06)][i],18) for i in range(5)];[cy(m,'black',.051,.014,(-.26+.13*i,.560,-.03),WD,18) for i in range(5)]
        else:T(m,'plas',[(0,.66,.04),(0,.48,.04),(.03,.40,-.02),(0,.38,-.14),(0,.38,-.27)],.020,8,(.86,.86,.84));cy(m,'enamel',.12,.24,(-.24,.108,-.05),(.84,.85,.83),n=26);b_(m,'plas',.16,.20,.15,.24,.210,0,(.20,.42,.50),.02)
    return m
def mit():   # a wide clay griddle with a domed lid on a plastered stand, heated by electricity, for large thin pancakes
    m=M();H=.66;L(m,'matte',[(0,0),(.30,0),(.31,.02),(.27,.20),(.28,.42),(.36,H-.05),(.37,H-.02),(.36,H),(0,H)],(0,0,0),(.66,.47,.32),48);L(m,'matte',[(0,H),(.345,H),(.350,H+.020),(.335,H+.026),(.325,H+.018),(0,H+.018)],(0,0,0),CL,48);L(m,'flow' if 0 else 'matte',[(0,H+.018),(.285,H+.018),(.285,H+.022),(.28,H+.0235),(0,H+.0235)],(0,0,0),(.60,.45,.30),40)
    rg=np.random.RandomState(4)
    for i in range(90):a=rg.rand()*2*pi;r=.27*sqrt(rg.rand());dot(m,.004+.003*rg.rand(),r*cos(a),H+.0242,r*sin(a),(.38,.26,.16))
    o=M();coil(o,[(.345,0),(.340,.03),(.290,.10),(.190,.165),(.080,.20),(.001,.208)],(0,0,0),lambda t,s:(ST if int(s*12)%4 else LD),40,stp=.019);T(o,'leather',[(-.035,.203,0),(-.025,.235,0),(.025,.235,0),(.035,.203,0)],.007,8,LD);m.merge(o,(0,H+.030,-.325),0,1,-1.15) if 0 else m.merge(o,(-.02,.345,-.43),0,1,-1.36)
    b_(m,'enamel',.13,.085,.022,0,.33,.285,(.82,.82,.80),.005);cy(m,'black',.020,.018,(-.03,.33,.298),IB,16,rx=pi/2);S(m,'lit',.006,(.035,.33,.298),(1,.35,.1),1,8);return m
# ---- food and small things
def pot(m,x,y,z,k=1.):   # the black clay coffee pot: a round belly, a tall neck, a spout, a handle, a small stopper
    L(m,'matte',[(0,0),(.045*k,0),(.072*k,.030*k),(.080*k,.062*k),(.066*k,.098*k),(.034*k,.122*k),(.021*k,.150*k),(.020*k,.205*k),(.027*k,.222*k),(.022*k,.224*k),(0,.212*k)],(x,y,z),CL,30);T(m,'matte',[(x+.066*k,y+.075*k,z),(x+.098*k,y+.105*k,z),(x+.118*k,y+.140*k,z)],.0095*k,9,CL);T(m,'matte',[(x-.022*k,y+.198*k,z),(x-.060*k,y+.200*k,z),(x-.088*k,y+.160*k,z),(x-.086*k,y+.110*k,z),(x-.070*k,y+.085*k,z)],.0085*k,9,CL);S(m,'grass' if 0 else 'matte',.019*k,(x,y+.226*k,z),(.55,.42,.22),.8,10);ring(m,'matte',.0275*k,.004*k,(x,y+.145*k,z),(.10,.085,.08),22,0,6)
def cup(m,x,y,z,C=(.92,.90,.86),f=1):   # a small cup without a handle
    L(m,'ceramic',[(0,0),(.014,0),(.016,.006),(.030,.038),(.0325,.050),(.0305,.050),(.028,.038),(.014,.009),(0,.008)],(x,y,z),C,20)
    ring(m,'ceramic',.0322,.0015,(x,y+.044,z),R_,20,0,4)
    if f:cy(m,'matte',.0285,.0012,(x,y+.0385,z),(.055,.028,.015),16)
def cof():   # a coffee set on a low tray with short legs
    m=M();W,D,H=.58,.34,.15;b_(m,'oak',W,.018,D,0,H-.009,0,WA,.004)
    for s in(-1,1):
        b_(m,'oak',W,.032,.014,0,H+.006,s*(D/2-.007),WA,.003);b_(m,'oak',.014,.032,D,s*(W/2-.007),H+.006,0,WA,.003);o=M();notch(o,W-.05,0,0,.007,WL,None,.018,.004);m.merge(o,(0,H+.005,s*(D/2-.007)),0 if s>0 else pi)
        for z in(-1,1):b_(m,'oak',.032,H-.015,.032,s*(W/2-.04),(H-.015)/2,z*(D/2-.035),WA,.005)
    for i in range(6):cup(m,-.225+.095*(i%4)+(.05 if i>3 else 0),H,.085-.085*(i//4),f=i in(0,1,2,5))
    o=M();ring(o,'rattan',.050,.012,(0,.010,0),ST,28,0,8);pot(o,0,.008,0,.96);m.merge(o,(.155,H,-.05),.5);L(m,'ceramic',[(0,0),(.028,0),(.040,.030),(.034,.052),(.030,.052),(.035,.030),(.025,.006),(0,.006)],(-.19,H,-.09),(.90,.88,.84),22);S(m,'matte',.030,(-.19,H+.032,-.09),(.95,.94,.90),.5,12);return m
def brz():   # a small clay stove for charcoal
    m=M();L(m,'matte',[(0,0),(.105,0),(.115,.012),(.070,.060),(.060,.085),(.085,.120),(.145,.165),(.165,.215),(.172,.235),(.160,.238),(.135,.180),(.075,.135),(0,.130)],(0,0,0),TC,40);rg=np.random.RandomState(2)
    for k in range(3):a=pi/2+2*pi*k/3;S(m,'matte',.024,(.160*cos(a),.240,.160*sin(a)),TC,1,12)
    for i in range(22):a=rg.rand()*2*pi;r=.095*sqrt(rg.rand());S(m,'glow' if i%3==0 else 'matte',.020+.008*rg.rand(),(r*cos(a),.158+.018*rg.rand(),r*sin(a)),(1,.28,.06) if i%3==0 else (.05,.045,.045),.8,7)
    return m
def inj():   # a large soft pancake with small heaps of stews and greens, in a basket tray
    m=M();coil(m,[(.001,.006),(.20,.010),(.245,.035),(.250,.040)],(0,0,0),lambda t,s:(ST if s<.82 else (R_ if int(t*28)%2 else Y_)),44);L(m,'matte',[(0,.014),(.205,.018),(.212,.024),(.205,.027),(0,.023)],(0,0,0),(.66,.53,.38),44);rg=np.random.RandomState(8)
    for i in range(150):a=rg.rand()*2*pi;r=.195*sqrt(rg.rand());dot(m,.003+.002*rg.rand(),r*cos(a),.0243+.0037*(r/.2),r*sin(a),(.42,.31,.21))
    H=[((.42,.09,.03),.050,0,0),((.78,.50,.10),.042,.105,0),((.10,.26,.07),.042,.105,1),((.52,.16,.05),.042,.105,2),((.86,.80,.62),.036,.105,3),((.30,.14,.07),.042,.105,4),((.62,.20,.10),.036,.105,5)]
    for c,r,d,k in H:
        a=k*pi/3+.3;x,z=d*cos(a),d*sin(a);S(m,'matte',r,(x,.026,z),c,.34,16)
        for i in range(20):b=rg.rand()*2*pi;q=r*.82*sqrt(rg.rand());S(m,'matte',.0055+.004*rg.rand(),(x+q*cos(b),.026+r*.33*sqrt(max(0,1-(q/r)**2)),z+q*sin(b)),tuple(np.array(c)*(.75+.6*rg.rand())),.8,5)
    for i in range(3):o=M();cy(o,'matte',.020,.085,(0,0,0),(.66,.53,.38),16,rx=pi/2);m.merge(o,(.235*cos(2.2+.28*i)*.80,.050,.235*sin(2.2+.28*i)*.80),.5+.3*i)
    return m
def jar():   # a tall round-bottomed clay water jar with two lugs, on a woven ring
    m=M();ring(m,'rattan',.115,.030,(0,.028,0),ST,36,0,10);L(m,'matte',[(0,.020),(.07,.028),(.150,.10),(.195,.21),(.190,.31),(.130,.415),(.070,.460),(.058,.520),(.078,.560),(.082,.575),(.070,.575),(.048,.522),(.055,.465),(0,.45)],(0,0,0),TC,44)
    for s in(-1,1):T(m,'matte',[(s*.150,.385,0),(s*.200,.375,0),(s*.215,.335,0),(s*.192,.290,0)],.014,10,TC)
    for y,r in((.395,.146),(.405,.138)):ring(m,'matte',r,.004,(0,y,0),tuple(np.array(TC)*.7),40,0,6)
    return m
def bas():   # a round coiled basket with a fitted domed lid
    m=M();coil(m,[(.001,.004),(.13,.004),(.165,.05),(.175,.13),(.160,.20)],(0,0,0),zig(O_,P_,Y_,ST,9,.44,.96),52);coil(m,[(.172,.190),(.174,.215),(.150,.265),(.085,.315),(.030,.335),(.001,.338)],(0,0,0),zig(O_,Y_,P_,ST,9,.08,.66),52);T(m,'leather',[(-.022,.332,0),(-.016,.356,0),(.016,.356,0),(.022,.332,0)],.005,8,LD);return m
def bsk():   # three flat coiled trays for the wall. origin: wall, middle
    m=M();K=[(.235,-.20,.10,zig(R_,Y_,G_,ST,12,.18,.92)),(.180,.23,.20,zig(B_,O_,B_,ST,10,.22,.90)),(.150,.17,-.20,zig(G_,O_,R_,ST,8,.22,.90))]
    for r,x,y,c in K:o=M();coil(o,[(.001,0),(r*.75,.006),(r*.97,.030),(r,.034)],(0,0,0),c,56);ring(o,'rattan',r,.005,(0,.035,0),LD,48,0,6);e=M();e.merge(o,(0,0,0),0);m.merge(e,(x,y,.006),0,1,pi/2)
    return m
def shm():   # folded white cotton shawls with bright woven borders
    m=M();P=((G_,Y_,CO,R_),(B_,Y_,CO,O_),(R_,Y_,CO,G_))
    for i in range(3):y=.030+.058*i;a=(-.03,.02,-.01)[i];o=M();PI_(o,'cotton',.38,.056,.27,(0,0,0),tuple(np.array(CO)*(1-.03*i)),.022,5,.008);band(o,.33,.036,0,0,.1365,P[i],None,.0016);(band(o,.33,.085,0,.0325,.075,P[i],None,.0016,ax=0) if i==2 else None);m.merge(o,(0,y,0),a)
    return m
def hon():   # a honey pot with a dipper and a piece of comb on a plate
    m=M();L(m,'matte',[(0,0),(.055,0),(.085,.04),(.088,.085),(.060,.125),(.055,.145),(.063,.155),(.055,.157),(.046,.143),(.050,.12),(0,.115)],(-.06,0,0),TC,32);cy(m,'flow' if 0 else 'gloss',.048,.004,(-.06,.136,0),(.78,.40,.03),24);rod(m,'oak',(-.06,.10,0),(.00,.27,.02),.005,WL,8);L(m,'ceramic',[(0,0),(.05,0),(.085,.012),(.083,.014),(.05,.005),(0,.005)],(.115,0,.03),(.90,.88,.82),28);rr_=.0115
    for i in range(5):
        for j in range(4):x=.115+(i-2)*rr_*1.75+(j%2)*rr_*.87;z=.03+(j-1.5)*rr_*1.52;L(m,'gloss',[(0,.005),(rr_,.005),(rr_,.026),(rr_*.8,.026),(rr_*.75,.021),(0,.021)],(x,0,z),(.82,.48,.07),6)
    return m
def boa():   # a small model of a papyrus reed boat with a long pole
    m=M();N=17;RS=(.80,.62,.32)
    for q in range(-4,5):
        P=[]
        for z in np.linspace(-1,1,N):w=.050*(1-abs(z)**2.4)+.004;y=.020+.115*abs(z)**3.2+.016*abs(q/4)**2*(1-abs(z)**4);P.append((w*q/4,y,.30*z))
        T(m,'rattan',P,.0115,7,tuple(np.array(RS)*(.86+.05*(q%4))))
    for z in(-.22,-.14,-.06,.02,.10,.18,.245):w=.050*(1-abs(z/.30)**2.4)+.016;y=.020+.115*abs(z/.30)**3.2;T(m,'rattan',[(w*sin(a),y+.014*cos(a)+.012*abs(sin(a)),z) for a in np.linspace(0,2*pi,13)],.0035,6,LD)
    rod(m,'oak',(.030,.050,-.20),(-.020,.085,.22),.0045,WL,7);b_(m,'oak',.10,.012,.20,0,.006,0,WA,.003);return m
# ---- music and play
def kra():   # a six-string lyre: a skin-covered bowl, two arms, a crossbar with tuning rings, on a stand
    m=M();o=M();L(o,'oak',[(0,-.085),(.055,-.080),(.110,-.050),(.132,-.012),(.135,0),(0,0)],(0,0,0),WA,36);L(o,'leather',[(0,0),(.134,0),(.136,.004),(.130,.008),(0,.006)],(0,0,0),(.78,.66,.46),36);ring(o,'leather',.135,.006,(0,-.006,0),LD,36,0,6)
    for i in range(18):a=2*pi*i/18;rod(o,'leather',(.136*cos(a),-.006,.136*sin(a)),(.085*cos(a+.17),-.068,.085*sin(a+.17)),.0018,LD,5)
    for s in(-1,1):T(o,'oak',[(s*.045,.014,.06),(s*.085,.016,-.10),(s*.135,.018,-.30),(s*.165,.020,-.47)],.0125,10,WL);S(o,'oak',.018,(s*.168,.020,-.490),WA,1,12)
    rod(o,'oak',(-.205,.022,-.445),(.205,.022,-.445),.0125,WL,10);b_(o,'oak',.095,.016,.014,0,.014,.055,WD,.003);b_(o,'oak',.05,.012,.02,0,.010,.118,WD,.003)
    for i in range(6):u=-.0375+.015*i;x=-.105+.042*i;rod(o,'steel',(u*.5,.014,.115),(u,.0235,.055),.0009,(.75,.75,.72),4);rod(o,'steel',(u,.0235,.055),(x,.036,-.445),.0009,(.75,.75,.72),4);ring(o,'leather',.0145,.0055,(0,0,0),[R_,Y_,G_,R_,Y_,G_][i],14,0,6) if 0 else T(o,'cotton',[(x,.022+.0155*cos(a),-.445+.0155*sin(a)) for a in np.linspace(0,2*pi,11)],.0052,6,[R_,Y_,G_,B_,O_,P_][i])
    m.merge(o,(0,.245,.035),0,1,pi/2-.20);b_(m,'oak',.24,.022,.20,0,.011,0,WA,.005);[rod(m,'oak',(s*.085,.02,-.05),(s*.07,.27,-.088),.008,WA,8) for s in(-1,1)];rod(m,'oak',(-.10,.105,.065),(.10,.105,.065),.010,WA,8) if 0 else None
    for s in(-1,1):T(m,'oak',[(s*.07,.02,-.02),(s*.07,.085,.020),(s*.07,.100,.085),(s*.07,.125,.105)],.008,8,WA)
    return m
def mas():   # a one-string fiddle: a diamond box with skin, a long neck, one big peg, a curved bow, on a stand
    m=M();o=M();r=.145;V=[(0,-r),(r,0),(0,r),(-r,0)]
    for k in(0,1):
        pass
    for i in range(4):
        a,b=np.array(V[i]),np.array(V[(i+1)%4]);c=(a+b)/2;l=np.hypot(*(b-a));e=M();b_(e,'oak',l+.008,.010,.075,0,0,0,WA,.002);o.merge(e,(c[0],c[1],0),0,1,0,atan2(b[1]-a[1],b[0]-a[0]))
    for z,c in((.0385,(.80,.68,.48)),(-.0385,(.76,.64,.45))):
        q=[np.array((x*1.02,y*1.02,z)) for x,y in V];V_=np.array(q);o.add('leather',V_,np.array([(0,1,2),(0,2,3)] if z>0 else [(0,2,1),(0,3,2)]),V_[:,:2]*3,np.tile(c,(4,1)))
    for i in range(4):
        a,b=np.array(V[i]),np.array(V[(i+1)%4])
        for t in np.linspace(.1,.9,6):p=a+(b-a)*t;rod(o,'leather',(p[0]*1.03,p[1]*1.03,.038),(p[0]*1.03,p[1]*1.03,-.038),.0018,LD,5)
    rod(o,'oak',(0,-.17,0),(0,.60,0),.0125,WL,12);S(o,'oak',.020,(0,.612,0),WA,1.1,12);rod(o,'oak',(-.085,.545,.0),(.040,.545,.0),.0085,WA,10);b_(o,'oak',.045,.022,.008,-.100,.545,0,WA,.003);b_(o,'oak',.036,.030,.012,0,-.055,.046,WD,.003);rod(o,'matte',(0,-.145,.040),(0,-.055,.062),.0022,(.07,.06,.055),5);rod(o,'matte',(0,-.055,.062),(0,.545,.014),.0022,(.07,.06,.055),5);m.merge(o,(0,.245,.0),0,1,-.14)
    b_(m,'oak',.26,.022,.20,0,.011,0,WA,.005);[T(m,'oak',[(s*.09,.02,-.02),(s*.09,.10,.01),(s*.088,.135,.055)],.008,8,WA) for s in(-1,1)];rod(m,'oak',(0,.02,-.075),(0,.52,-.088),.009,WA,8);b_(m,'oak',.10,.020,.02,0,.52,-.080,WA,.004)
    T(m,'oak',[(.165+.075*sin(pi*t),.030+.47*t,.055-.03*t) for t in np.linspace(0,1,13)],.0060,8,WL);rod(m,'matte',(.165,.035,.055),(.165,.495,.026),.0026,(.09,.075,.07),5);return m
def was():   # four end-blown flutes of different length in a leather case, one lying out
    m=M();BM=(.74,.57,.30);L(m,'leather',[(0,0),(.050,0),(.055,.01),(.055,.30),(.049,.30),(.049,.012),(0,.012)],(0,0,0),LD,28);ring(m,'leather',.055,.005,(0,.298,0),LE,28,0,6);ring(m,'leather',.056,.004,(0,.06,0),LE,28,0,6)
    for i,(x,z,h) in enumerate(((-.022,-.01,.55),(.020,-.016,.50),(.0,.022,.45))):L(m,'bamboo',[(.006,0),(.0105,0),(.0105,h),(.0075,h),(.0075,h-.02),(.006,h-.02)],(x,.014,z),tuple(np.array(BM)*(1-.08*i)),14);[cy(m,'matte',.0032,.002,(x,.014+h-.13-.03*k,z+.0098),(.04,.03,.02),8,rx=pi/2) for k in range(3)]
    return m
def geb():   # a board with two rows of six hollows and a store at each end, with seeds, for two players
    m=M();W,D,H=.58,.20,.060;p=.066;R=.026;xs=[(i-2.5)*p for i in range(6)];zs=(-.042,.042);b_(m,'oak',W,.030,D,0,.015,0,WA,.010);n=20;rg=np.random.RandomState(5)
    hol=[(x,z,R,R) for x in xs for z in zs]+[(s*(W/2-.050),0,.030,.062) for s in(-1,1)]
    nx=116;nz=40;X=np.linspace(-W/2+.006,W/2-.006,nx+1);Z=np.linspace(-D/2+.006,D/2-.006,nz+1)
    def hh(x,z):
        y=H
        for a,b,rx,rz in hol:
            q=((x-a)/rx)**2+((z-b)/rz)**2
            if q<1:y=min(y,H-.024*sqrt(1-q)-.001)
        return y
    V=np.array([(x,hh(x,z),z) for z in Z for x in X]);F=[f for j in range(nz) for i in range(nx) for a in(j*(nx+1)+i,) for f in((a,a+nx+1,a+1),(a+1,a+nx+1,a+nx+2))];m.add('oak',V,np.array(F),V[:,[0,2]]*2.5,np.array([np.array(WL if y>H-.0005 else WA)*1. for y in V[:,1]]))
    for s in(-1,1):f_(m,'oak',W-.012,.034,.010,0,H-.018,s*(D/2-.0115),WL);f_(m,'oak',.010,.034,D-.012,s*(W/2-.0115),H-.018,0,WL);o=M();notch(o,W-.06,0,0,0,WL,None,.022,.004);m.merge(o,(0,.020,s*(D/2+.0002)),0 if s>0 else pi)
    for a,b,rx,rz in hol:
        k=4 if rx==R else (7 if a>0 else 5)
        for i in range(k):t=2*pi*i/k+rg.rand();q=.45*rx;S(m,'gloss',.0065,(a+q*cos(t),H-.0165,b+q*sin(t)*(rz/rx if rx!=R else 1)),[(.34,.05,.03),(.42,.30,.18),(.16,.09,.05)][(i+k)%3],.85,9)
    return m
def loo():   # a weaver's loom: a strong frame, white threads, a cloth with a bright border growing on the front beam, a bench
    m=M();W,D,H=1.10,1.15,1.52;zf=D/2-.05;zb=-D/2+.05
    for s in(-1,1):
        for z in(zf,zb):b_(m,'oak',.070,H if z==zb else .80,.070,s*(W/2-.035),(H if z==zb else .80)/2,z,WA,.008)
        b_(m,'oak',.060,.070,D-.10,s*(W/2-.035),.74,0,WA,.006);b_(m,'oak',.050,.060,D-.10,s*(W/2-.035),.14,0,WA,.006);b_(m,'oak',.070,H,.070,s*(W/2-.035),H/2,.0,WA,.008);b_(m,'oak',.055,.060,D/2-.05,s*(W/2-.035),H-.05,zb/2,WA,.006)
    for y,z in((.14,zb),(H-.05,zb),(H-.05,0),(.14,0)):b_(m,'oak',W-.10,.060,.050,0,y,z,WA,.006)
    for y,z,r in((.80,zf,.042),(.80,zb,.046),(.36,zf-.10,.050)):rod(m,'oak',(-W/2+.01,y,z),(W/2-.01,y,z),r,WL,18)
    w=.74;yt=.842
    for i in range(62):x=-w/2+w*(i+.5)/62;c=CO if 5<i<56 else (G_,Y_,R_)[i%3];u=(-1)**i;rod(m,'cotton',(x,yt,.20),(x,yt+.030*u,-.02),.0016,c,4);rod(m,'cotton',(x,yt+.030*u,-.02),(x,yt+.004,zb),.0016,c,4)
    f_(m,'cotton',w,.004,zf-.20,0,yt,(zf+.20)/2,CO);o=M();band(o,zf-.21,.10,0,0,0,(G_,Y_,CO,R_),None,.0016);e=M();e.merge(o,(0,0,0),0,1,-pi/2);[m.merge(e,(s*(w/2-.055),yt+.0025,(zf+.20)/2),pi/2) for s in(-1,1)];f_(m,'cotton',w,.40,.004,0,.60,zf-.005,CO);cy(m,'cotton',.062,w,(-0,.36-w/2,zf-.10),CO,28,rz=pi/2)
    for z,y in((-.02,.0),(-.09,.02)):
        for yy in(yt+.16+y,yt-.16+y):b_(m,'oak',w+.10,.020,.014,0,yy,z,WL,.003)
        for i in range(40):rod(m,'cotton',(-w/2+w*(i+.5)/40,yt-.155+y,z),(-w/2+w*(i+.5)/40,yt+.155+y,z),.0011,(.80,.76,.66),4)
        for s in(-1,1):rod(m,'cotton',(s*.30,yt+.17+y,z),(s*.30,H-.06,z),.003,(.60,.50,.36),5);rod(m,'cotton',(s*.20,yt-.17+y,z),(s*.17,.10,z+.05),.003,(.60,.50,.36),5)
    for s in(-1,1):b_(m,'oak',.030,.72,.022,s*(w/2+.08),yt+.28,.145,WA,.003);b_(m,'oak',.14,.020,.44,s*.17,.085,.10,WL,.004)
    b_(m,'oak',w+.20,.055,.035,0,yt-.035,.145,WA,.005);b_(m,'oak',w+.20,.055,.035,0,yt+.085,.145,WA,.005);b_(m,'oak',w+.28,.05,.05,0,yt+.64,.145,WA,.005);[f_(m,'bamboo',.0022,.085,.010,-w/2+w*(i+.5)/50,yt+.025,.145,(.72,.56,.32)) for i in range(50)];o=M();S(o,'oak',.030,(0,0,0),WL,.5,14,3.2);b_(o,'cotton',.075,.016,.024,0,.010,0,R_,.005);m.merge(o,(.16,yt+.020,.28),.5)
    return m
def wea():   # a framed piece of hand-woven cotton border. origin: wall, middle
    m=M();W,H=.62,.86;b_(m,'oak',W-.04,H-.04,.010,0,0,.006,WD,0)
    for s in(-1,1):b_(m,'oak',.045,H,.026,s*(W/2-.0225),0,.013,WA,.005);b_(m,'oak',W-.088,.045,.026,0,s*(H/2-.0225),.013,WA,.005)
    f_(m,'cotton',W-.09,H-.09,.003,0,0,.0125,CO);y=-.300
    for h,p in((.16,(G_,Y_,CO,R_)),(.09,(B_,O_,CO,Y_)),(.20,(R_,Y_,CO,G_)),(.09,(B_,O_,CO,Y_)),(.14,(G_,Y_,CO,R_))):band(m,W-.12,h-.012,0,y+h/2-.045,.0145,p,None,.0016);y+=h
    return m
# ---- lamps
def chd():   # a ring of black iron on chains with eight candle-shaped lamps
    m=M();y=-.74;cy(m,'black',.060,.022,(0,-.022,0),IB,24);rod(m,'black',(0,-.02,0),(0,-.22,0),.006,IB,8);S(m,'black',.024,(0,-.23,0),IB,1,14);R=.40;n=8
    for r_,t in((R,.011),):ring(m,'black',r_,t,(0,y,0),IB,56,0,8);ring(m,'black',r_,.007,(0,y+.055,0),IB,56,0,6)
    for i in range(32):a=2*pi*i/32;rod(m,'black',(R*cos(a),y,R*sin(a)),(R*cos(a+.098),y+.055,R*sin(a+.098)),.0035,IB,5);rod(m,'black',(R*cos(a+.196),y,R*sin(a+.196)),(R*cos(a+.098),y+.055,R*sin(a+.098)),.0035,IB,5)
    for k in range(4):a=pi/4+k*pi/2;P=np.array((R*cos(a),y+.055,R*sin(a)));Q=np.array((0,-.235,0));rod(m,'black',tuple(P),tuple(Q),.0045,IB,6);[S(m,'black',.010,tuple(P+(Q-P)*t),IB,1,8) for t in(.25,.5,.75)]
    for i in range(n):a=2*pi*i/n;x,z=(R+.045)*cos(a),(R+.045)*sin(a);T(m,'black',[(R*cos(a),y+.01,R*sin(a)),((R+.025)*cos(a),y-.012,(R+.025)*sin(a)),(x,y+.012,z)],.006,8,IB);L(m,'black',[(0,0),(.012,0),(.036,.012),(.034,.015),(.012,.006),(0,.006)],(x,y+.012,z),IB,18);cy(m,'ceramic',.0115,.075,(x,y+.018,z),(.92,.88,.78),14);L(m,'glow',[(0,0),(.009,0),(.0165,.018),(.012,.038),(.003,.058),(0,.060)],(x,y+.093,z),LG,14)
    return m
LG=(1,.88,.68)
def cei():   # a shallow woven bowl turned over against the ceiling, light coming through its foot
    m=M();cy(m,'black',.07,.012,(0,-.012,0),IB,24);coil(m,[(.085,-.125),(.150,-.085),(.195,-.030),(.200,-.008)],(0,0,0),lambda t,s:(ST if int(s*7)%3 else LD),52);L(m,'glow',[(0,-.126),(.084,-.120),(.084,-.114),(0,-.112)],(0,0,0),LG,28);return m
def sco():   # a wall lamp of black iron: a small cage round a glass cylinder. origin: wall, middle
    m=M();b_(m,'black',.060,.26,.010,0,0,.005,IB,.004);T(m,'black',[(0,-.06,.01),(0,-.085,.05),(0,-.075,.095),(0,-.055,.10)],.007,8,IB);z=.10;L(m,'black',[(0,-.055),(.045,-.055),(.050,-.045),(.045,-.040),(0,-.040)],(0,0,z),IB,26);L(m,'black',[(0,.125),(.048,.125),(.052,.135),(.020,.165),(.008,.18),(0,.185)],(0,0,z),IB,26);cy(m,'glow',.016,.11,(0,-.02,z),LG,16);L(m,'clear',[(.036,-.040),(.038,-.040),(.038,.125),(.036,.125)],(0,0,z),(.95,.96,.93),26)
    for i in range(8):a=2*pi*i/8;rod(m,'black',(.043*cos(a),-.045,z+.043*sin(a)),(.045*cos(a),.128,z+.045*sin(a)),.0028,IB,5)
    for s in(-1,1):S(m,'black',.008,(0,s*.10,.012),IB,.6,8)
    return m
def shade(m,x,y,z,r0,r1,h):   # a drum of cotton with a narrow woven border
    L(m,'shade',[(r0-.004,0),(r0,0),(r1,h),(r1-.004,h)],(x,y,z),(.96,.90,.76),40);ring(m,'cotton',r0,.004,(x,y+.004,z),R_,40,0,5);ring(m,'cotton',r0-.001,.003,(x,y+.014,z),Y_,40,0,5);ring(m,'cotton',r1,.004,(x,y+h-.004,z),G_,40,0,5)
def flo():   # a floor lamp on a carved post with three feet
    m=M();turn(m,0,0,.06,1.30,.026,WA);[ring(m,'oak',.030,.006,(0,y,0),WL,24,0,6) for y in(.40,.44,.90,.94)]
    for k in range(3):a=pi/2+2*pi*k/3;T(m,'oak',[(.01*cos(a),.16,.01*sin(a)),(.11*cos(a),.12,.11*sin(a)),(.19*cos(a),.030,.19*sin(a)),(.215*cos(a),.018,.215*sin(a))],.017,10,WA)
    cy(m,'brass',.008,.16,(0,1.28,0),BZ,10);S(m,'glow',.038,(0,1.47,0),LG,1.1,14);shade(m,0,1.34,0,.22,.155,.27);return m
def lmp():   # a table lamp on a black clay jug
    m=M();L(m,'matte',[(0,0),(.055,0),(.088,.040),(.095,.085),(.070,.135),(.032,.165),(.026,.205),(.030,.215),(0,.215)],(0,0,0),CL,32);ring(m,'matte',.074,.0035,(0,.130,0),(.11,.09,.08),30,0,5);cy(m,'brass',.006,.07,(0,.21,0),BZ,10);S(m,'glow',.028,(0,.295,0),LG,1.1,12);shade(m,0,.235,0,.145,.095,.18);return m
def lan():   # an outdoor wall lantern under a small dome. origin: wall, middle
    m=M();b_(m,'black',.085,.34,.012,0,0,.006,IB,.005);T(m,'black',[(0,.12,.01),(0,.165,.06),(0,.165,.125),(0,.135,.14)],.010,9,IB);z=.14;L(m,'black',[(0,.145),(.012,.140),(.030,.128),(.075,.100),(.095,.060),(.098,.040),(.088,.040),(0,.045)],(0,0,z),IB,32);L(m,'black',[(0,-.145),(.020,-.140),(.060,-.118),(.072,-.100),(.066,-.092),(0,-.092)],(0,0,z),IB,30);cy(m,'glow',.026,.10,(0,-.075,z),LG,18);L(m,'clear',[(.060,-.092),(.062,-.092),(.080,.042),(.078,.042)],(0,0,z),(.95,.95,.92),30)
    for i in range(6):a=2*pi*i/6+.52;rod(m,'black',(.066*cos(a),-.096,z+.066*sin(a)),(.085*cos(a),.045,z+.085*sin(a)),.0035,IB,5)
    return m
def gol():   # a small soccer goal: round posts, a net on a low frame behind
    m=M();W,H,D=2.40,1.60,.95;PW=(.93,.93,.92);NT=(.80,.80,.78)
    for s in(-1,1):rod(m,'gloss',(s*W/2,0,D/2),(s*W/2,H,D/2),.040,PW,14);rod(m,'gloss',(s*W/2,.030,D/2),(s*W/2,.030,-D/2),.026,PW,10);T(m,'gloss',[(s*W/2,H,D/2),(s*W/2,H-.01,D/2-.30),(s*W/2,.03,-D/2)],.022,9,PW);S(m,'gloss',.041,(s*W/2,H,D/2),PW,1,14)
    rod(m,'gloss',(-W/2,H,D/2),(W/2,H,D/2),.040,PW,14);rod(m,'gloss',(-W/2,.030,-D/2),(W/2,.030,-D/2),.026,PW,10);q=D/2-.30
    for i in range(1,20):x=-W/2+W*i/20;rod(m,'cord',(x,H-.01,D/2-.03),(x,H-.03,q),.0028,NT,4);rod(m,'cord',(x,H-.03,q),(x,.04,-D/2),.0028,NT,4)
    for j in range(1,13):t=j/13;rod(m,'cord',(-W/2,H-.03-(H-.07)*t,q-(q+D/2)*t),(W/2,H-.03-(H-.07)*t,q-(q+D/2)*t),.0028,NT,4)
    for j in range(2):rod(m,'cord',(-W/2,H-.02,D/2-.12-.10*j),(W/2,H-.02,D/2-.12-.10*j),.0028,NT,4)
    for s in(-1,1):
        for j in range(1,13):y=.03+(H-.06)*j/13;z=-D/2+(q+D/2)*j/13;rod(m,'cord',(s*W/2,y,z),(s*W/2,y,D/2),.0028,NT,4)
        for i in range(1,8):z=-D/2+D*i/8;yt=min(H-.02,.03+(H-.06)*(z+D/2)/(q+D/2));rod(m,'cord',(s*W/2,.03,z),(s*W/2,yt,z),.0028,NT,4)
    return m
# ---- rows
_h='ethiopian highland gondar africa carved wood';_w=['#ffffff','#d8b48c','#8f6a4a','#3c2f28'];_1=['#ffffff'];_p=['#ffffff','#d9c7a8','#b98a68','#8fa08c'];_i=['#ffffff'];S_='Ethiopian highland castle'
add12(S_,'Seating',[('et_cha','Carved chair with a woven leather seat','dining desk side '+_h,cha,_w),('et_arm','Carved armchair with a woven leather seat','reading desk '+_h,lambda:cha(1,.60),_w),('et_set','Carved bench with woven leather and cushions','couch sofa settee hall '+_h,sett,_w),('et_stl','Round three-legged stool','seat low dished '+_h,stl,_w)])
add12(S_,'Tables',[('et_mes','Woven basket table with a pointed lid','mesob injera coiled dining '+_h,mes,_1),('et_rtb','Low round table with three legs','coffee side '+_h,rtb,_w),('et_tab','Long table with carved rails','dining hall '+_h,tab,_w),('et_dsk','Writing table with a carved rack','desk drawers study '+_h,dsk,_w),('et_nst','Bedside chest with a carved door','nightstand cupboard '+_h,nst,_w)])
add12(S_,'Beds',[('et_bed','Wide carved bed laced with leather','double alga cushions cotton '+_h,bed,_w),('et_sgl','Narrow carved bed laced with leather','single alga child guest '+_h,lambda:bed(.96),_w)])
add12(S_,'Storage',[('et_chs','Iron-bound chest with carved rounds','trunk blanket box '+_h,chs,_w),('et_war','Carved wardrobe with woven leather doors','closet armoire clothes '+_h,war,_w),('et_scr','Carved folding screen','room divider '+_h,scr,_w),('et_bas','Coiled basket with a domed lid','sewing bread box color '+_h,bas,_1)])
add12(S_,'Kitchen',[('et_kit','Plastered kitchen bench with a stone top','counter cabinet base doors '+_h,lambda:kitu(0),_p),('et_snk','Stone sink in a plastered bench','kitchen sink cabinet black taps '+_h,lambda:kitu(1),_p),('et_mit','Clay griddle with a woven lid','injera mitad stove pancake electric '+_h,mit,_1)])
add12(S_,'Dishes',[('et_cof','Coffee pot and small cups on a footed tray','jebena buna coffee set '+_h,cof,_1),('et_jar','Clay water jar on a woven ring','pot jug terracotta '+_h,jar,_1)])
add12(S_,'Heating and cooling',[('et_brz','Small clay charcoal stove','brazier coals coffee roasting '+_h,brz,_1)])
add12(S_,'Food',[('et_inj','Injera with stews and greens','flatbread pancake lentils dinner sharing '+_h,inj,_1),('et_hon','Honey pot with a piece of comb','bees sweet jar '+_h,hon,_1)])
add12(S_,'Little things',[('et_shm','Folded cotton shawls with woven borders','shamma textile white cloth '+_h,shm,_1),('et_boa','Model of a papyrus reed boat','tankwa lake tana toy '+_h,boa,_1)])
add12(S_,'Wall art',[('et_bsk','Three coiled basket trays','woven color round '+_h,bsk,_1),('et_wea','Framed hand-woven border','textile cotton pattern '+_h,wea,_w)],'w')
add12(S_,'Music',[('et_kra','Krar, a six-string lyre','harp string pluck '+_h,kra,_w),('et_mas','Masenqo, a one-string fiddle','bow horsehair violin '+_h,mas,_w),('et_was','Washint flutes in a leather case','bamboo wind herder '+_h,was,_1)])
add12(S_,'Play',[('et_geb','Gebeta board with seeds','mancala game two players pits '+_h,geb,_w)])
add12(S_,'Workshop',[('et_loo',"Weaver's loom with a bordered cloth",'weaving threads cotton textile craft '+_h,loo,_w)])
add12(S_,'Lamps',[('et_chd','Iron ring chandelier with eight lights','great hall dining black '+_h,chd,_1),('et_cei','Woven ceiling lamp','flush basket hall '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('et_sco','Iron wall lamp with a glass cylinder','sconce black '+_h,sco,_1),('et_lan','Domed outdoor lantern','wall porch roof iron black '+_h,lan,_1)],'w')
add12(S_,'Lamps',[('et_flo','Floor lamp on a carved post','standing reading cotton shade '+_h,flo,_w),('et_lmp','Table lamp on a black clay jug','bedside desk cotton shade '+_h,lmp,_1)])
add12(S_,'Outdoor sports',[('et_gol','Soccer goal with a net','football ball kick yard game '+_h,gol,['#ffffff'])])
LAMP.update(et_chd=(-.62,1.9),et_cei=(-.12,1.2),et_sco=(.5,.75),et_lan=(.5,1.0),et_flo=(.8,1.0),et_lmp=(.6,.7))
KIT2+=KIT12[K150:]
import opener
for _i,_f in dict(et_nst=nst,et_chs=chs,et_war=war,et_dsk=dsk,et_kit=lambda o:kitu(0,o),et_snk=lambda o:kitu(1,o)).items():opener.OWN[_i]=lambda _f=_f:_f(1)
