"""Things for yards, driveways and roofs, and outdoor sports. Same conventions as kit2.py; run through its namespace."""
KIT7=[];SINK=set();ROOFLAY=set();FENCE={}
GAL=(.55,.57,.58);WHT=(.92,.92,.90);CED=(.86,.62,.42);DKW=(.42,.29,.19);STN=(.46,.44,.41)
def add7(g,rows,kind='f'):
    for r in rows:i,n,w,f=r[:4];KIT7.append((i,n,w,kind,g,f,r[4] if len(r)>4 else None))
def gon(m,mat,pts,y0,y1,C=(1,1,1)):   # a flat shape (x,z outline, counter-clockwise seen from above) with thickness
    p=np.array(pts,float);n=len(p);c=p.mean(0);P=[];N=[];F=[]
    a2=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]);p=p if a2<0 else p[::-1]
    P+= [(c[0],y1,c[1])]+[(x,y1,z) for x,z in p];N+=[(0,1,0)]*(n+1);F+=[[0,1+i,1+(i+1)%n] for i in range(n)]
    for i in range(n):
        a,b=p[i],p[(i+1)%n];d=b-a;l=np.hypot(*d)+1e-9;nn=(-d[1]/l,0,d[0]/l);k=len(P);P+=[(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])];N+=[nn]*4;F+=[[k,k+1,k+2],[k,k+2,k+3]]
    P=np.array(P);N=np.array(N);F=np.array(F);q=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=(q*N[F[:,0]]).sum(1)<0;F[bad]=F[bad][:,::-1]
    return m.add(mat,P,F,P[:,[0,2]]*.5,C,N)
def oval(rx,rz,n=40,wob=0,seed=0,p=2):
    a=np.linspace(0,2*pi,n,endpoint=False);g=rnd(seed);k=1+wob*(np.sin(a*2+g.rand()*6)*.5+np.sin(a*3+g.rand()*6)*.35);c,s=np.cos(a),np.sin(a);e=2/p;return np.stack([rx*k*np.sign(c)*np.abs(c)**e,rz*k*np.sign(s)*np.abs(s)**e],1)
def rock(m,c,r,seed,C=STN,sy=.7,mat='stone'):
    g=rnd(seed);n=16;v,u,F=grid(9,n);th=v*pi;ph=u*2*pi;D=np.stack([np.sin(th)*np.cos(ph),np.cos(th),np.sin(th)*np.sin(ph)],1);k=np.ones(len(D))
    for i in range(7):q=g.randn(3);q/=np.linalg.norm(q);k=np.minimum(k,(.72+.2*g.rand())/np.maximum((D*q).sum(1),.05))
    P=D*k[:,None]*r*[1,sy,1]*(.9+.25*g.rand(3));N=smooth(P,F);
    if (N*D).sum()<0:F=F[:,::-1];N=-N
    return m.merge(M().add(mat,P,F,np.stack([u*r*3,v*r*2],1),np.array(C)*(.85+.25*g.rand()),N),c,ry=g.rand()*6)
# ---------- trees and shrubs
LF=dict(oak=[(.10,.20,.04),(.14,.26,.06),(.07,.15,.03),(.18,.30,.08)],maple=[(.62,.14,.05),(.75,.26,.06),(.50,.09,.05),(.80,.38,.08)],birch=[(.22,.36,.10),(.30,.44,.13),(.17,.29,.08)],cherry=[(.93,.66,.72),(.97,.78,.82),(.86,.52,.62),(.98,.88,.90)],lime=[(.30,.46,.10),(.38,.54,.14),(.24,.38,.08)],blue=[(.16,.26,.22),(.22,.33,.29),(.12,.20,.17)],plum=[(.22,.05,.09),(.30,.08,.12),(.16,.04,.07)],yew=[(.05,.12,.04),(.08,.17,.05),(.04,.09,.03)],gold=[(.85,.62,.12),(.92,.74,.18),(.70,.48,.08)])
def many(m,mat,q,d,ln,w,C,N=None,seed=0,fold=.18,droop=.25):   # very many small leaves at once: where, which way, how long, how wide
    g=rnd(seed);n=len(q);q=np.asarray(q,float);d=np.asarray(d,float);d=d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9);r=g.randn(n,3);s=np.cross(d,r);s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9;u=np.cross(s,d);u*=np.where(u[:,1:2]<0,-1,1);ln=np.broadcast_to(np.asarray(ln,float),(n,))[:,None];w=np.broadcast_to(np.asarray(w,float),(n,))[:,None]
    a=q;t=q+d*ln-u*ln*droop*.5;b=q+d*ln*.45+s*w/2+u*w*fold;c=q+d*ln*.45-s*w/2+u*w*fold;P=np.stack([a,b,t,c],1).reshape(-1,3);N0=np.repeat(u if N is None else np.asarray(N,float),4,0);k=np.arange(n)[:,None]*4;F=np.concatenate([k+[0,1,2],k+[0,2,3]]);X=np.repeat(np.asarray(C,float),4,0)*np.tile([.80,1.,1.12,1.],n)[:,None]
    return m.add(mat,np.concatenate([P,P]),np.concatenate([F,F[:,::-1]+len(P)]),np.zeros((len(P)*2,2)),np.concatenate([X,X]),np.concatenate([N0,N0]))
def crown(m,bl,n,C,ln=.16,w=.09,sh='oval',seed=1,mat='leafm',dark=.30,nt=2,k=3.2):   # leaves over round masses, with a dark heart so that you cannot see through
    g=rnd(seed);bl=np.array(bl,float);R=bl[:,3];pr=R**2/np.sum(R**2);C=np.array(C)
    for x,y,z,r in bl:S(m,'leafm',r*.66,(x,y,z),C[-1 if len(C)<4 else 2]*dark,n=10)
    n=int(n*k);b=bl[g.choice(len(bl),n,p=pr)];d=g.randn(n,3);d/=np.linalg.norm(d,axis=1,keepdims=True);q=b[:,:3]+d*b[:,3:]*(.62+.42*g.rand(n,1)**.6)
    D=np.linalg.norm(q[:,None]-bl[None,:,:3],axis=2)/bl[None,:,3];ok=D.min(1)>.60;q,d,D=q[ok],d[ok],D[ok];n=len(q);dep=np.clip((D.min(1)-.6)/.4,0,1)[:,None];c0=(bl[:,:3]*pr[:,None]).sum(0);o=q-c0;o/=np.linalg.norm(o,axis=1,keepdims=True)+1e-9;N=d*.55+o*.6+[0,.15,0];N/=np.linalg.norm(N,axis=1,keepdims=True)
    X=C[g.randint(len(C),size=n)]*(.38+.62*dep)*(.80+.30*(o[:,1:2]*.5+.5))*(.85+.3*g.rand(n,1));many(m,mat,q,d*.5+g.randn(n,3)*.55+[0,-.15,0],ln*(.7+.5*g.rand(n)),w,X,N,seed)
def trunk(m,p,r,C=(.20,.15,.11),mat='matte',top=.45):   # tapering, a little crooked
    q=curve([tuple(a) for a in p],7);n=len(q)
    for i in range(n-1):
        t=i/(n-1);a,b=q[i],q[i+1];tube(m,mat,[tuple(a),tuple((a+b)/2),tuple(b)],r*(1-(1-top)*t)*(1.25 if i==0 else 1),9,np.array(C)*(.9+.2*((i*7)%3)/2))
def tree(h=4.6,r=1.35,C='oak',seed=1,n=2300,tr=.10,tc=(.20,.15,.11),ln=.20,w=.12,low=.36,sh='oval',nb=9,flat_=.8,fruit=None):
    m=M();g=rnd(seed);y0=h*low;trunk(m,[(0,0,0),(.05*g.randn(),h*.2,.04*g.randn()),(.06*g.randn(),y0+.2,.06*g.randn()),(0,h*.72,0)],tr,tc);bl=[(0,h-r*.95,0,r*.62)]
    for i in range(nb):
        a=i*2.4+g.rand();q=r*(.42+.28*g.rand());y=y0+r*.35+(h-r*.75-y0-r*.35)*g.rand();bl.append((q*np.cos(a),y,q*np.sin(a),r*(.40+.16*g.rand())));trunk(m,[(0,y0*.95,0),(q*.4*np.cos(a),y0+(y-y0)*.55,q*.4*np.sin(a)),(q*.8*np.cos(a),y,q*.8*np.sin(a))],tr*.42,tc)
    crown(m,bl,n,LF[C],ln,w,sh,seed+3)
    if fruit:
        for i in range(46):b=bl[g.randint(len(bl))];d=g.randn(3);d/=np.linalg.norm(d);d[1]=-abs(d[1])*.7;S(m,'gloss',fruit[1],tuple(np.array(b[:3])+d*b[3]*1.03),fruit[0],n=12)
    return m
def birch():
    m=M();g=rnd(4)
    for k,(x,z) in enumerate(((0,0),(.32,.16),(-.2,.28))):
        h=5.2-.5*k;trunk(m,[(x,0,z),(x*1.2,h*.35,z*1.2),(x*1.7,h*.7,z*1.7),(x*1.9,h*.95,z*1.9)],.055,(.86,.85,.80));[ring(m,'matte',.057*(1-.5*t),.004,(x*(1+.9*t),h*t*.95,z*(1+.9*t)),(.12,.11,.10),14,q=4) for t in np.sort(g.rand(16))*.8]
        crown(m,[(x*1.7+.42*np.cos(i*2.4)*(1-i/11),h*(.48+.05*i),z*1.7+.42*np.sin(i*2.4)*(1-i/11),.42*(1-.045*i)) for i in range(10)],720,LF['birch'],.10,.065,seed=k+5)
    return m
def pinet(h=5.0,R=1.25,C='yew',n=30,snow=False):   # layered boughs of needles
    m=M();g=rnd(2);trunk(m,[(0,0,0),(0,h*.4,0),(0,h*.98,0)],.09,(.19,.13,.09),top=.12);L(m,'leafm',[(R*.62,.55),(R*.30,h*.45),(.02,h*.96),(0,h*.97)],C=np.array(LF[C][-1])*.5,n=18)
    for i in range(n):
        t=i/(n-1);y=.42+(h-.6)*t;r=R*(1-t)**.85+.07;k=max(5,int(15*(1-t)+4))
        for j in range(k):
            a=j*2*pi/k+i*1.3+.2*g.randn();rr=r*(.85+.25*g.rand());c=np.array(LF[C][g.randint(3)])*(.85+.4*g.rand());q=(.05*np.cos(a),y,.05*np.sin(a))
            leaf(m,q,a,.12+.55*t,rr,rr*.34+.04,c,.55,'lance',5,.35,ns=2);leaf(m,(q[0]+rr*.35*np.cos(a),y+.02,q[2]+rr*.35*np.sin(a)),a+.5,.1+.5*t,rr*.55,rr*.22+.03,c*1.1,.5,'lance',3,.3,ns=2);leaf(m,(q[0]+rr*.35*np.cos(a),y+.02,q[2]+rr*.35*np.sin(a)),a-.5,.1+.5*t,rr*.55,rr*.22+.03,c,.5,'lance',3,.3,ns=2)
    return m
def palmt(h=4.4,n=19):
    m=M();g=rnd(6);p=curve([(0,0,0),(.10,h*.35,0),(.32,h*.7,.03),(.55,h,.05)],12)
    for i in range(len(p)-1):t=i/len(p);tube(m,'matte',[tuple(p[i]),tuple((p[i]+p[i+1])/2),tuple(p[i+1])],.125*(1-.38*t)*(1.35 if i==0 else 1),12,(np.array((.36,.29,.21))*(.82+.3*(i%2))))
    top=p[-1]
    for i in range(n):
        a=i*2.4;el=1.05-1.35*i/n;l=1.75+.3*g.rand();c=np.cos(a);s=np.sin(a);E=np.linspace(el,el-1.35,17);x=np.cumsum(np.cos(E))*l/17;y=np.cumsum(np.sin(E))*l/17;q=np.stack([top[0]+x*c,top[1]+y,top[2]+x*s],1);tube(m,'leafm',q,.012,5,(.24,.30,.10))
        for j in range(2,34):
            t=j/34*16;k=int(t);b=q[k]+(q[min(k+1,16)]-q[k])*(t-k)
            for sd in(-1,1):leaf(m,tuple(b),a+sd*(1.15-.5*j/34),E[k]*.6-.15,.50*np.sin(pi*(j/34)**.7*.94+.12)+.06,.045,np.array([(.13,.25,.06),(.17,.31,.08)][j%2])*(.8+.4*g.rand()),.55,'lance',2,.3,ns=2)
    [S(m,'matte',.085,(top[0]+.12*np.cos(k*2.1),top[1]-.10,top[2]+.12*np.sin(k*2.1)),(.30,.20,.10),n=14) for k in range(3)];return m
def willow():
    m=M();g=rnd(8);trunk(m,[(0,0,0),(.08,.9,.02),(-.05,1.8,.05),(0,2.7,0)],.17,(.25,.20,.14));S(m,'leafm',.75,(0,3.15,0),(.05,.08,.02),sy=.6,n=12)
    A=[];Q=[]
    for i in range(210):
        a=i*2.4;r=.25+1.40*np.sqrt(g.rand());y=3.85-.30*r*r;l=min(1.3+1.4*g.rand(),y-.15);c,s_=np.cos(a),np.sin(a);q=curve([(r*.4*c,y+.06,r*.4*s_),(r*c,y,r*s_),((r+.16)*c,y-l*.5,(r+.16)*s_),((r+.12)*c,y-l,(r+.12)*s_)],7)
        if i%3==0:tube(m,'leafm',q,.004,3,(.30,.34,.12))
        t=g.rand(34)*(len(q)-1.01);k=t.astype(int);Q.append(q[k]+(q[k+1]-q[k])*(t-k)[:,None]);A.append(np.tile([c*.5,-1.,s_*.5],(34,1))+g.randn(34,3)*.35)
    Q,A=np.concatenate(Q),np.concatenate(A);n=len(Q);N=Q-[0,2.4,0];N/=np.linalg.norm(N,axis=1,keepdims=True);many(m,'leafm',Q,A,.17,.030,np.array(LF['lime'])[g.randint(3,size=n)]*(.6+.5*g.rand(n,1)),N,3)
    return m
def shrub(C='oak',r=.42,n=900,fl=None,seed=1,h=None,ln=.075,w=.042,nf=110,fr=.022):
    m=M();h=h or r*1.7;bl=[(r*.42*np.cos(i*2.1),h*.42+.10*r*np.sin(i*4),r*.42*np.sin(i*2.1),r*.62) for i in range(3)]+[(0,h-r*.62,0,r*.62)];crown(m,bl,n,LF[C],ln,w,seed=seed);g=rnd(seed+1)
    for i in range(nf if fl else 0):
        b=bl[g.randint(4)];d=g.randn(3);d/=np.linalg.norm(d);d[1]=abs(d[1]);q=np.array(b[:3])+d*b[3]*1.05
        if q[1]>.08:o=M();c=np.array(fl[g.randint(len(fl))]);[leaf(o,(0,0,0),k*1.257,.55,fr*1.5,fr*1.2,c*(.85+.2*g.rand()),.6,'oval',2,.1,mat='petal',ns=2) for k in range(5)];S(o,'petal',fr*.35,(0,.005,0),(.85,.70,.25),n=6);m.merge(o,tuple(q),ry=np.arctan2(d[0],d[2]),rx=np.arccos(d[1])*.9)
    return m
def hydr(C=((.42,.50,.85),(.55,.62,.92),(.36,.42,.76))):
    m=shrub('birch',.46,800,seed=3,ln=.11,w=.08);g=rnd(4)
    for i in range(17):
        a=i*2.4;t=np.sqrt((i+.5)/17);q=np.array((.50*t*np.cos(a),.80-.38*t*t,.50*t*np.sin(a)));S(m,'petal',.072,tuple(q),np.array(C[2])*.8,sy=.85,n=12)
        k=np.arange(150);y=1-1.6*(k+.5)/150;rr=np.sqrt(np.maximum(0,1-y*y));b=k*2.4;d=np.stack([rr*np.cos(b),y*.85,rr*np.sin(b)],1);many(m,'petal',q+d*.072,d*.35+g.randn(150,3)*.5,.026,.024,np.array(C)[k%3]*(.75+.35*g.rand(150,1)),d,i)
    return m
def hedge(w=1.8,h=1.05,d=.55,C='yew',n=2300):
    m=M();g=rnd(1);B(m,'leafm',w-.05,h-.06,d-.07,(0,h/2-.02,0),np.array(LF[C][-1])*.35,r=.03,seg=.3);A=[('t',w*d),('f',w*h),('b',w*h),('l',d*h),('r',d*h)];pr=np.array([a for _,a in A]);pr/=pr.sum()
    n=int(n*3.4);k=g.choice(5,n,p=pr);u=g.rand(n)-.5;v=g.rand(n);j=.022*g.randn(n)-.004;nn=np.array([(0,1,0),(0,0,1),(0,0,-1),(-1,0,0),(1,0,0)],float)[k]
    q=np.where((k==0)[:,None],np.stack([u*w,h+j,(v-.5)*d],1),np.where((k==1)[:,None],np.stack([u*w,v*h,d/2+j],1),np.where((k==2)[:,None],np.stack([u*w,v*h,-d/2-j],1),np.where((k==3)[:,None],np.stack([-w/2-j,v*h,u*d],1),np.stack([w/2+j,v*h,u*d],1)))))
    many(m,'leafm',q,nn*.45+g.randn(n,3)*.5+[0,.1,0],.050*(.7+.6*g.rand(n)),.030,np.array(LF[C])[g.randint(3,size=n)]*(.75+.55*g.rand(n,1))*np.clip(.62+22*j,.4,1.1)[:,None],nn*.8+[0,.25,0],2)
    return m
def grasst(C=((.62,.56,.36),(.70,.63,.42),(.36,.42,.18)),h=1.15,n=150,pl=16):   # tall ornamental grass with feathery plumes
    m=M();g=rnd(1)
    for i in range(n):a=i*2.4;leaf(m,(.09*np.sqrt(i/n)*np.cos(a),0,.09*np.sqrt(i/n)*np.sin(a)),a,1.45-.35*g.rand(),h*(.7+.4*g.rand()),.013,C[g.randint(3)],.8+.6*g.rand(),'grass',6,.2,ns=2)
    for i in range(pl):
        a=i*2.4;r=.10+.22*g.rand();H=h*(1.05+.3*g.rand());q=curve([(0,.05,0),(r*.4*np.cos(a),H*.6,r*.4*np.sin(a)),(r*np.cos(a),H,r*np.sin(a))],7);tube(m,'leafm',q,.003,4,(.62,.54,.34))
        for k in range(26):t=.70+.30*k/26;b=q[int(t*(len(q)-1))];leaf(m,tuple(b),k*2.4,.8,.075,.009,(.86,.78,.62),.6,'lance',2,.1,ns=2)
    return m
def flbed(rx=1.0,rz=.5,cols=FL,seed=1,n=42,h=(.16,.36),edge='stone',p=2.6):   # a planted bed with a stone edge
    m=M();o=oval(rx,rz,40,.05,seed,p);gon(m,'soil',o*.97,0,.05,(1,1,1));g=rnd(seed);l=0;q=np.concatenate([o,o[:1]])
    d=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(q,axis=0).T))])
    if edge:
        k=int(d[-1]/.155)
        for i in range(k):s=(i+.5)*d[-1]/k;x=np.interp(s,d,q[:,0]);z=np.interp(s,d,q[:,1]);rock(m,(x,.045,z),.085,seed*50+i,STN if i%3 else (.36,.35,.34))
    sp=[]
    while len(sp)<n:
        x,z=(g.rand(2)*2-1)*[rx,rz]
        if (abs(x)/rx)**p+(abs(z)/rz)**p<.74:sp.append((x,z))
    if n:   # a carpet of leaves, stems and layered heads
        sp=np.array(sp);k=26;b=np.repeat(sp,k,0)+g.randn(n*k,2)*.045;y=.05+.6*h[0]*g.rand(n*k);q=np.stack([b[:,0],y,b[:,1]],1);d=np.stack([g.randn(n*k),.9+.4*g.rand(n*k),g.randn(n*k)],1);many(m,'leafm',q,d,.085,.022,np.array(G)[g.randint(4,size=n*k)]*(.45+.9*(y/ (h[0]+.05)))[:,None],np.tile([0,1.,0],(n*k,1)),seed)
        for i,(x,z) in enumerate(sp):
            for r in range(3):
                X,Z=x+.06*g.randn(),z+.05*g.randn();H=h[0]+(h[1]-h[0])*g.rand();T(m,'leafm',[(x,.05,z),((x+X)/2,.05+H*.6,(z+Z)/2),(X,.05+H,Z)],.0022,3,(.10,.22,.06));c=np.array(cols[int(np.clip((x/rx+1)*len(cols)/2+.35*g.randn(),0,len(cols)-1))]);e=np.array([X,.05+H,Z])
                t=np.arange(15);el=np.where(t<8,.15,.75);aa=t*2.4;dd=np.stack([np.cos(aa)*np.cos(el),np.sin(el),np.sin(aa)*np.cos(el)],1);many(m,'petal',np.tile(e,(15,1)),dd,.036-.012*(t>=8),.022,np.tile(c,(15,1))*(.8+.3*g.rand(15,1)),np.tile([0,1.,.1],(15,1)),i);S(m,'petal',.007,tuple(e+[0,.004,0]),(.80,.58,.12),n=6)
    return m
def rosebush(C=((.72,.06,.10),(.82,.12,.15))):
    m=shrub('oak',.40,700,seed=5,ln=.07);g=rnd(2)
    for i in range(22):
        a=i*2.4;t=np.sqrt((i+.5)/22);o=M();[leaf(o,(0,0,0),k*2.4,1.25-.075*k,.030+.0016*k,.032,np.array(C[k%2])*(.7+.028*k),.55,'oval',3,-.3,mat='petal',ns=2) for k in range(13)];m.merge(o,(.42*t*np.cos(a),.70-.30*t*t,.42*t*np.sin(a)),rx=.5*t,ry=-a+pi/2)
    return m
def sunrow():
    m=M();g=rnd(1)
    for i in range(6):
        x=(i-2.5)*.27;z=.09*(-1)**i;H=1.35+.45*g.rand();T(m,'leafm',[(x,0,z),(x+.02,H*.5,z),(x,H,z+.05)],.011,6,(.18,.30,.08),k=6);[leaf(m,(x,H*(.18+.09*k),z),k*2.4,.35,.26-.012*k,.19,G[k%4],1.0,'heart',5,.15,ns=3) for k in range(8)]
        o=M();[leaf(o,(.055*np.cos(k*.349),0,.055*np.sin(k*.349)),k*.349,.15+.2*(k%2),.085,.03,(.96,.70-.1*(k%2),.07),.3,'lance',3,.1,mat='petal',ns=2) for k in range(18)];cy(o,'petal',.068,.02,(0,-.008,0),(.20,.11,.05),n=22);m.merge(o,(x,H,z+.06),rx=1.05,ry=.3*g.randn())
    return m
add7('Garden',[('toak','Oak tree','yard tree shade green big',OO(tree,5.6,1.75,'oak',1,2900,.15,nb=11)),('tmapl','Red maple','yard tree autumn fall red',OO(tree,4.6,1.35,'maple',2,2300,w=.16)),('tchry','Cherry blossom tree','yard tree spring pink flowering',OO(tree,4.0,1.40,'cherry',3,3200,.10,(.17,.10,.09),.10,.09)),('tappl','Apple tree','yard tree fruit orchard',OO(tree,3.4,1.15,'oak',4,2100,.09,ln=.13,w=.075,fruit=((.70,.06,.05),.042))),('tlemo','Lemon tree','yard tree fruit citrus mediterranean',OO(tree,2.6,.85,'oak',5,1700,.06,ln=.11,w=.05,fruit=((.93,.74,.08),.036))),('tplum','Purple plum tree','yard tree burgundy small',OO(tree,3.6,1.1,'plum',6,2000,ln=.13,w=.07)),('tgold','Golden ash','yard tree autumn fall yellow',OO(tree,4.8,1.3,'gold',7,2300,ln=.17,w=.075)),
 ('tbirc','Birch clump','yard tree white bark',birch),('tpine','Spruce','yard tree evergreen pine conifer',pinet),('tblue','Blue spruce','yard tree evergreen pine conifer silver',OO(pinet,3.6,1.15,'blue',24)),('tpalm','Palm tree','yard tree beach tropical',palmt),('tcypr','Italian cypress','yard tree evergreen mediterranean tall slim',OO(pinet,4.4,.36,'yew',40)),('twill','Weeping willow','yard tree',willow),
 ('shgre','Green shrub','yard bush plant',shrub),('shaza','Pink azalea','yard bush flowering plant',OO(shrub,'oak',.45,900,[(.90,.30,.52),(.95,.45,.62)],2)),('shfor','Forsythia','yard bush flowering spring yellow plant',OO(shrub,'lime',.5,700,[(.96,.80,.12),(.90,.70,.08)],3,1.05,nf=130)),('hydrb','Blue hydrangea','yard bush flowering plant',hydr),('hydrp','Pink hydrangea','yard bush flowering plant',OO(hydr,((.86,.46,.60),(.93,.62,.72),(.76,.34,.50)))),('hydrw','White hydrangea','yard bush flowering plant',OO(hydr,((.88,.90,.84),(.95,.95,.90),(.76,.80,.70)))),('roser','Red rose bush','yard flowering plant roses',rosebush),('rosew','White rose bush','yard flowering plant roses',OO(rosebush,((.90,.88,.80),(.96,.94,.88)))),('rosep','Pink rose bush','yard flowering plant roses',OO(rosebush,((.88,.48,.56),(.94,.62,.68)))),
 ('grasp','Pampas grass','yard ornamental plant tall',grasst),('grasr','Purple fountain grass','yard ornamental plant',OO(grasst,((.32,.09,.13),(.40,.13,.16),(.24,.06,.10)),.8,150,20)),('sunfr','Row of sunflowers','yard flowers garden tall',sunrow),
 ('flbed','Mixed flower bed','yard garden flowers border stone',flbed),('flbdr','Round rose and white bed','yard garden flowers circle stone',OO(flbed,.7,.7,[(.93,.93,.9),(.90,.45,.58)],3,40,p=2)),('flbdl','Lavender border','yard garden flowers purple stone',OO(flbed,1.4,.34,[(.45,.33,.68),(.52,.4,.75)],4,60,(.26,.40),p=5)),('flbdt','Tulip bed','yard garden flowers spring stone',OO(flbed,1.2,.45,[(.86,.16,.16),(.96,.78,.16),(.92,.48,.62)],5,50,(.24,.32),p=4)),
 ('mulch','Mulched bed','yard garden brown border stone empty',OO(flbed,1.0,.6,FL,6,0)),('ivyar','Boulder with moss','yard garden rock stone',lambda:(lambda m:(rock(m,(0,.30,0),.52,3,STN,.75),rock(m,(.45,.12,.2),.22,5),rock(m,(-.42,.10,.25),.18,8),crown(m,[(-.05,.52,-.1,.24)],160,LF['lime'],.04,.03,seed=2),m)[-1])(M()))])

# ---------- water
def koi(m,x,z,y,a,C,l=.26):
    o=M();u,v,F=grid(10,8);t=v;r=.036*np.sin(pi*t**.7)**.8+.002;p=u*2*pi;P=np.stack([r*np.cos(p)*.8,r*np.sin(p),(t-.5)*l+0*p],1);x_=.03*np.sin(t*5);P[:,0]+=x_;N=smooth(P,F);F=F if (N[:,1]*np.sin(p)).sum()>0 else F[:,::-1];c=np.where((np.sin(t*9+np.cos(p)*2)>.1)[:,None],np.array([.95,.95,.92]),np.array(C));o.add('gloss',P,F,np.stack([u,v],1),c,smooth(P,F));leaf(o,(.03*np.sin(5),0,.5*l),pi/2,0,.09,.07,C,.1,'heart',3,mat='petal',ns=2);m.merge(o,(x,y,z),ry=a)
def pondf(rx=1.3,rz=.9,seed=1,fall=False,fish=6,wob=.10):   # sunk into the lawn, stones all round
    m=M();o=oval(rx,rz,44,wob,seed);g=rnd(seed);n=len(o);q=o*.99;b=o*.62;P=[(x,.02,z) for x,z in q]+[(x,-.45,z) for x,z in b]+[(0,-.5,0)];F=[]
    for i in range(n):j=(i+1)%n;F+=[[i,j,n+i],[j,n+j,n+i],[n+i,n+j,2*n]]
    P=np.array(P);F=np.array(F);c=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F[c[:,1]<0]=F[c[:,1]<0][:,::-1];m.add('matte',P,F,P[:,[0,2]],np.where(P[:,1:2]>-.1,np.array([[.10,.10,.085]]),np.array([[.035,.05,.045]])),smooth(P,F))
    gon(m,'water',o*.985,-.075,-.07);[koi(m,rx*.5*np.cos(i*2.4)*(.4+.5*g.rand()),rz*.5*np.sin(i*2.4)*(.4+.5*g.rand()),-.12-.04*g.rand(),g.rand()*6,[(.90,.28,.05),(.92,.42,.08),(.85,.18,.06)][i%3]) for i in range(fish)]
    for i in range(7):
        a=i*2.4+1;r=.45+.4*g.rand();x,z=rx*r*.8*np.cos(a),rz*r*.8*np.sin(a);R=.075+.05*g.rand();w=np.linspace(.25,2*pi-.25,16);gon(m,'leafm',np.concatenate([[(x,z)],np.stack([x+R*np.cos(w+a),z+R*np.sin(w+a)],1)]),-.069,-.064,(.10+.05*g.rand(),.26,.07))
        if i in(1,4):[leaf(m,(x,-.055,z),k*.7,.5+.5*(k%2),.07,.032,(.95,.68,.80) if i==1 else (.95,.94,.90),.3,'lance',3,.3,mat='petal',ns=2) for k in range(9)]
    d=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(np.concatenate([o,o[:1]]),axis=0).T))]);k=int(d[-1]/.27);O_=np.concatenate([o,o[:1]])
    for i in range(k):s=(i+.5+.25*g.randn())*d[-1]/k;rock(m,(np.interp(s,d,O_[:,0])*1.05,.05,np.interp(s,d,O_[:,1])*1.05),.15+.05*g.rand(),seed*70+i,STN if i%3 else (.33,.32,.31),.62)
    for i in range(3):   # reeds
        a=2.3+i*.35;x,z=rx*1.02*np.cos(a),rz*1.02*np.sin(a);[leaf(m,(x+.05*g.randn(),0,z+.05*g.randn()),g.rand()*6,1.45,.5+.35*g.rand(),.02,G[j%4],.5,'grass',5,.3,ns=2) for j in range(18)]
    if fall:
        for i,(x,y,z,r) in enumerate(((-.5,.16,-1.05,.32),(.5,.16,-1.05,.32),(0,.2,-1.15,.36),(-.33,.46,-1.12,.25),(.33,.46,-1.12,.25),(0,.52,-1.25,.28),(-.24,.72,-1.18,.17),(.24,.72,-1.18,.17))):rock(m,(x,y,z),r,900+i,STN if i%2 else (.36,.35,.34),.7)
        B(m,'stone',.42,.05,.34,(0,.77,-1.0),(.40,.39,.37),r=.01,seg=.1);u,v,F=grid(16,8);P=np.stack([(u-.5)*(.32+.10*v),.80-.86*v**1.6,-.84+.14*np.sin(v*1.6)+.008*np.sin(u*34)],1);N=smooth(P,F);m.add('water',P,F,np.stack([u,v],1),(1,1,1),N);m.add('water',P-N*.006,F[:,::-1],np.stack([u,v],1),(1,1,1),-N)
    return m
def pool(o,dep=1.25,ladder=None,board=False,steps=None,rim=.34):   # an outline sunk into the ground, tiled, with a stone rim
    m=M();o=np.array(o,float);a2=np.sum(o[:,0]*np.roll(o[:,1],-1)-np.roll(o[:,0],-1)*o[:,1]);o=o if a2>0 else o[::-1];n=len(o);d=np.roll(o,-1,0)-np.roll(o,1,0);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;out=o+np.stack([d[:,1],-d[:,0]],1)*rim;T_=(.30,.62,.70)
    for i in range(n):
        j=(i+1)%n;a,b,A,B_=o[i],o[j],out[i],out[j]
        for mat,pts,nn,C in((('gloss',[(a[0],.03,a[1]),(b[0],.03,b[1]),(b[0],-.16,b[1]),(a[0],-.16,a[1])],None,(.16,.36,.46)),('matte',[(a[0],-.16,a[1]),(b[0],-.16,b[1]),(b[0],-dep,b[1]),(a[0],-dep,a[1])],None,T_),('stone',[(a[0],.045,a[1]),(b[0],.045,b[1]),(B_[0],.045,B_[1]),(A[0],.045,A[1])],(0,1,0),(.66,.63,.58)),('stone',[(A[0],.045,A[1]),(B_[0],.045,B_[1]),(B_[0],-.02,B_[1]),(A[0],-.02,A[1])],None,(.55,.53,.49)))):
            P=np.array(pts);F=np.array([[0,1,2],[0,2,3]]);q=np.cross(P[1]-P[0],P[2]-P[0]);c=np.array([o[:,0].mean(),0,o[:,1].mean()]);w=np.array(nn) if nn else (c-P.mean(0))*[1,0,1]*(1 if mat!='stone' else -1)
            if q@w<0:F=F[:,::-1];q=-q
            m.add(mat,P,F,P[:,[0,2]]*.6 if nn else np.stack([np.arange(4)%2*1.,P[:,1]],1),C,np.tile(q/(np.linalg.norm(q)+1e-9),(4,1)))
    gon(m,'matte',o,-dep-.02,-dep,(.36,.68,.75));gon(m,'water',o*.998,-.115,-.11);x0,z0=o.min(0);x1,z1=o.max(0)
    if ladder is not None:
        x,z,ry=ladder;q=M()
        for s in(-1,1):T(q,'steel',[(s*.22,-.75,.06),(s*.22,.1,.06),(s*.22,.66,.0),(s*.22,.72,-.2),(s*.22,.5,-.36),(s*.22,.03,-.38)],.02,8,k=8)
        [B(q,'steel',.44,.03,.07,(0,y,.06),r=.008) for y in(-.25,-.5,-.72)];m.merge(q,(x,0,z),ry=ry)
    if board:B(m,'enamel',.42,.05,2.4,(0,.52,z0-.55),(.86,.92,.94),r=.02,seg=.2);[T(m,'steel',[(s*.26,.04,z0-1.5),(s*.26,.5,z0-1.4),(s*.26,.95,z0-1.2),(s*.26,.95,z0-.5),(s*.26,.5,z0-.45),(s*.26,.04,z0-.4)],.018,8,k=6) for s in(-1,1)];B(m,'concr',.5,.42,.7,(0,.25,z0-1.0),(.8,.8,.78),r=.02,seg=.2)
    if steps:[B(m,'matte',steps,.26,.32,(x0+steps/2+.02 if 0 else 0,-.30-.26*i,z1-.17-.32*i),(.42,.72,.78),r=.01,seg=.3) for i in range(3)]
    return m
def rrect(w,d,r=.25,k=6):
    p=[]
    for a0,cx,cz in((0,w/2-r,d/2-r),(pi/2,-w/2+r,d/2-r),(pi,-w/2+r,-d/2+r),(3*pi/2,w/2-r,-d/2+r)):
        for t in np.linspace(0,pi/2,k):p.append((cx+r*np.cos(a0+t),cz+r*np.sin(a0+t)))
    q=[p[0]]
    for a in p[1:]+[p[0]]:
        l=np.hypot(a[0]-q[-1][0],a[1]-q[-1][1]);s=max(1,int(l/.7));q+=[(q[-1][0]*0+b0+(a[0]-b0)*i/s,b1+(a[1]-b1)*i/s) for b0,b1 in(q[-1],) for i in range(1,s+1)]
    return np.array(q[:-1])
def kidney(k=1.):a=np.linspace(0,2*pi,56,endpoint=False);r=1+.22*np.cos(2*a);return np.stack([k*2.6*r*np.cos(a),k*(1.55*r*np.sin(a)+.55*np.cos(a)**2*1.2)],1)
def agpool(R=1.85,h=1.1):   # round pool standing on the grass
    m=M();L(m,'enamel',[(R,0),(R+.02,.03),(R+.02,h-.03),(R,h)],n=48,C=(1,1,1));L(m,'plas',[(R+.09,h-.01),(R+.09,h+.035),(R-.05,h+.035),(R-.05,h-.01)],n=48,C=WHT);L(m,'matte',[(R-.02,h),(R-.02,.04),(0,.04)],n=48,C=(.30,.60,.72));cy(m,'water',R-.03,.006,(0,h-.14,0),n=48)
    for i in range(14):a=i*2*pi/14;B(m,'plas',.05,h,.10,((R+.05)*np.sin(a),h/2,(R+.05)*np.cos(a)),WHT,r=.012,seg=.3,ry=a)
    for s in(-1,1):T(m,'plas',[(s*.24,0,R+.95),(s*.24,h+.55,R+.18),(s*.24,h+.60,R),(s*.24,h+.55,R-.18),(s*.24,.1,R-.75)],.024,8,WHT,k=5)
    [B(m,'plas',.48,.03,.12,(0,.24+.27*i,R+.86-.15*i),WHT,r=.01) for i in range(4)];return m
def fount(tier=3):
    m=M();C=(.62,.60,.56);L(m,'stone',[(0,0),(.92,0),(.95,.05),(.86,.10),(.86,.34),(.94,.38),(.94,.44),(.78,.44),(.76,.16),(0,.14)],n=44,C=C);cy(m,'water',.77,.004,(0,.36,0),n=44);L(m,'stone',[(.20,.14),(.16,.24),(.09,.34),(.11,.62),(.14,.70),(.10,.78)],n=24,sm=3,C=C)
    y=.78
    for i in range(tier-1):
        R=(.52,.30,.18)[i];L(m,'stone',[(.06,y),(R*.6,y+.03),(R*.95,y+.13),(R,y+.16),(R*.95,y+.165),(R*.8,y+.10),(0,y+.07)],n=36,C=C);cy(m,'water',R*.92,.003,(0,y+.135,0),n=36);L(m,'water',[(R*1.10,(.37 if i==0 else y-.36)),(R*1.08,y-.1),(R*1.06,y+.10),(R*1.0,y+.16)],n=30);L(m,'stone',[(.05,y+.08),(.07,y+.2),(.045,y+.3),(.07,y+.42)],n=20,sm=3,C=C);y+=.42
    S(m,'stone',.07,(0,y+.05,0),C,n=16);[T(m,'water',[(0,y+.1,0),(.05*np.cos(a),y+.24,.05*np.sin(a)),(.13*np.cos(a),y+.2,.13*np.sin(a)),(.2*np.cos(a),y-.05,.2*np.sin(a))],.004,5,k=5) for a in np.arange(8)*pi/4];return m
P7=[('pondk','Koi pond','yard garden fish water stones',pondf),('pondl','Large fish pond','yard garden koi water stones',OO(pondf,2.1,1.4,4,fish=10,wob=.14)),('pondw','Pond with waterfall','yard garden koi fish water stones',OO(pondf,1.4,1.05,2,True,6)),
 ('poolr','Swimming pool','yard garden water swim rectangle in ground',OO(pool,rrect(7.0,3.6),1.35,(3.45,0,-pi/2),False,2.2)),('pooll','Lap pool','yard garden water swim long in ground',OO(pool,rrect(9.5,2.4),1.25,(4.70,0,-pi/2),False,1.6)),('poolk','Kidney pool','yard garden water swim curved in ground',OO(pool,kidney(),1.3,None)),('poold','Pool with diving board','yard garden water swim in ground',OO(pool,rrect(4.0,7.6),1.9,(1.95,1.4,-pi/2),True,2.4)),('poolp','Plunge pool','yard garden water swim small in ground',OO(pool,rrect(2.6,2.2,.12),1.2,None,False,1.2))]
SINK|={k[0] for k in P7}
add7('Water',P7+[('poola','Above-ground pool','yard garden water swim round',agpool,['#8fb8c4','#f4f2ec','#5d7468','#26374a','#d8cfc0']),('foun3','Tiered stone fountain','yard garden water',fount),('foun2','Small stone fountain','yard garden water',OO(fount,2))])
