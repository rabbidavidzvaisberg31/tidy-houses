"""Tablecloths, closet rods, hangers, clothes on hangers and doors. Same conventions as kit2.py; run through its namespace."""
OO=lambda f,*a,**k:lambda:f(*a,**k)
def _two(m,mat,P,F,U,C=(1,1,1),off=.004):   # cloth seen from both sides
    N=smooth(P,F);m.add(mat,P,F,U,C);m.add(mat,P-N*off,F[:,::-1],U,np.broadcast_to(np.asarray(C,float),P.shape)*.8)
# ---------- tables with a cloth that hangs straight
def drape(m,mat,w,d,y,o,r=.03,seed=1,rnd_=False,fold=.016):
    g=np.random.RandomState(seed)
    if rnd_:n=240;t=np.linspace(0,2*pi,n+1);base=np.stack([w/2*np.cos(t),w/2*np.sin(t)],1);nn=np.stack([np.cos(t),np.sin(t)],1);cw=np.ones(n+1)*.6;s=t*w/2
    else:
        pts=[];ns=[];cs=[]
        for k,(cx,cz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):   # corner arcs with straight runs between
            a=np.linspace(k*pi/2,(k+1)*pi/2,27);c=np.array([cx*(w/2-r),cz*(d/2-r)]);q=np.stack([np.cos(a),np.sin(a)],1);pts.append(c+q*r);ns.append(q);cs.append(np.sin((a-a[0])*2))
            nx=[(-1,1),(-1,-1),(1,-1),(1,1)][k];e=np.array([nx[0]*(w/2-r),nx[1]*(d/2-r)])+q[-1]*r;L=np.linalg.norm(e-pts[-1][-1]);m_=int(L/.028);u=np.linspace(0,1,m_+1)[1:-1,None];pts.append(pts[-1][-1]*(1-u)+e*u);ns.append(np.repeat(q[-1:],m_-1,0));cs.append(np.zeros(m_-1))
        base=np.concatenate(pts);nn=np.concatenate(ns);cw=np.concatenate(cs);base=np.vstack([base,base[:1]]);nn=np.vstack([nn,nn[:1]]);cw=np.append(cw,cw[0]);s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(base,axis=0),axis=1))])
    n=len(base)-1;S=s[-1];k1,k2,k3=[int(S*f) for f in(5.2,8.3,2.1)];wv=np.sin(2*pi*k1*s/S+g.rand()*6)*.55+np.sin(2*pi*k2*s/S+g.rand()*6)*.3+np.sin(2*pi*k3*s/S+g.rand()*6)*.35
    nv=22;u,v,F=grid(n,nv);i=np.round(u*n).astype(int);D=o*(1+.30*cw[i]);b=np.clip(v*D/.03,0,1)   # first a soft bend over the edge, then straight down
    out=.004+.010*np.sin(b*pi/2)+v*(.012+.050*cw[i])+fold*v**1.1*wv[i]*(1+.8*cw[i]);yy=y+.004-v*D+.012*(1-np.sin(b*pi/2))*v
    P=np.stack([base[i,0]+nn[i,0]*out,yy,base[i,1]+nn[i,1]*out],1);U=np.stack([base[i,0]+nn[i,0]*v*D,base[i,1]+nn[i,1]*v*D],1);_two(m,mat,P,F,U)
    q=np.linspace(0,1,17)[1:];R=np.concatenate([[[0,0]]]+[base[:-1]*k+0*nn[:-1] for k in q]);T_=[[0,1+(j+1)%n,1+j] for j in range(n)]
    for a in range(len(q)-1):
        for j in range(n):A=1+a*n+j;B_=1+a*n+(j+1)%n;T_+=[[A,B_,B_+n],[A,B_+n,A+n]]
    PT=np.stack([R[:,0],np.full(len(R),y+.004),R[:,1]],1);PT[1+(len(q)-1)*n:,[0,2]]+=nn[:-1]*.004;FT=np.array(T_);nrm=np.cross(PT[FT[:,1]]-PT[FT[:,0]],PT[FT[:,2]]-PT[FT[:,0]])[:,1];FT=np.where((nrm<0)[:,None],FT[:,::-1],FT);m.add(mat,PT,FT,R,(1,1,1),np.tile([0,1.,0],(len(PT),1)))
def clothtab(w=1.9,d=.98,h=.80,mat='gingm',o=.24):
    m=M();W=(.62,.42,.30);B(m,'oak',w-.03,.03,d-.03,(0,h-.018,0),W,r=.004,seg=.2,uvrot=True)
    for a in(-1,1):
        for b in(-1,1):L(m,'oak',[(.0,0),(.022,0),(.028,.1),(.036,h-.12),(.036,h-.03)],(a*(w/2-.09),0,b*(d/2-.09)),W,n=20)
        B(m,'oak',w-.2,.08,.022,(0,h-.075,a*(d/2-.09)),W,r=.003,uvrot=True);B(m,'oak',.022,.08,d-.2,(a*(w/2-.09),h-.075,0),W,r=.003)
    drape(m,mat,w,d,h-.004,o);return m
def clothrnd(w=1.15,h=.76,mat='linen'):m=M();cy(m,'oak',.05,h-.03,(0,0,0),(.62,.42,.30));cy(m,'oak',.24,.03,(0,0,0),(.62,.42,.30));cy(m,'oak',w/2-.01,.024,(0,h-.026,0),(.62,.42,.30),n=64);drape(m,mat,w,w,h-.002,h-.03,rnd_=True,seed=4,fold=.030);return m
# ---------- hangers. Modelled hanging (hook at the origin, front to +z), then laid flat: up becomes -z, front becomes +y
HSPOT={};RODS={}
def lay(id,m,back=.05):
    o=M()
    for k,l in m.p.items():
        for P,F,U,C,N in l:
            R=lambda A:np.stack([A[:,0],A[:,2],-A[:,1]],1);Q=R(np.asarray(P,float));Q[:,1]+=back;o.add(k,Q,F,U,C,None if N is None else R(np.asarray(N,float)))
    HSPOT[id]=[0,back,-.0145];return o
def hook(m,mat='alu',C=(1,1,1),r=.0018):
    a=np.linspace(-.35,pi*1.02,16);T(m,mat,[(0,-.072,0),(0,-.045,0),(.004,-.030,0)]+[(.017*np.cos(t),.017*np.sin(t),0) for t in a],r,k=3,n=8,C=C)
def hangw(m,mat='oak',C=(1,1,1),bar=True,w=.21,r=.0075,fl=1.0):   # shaped shoulders, flat bar below
    x=np.linspace(-1,1,25);T(m,mat,[(w*t,-.074-.052*abs(t)**1.35,.012*fl*t*t) for t in x],r,n=12,C=C)
    if bar:T(m,mat,[(-w*.93,-.122,.01),(-w*.86,-.142,.008),(0,-.142,.006),(w*.86,-.142,.008),(w*.93,-.122,.01)],r*.55,n=10,k=5,C=C)
def hang1(k):
    m=M()
    if k=='wood':hook(m);hangw(m)
    elif k=='woodn':hook(m);T(m,'oak',[(.165*t,-.080-.050*abs(t)**1.2,0) for t in np.linspace(-1,1,21)],.007,n=12)   # inside a garment
    elif k=='velvet':hook(m,'alu',(.9,.8,.62));hangw(m,'velvet',r=.0045);[T(m,'velvet',[(s*.10,-.095,.004),(s*.105,-.088,.004),(s*.112,-.097,.004)],.003) for s in(-1,1)]
    elif k=='wire':hook(m,'alu',r=.0014);T(m,'alu',[(0,-.07,0),(-.10,-.098,0),(-.20,-.150,0),(-.205,-.160,0),(-.19,-.166,0),(0,-.166,0),(.19,-.166,0),(.205,-.160,0),(.20,-.150,0),(.10,-.098,0),(0,-.07,0)],.0014,k=6)
    elif k=='clip':
        hook(m);T(m,'alu',[(-.17,-.085,0),(0,-.085,0),(.17,-.085,0)],.003);cy(m,'alu',.006,.03,(0,-.09,0))
        for s in(-1,1):B(m,'black',.034,.05,.016,(s*.13,-.108,0),r=.004);B(m,'alu',.03,.012,.02,(s*.13,-.10,0),r=.002)
    elif k=='plas':
        hook(m,'plas',r=.0032);hangw(m,'plas',r=.0042,fl=0);[T(m,'plas',[(s*.12,-.100,0),(s*.12,-.118,0),(s*.135,-.118,0)],.003,k=4) for s in(-1,1)]
    elif k=='satin':
        hook(m,'brass');x=np.linspace(-1,1,41);u,v,F=grid(18,40);i=np.round(v*40).astype(int);t=x[i];a=u*2*pi;r=.021*(1-abs(t)**6*.7)*(1+.05*np.sin(t*70));m.add('cotton',np.stack([.19*t,-.082-.045*abs(t)**1.4+r*np.cos(a),r*np.sin(a)],1),F,np.stack([u*.1,t*.2],1));T(m,'cotton',[(-.035,-.05,.02),(-.02,-.04,.024),(0,-.052,.024),(.02,-.04,.024),(.035,-.05,.02)],.004,k=6,C=(.8,.8,.8))
    return m
def hangset():
    m=M()
    for i in range(6):o=M();hangw(o);hook(o);m.merge(lay('x',o,0),(.003*(i%2),.008+.0155*i,.004*((i*5)%3)),ry=.03*((i*7)%5-2))
    HSPOT.pop('x',0);return m
# ---------- clothes
def sg(x,p):return np.sign(x)*np.abs(x)**p
def body(m,mat,pr,C=(1,1,1),folds=5,amp=.012,seed=1,nu=72,nv=48,hem=0,start=.35,uvs=1.,y1=None):
    """pr: rows of (y, half width, half depth) from the neck down"""
    p=np.array(pr,float);g=np.random.RandomState(seed);yy=np.linspace(0,1,nv+1)**1.15*(p[-1,0]-p[0,0])+p[0,0];u,v,F=grid(nu,nv);i=np.round(v*nv).astype(int);y=yy[i];I=lambda k:np.interp(-y,-p[:,0],p[:,k]);w,d=I(1),I(2);a=u*2*pi;x=w*sg(np.sin(a),.92);z=d*sg(np.cos(a),.80)
    k=np.clip((v-start)/(1-start),0,1)**1.3;f=np.sin(x/np.maximum(w,.01)*folds+g.rand()*6)*.6+np.sin(x/np.maximum(w,.01)*folds*1.9+g.rand()*6+2*v)*.4;cr=.0035*np.sin(y*31+x*17+g.rand()*6)*np.sin(x*23-y*9)*np.clip(v*4,0,1);z=z+amp*k*f+cr*np.sign(np.cos(a));x=x*(1+.02*k*np.sin(a*3+1))
    if hem:y=y-hem*k*np.sin(a*4)
    P=np.stack([x,y,z],1);sh=np.ones(len(P))-.10*np.clip(-f*k,0,1);_two(m,mat,P,F[:,::-1],np.stack([(u*2*w.max()*2)*uvs,y*uvs],1),np.asarray(C)*sh[:,None]);return m
def limb(m,mat,pts,rad,C=(1,1,1),seed=1,n=26,nv=34,sq=.85,cuff=None,cr=.004):   # sleeve or trouser leg: cross sections stay level
    p=np.array(pts,float);r=np.array(rad,float);t=np.linspace(0,1,len(p));u,v,F=grid(n,nv);g=np.random.RandomState(seed);Q=np.stack([np.interp(v,t,p[:,k]) for k in range(3)],1);R=np.stack([np.interp(v,t,r[:,k]) for k in range(2)],1);a=u*2*pi;c=cr*np.sin(v*17+np.sin(a)*2.5+g.rand()*6)*np.clip(v*5,0,1)*np.clip((1-v)*8,0,1)
    P=Q+np.stack([(R[:,0]+c*.4)*sg(np.sin(a),sq),0*a,(R[:,1]+c)*sg(np.cos(a),sq)],1);L_=np.linalg.norm(np.diff(p,axis=0),axis=1).sum();_two(m,mat,P,F[:,::-1],np.stack([u*.4,-v*L_],1),C,off=.003)
    if cuff:e=p[-1];h,ck=cuff;_band(m,mat,e,r[-1]*1.05,h,np.asarray(C)*ck)
def _band(m,mat,c,r,h,C,n=30,sq=.85):
    u,v,F=grid(n,5);a=u*2*pi;b=1+.02*np.sin(v*pi);_two(m,mat,np.stack([c[0]+r[0]*b*sg(np.sin(a),sq),c[1]+h/2-v*h,c[2]+r[1]*b*sg(np.cos(a),sq)],1),F[:,::-1],np.stack([u*.4,-v*h],1),C,off=.003)
def neckring(m,mat,w,d,y,r,C=(1,1,1),dip=.03,z=.0):T(m,mat,[(w*np.sin(a),y-dip*max(0,np.cos(a))**1.5+.008*(np.cos(a)<0),z+d*np.cos(a)) for a in np.linspace(0,2*pi,41)],r,n=10,C=C)
def top_(m,mat,L_,w=.235,sl=(.24,.075),long=False,C=(1,1,1),seed=1,loose=1.,d=.055,uvs=1.,amp=.010,cuff=None):
    S=-.068;body(m,mat,[(S,.070,.026),(S-.006,.080,.029),(S-.030,.140,.033),(S-.050,.182,.035),(S-.066,.196,.037),(S-.10,.202,.042),(S-.20,w*.90,d*.86),(-L_*.6,w*loose*.93,d*.95),(-L_,w*loose*.97,d*.95)],C,seed=seed,amp=amp,uvs=uvs)
    for s in(-1,1):
        if long:limb(m,mat,[(s*.158,S-.050,.0),(s*.192,S-.095,.002),(s*.214,S-.18,.006),(s*.232,S-.33,.014),(s*.238,S-.47,.024),(s*.234,S-.60,.034)],[(.022,.030),(.036,.042),(.040,.046),(.038,.043),(.034,.038),(.028,.032)],C,seed=seed+s,cuff=cuff)
        else:limb(m,mat,[(s*.158,S-.050,.0),(s*.194,S-.092,.002),(s*.222,S-.16,.004),(s*.238,S-.225,.006)],[(.022,.030),(.038,.040),(.046,.042),(.050,.040)],C,seed=seed+s,nv=18)
def btn(m,x,y,z,r=.0052,mat='white',C=(1,1,1)):cy(m,mat,r,.003,(x,y,z),C,rx=pi/2,n=14)
def _zf(L_,y,d=.055):return np.interp(-y,[.068,.098,.134,.168,.268,L_*.6,L_],[.027,.034,.038,.043,d*.86,d*.95,d*.95])
def strip(m,mat,x0,x1,ya,yb,L_,C,d=.055,lift=.004,n=20,skew=0):   # a band lying on the front
    u,v,F=grid(2,n);y=ya+(yb-ya)*v;x=x0+(x1-x0)*u+skew*v;z=_zf(L_,y,d)+lift;_two(m,mat,np.stack([x,y,z],1),F[:,::-1],np.stack([x,y],1),C,off=.002)
def gtee(id,kid=0,stripe=0):
    m=M();hang=hang1('woodn')
    if kid:m.merge(hang,k=.72)
    else:m.merge(hang)
    o=M();top_(o,'cotton',.70,seed=3);neckring(o,'cotton',.074,.040,-.072,.0055,(.86,.86,.86),dip=.035)
    for s in(-1,1):_band(o,'cotton',np.array([s*.2375,-.068-.216,.006]),np.array([.0512,.0412]),.02,(.93,.93,.93))
    if kid:   # a star on the front
        a=np.linspace(0,2*pi,11)[:-1]+pi/2;r=np.where(np.arange(10)%2==0,.07,.03);P=np.vstack([[0,-.34,.066],np.stack([r*np.cos(a),-.34+r*np.sin(a),np.full(10,.066)],1)]);F=np.array([[0,1+i,1+(i+1)%10] for i in range(10)]);o.add('card',P,F,P[:,:2],(1.1,.95,.5));m.merge(o,k=.72)
    else:m.merge(o)
    return lay(id,m)
def collar(m,mat,C=(1,1,1),w=.072,open_=.0,h=.034):
    neckring(m,mat,w,.038,-.064,.009,np.asarray(C)*.93,dip=.018)
    for s in(-1,1):   # two points folded down
        P=np.array([(s*.004,-.080,.043),(s*.070,-.054,.016),(s*.098,-.082,.036),(s*(.052+open_),-.080-h*1.35,.052)]);F=np.array([[0,1,2],[0,2,3]]) if s>0 else np.array([[0,2,1],[0,3,2]])
        n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])[:,2].mean();F=F if n>0 else F[:,::-1];m.add(mat,P+[0,0,.003],F,P[:,:2],C);m.add(mat,P-[0,0,.001],F[:,::-1],P[:,:2],np.asarray(C)*.8)
def gshirt(id,mat='cotton',den=0):
    m=M();m.merge(hang1('woodn'));C=(1,1,1);top_(m,mat,.60 if den else .76,long=True,seed=5,w=.24,cuff=(.055,.94),d=.062 if den else .055);collar(m,mat,C);L_=.60 if den else .76;d=.062 if den else .055;strip(m,mat,-.016,.016,-.10,-L_+.01,L_,(.95,.95,.95),d)
    for i in range(6):btn(m,0,-.125-i*(L_-.17)/5,_zf(L_,-.125-i*(L_-.17)/5,d)+.007,mat='brass' if den else 'white',r=.0075 if den else .0052)
    for s in((-1,1) if den else (1,)):strip(m,mat,s*.115-.05,s*.115+.05,-.24,-.35,L_,(.92,.92,.92),d,.005);strip(m,mat,s*.115-.052,s*.115+.052,-.235,-.262,L_,(.86,.86,.86),d,.007)
    if den:_band(m,mat,np.array([0,-L_-.012,0]),np.array([.235,.062]),.05,(.9,.9,.9))
    return lay(id,m,.07)
def gknit(id,hood=0,card=0):
    mat='cotton' if hood else 'knit';m=M();m.merge(hang1('woodn'));top_(m,mat,.62,long=True,seed=7,w=.245,d=.066,cuff=(.06,.88),amp=.007);_band(m,mat,np.array([0,-.645,0]),np.array([.239,.066]),.06,(.88,.88,.88));L_=.62
    if hood:
        u,v,F=grid(30,16);a=(u-.5)*pi*1.5;ph=v*pi*.62;R=.092;P=np.stack([R*np.sin(a)*np.cos(ph*.8)*1.05,-.075-.10*v**1.3-.0*a,-.030-.030*np.cos(a)*(1-v)-.022*np.sin(v*pi)],1);_two(m,mat,P,F,np.stack([u*.3,v*.2],1),(.93,.93,.93));neckring(m,mat,.084,.050,-.070,.015,(.95,.95,.95),dip=.045)
        for s in(-1,1):T(m,'white',[(s*.028,-.118,.056),(s*.032,-.17,.066),(s*.030,-.235,.073)],.0028,k=5)
        u,v,F=grid(14,8);y=-.40-.16*v;x=(u-.5)*2*(.075+.055*np.clip(v*1.6,0,1));_two(m,mat,np.stack([x,y,_zf(L_,y,.066)+.010-.006*(abs(u-.5)*2)**4],1),F[:,::-1],np.stack([x,y],1),(.94,.94,.94))
    elif card:
        neckring(m,mat,.078,.044,-.070,.008,(.9,.9,.9),dip=.16);strip(m,mat,-.018,.018,-.22,-.64,L_,(.86,.86,.86),.066,.006)
        for i in range(5):btn(m,0,-.25-i*.085,_zf(L_,-.25-i*.085,.066)+.009,.0075,'oak',(.5,.4,.3))
    else:neckring(m,mat,.080,.046,-.068,.012,(.9,.9,.9),dip=.028)
    return lay(id,m,.08)
def gblaz(id):
    m=M();m.merge(hang1('woodn'));L_=.76;d=.066;top_(m,'wool',L_,long=True,seed=9,w=.232,d=d,amp=.006,cuff=(.02,.95));u,v,F=grid(6,16)
    y=-.075-.27*v;z=_zf(L_,y,d)+.006;_two(m,'cotton',np.stack([(u-.5)*2*(.060*(1-v)+.002),y,z],1),F[:,::-1],np.stack([u*.1,y],1),(1.05,1.05,1.05),off=.001)   # shirt showing
    for s in(-1,1):   # lapels
        Q=[(-.060,.066,.080),(-.095,.056,.105),(-.150,.046,.122),(-.158,.044,.098),(-.170,.042,.118),(-.25,.022,.078),(-.345,.000,.012)];P=[];
        for (y,a,b) in Q:
            for x in(a,b):P.append((s*x,y,_zf(L_,y,d)+.011 if y<-.08 else .030))
        P=np.array(P);F=[];[F.extend([[2*i,2*i+1,2*i+3],[2*i,2*i+3,2*i+2]]) for i in range(len(Q)-1)];F=np.array(F);n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])[:,2].mean();F=F if n>0 else F[:,::-1];_two(m,'wool',P,F,P[:,:2],(.90,.90,.90),off=.003)
        strip(m,'wool',s*.125-.06,s*.125+.06,-.50,-.545,L_,(.86,.86,.86),d,.006)
    strip(m,'wool',.060,.150,-.27,-.288,L_,(.84,.84,.84),d,.006,n=4);T(m,'wool',[(.003,-.35,.074),(.004,-.55,.077),(-.012,-.75,.077)],.002,C=(.6,.6,.6))
    for y in(-.36,-.44):btn(m,.012,y,_zf(L_,y,d)+.008,.009,'black')
    neckring(m,'wool',.074,.040,-.060,.012,(.9,.9,.9),dip=.005);return lay(id,m,.08)
def gtrous(id,mat='wool'):   # folded over the bar
    m=M();m.merge(hang1('wood'));n=64;s=np.linspace(0,1,n+1);u,v,F=grid(18,n);i=np.round(v*n).astype(int);La,Lb=.60,.54;tot=La+Lb;q=s*tot;yb=-.142;R=.016
    y=np.where(q<La,yb-(La-q),yb-(q-La));z=np.where(q<La,1,-1)*(R+.012*np.clip(np.abs(q-La)/.2,0,1));c=np.abs(q-La)<.03;ang=(q-La)/.03*pi/2;y=np.where(c,yb+R*np.cos(ang),y);z=np.where(c,-(R)*np.sin(ang),z)
    for lay_,off in((0,.0),(1,.010)):
        w=.105+.028*np.interp(q,[0,La,tot],[0,.4,1])[i];x=(u-.5)*2*w+.004*lay_;zz=z[i]*(1+off*30*np.clip(np.abs(q[i]-La)/.05,.4,1))+.003*np.sin(u*9+q[i]*7+lay_);P=np.stack([x,y[i]+(off if lay_ else 0)*c[i],zz],1);_two(m,mat,P,F,np.stack([x,q[i]],1),(1,1,1) if lay_ else (.92,.92,.92),off=.003)
    return lay(id,m,.05)
def gjeans(id,mat='denim',short=0):   # held by the waist
    m=M();m.merge(hang1('clip'));y0=-.128;Lg=.46 if short else 1.02;body(m,mat,[(y0,.178,.022),(y0-.05,.182,.034),(y0-.18,.200,.050),(y0-.27,.204,.052)],amp=.003,nv=16,start=0,seed=2);_band(m,mat,np.array([0,y0-.018,0]),np.array([.180,.027]),.038,(.86,.86,.86))
    for s in(-1,1):limb(m,mat,[(s*.100,y0-.20,0),(s*.106,y0-.32,0),(s*.108,y0-.60 if not short else y0-.38,.004),(s*.108,y0-Lg,.004)],[(.098,.049),(.096,.050),(.084 if not short else .100,.046),(.082 if not short else .104,.042)],seed=4+s,cuff=(.022,.9),n=36,nv=44,cr=.005);T(m,mat,[(s*.165,y0-.05,.034),(s*.120,y0-.095,.047),(s*.07,y0-.10,.050)],.0022,k=5,C=(.75,.7,.6))
    for x in(-.12,-.06,.06,.12):B(m,mat,.010,.05,.004,(x,y0-.018,.029),(.82,.82,.82),r=.001)
    btn(m,0,y0-.018,.031,.008,'brass');T(m,mat,[(.0,y0-.04,.035),(.004,y0-.12,.048),(0,y0-.19,.053)],.002,C=(.75,.7,.6));return lay(id,m,.055)
def gskirt(id):
    m=M();m.merge(hang1('clip'));y0=-.128;L_=.62;u,v,F=grid(168,26);a=u*2*pi;w=np.interp(v,[0,.12,1],[.170,.182,.265]);d=np.interp(v,[0,.12,1],[.020,.030,.062]);tri=np.abs(((u*28)%1)-.5)*2-.5;pl=tri*(.004+.030*v)
    x=(w+pl*.5*np.abs(np.sin(a)))*np.sin(a);z=(d+pl)*np.cos(a);_two(m,'cotton',np.stack([x,y0-v*L_,z],1),F[:,::-1],np.stack([u*1.2,-v*L_],1),(1+.12*tri)[:,None]*np.ones(3));_band(m,'cotton',np.array([0,y0-.014,0]),np.array([.173,.025]),.032,(.88,.88,.88));return lay(id,m,.075)
def gdress(id,long=0,seed=1):
    m=M();m.merge(hang1('satin'));L_=1.42 if long else 1.0;S=-.085;rows=[(S-.03,.115,.040),(S-.08,.158,.052),(S-.17,.172,.060),(S-.33,.148,.050),(S-.38,.150,.050),(S-.55,.200,.066),(-L_,.31 if long else .29,.105)];body(m,'cotton',rows,folds=9 if long else 7,amp=.030,seed=seed,nu=120,nv=56,start=.36);T(m,'cotton',[(.150*np.sin(t),S-.355,.055*np.cos(t)) for t in np.linspace(0,2*pi,41)],.009,C=(.80,.80,.80))
    for s in(-1,1):T(m,'cotton',[(s*.105,S-.045,.044),(s*.100,-.085,.015),(s*.100,-.088,-.015),(s*.105,S-.045,-.040)],.0055,k=6)
    if long:
        o=np.linspace(0,1,7)
        for s in(-1,1):T(m,'cotton',[(.0,S-.355,.062),(s*.05,S-.335,.078),(s*.06,S-.375,.078),(0,S-.36,.064),(s*.03,S-.50,.085)],.005,k=5,C=(.8,.8,.8))
    return lay(id,m,.10)
def gbag(id):
    m=M();hook(m);B(m,'canvas',.54,1.05,.10,(0,-.60,0),r=.035,seg=.05,puff=.012,wr=.006,seed=3);T(m,'black',[(0,-.10,.064),(0,-.6,.064),(0,-1.10,.062)],.0035);B(m,'alu',.012,.03,.005,(0,-.16,.068),r=.002);B(m,'clear',.16,.20,.002,(.13,-.27,.066),r=.001);return lay(id,m,.07)
# ---------- rods
def rodpts(id,w,y,z,n=None):
    n=n or max(3,int((w-.10)/.066));RODS[id]=RODS.get(id,[])+[(round(-(w-.10)/2+i*(w-.10)/(n-1),4),y+.0125,z) for i in range(n)]
def rod(id,w,mat='alu',shelf=0):
    m=M();z=.29
    if shelf:B(m,'oak',w,.022,.36,(0,.075,.18),r=.002,uvrot=True,seg=.12)
    T(m,mat,[(-w/2+.02,0,z),(0,0,z),(w/2-.02,0,z)],.0125,n=20)
    for x in([-w/2+.03,w/2-.03]+([0] if w>1.5 else [])+([-w/6,w/6] if w>2.9 else [])):
        T(m,mat,[(x,.0,z),(x,.012,z-.05),(x,.045,z-.12),(x,.055,.02),(x,.055,.006)] if shelf else [(x,-.012,z),(x,-.012,.16),(x,-.012,.012)],.007,n=12,k=4)
        if shelf:B(m,mat,.022,.19,.006,(x,-.030,.003),r=.001);T(m,mat,[(x,-.115,.008),(x,-.06,.10),(x,.01,.20),(x,.055,.30)],.005,k=4)
        else:cy(m,mat,.030,.008,(x,-.012,0),rx=pi/2,n=28)
        ring(m,mat,.0155,.005,(x,0,z),rx=0,q=10) if 0 else B(m,mat,.018,.032,.032,(x,0,z),r=.010)
    for s in(-1,1):cy(m,mat,.017,.012,(s*(w/2-.012)-.006,0,z),rz=-pi/2,n=24)
    rodpts(id,w,0,z);return m
def rackn(id='rackn',two=0):
    m=M();w=1.3;h=1.62;D=.44
    for s in(-1,1):
        T(m,'black',[(s*w/2,.055,-D/2),(s*w/2,.055,0),(s*w/2,.055,D/2)],.0125,n=16);T(m,'black',[(s*w/2,.055,0),(s*w/2,.8,0),(s*w/2,h,0)],.0125,n=16)
        for z in(-1,1):S(m,'black',.026,(s*w/2,.026,z*(D/2-.01)));B(m,'alu',.012,.03,.03,(s*w/2,.045,z*(D/2-.01)),r=.003)
    for y in((h,.86) if two else (h,)):T(m,'black',[(-w/2-(.05 if y==h else 0),y,0),(0,y,0),(w/2+(.05 if y==h else 0),y,0)],.0125,n=20);rodpts(id,w-.04,y,0)
    for z in(-.14,-.05,.05,.14):T(m,'black',[(-w/2,.075,z),(0,.075,z),(w/2,.075,z)],.006,n=10)
    for s in(-1,1):T(m,'black',[(s*w/2,.075,-.16),(s*w/2,.075,0),(s*w/2,.075,.16)],.008,n=10)
    return m
def closet2(id='closet2',w=1.5,h=2.25,D=.55):   # two rods one above the other, a tall side, drawers' worth of shelves
    m=M();t=.02;f='front';xm=.20
    for x in(-w/2+t/2,xm,w/2-t/2):B(m,f,t,h,D,(x,h/2,0),r=.0015,seg=.12)
    B(m,f,w,h,.01,(0,h/2,-D/2+.005),r=.001,seg=.2);B(m,f,w,t,D,(0,h-t/2,0),r=.001,seg=.12);B(m,f,w,t,D-.01,(0,.08,0),r=.001,seg=.12);B(m,f,w,.07,.015,(0,.035,D/2-.03),r=.001);B(m,f,w-.02,t,D-.01,(0,2.02,0),r=.001,seg=.12)
    a=(-w/2+xm)/2;W=xm+w/2-t
    for y in(1.92,1.0):T(m,'brass',[(a-W/2,y,0),(a,y,0),(a+W/2,y,0)],.0125,n=18);n=int((W-.08)/.07);RODS[id]=RODS.get(id,[])+[(round(a-(W-.08)/2+i*(W-.08)/(n-1),4),y+.0125,0) for i in range(n)]
    c=(xm+w/2)/2
    for y in(.40,.72,1.04,1.36,1.68):B(m,f,w/2-xm-t,t,D-.02,(c,y,0),r=.001,seg=.12)
    return m
# ---------- doors: fill a doorway of the given size, hinged at the edges, opening to +z
def leaf_(st,w,h,hs):   # one leaf, its hinge edge at x=0 reaching to +x
    m=M();t=.036;C=(1,1,1);F_='front';st_=.105 if w>.6 else .085;rail_=.115;z=t/2
    if st in('pan','lou','gla'):
        for x in(st_/2,w-st_/2):B(m,F_,st_,h,t,(x,h/2,0),C,r=.003,seg=.15)
        ys={'pan':[(.10,.20),(.92,.13),(h-.06,.12)],'lou':[(.09,.18),(1.0,.11),(h-.055,.11)],'gla':[(.12,.24),(h-.055,.11)]}[st]
        for y,b in ys:B(m,F_,w-2*st_,b,t,(w/2,y,0),C,r=.003,seg=.15)
        for (ya,ba),(yb,bb) in zip(ys,ys[1:]):
            lo,hi=ya+ba/2,yb-bb/2;iw=w-2*st_
            if st=='pan':
                n=2 if w>.6 else 1
                if n==2:B(m,F_,.09,hi-lo,t,(w/2,(lo+hi)/2,0),C,r=.003,seg=.15)
                pw=(iw-(.09 if n==2 else 0))/n
                for k in range(n):x=w/2+(k-(n-1)/2)*(pw+.09);B(m,F_,pw,hi-lo,.012,(x,(lo+hi)/2,0),C,r=.001,seg=.15);B(m,F_,pw-.07,hi-lo-.07,.026,(x,(lo+hi)/2,0),C,r=.007,seg=.15)
            elif st=='lou':
                n=int((hi-lo)/.042)
                for k in range(n):B(m,F_,iw+.004,.050,.007,(w/2,lo+(k+.5)*(hi-lo)/n,0),C,r=.002,rx=-.75,seg=.3)
            else:
                B(m,'clear',iw,hi-lo,.006,(w/2,(lo+hi)/2,0),r=.001);nx=2 if w>.6 else 1;ny=5
                for k in range(1,nx):B(m,F_,.022,hi-lo,.028,(st_+iw*k/nx,(lo+hi)/2,0),C,r=.003)
                for k in range(1,ny):B(m,F_,iw,.022,.028,(w/2,lo+(hi-lo)*k/ny,0),C,r=.003)
    elif st=='fla':B(m,'oak',w,h,t,(w/2,h/2,0),(.95,.88,.78),r=.002,seg=.12)
    else:   # barn
        n=max(4,int(w/.13));[B(m,'oak',w/n-.003,h,.026,((k+.5)*w/n,h/2,0),np.array((.80,.66,.52))*(1+.10*np.sin(k*2.7)),r=.003,seg=.12) for k in range(n)]
        for y in(.12,h/2,h-.12):
            for s in(-1,1):B(m,'oak',w,.12,.016,(w/2,y,s*.021),(.74,.60,.47),r=.003,uvrot=True,seg=.12)
        for a,b in((.18,h/2-.06),(h/2+.06,h-.18)):
            L_=np.hypot(w-.02,b-a)
            for s in(-1,1):B(m,'oak',.11,L_-.09,.014,(w/2,(a+b)/2,s*.0205),(.74,.60,.47),r=.003,rz=-np.arctan2(w-.12,b-a),seg=.12)
    kx=w-.062
    if st=='barn':
        for s in(-1,1):T(m,'black',[(kx,.92,s*.029),(kx,.94,s*.062),(kx,1.05,s*.066),(kx,1.16,s*.062),(kx,1.18,s*.029)],.008,k=5)
    else:
        for s in(-1,1):cy(m,'brass',.026,.006,(kx,1.0,s*z if s>0 else -z-.006),rx=pi/2,n=28);T(m,'brass',[(kx,1.0,s*z),(kx,1.0,s*(z+.042)),(kx-.02,1.0,s*(z+.050)),(kx-.115,1.0,s*(z+.050))],.0085,k=5,n=12)
        for y in(.22,h/2,h-.22):cy(m,'brass',.007,.09,(-.004,y-.045,z),n=12)
    return m
def door6(st,size=0,o=False):
    m=M();W,H_=((.92,2.12),(1.70,2.45),(3.40,2.45))[size];g=.006
    if st=='barn':
        z=.108;zr=z;h=H_+.03;n=1 if size==0 else 2;lw=(W+.10)/n;T(m,'black',[(-W-.02 if n==1 else -W*(.74 if size==1 else .69),H_+.13,zr),(0,H_+.13,zr),(W/2+.06 if n==1 else W*(.74 if size==1 else .69),H_+.13,zr)],.013,n=14)
        for x in np.linspace(-W*(.8 if n==1 else .66),W*(.42 if n==1 else .66),5):cy(m,'black',.012,.05,(x,H_+.13,.06),rx=pi/2,n=16)
        for k in range(n):
            s=0 if n==1 else (-1,1)[k];x0=(-W/2-.05 if n==1 else (-lw if k==0 else 0));x0-=0 if not o else (W+.04 if n==1 else -s*(lw*(.56 if size==1 else .38)));l=leaf_('barn',lw-.004,h,0)
            if n==2 and k==0:
                l2=M()
                for kk,q in l.p.items():
                    for P,F,U,C,N in q:P=np.asarray(P,float).copy();P[:,0]=lw-P[:,0];l2.add(kk,P,F[:,::-1],U,C,None if N is None else np.asarray(N)*[-1,1,1])
                l=l2
            m.merge(l,(x0,.012,z))
            for x in(.16,lw-.16):cy(m,'black',.045,.012,(x0+x,H_+.165,zr+.016),rx=pi/2,n=28);B(m,'black',.035,.24,.006,(x0+x,H_+.06,zr+.026),r=.001)
        return m
    n=(1,2,4)[size];lw=(W-g*(n+1))/n;a=1.62
    for k in range(n):
        left=k<n/2;s=1 if left else -1;l=leaf_(st,lw,H_-.016,0)
        if not left:
            l2=M()
            for kk,q in l.p.items():
                for P,F,U,C,N in q:P=np.asarray(P,float).copy();P[:,0]*=-1;l2.add(kk,P,F[:,::-1],U,C,None if N is None else np.asarray(N)*[-1,1,1])
            l=l2
        if n<4:m.merge(l,(-s*(W/2-g),.008,.012 if o else 0),ry=-s*a if o else 0)
        else:   # folds in pairs
            j=k if left else 3-k;hx=-s*(W/2-g)
            if not o:m.merge(l,(hx+s*j*(lw+g),.008,0))
            elif j==0:m.merge(l,(hx,.008,.012),ry=-s*1.45)
            else:c,q=np.cos(1.45),np.sin(1.45);m.merge(l,(hx+s*(c*lw+.045),.008,.012+q*lw),ry=s*1.45)
    return m
CL=['#f4f2ec','#26374a','#8fb8c4','#c79a96','#5d7468','#e6c36a','#c8453c','#17171a','#8b8781','#7d3f4a'];DT=['#f4f2ec','#d8cfc0','#26374a','#5d7468','#8fb8c4','#c8453c','#e6c36a','#c9a28d','#35373a','#17171a','#6b4a33']
HG=[('htee','T-shirt on a hanger','shirt top',OO(gtee,'htee'),CL),('hkid',"Kid's T-shirt on a hanger",'shirt top child star',OO(gtee,'hkid',kid=1),CL[::-1]),('hshirt','Button-down shirt','top blouse long sleeve',OO(gshirt,'hshirt'),CL),('hdenj','Denim jacket','coat jean',OO(gshirt,'hdenj',mat='denim',den=1),['#8fa9c4','#5a7394','#26374a','#e8e6df','#35373a']),
 ('hknit','Sweater on a hanger','jumper pullover knit',OO(gknit,'hknit'),['#d8cfc0','#5d7468','#c79a96','#26374a','#b98b52','#7d3f4a','#f4f2ec','#17171a']),('hhood','Hoodie','sweatshirt top',OO(gknit,'hhood',hood=1),['#8b8781','#26374a','#c79a96','#17171a','#5d7468','#8fb8c4','#e6c36a','#c8453c']),('hcard','Cardigan','sweater knit',OO(gknit,'hcard',card=1),['#e8dfce','#c79a96','#5d7468','#8b8781','#26374a']),
 ('hblaz','Blazer','suit jacket formal',OO(gblaz,'hblaz'),['#3a4250','#17171a','#8b8781','#a98d6c','#7d3f4a','#5d7468']),('htrou','Trousers on a hanger','pants slacks suit',OO(gtrous,'htrou'),['#3a4250','#17171a','#8b8781','#a98d6c','#d8cfc0']),('hjean','Jeans on a hanger','pants denim',OO(gjeans,'hjean'),['#6f8fb3','#4a6388','#26374a','#35373a','#e8e6df']),('hshor','Shorts on a hanger','pants',OO(gjeans,'hshor',mat='cotton',short=1),['#c9b48f','#26374a','#5d7468','#f4f2ec','#c8653f']),
 ('hskir','Pleated skirt','',OO(gskirt,'hskir'),['#c79a96','#26374a','#17171a','#5d7468','#e6c36a','#7d3f4a']),('hsund','Sundress','dress summer',OO(gdress,'hsund'),['#e6c36a','#8fb8c4','#c8653f','#f4f2ec','#c79a96','#5d7468']),('hgown','Long gown','dress formal party',OO(gdress,'hgown',long=1,seed=6),['#7d3f4a','#26374a','#17171a','#5d7468','#b9a3c9','#c79a96']),('hbag','Garment bag','suit cover travel',OO(gbag,'hbag'),['#26374a','#17171a','#8b8781','#d8cfc0'])]
HR=[('hgwood','Wooden hanger',OO(hang1,'wood'),['#e2b98a','#a97b52','#5d4433','#f4f2ec','#17171a']),('hgvel','Velvet hanger',OO(hang1,'velvet'),['#17171a','#c79a96','#8b8781','#5d7468','#26374a','#f4f2ec']),('hgwire','Wire hanger',OO(hang1,'wire'),None),('hgclip','Clip hanger',OO(hang1,'clip'),None),('hgplas','Plastic hanger',OO(hang1,'plas'),['#f4f2ec','#8fb8c4','#e6a5b8','#e6c36a','#8fbf9f','#17171a']),('hgsat','Padded satin hanger',OO(hang1,'satin'),['#e9c9c6','#f4f2ec','#b9ccd3','#cdbfe0'])]
ZR=[('Small',.75),('Medium',1.2),('Large',1.8),('Extra large',2.4)];KIT6=[('dinc','Table with tablecloth','dining kitchen gingham checked','f','Tables',clothtab,None),('dincp','Table with plain tablecloth','dining kitchen linen','f','Tables',OO(clothtab,mat='linen'),['#f4f2ec','#d8cfc0','#8fb8c4','#c79a96','#5d7468','#e6c36a','#26374a','#c8453c']),('dincr','Round table with tablecloth','dining kitchen linen party','f','Tables',clothrnd,['#f4f2ec','#d8cfc0','#8fb8c4','#c79a96','#5d7468','#e6c36a','#26374a','#7d3f4a'])]
KIT6+=[(i,n,w+' clothes clothing hanger hang closet','h','Clothes',f,t) for i,n,w,f,t in HG]+[(i,n,'coat hanger clothes closet hang','h','Clothes',(lambda i=i,f=f:lay(i,f(),.022 if i=='hgsat' else .012)),t) for i,n,f,t in HR]+[('hgset','Stack of hangers','coat hanger clothes closet wood','f','Clothes',hangset,['#e2b98a','#a97b52','#5d4433','#f4f2ec','#17171a'])]
for b,n,w,sh in(('rod','Closet rod','hanging rod rail bar clothes closet curtain wardrobe hanger',0),('rodsh','Closet shelf with rod','hanging rod rail bar clothes closet wardrobe shelf hanger',1)):
    for j,(q,W_) in enumerate(ZR):i=b if j==1 else b+str(j+1);KIT6.append((i,n if j==1 else '',w if j==1 else '','w','Clothes',OO(rod,i,W_,shelf=sh),None))
    ZS[b]=[[q,b if j==1 else b+str(j+1)] for j,(q,W_) in enumerate(ZR)]
KIT6+=[('rackn','Empty clothes rack','garment rail rod hanging clothes closet wardrobe','f','Clothes',rackn,None),('rackd','Double clothes rack','garment rail rod hanging clothes closet wardrobe empty','f','Clothes',OO(rackn,'rackd',two=1),None),('closet2','Closet with two rods','wardrobe hanging clothes shelves rod','f','Clothes',closet2,['#f4f2ec','#e3dccd','#a9805a','#8b8781','#26374a','#35373a'])]
for s,n,w in(('pan','Painted four-panel door','white classic paneled inset victorian'),('fla','Flat wood door','modern oak'),('gla','Glass-pane door','french window'),('lou','Louvered door','shutter closet beach'),('barn','Sliding barn door','farmhouse rustic wood')):
    for j,x in enumerate(('','w','q')):
        for o in(0,1):KIT6.append(('dr'+s+x+('_o' if o else ''),n if not(j or o) else '',w+' doorway door entrance' if not(j or o) else '','d','Doors',OO(door6,s,j,bool(o)),None if s in('fla','barn') else DT))
