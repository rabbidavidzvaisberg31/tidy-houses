"""Furniture true to a house's architecture: Craftsman, Victorian, Mediterranean, modern beach. Same conventions as kit2.py; run through its namespace."""
KIT12=[];STYLE12={}
GMAP={'Sofas & chairs':'Seating','Art and sculpture':'Art','Sports':'Outdoor sports'}   # only names that the item list knows
def add12(st,g,rows,kind='f'):
    g=GMAP.get(g,g)
    for r in rows:i,n,w,f=r[:4];STYLE12[i]=st;KIT12.append((i,n,w+' '+st.lower(),kind,g,f,r[4] if len(r)>4 else None))
FUM=(.60,.40,.24);ROSE=(.42,.20,.13);SPAN=(.40,.25,.16);TEAK=(1.02,.80,.58);COP=(.62,.33,.16);IRN=(.055,.05,.05)
SAD=['#6e3b22','#2f2a27','#7d2f2a','#33473a','#8a6a45'];VLV=['#7a2436','#2f5d56','#2f3f6b','#a77a35','#5d3a63','#c79a96','#3b3a3a'];WHL=['#efe9dc','#d9c9ae','#8f9a8b','#6d7f92','#b9674a','#3c4757'];OILC=['#ffffff','#d8c7ae','#8a6f55']
def pst(m,x,z,h,w=.05,C=FUM,mat='oak',y=0,r=.004):BW(m,mat,w,h,w,(x,y+h/2,z),C,r=r)
def rail12(m,mat,a,b,w,t,C):beam(m,mat,a,b,w,t,C)
def pin(m,x,y,z,s=1,mat='brass',C=(.55,.38,.25)):B(m,mat,.05,.028,.006,(x,y,z),C,r=.002);T(m,mat,[(x-.02*s,y,z+.006),(x-.014*s,y-.022,z+.016),(x+.014*s,y-.022,z+.016),(x+.02*s,y,z+.006)],.0035,6,C)   # a bail pull
def strap(m,x,y,z,l,s,C=(.55,.38,.25),mat='brass'):
    B(m,mat,l,.028,.005,(x+s*l/2,y,z),C,r=.002);S(m,mat,.021,(x+s*l,y,z),C,sx=1.2,n=10);[S(m,mat,.006,(x+s*l*q,y,z+.004),C,n=8) for q in(.15,.5,.85)]
def turn(m,mat,x,z,y0,y1,r,C,prof=None,n=16):   # a turned leg or post
    p=np.array(prof or [(.45,0),(.55,.03),(.8,.08),(.5,.12),(.42,.2),(.75,.42),(.95,.6),(.6,.72),(.5,.76),(1,.8),(1,.86),(.6,.9),(.95,.93),(.95,1)],float)
    pr=[(0,y0)]+[(a*r,y0+(y1-y0)*b) for a,b in p]+[(0,y1)];return L(m,mat,pr,(x,0,z),C,n)
def cabr(m,mat,x,z,h,C,s=1,q=1,r=.028):   # a cabriole leg that curves out at the knee
    p=[(x+s*.012,h,z+q*.012),(x+s*.035,h*.80,z+q*.03),(x+s*.012,h*.45,z+q*.01),(x-s*.004,h*.16,z-q*.002),(x+s*.022,.018,z+q*.02)];c=curve(p,6);n=len(c)
    for i in range(n-1):t=i/(n-1);T(m,mat,[tuple(c[i]),tuple((c[i]+c[i+1])/2),tuple(c[i+1])],r*(1.25-.75*min(1,t*1.25)+(.35*max(0,t-.85)/.15)),9,C)
    S(m,mat,.026,(x+s*.026,.016,z+q*.026),C,sy=.65,n=12)
def scroll(m,mat,c,R,r,C,s=1,turns=1.6,a0=0,ax='xy',n=30,g=.18):   # iron or carved spiral
    a=np.linspace(0,turns*2*pi,n);q=R*(g+(1-g)*(1-a/a.max()));u,v=q*np.cos(a0+s*a),q*np.sin(a0+s*a);p=[(c[0]+i,c[1]+j,c[2]) if ax=='xy' else (c[0]+i,c[1],c[2]+j) if ax=='xz' else (c[0],c[1]+j,c[2]+i) for i,j in zip(u,v)];return T(m,mat,p,r,7,C)
def tuft(m,w,h,d,c,cols,rows,rx=0,mat='velvet',puff=.012,but=True):   # button-back upholstery: a soft panel with diamond buttons
    o=M();nx,ny=max(24,int(w/.022)),max(12,int(h/.022));u,v,F=grid(nx,ny);X,Y=(u-.5)*w,(v-.5)*h;a=u*cols;b=v*rows;D=np.minimum(np.hypot(a-np.round(a*1),(b-np.round(b)))+0,np.hypot((a+.5)-np.round(a+.5),(b+.5)-np.round(b+.5)));D=np.clip(D/.5,0,1);ed=np.clip(np.minimum(np.minimum(u,1-u)*w,np.minimum(v,1-v)*h)/.05,0,1)
    Z=d/2+np.sqrt(ed)*.035*(.35+.65*np.sin(D*pi/2))-.035;P=np.stack([X,Y,Z],1);N=smooth(P,F)
    if N[:,2].mean()<0:F=F[:,::-1];N=-N
    o.add(mat,P,F,np.stack([X,Y],1),(1,1,1),N);BW(o,mat,w,h,d*.8,(0,0,-d*.12),r=min(.03,d*.35),seg=.2)
    if but:
        for j in range(rows*2+1):
            for i in range(cols+1):
                x=(i+(.5 if j%2 else 0))/cols;y=j/(rows*2)
                if .03<x<.97 and .06<y<.94:S(o,mat,.011,((x-.5)*w,(y-.5)*h,d/2-.018),(.85,.85,.85),n=9)
    return m.merge(o,c,rx=rx)
def nails(m,p,C=(.70,.52,.28),r=.006):[S(m,'brass',r,tuple(q),C,n=7) for q in p]
def crest(m,mat,w,h,y,z,C,t=.03,n=9):   # a carved top: a run of leaves rising to the middle
    for i in range(n):
        q=(i/(n-1)-.5)*2;H=h*(1-.75*abs(q)**1.3);S(m,mat,.5*w/n*1.25,(q*w/2*.92,y+H*.35,z),C,sy=max(.5,H/(w/n)*1.1),n=12)
    [scroll(m,mat,(s*w*.30,y+h*.42,z+t*.5),h*.30,.008,C,s=s) for s in(-1,1)]
    S(m,mat,h*.30,(0,y+h*.95,z),C,n=12);[S(m,mat,h*.17,(s*h*.36,y+h*.82,z),C,n=10) for s in(-1,1)]
# ---------- Craftsman: quarter-sawn oak, square spindles, leather, copper and art glass
def spind(m,x0,x1,y0,y1,z,n,C=FUM,w=.018,ax='x',mat='oak'):
    for i in range(n):q=x0+(x1-x0)*(i+.5)/n;B(m,mat,w,y1-y0,.012,(q,(y0+y1)/2,z),C,r=.002) if ax=='x' else B(m,mat,.012,y1-y0,w,(z,(y0+y1)/2,q),C,r=.002)
def morris(rock=False):
    m=M();w,D=.80,.86;y=.05 if rock else 0
    for s in(-1,1):
        x=s*(w/2-.03);[pst(m,x,z,.60-y,.055,y=y) for z in(D/2-.05,-D/2+.10)];BW(m,'oak',.13,.03,D+.04,(x+s*.012,.615,0),FUM,r=.005);BW(m,'oak',.028,.075,D-.2,(x,.14+y,0),FUM,r=.003);BW(m,'oak',.028,.06,D-.2,(x,.55,0),FUM,r=.003);spind(m,-D/2+.16,D/2-.09,.17+y,.53,x,8,ax='z',w=.032)
        [S(m,'oak',.012,(x,.632,z),FUM,sy=.5,n=8) for z in(D/2-.05,-D/2+.10)]
        if rock:c=[(x,.05+.10*(q/.55)**2,q) for q in np.linspace(-.55,.55,13)];[beam(m,'oak',c[i],c[i+1],.05,.045,FUM) for i in range(12)]
    [BW(m,'oak',w-.08,.09,.028,(0,.29+y*.4,z),FUM,r=.003) for z in(D/2-.05,-D/2+.12)];b=M();[pst(b,s*.27,0,.68,.04) for s in(-1,1)];[BW(b,'oak',.5,.055,.02,(0,.10+.135*i,0),FUM,r=.003) for i in range(5)];m.merge(b,(0,.33,-D/2+.16),rx=-.32)
    cush(m,.62,.15,.66,(0,.41,.06),'leather');cush(m,.60,.62,.15,(0,.74,-.24),'leather',rx=-.32);return m
def settle(w=1.95):
    m=M();D=.80
    for s in(-1,1):
        x=s*(w/2-.035);[pst(m,x,z,.78,.065) for z in(D/2-.05,-D/2+.05)];[BW(m,'oak',.035,h,D-.12,(x,y,0),FUM,r=.004) for y,h in((.74,.09),(.20,.11))];spind(m,-D/2+.09,D/2-.09,.25,.70,x,7,ax='z',w=.05)
    [BW(m,'oak',w-.1,h,.035,(0,y,-D/2+.05),FUM,r=.004) for y,h in((.74,.09),(.20,.11))];BW(m,'oak',w-.1,.12,.035,(0,.22,D/2-.05),FUM,r=.004);spind(m,-w/2+.08,w/2-.08,.25,.70,-D/2+.05,int(w/.115),w=.05);BW(m,'oak',w-.12,.02,D-.12,(0,.28,0),FUM)
    n=round(w/.62);k=(w-.15)/n
    for i in range(n):x=(i-(n-1)/2)*k;cush(m,k-.012,.16,.66,(x,.37,.02),'leather');cush(m,k-.02,.42,.14,(x,.64,-.24),'leather',rx=-.2)
    return m
def misch(arm=False):
    m=M();w=.46 if not arm else .56;[pst(m,s*(w/2-.022),.19,.45 if not arm else .66,.042) for s in(-1,1)];[(beam(m,'oak',(s*(w/2-.022),0,-.21),(s*(w/2-.022),.46,-.20),.042,.042,FUM),beam(m,'oak',(s*(w/2-.022),.45,-.20),(s*(w/2-.022),1.02,-.26),.042,.036,FUM)) for s in(-1,1)]
    [BW(m,'oak',w-.05,.055,.022,(0,.42,z),FUM,r=.003) for z in(.19,-.20)];[BW(m,'oak',.022,.055,.36,(s*(w/2-.022),.42,0),FUM,r=.003) for s in(-1,1)];[BW(m,'oak',.018,.04,.36,(s*(w/2-.022),.16,0),FUM,r=.003) for s in(-1,1)];BW(m,'oak',w-.05,.04,.018,(0,.20,.19),FUM)
    b=M();[BW(b,'oak',w-.05,h,.02,(0,y,0),FUM,r=.003) for y,h in((.06,.04),(.49,.07))];spind(b,-w/2+.05,w/2-.05,.08,.46,0,5,w=.03);m.merge(b,(0,.50,-.206),rx=-.105)
    if arm:[BW(m,'oak',.07,.024,.46,(s*(w/2-.015),.665,-.02),FUM,r=.004) for s in(-1,1)]
    cush(m,w-.04,.06,.40,(0,.465,0),'leather');return m
def libtab():
    m=M();w,D=1.35,.80;BW(m,'oak',w,.035,D,(0,.745,0),FUM,r=.005,uvrot=True);[pst(m,s*(w/2-.09),q*(D/2-.08),.73,.07) for s in(-1,1) for q in(-1,1)]
    for s in(-1,1):[BW(m,'oak',.03,h,D-.2,(s*(w/2-.09),y,0),FUM,r=.003) for y,h in((.67,.08),(.15,.08))];spind(m,-D/2+.13,D/2-.13,.19,.63,s*(w/2-.09),6,ax='z',w=.03)
    BW(m,'oak',w-.2,.025,.30,(0,.165,0),FUM,r=.003,uvrot=True);[BW(m,'oak',w-.2,.12,.025,(0,.665,q*(D/2-.08)),FUM,r=.003) for q in(-1,1)]
    for s in(-1,1):BW(m,'oak',.42,.095,.02,(s*.27,.665,D/2-.06),FUM,r=.003);pin(m,s*.27,.675,D/2-.048,C=COP)
    return m
def misdt():
    m=M();cy(m,'oak',.68,.035,(0,.715,0),FUM,n=64);cy(m,'oak',.60,.075,(0,.64,0),FUM,n=56);BW(m,'oak',.17,.60,.17,(0,.36,0),FUM,r=.006)
    for k in range(4):o=M();beam(o,'oak',(.05,.10,0),(.44,.075,0),.075,.07,FUM);BW(o,'oak',.09,.06,.09,(.44,.03,0),FUM,r=.006);beam(o,'oak',(.08,.14,0),(.10,.62,0),.04,.05,FUM);tube(o,'oak',curve([(.10,.30,0),(.15,.22,0),(.27,.14,0),(.38,.11,0)],5),.022,8,FUM);m.merge(o,ry=k*pi/2+pi/4)
    return m
def missb():   # sideboard with plate rail and strap hinges
    m=M();w,D,h=1.55,.54,.96;[pst(m,s*(w/2-.03),q*(D/2-.03),h,.06) for s in(-1,1) for q in(-1,1)];BW(m,'oak',w+.05,.03,D+.03,(0,h,0),FUM,r=.005,uvrot=True);X(m,'oak',w-.06,h-.17,D-.04,(0,.14+(h-.17)/2,-.01),FUM)
    BW(m,'oak',w-.02,.03,.03,(0,h+.24,-D/2+.02),FUM);[pst(m,s*(w/2-.03),-D/2+.02,.25,.035,y=h) for s in(-1,1)];BW(m,'oak',w-.08,.20,.016,(0,h+.11,-D/2+.015),FUM,uvrot=True);BW(m,'oak',w-.04,.018,.10,(0,h+.25,-D/2+.055),FUM)
    f=D/2-.012
    for s in(-1,1):BW(m,'oak',.40,.62,.022,(s*.52,.47,f),FUM,r=.003);BW(m,'oak',.28,.50,.008,(s*.52,.47,f+.010),tuple(np.array(FUM)*.93));[strap(m,s*.71,y,f+.018,.24,-s,COP) for y in(.27,.67)];ring(m,'brass',.018,.004,(s*.36,.47,f+.03),COP,n=16,rx=pi/2);pin(m,s*.50,.86,f+.022,1.3,C=COP);BW(m,'oak',.44,.12,.022,(s*.52,.865,f),FUM,r=.003)
    for i,(y,q) in enumerate(((.27,.22),(.50,.20),(.70,.17),(.865,.12))):BW(m,'oak',.52,q,.022,(0,y,f),FUM,r=.003);[pin(m,s*.14,y+.01,f+.014,1.2,C=COP) for s in(-1,1)]
    return m
def misbk():   # bookcase with small panes over the doors
    m=M();w,h,D=1.2,1.42,.34;t=.028
    for s in(-1,1):BW(m,'oak',t,h,D,(s*(w/2-t/2),h/2,0),FUM,r=.003);[BW(m,'oak',.022,.05,.10,(s*(w/2+.011),y,q*.08),FUM,r=.003) for y in(.20,h-.14) for q in(-1,1)]
    BW(m,'oak',w,h-.1,.012,(0,h/2,-D/2+.008),tuple(np.array(FUM)*.8));[BW(m,'oak',w-.05,.022,D-.03,(0,y,0),FUM,r=.002,uvrot=True) for y in(.10,.42,.74,1.05,h-.05)];BW(m,'oak',w,.10,.018,(0,h+.02,-D/2+.02),FUM);BW(m,'oak',w-.05,.09,.02,(0,.045,D/2-.03),FUM)
    for s in(-1,1):
        x=s*(w/4-.012);k=w/2-.03;z=D/2-.008;[BW(m,'oak',.05,h-.16,.02,(x+q*(k/2-.025),.75-.02,z),FUM,r=.002) for q in(-1,1)];[BW(m,'oak',k,.055,.02,(x,y,z),FUM,r=.002) for y in(.135,h-.08)];[B(m,'oak',.014,h-.26,.014,(x+q*k/6,.73,z),FUM) for q in(-1,1)];[B(m,'oak',k-.08,.014,.014,(x,y,z),FUM) for y in(.42,.74,1.05,1.20)];B(m,'clear',k-.09,h-.24,.003,(x,.73,z-.004));pin(m,s*.045,.78,z+.013,.7,C=COP)
    [m.merge(K.booksrow(9,sd),(x,y,-.02),k=.95) for x,y,sd in((-.27,.435,3),(.28,.435,5),(-.27,.755,7),(.26,1.065,9))];return m
def misbed(w=1.62,l=2.05):
    m=M()
    for z,h in((-l/2-.02,1.18),(l/2+.02,.80)):
        [pst(m,s*(w/2+.035),z,h,.075) for s in(-1,1)];[S(m,'oak',.02,(s*(w/2+.035),h+.002,z),FUM,sy=.5,n=8) for s in(-1,1)];BW(m,'oak',w+.16,.03,.11,(0,h-.03,z),FUM,r=.004,uvrot=True);BW(m,'oak',w,.12,.03,(0,.30,z),FUM,r=.003);BW(m,'oak',w,.07,.03,(0,h-.12,z),FUM,r=.003);spind(m,-w/2+.03,w/2-.03,.35,h-.14,z,15,w=.045)
    [BW(m,'oak',.03,.16,l,(s*(w/2+.02),.32,0),FUM,r=.003) for s in(-1,1)];b=K.bed(w-.02,l-.05);q=M()
    for mat,v in b.p.items():
        for P in v:
            if mat not in('oak','walnut') and P[0][:,1].min()>.2 and not(P[0][:,1].max()>.6 and np.ptp(P[0][:,2])<.22 and np.ptp(P[0][:,1])>.3):q.p.setdefault(mat,[]).append(P)
    return m.merge(q,(0,.02,0))
def misnt(o=0):
    m=M();[pst(m,s*.21,q*.17,.62,.04) for s in(-1,1) for q in(-1,1)];BW(m,'oak',.52,.025,.44,(0,.63,0),FUM,r=.004);[BW(m,'oak',.02,.16,.32,(s*.21,.53,0),FUM) for s in(-1,1)];BW(m,'oak',.40,.16,.02,(0,.53,-.17),FUM);BW(m,'oak',.38,.14,.022,(0,.53,.17),FUM,r=.003);pin(m,0,.54,.185,1.2,C=COP);BW(m,'oak',.44,.022,.36,(0,.17,0),FUM,r=.003);[spind(m,-.14,.14,.19,.45,s*.21,4,ax='z',w=.022) for s in(-1,1)];return m
def misdr():
    m=M();w,h,D=1.0,1.22,.50;[BW(m,'oak',.05,h,.06,(s*(w/2-.025),h/2,q*(D/2-.03)),FUM,r=.004) for s in(-1,1) for q in(-1,1)];X(m,'oak',w-.05,h-.14,D-.03,(0,.12+(h-.14)/2,-.005),FUM);BW(m,'oak',w+.06,.03,D+.04,(0,h+.01,0),FUM,r=.005,uvrot=True);f=D/2-.008;BW(m,'oak',w-.02,.10,.02,(0,h+.07,-D/2+.02),FUM)
    for y,q in((.27,.24),(.52,.22),(.75,.20)):BW(m,'oak',w-.13,q-.012,.022,(0,y,f),FUM,r=.003);[pin(m,s*.27,y+.01,f+.013,1.5,C=COP) for s in(-1,1)]
    for y in(.94,1.10):[(BW(m,'oak',(w-.15)/2,.145,.022,(s*(w/4-.03),y,f),FUM,r=.003),pin(m,s*(w/4-.03),y+.01,f+.013,1.3,C=COP)) for s in(-1,1)]
    return m
ART=[(.95,.62,.22),(.52,.60,.26),(.86,.40,.16),(.93,.80,.50)]
def artgl(m,w,h,c,ry=0,seed=1,mat='shade',fr=COP):   # one pane of leaded glass in a square design
    o=M();B(o,mat,w,h,.004,(0,0,0),(1.05,.82,.48));q=w*.17
    for x,y,C in((-w/2+q*.75,h/2-q*.75,ART[1]),(w/2-q*.75,h/2-q*.75,ART[1]),(0,h/2-q*.75,ART[2]),(0,-h*.12,ART[0])):B(o,mat,q,q,.008,(x,y,.001),C)
    for x in(-w/2+q*1.5,w/2-q*1.5):B(o,'black',.004,h,.009,(x,0,0))
    B(o,'black',w,.004,.009,(0,h/2-q*1.5,0));[B(o,'brass',w+.008,.012,.012,(0,s*h/2,0),fr) for s in(-1,1)];[B(o,'brass',.012,h+.012,.012,(s*w/2,0,0),fr) for s in(-1,1)];return m.merge(o,c,ry=ry)
def boxlan(w,h,y):   # a square lantern of four art-glass panes
    m=M();[artgl(m,w,h,(np.sin(k*pi/2)*w/2,y,np.cos(k*pi/2)*w/2),ry=k*pi/2) for k in range(4)];P=[];o=M();a=w/2+.05
    for k in range(4):
        u,v,F=grid(1,1);pts=np.array([(-a,0,a),(a,0,a),(.02,.075,.02),(-.02,.075,.02)],float);n=np.cross(pts[1]-pts[0],pts[3]-pts[0]);n/=np.linalg.norm(n);m.merge(M().add('brass',np.concatenate([pts,pts]),np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),np.zeros((8,2)),COP,np.concatenate([[n]*4,[-n]*4])),(0,y+h/2+.008,0),ry=k*pi/2)
    bulb(m,(0,y,0),.035);return m
def mispen():m=boxlan(.22,.26,-.62);cy(m,'brass',.065,.02,(0,-.02,0),COP);[ring(m,'brass',.014,.0028,(0,-.035-.024*i,0),COP,n=12,rx=pi/2 if i%2 else 0) for i in range(16)];return m
def misch3():
    m=M();BW(m,'oak',1.0,.05,.07,(0,-.34,0),FUM,r=.004,uvrot=True);BW(m,'oak',.07,.05,.7,(0,-.345,0),FUM,r=.004);cy(m,'brass',.075,.02,(0,-.02,0),COP);[cy(m,'brass',.007,.32,(x,-.335,0),COP) for x in(-.05,.05)]
    for x,z in((-.44,0),(.44,0),(0,-.29),(0,.29)):m.merge(boxlan(.13,.15,0),(x,-.56,z));cy(m,'brass',.004,.12,(x,-.47,z),COP)
    return m
def missc():m=M();BW(m,'oak',.11,.26,.022,(0,0,.011),FUM,r=.003);BW(m,'oak',.03,.03,.17,(0,.09,.09),FUM);m.merge(boxlan(.12,.15,0),(0,-.06,.155));return m
def mislamp(h=.62,w=.44,flr=False):   # oak base, four-sided glass shade
    m=M();y=h*.60
    if flr:BW(m,'oak',.36,.05,.36,(0,.025,0),FUM,r=.005);BW(m,'oak',.075,y+.1,.075,(0,(y+.1)/2+.02,0),FUM,r=.004);[tube(m,'oak',curve([(.03*np.cos(a),.30,.03*np.sin(a)),(.07*np.cos(a),.14,.07*np.sin(a)),(.15*np.cos(a),.05,.15*np.sin(a))],5),.016,8,FUM) for a in np.arange(4)*pi/2]
    else:BW(m,'oak',.19,.03,.19,(0,.015,0),FUM,r=.004);BW(m,'oak',.055,y,.055,(0,y/2+.02,0),FUM,r=.003);[BW(m,'oak',.016,y*.7,.06,(np.sin(a)*.045,y*.35+.03,np.cos(a)*.045),FUM,ry=a) for a in np.arange(4)*pi/2]
    H=.16 if not flr else .20;a,b=w/2,w*.17
    for k in range(4):
        pts=np.array([(-a,0,a),(a,0,a),(b,H,b),(-b,H,b)],float);n=np.cross(pts[1]-pts[0],pts[3]-pts[0]);n/=np.linalg.norm(n);o=M()
        def pan(p,q,r,s,C,l=0):f=lambda u,v:(pts[0]*(1-u)+pts[1]*u)*(1-v)+(pts[3]*(1-u)+pts[2]*u)*v+n*l;Z=np.array([f(p,r),f(q,r),f(q,s),f(p,s)]);o.add('shade',np.concatenate([Z,Z]),np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),np.zeros((8,2)),C,np.concatenate([[n]*4,[-n]*4]))
        pan(0,1,0,.2,ART[1]);pan(0,1,.2,1,(1.02,.80,.46));[pan(q-.05,q+.05,.24,.5,ART[2],.001) for q in(.25,.5,.75)];f=lambda u,v:tuple((pts[0]*(1-u)+pts[1]*u)*(1-v)+(pts[3]*(1-u)+pts[2]*u)*v+n*.003)
        for p,q,r in((f(0,0),f(1,0),.006),(f(0,1),f(1,1),.005),(f(0,0),f(0,1),.006),(f(0,.2),f(1,.2),.003),(f(.33,0),f(.33,1),.0025),(f(.67,0),f(.67,1),.0025)):bar7(o,'brass',p,q,r,COP,6)
        m.merge(o,(0,y+.03,0),ry=k*pi/2)
    cy(m,'brass',.03,.03,(0,y+H+.03,0),COP);bulb(m,(0,y+.05,0),.035);return m
def taboret():
    m=M();[pst(m,s*.16,q*.16,.52,.04) for s in(-1,1) for q in(-1,1)];BW(m,'oak',.44,.024,.44,(0,.53,0),FUM,r=.004);g=rnd(2);[X(m,'gloss',.105,.012,.105,(-.11+.11*i,.545,-.11+.11*j),tuple(np.array((.20,.33,.22))*(.8+.5*g.rand())),.003) for i in range(3) for j in range(3)];[BW(m,'oak',.34,.05,.02,(0,.48,s*.16),FUM) for s in(-1,1)];[BW(m,'oak',.02,.05,.34,(s*.16,.48,0),FUM) for s in(-1,1)];BW(m,'oak',.30,.02,.30,(0,.15,0),FUM);return m
def mclock():   # tall clock
    m=M();w,D,h=.46,.28,1.92;X(m,'oak',w,h-.06,D,(0,(h-.06)/2+.03,0),FUM);BW(m,'oak',w+.09,.035,D+.07,(0,h,0),FUM,r=.004);BW(m,'oak',w+.05,.10,D+.04,(0,.05,0),FUM,r=.004);z=D/2;BW(m,'oak',w-.06,.42,.014,(0,h-.28,z+.004),FUM);cy(m,'brass',.155,.008,(0,h-.28,z+.012),COP,n=44,rx=pi/2);cy(m,'enamel',.14,.008,(0,h-.28,z+.016),(.93,.88,.76),n=44,rx=pi/2)
    for i in range(12):a=i*pi/6;B(m,'black',.008,.026,.002,(.115*np.sin(a),h-.28+.115*np.cos(a),z+.026),rz=-a)
    B(m,'black',.008,.085,.002,(-.022,h-.25,z+.028),rz=.65);B(m,'black',.005,.11,.002,(.03,h-.235,z+.030),rz=-.6);X(m,'black',w-.16,h-.86,.006,(0,.72,z+.001),(.10,.07,.05));[BW(m,'oak',.05,h-.72,.02,(s*(w/2-.055),.71,z+.008),FUM) for s in(-1,1)];[BW(m,'oak',w-.08,.05,.02,(0,y,z+.008),FUM) for y in(.16,.72,1.27)];cy(m,'brass',.005,.66,(0,.50,z+.012));cy(m,'brass',.07,.01,(0,.50,z+.018),n=32,rx=pi/2);return m
def grueby(k=0):
    m=M();C=[(.24,.36,.20),(.30,.38,.44),(.62,.42,.20)][k];pr=[[(0,0),(.06,0),(.095,.04),(.10,.10),(.075,.17),(.045,.20),(.05,.225),(.042,.225),(.036,.20),(0,.19)],[(0,0),(.05,0),(.062,.03),(.066,.16),(.052,.25),(.04,.275),(.046,.30),(.038,.30),(.03,.275),(0,.27)],[(0,0),(.07,0),(.13,.05),(.13,.10),(.085,.14),(.08,.155),(.07,.155),(0,.13)]][k];L(m,'plas',pr,C=C,n=44,sm=4)
    if k<2:[T(m,'plas',[(.93*r*np.cos(a),y,.93*r*np.sin(a)) for r,y in pr[2:6] for a in[i*pi/4]],.007,6,tuple(np.array(C)*1.25),k=4) for i in range(8)]
    return m
add12('Craftsman','Seating',[('morrs','Morris chair','armchair leather oak slats stickley arts crafts recliner',morris,SAD),('morrr','Mission rocker','rocking chair leather oak arts crafts',O(morris,rock=True),SAD),('settl','Mission settle','sofa couch leather oak slats arts crafts',settle,SAD),('setts','Small mission settle','loveseat sofa leather oak arts crafts',O(settle,w=1.35),SAD),('misdc','Mission dining chair','chair oak leather arts crafts',misch,SAD),('misda','Mission dining armchair','chair oak leather arts crafts',O(misch,arm=True),SAD)])
add12('Craftsman','Tables',[('libta','Mission library table','desk table oak office living arts crafts',libtab,OILC),('misdt','Round mission dining table','dining table oak pedestal arts crafts',misdt,OILC),('misnt','Mission night table','nightstand bedside bedroom oak arts crafts',misnt,OILC),('tabor','Tile-top taboret','side table plant stand green tile oak arts crafts',taboret,OILC)])
add12('Craftsman','Storage',[('missb','Mission sideboard','buffet dining cabinet oak copper hinges arts crafts',missb,OILC),('misbk','Glass-door bookcase','bookshelf books oak living office arts crafts',misbk,OILC),('misdr','Mission chest of drawers','dresser bedroom oak copper pulls arts crafts',misdr,OILC)])
add12('Craftsman','Beds',[('misbd','Mission spindle bed','queen bedroom sleep oak slats arts crafts',misbed,FA)])
add12('Craftsman','Lamps',[('mispn','Art-glass lantern','light ceiling pendant copper arts crafts',mispen),('misc4','Four-lantern chandelier','light ceiling dining oak copper art glass arts crafts',misch3)],'c')
add12('Craftsman','Lamps',[('missc','Lantern wall sconce','light wall copper art glass arts crafts',missc)],'w')
add12('Craftsman','Lamps',[('mistl','Art-glass table lamp','light table oak leaded glass arts crafts',mislamp),('misfl','Art-glass floor lamp','light floor standing oak leaded glass arts crafts',O(mislamp,h=1.95,w=.60,flr=True))])
add12('Craftsman','Little things',[('mclok','Mission tall clock','grandfather clock oak hall living arts crafts',mclock),('grue1','Green leaf pottery vase','art pottery matte vase arts crafts',grueby),('grue2','Tall blue pottery vase','art pottery matte vase arts crafts',O(grueby,k=1)),('grue3','Low amber pottery bowl','art pottery matte bowl arts crafts',O(grueby,k=2))])
