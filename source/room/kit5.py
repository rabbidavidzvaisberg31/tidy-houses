"""Things for decks, patios and hallways. Same conventions as kit2.py; run through its namespace."""
def BW(m,mat,w,h,d,c,C=(1,1,1),**k):
    if max(w,h,d)>.2:k.setdefault('seg',.09)
    return B(m,mat,w,h,d,c,C,**k)
TK=(.93,.80,.64);TF=['#efece6','#d9d2c5','#6d7f92','#26374a','#8f9a8b','#5d7468','#c79a96','#e6c36a','#c8653f','#57524e'];BLK=(.05,.05,.055)
def slats(m,w,d,y,n,mat='oak',C=TK,t=.022,gap=.012,c=(0,0),along=True):   # boards side by side, running along x
    k=(d if along else w)/n
    B(m,mat,w-.02,.004,d-.02,(c[0],y-t/2+.004,c[1]),(.10,.07,.05),r=.001,seg=.09)   # a dark board under the gaps, so small things do not fall through
    for i in range(n):
        q=-((d if along else w)/2)+(i+.5)*k;BW(m,mat,w if along else k-gap,t,k-gap if along else d,(c[0],y,c[1]+q) if along else (c[0]+q,y,c[1]),C,r=.004,uvrot=along)
def cush(m,w,h,d,c,mat='linen',puff=.02,**k):BW(m,mat,w,h,d,c,r=min(.045,h*.42),seg=.05,puff=puff,wr=.004,**k)
def osofa(n=2,arm=(1,1)):
    m=M();w=.72*n+.16;D=.82
    for s in(-1,1):
        x=s*(w/2-.03)
        for z,h in((D/2-.03,.6),(-D/2+.03,.74)):BW(m,'oak',.055,h,.055,(x,h/2,z),TK,r=.006)
        BW(m,'oak',.075,.032,D+.02,(x,.615,0),TK,r=.008);BW(m,'oak',.03,.07,D-.1,(x,.28,0),TK,r=.004)
        for k in range(4):BW(m,'oak',.018,.3,.04,(x,.45,-.27+k*.18),TK,r=.003)
    for z in(-D/2+.03,D/2-.03):BW(m,'oak',w-.1,.075,.03,(0,.28,z),TK,r=.004,uvrot=True)
    slats(m,w-.1,D-.1,.31,7);[BW(m,'oak',w-.1,.05,.022,(0,y,-D/2+.03),TK,r=.004,uvrot=True) for y in(.44,.54,.64,.72)]
    for i in range(n):
        x=(i-(n-1)/2)*.73;cush(m,.71,.15,.70,(x,.40,.03));cush(m,.69,.42,.16,(x,.66,-.27),rx=-.17)
    return m
def adir():
    m=M();C=(1,1,1);W='enamel'
    for s in(-1,1):
        BW(m,W,.028,.5,.09,(s*.29,.25,.36),C,r=.005);BW(m,W,.026,.1,.98,(s*.255,.24,-.05),C,rx=.24,r=.005);BW(m,W,.13,.024,.78,(s*.325,.515,.04),C,r=.01);BW(m,W,.03,.14,.07,(s*.29,.44,.32),C,r=.004)
        BW(m,W,.028,.52,.07,(s*.27,.26,-.30),C,r=.005)
    for i in range(6):z=.36-.088*i;BW(m,W,.56,.02,.08,(0,.375-.022*i-.001*i*i,z),C,rx=.235,r=.005,uvrot=True)
    for i in range(7):
        x=(i-3)*.078;h=.86-.022*(i-3)**2;o=M();BW(o,W,.072,h,.018,(0,h/2,0),C,r=.008);m.merge(o,(x,.22,-.17),rx=-.42,rz=-.03*(i-3)*.6)
    BW(m,W,.6,.05,.022,(0,.52,-.345),C,rx=-.42,r=.004);BW(m,W,.5,.05,.022,(0,.82,-.475),C,rx=-.42,r=.004);return m
def otable(w=1.9,d=.95,h=.74,n=8,L_=(.08,.08)):
    m=M();slats(m,w,d-.12,h-.013,n,t=.026);[BW(m,'oak',w,.03,.06,(0,h-.015,s*(d/2-.03)),TK,r=.005,uvrot=True) for s in(-1,1)]
    for z in(-1,1):BW(m,'oak',w-.2,.07,.026,(0,h-.065,z*(d/2-.09)),TK,r=.004,uvrot=True)
    for x in(-1,1):
        BW(m,'oak',.026,.07,d-.2,(x*(w/2-.09),h-.065,0),TK,r=.004)
        for z in(-1,1):BW(m,'oak',L_[0],h-.03,L_[1],(x*(w/2-.09),(h-.03)/2,z*(d/2-.09)),TK,r=.007)
    return m
def ochair():
    m=M()
    for s in(-1,1):
        BW(m,'oak',.045,.64,.045,(s*.27,.32,.24),TK,r=.006);BW(m,'oak',.045,.92,.045,(s*.27,.46,-.27),TK,rx=-.1,r=.006);BW(m,'oak',.06,.026,.54,(s*.27,.65,0),TK,r=.008);BW(m,'oak',.024,.06,.48,(s*.27,.40,-.01),TK,r=.004)
    slats(m,.5,.5,.43,7);[BW(m,'oak',.5,.06,.02,(0,y,-.275-(y-.5)*.1),TK,r=.004,uvrot=True) for y in(.58,.68,.78,.88)];cush(m,.49,.05,.48,(0,.468,.0),puff=.012);return m
def obench(w=1.4):
    m=M();slats(m,w,.42,.45,6);[BW(m,'oak',.055,.86 if z<0 else .44,.055,(s*(w/2-.08),.43 if z<0 else .22,z),TK,r=.006) for s in(-1,1) for z in(-.19,.19)];[BW(m,'oak',.03,.05,.36,(s*(w/2-.08),.40,0),TK,r=.004) for s in(-1,1)]
    [BW(m,'oak',w-.1,.06,.024,(0,y,-.19),TK,r=.004,uvrot=True) for y in(.56,.85)];[BW(m,'oak',.045,.24,.014,(x,.705,-.19),TK,r=.003) for x in np.linspace(-w/2+.17,w/2-.17,12)]
    for s in(-1,1):BW(m,'oak',.055,.028,.46,(s*(w/2-.08),.65,.0),TK,r=.008);BW(m,'oak',.045,.2,.045,(s*(w/2-.08),.55,.19),TK,r=.005)
    return m
def picnic():
    m=M();slats(m,1.8,.74,.74,5,t=.035,gap=.01)
    for s in(-1,1):
        slats(m,1.8,.28,.45,2,t=.035,gap=.01,c=(0,s*.62))
    for x in(-.62,.62):
        BW(m,'oak',.04,.09,1.5,(x,.385,0),TK,r=.005);BW(m,'oak',.04,.09,.7,(x,.68,0),TK,r=.005)
        for s in(-1,1):BW(m,'oak',.04,.86,.09,(x+.041,.36,s*.44),TK,rx=-s*.48,r=.005)
    return m
def canopy(m,R,y0,h,n,mat,C1=None,val=.13,rib=True,c=(0,0)):   # a stretched umbrella top with a hanging edge, seen from above and below
    for i in range(n):
        a0=i*2*pi/n;a1=(i+1)*2*pi/n;u,v,F=grid(8,8);t=v;a=a0+(a1-a0)*u;e=np.cos(pi/n)/np.cos(a-(a0+a1)/2)*(1-.035*np.sin(pi*u));r=t*R*e;y=y0+h*(1-t**1.25)-.05*np.sin(pi*u)*t*(1-t)*2;P=np.stack([c[0]+r*np.cos(a),y,c[1]+r*np.sin(a)],1);N=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F if N[:,1].mean()>0 else F[:,::-1];C=(1,1,1) if C1 is None or i%2==0 else C1;UV=np.stack([(u-.5)*r*2*np.sin(pi/n),t*R],1)
        q=smooth(P,F);m.add(mat,np.concatenate([P,P-q*.003]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([UV,UV]),C,np.concatenate([q,-q]))
        if val:
            u,v,F=grid(8,2);a=a0+(a1-a0)*u;e=np.cos(pi/n)/np.cos(a-(a0+a1)/2)*(1-.035*np.sin(pi*u));dr=val*v*(1-.25*np.abs(np.sin(2*pi*u))*v);P=np.stack([c[0]+R*e*np.cos(a),y0-dr,c[1]+R*e*np.sin(a)],1);q=np.stack([np.cos(a),0*a,np.sin(a)],1);N=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F if (N*q[F[:,0]]).sum()>0 else F[:,::-1];m.add(mat,np.concatenate([P,P-q*.003]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([u,v*val],1)]*2),C,np.concatenate([q,-q]))
        if rib:T(m,'oak',[(c[0]+.03*np.cos(a0),y0+h-.05,c[1]+.03*np.sin(a0)),(c[0]+R*.55*np.cos(a0),y0+h*.5-.02,c[1]+R*.55*np.sin(a0)),(c[0]+R*.985*np.cos(a0),y0-.012,c[1]+R*.985*np.sin(a0))],.009,6,TK)
def umbp():
    m=M();cy(m,'black',.25,.05,(0,0,0),BLK,r2=.24,n=40);cy(m,'black',.035,.35,(0,.05,0),BLK);cy(m,'oak',.022,2.42,(0,.05,0),TK);canopy(m,1.45,2.06,.42,8,'linen');S(m,'oak',.03,(0,2.5,0),TK);[T(m,'oak',[(.03*np.cos(a),1.75,.03*np.sin(a)),(.78*np.cos(a),2.26,.78*np.sin(a))],.007,6,TK) for a in np.arange(8)*pi/4];cy(m,'oak',.045,.07,(0,1.72,0),TK);return m
def umbb():
    m=M();o=M();cy(o,'white',.016,2.0,(0,0,0));canopy(o,1.0,1.62,.36,8,'linen',(.99,.98,.95),val=.09,rib=False);S(o,'white',.022,(0,2.02,0));m.merge(o,(0,0,0),rz=.14);cy(m,'white',.16,.07,(0,0,0),r2=.12);return m
def grill():
    m=M();BW(m,'black',.62,.62,.5,(0,.43,0),BLK,r=.01);BW(m,'steel',.29,.52,.012,(-.15,.42,.254),r=.004);BW(m,'steel',.29,.52,.012,(.15,.42,.254),r=.004);[BW(m,'steel',.016,.3,.03,(s*.035,.44,.272),(.8,.8,.82),r=.006) for s in(-1,1)]
    BW(m,'steel',.66,.12,.54,(0,.80,0),r=.012);[(cy(m,'black',.026,.03,(x,.80,.27),BLK,rx=pi/2),BW(m,'white',.004,.018,.003,(x,.812,.302))) for x in(-.22,-.075,.075,.22)]
    u,v,F=grid(16,12);a=v*pi;P=np.stack([(u-.5)*.66,.86+.24*np.sin(a),.27*np.cos(a)],1);N=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F if (N*np.stack([0*a,np.sin(a),np.cos(a)],1)[F[:,0]]).sum()>0 else F[:,::-1];m.add('steel',P,F,np.stack([u,v],1),(.9,.9,.92))
    for s in(-1,1):slab_=[(0,0)]+[(.27*np.cos(b),.24*np.sin(b)) for b in np.linspace(0,pi,20)];Q=np.array([(s*.33,.86+y,z) for z,y in slab_]);f=np.array([(0,i,i+1) for i in range(1,20)]);nn=np.cross(Q[1]-Q[0],Q[5]-Q[0])[0]*s;m.add('black',Q,f if nn>0 else f[:,::-1],Q[:,1:],BLK,np.tile([s,0,0.],(len(Q),1)));BW(m,'steel',.34,.025,.46,(s*.51,.83,0),r=.006);BW(m,'black',.02,.03,.4,(s*.36,.80,0),BLK,r=.003)
    T(m,'steel',[(-.24,.93,.29),(-.24,.94,.325),(.24,.94,.325),(.24,.93,.29)],.011);cy(m,'steel',.034,.012,(0,1.0,.232),rx=1.0);[cy(m,'black',.055,.03,(sx*.25,.055,sz*.2),BLK,rz=pi/2) for sx in(-1,1) for sz in(-1,1)];return m
def kgrill():   # barrel charcoal grill on a cart
    m=M();E_='enamel';o=M();L(o,E_,[(0,0),(.20,0),(.225,.02),(.23,.05),(.23,.75),(.225,.78),(.20,.80),(0,.80)],n=44,sm=1);m.merge(o,(-.40,.83,0),rz=-pi/2);B(m,'steel',.79,.012,.012,(0,.83,.228),r=.004);B(m,'steel',.79,.012,.012,(0,.83,-.228),r=.004)
    cy(m,'black',.035,.20,(.27,1.02,-.03),BLK,n=24);cy(m,'black',.052,.012,(.27,1.23,-.03),BLK,n=24);T(m,'steel',[(-.15,.95,.20),(-.15,.96,.25),(.15,.96,.25),(.15,.95,.20)],.010,k=4);cy(m,'steel',.035,.008,(0,.975,.175),rx=.9)
    for x in(-.32,.32):[T(m,'black',[(x,.70,z*.55),(x,.05,z)],.014,4,BLK) for z in(-.24,.24)]
    BW(m,'oak',.74,.02,.44,(0,.27,0),r=.004,uvrot=True) if 'BW' in globals() else B(m,'oak',.74,.02,.44,(0,.27,0));BW(m,'oak',.26,.02,.40,(-.55,.82,0),r=.004,uvrot=True);[T(m,'black',[(-.41,.70,z),(-.66,.80,z)],.008,3,BLK) for z in(-.15,.15)]
    [cy(m,'black',.08,.03,(.335,.08,z),BLK,rz=-pi/2) for z in(-.24,.24)];return m
def firep():
    m=M();g=rnd(3)
    for j in range(3):
        for i in range(12):a=(i+.5*(j%2))*2*pi/12;o=M();BW(o,'stone',.265,.115,.17,(0,0,0),tuple(np.array([.62,.58,.53])*(.8+.35*g.rand())),r=.014,seg=.06,wr=.006,seed=i+j*12);m.merge(o,(.46*np.cos(a),.06+.12*j,.46*np.sin(a)),ry=-a+pi/2)
    cy(m,'soil',.37,.05,(0,.12,0));ring(m,'black',.375,.012,(0,.37,0),BLK)
    for i in range(6):a=i*1.05;T(m,'matte',[(.24*np.cos(a),.17,.24*np.sin(a)),(.02*np.cos(a),.36,.02*np.sin(a))],.034,8,(.10,.065,.045))
    for i in range(16):
        a=i*2.4;r=.13*np.sqrt(i/16);h=.2+.24*g.rand()*(1-r*3);b=(r*np.cos(a),.24,r*np.sin(a));leaf(m,b,a,1.45,h,.09,(1.,.42+.3*g.rand(),.09),.2+.3*g.rand(),'lance',7,.4,mat='glow',ns=3)
    [S(m,'glow',.03,(.12*np.cos(i*2.4),.2,.12*np.sin(i*2.4)),(1,.25,.04)) for i in range(7)];return m
def pergo(w=3.0,d=2.4,h=2.45):
    m=M()
    for x in(-1,1):
        for z in(-1,1):BW(m,'oak',.11,h-.16,.11,(x*(w/2-.15),(h-.16)/2,z*(d/2-.15)),TK,r=.008);BW(m,'oak',.17,.1,.17,(x*(w/2-.15),.05,z*(d/2-.15)),TK,r=.01)
        for z in(-1,1):BW(m,'oak',.05,.05,.5,(x*(w/2-.15),h-.35,z*(d/2-.36)),TK,rx=z*.78,r=.005)
    for z in(-1,1):[BW(m,'oak',w,.15,.04,(0,h-.12,z*(d/2-.15)+k*.075),TK,r=.006,uvrot=True) for k in(-1,1)]
    for i in range(9):BW(m,'oak',.045,.12,d+.1,((i-4)*(w-.25)/8,h-.04,0),TK,r=.006)
    for i in range(7):BW(m,'oak',w,.03,.045,(0,h+.034,(i-3)*(d-.15)/6),TK,r=.004,uvrot=True)
    return m
def hottub():
    m=M();w=1.9
    for ry in range(4):
        for i in range(17):o=M();BW(o,'oak',w/17-.006,.78,.03,((i-8)*w/17,.42,w/2),TK,r=.005);m.merge(o,(0,0,0),ry=ry*pi/2)
    for ry in range(4):o=M();BW(o,'plas',w+.06,.07,.24,(0,.845,w/2-.09),(.86,.87,.87),r=.03,seg=.05);m.merge(o,(0,0,0),ry=ry*pi/2)
    for ry in range(4):o=M();quad(o,'plas',w-.36,.7,(0,.52,-(w/2-.2)),(.75,.82,.85));m.merge(o,(0,0,0),ry=ry*pi/2);[cy(m,'steel',.03,.01,(.6*np.cos(ry*pi/2+k)*1.2,.62,.6*np.sin(ry*pi/2+k)*1.2)) for k in()]
    BW(m,'water',w-.36,.01,w-.36,(0,.76,0),r=.002,seg=.1);BW(m,'black',w-.02,.05,w-.02,(0,.025,0),BLK,r=.005);[cush(m,.34,.1,.09,(s*.45,.90,-w/2+.2),'plas',C=(.25,.3,.34)) for s in(-1,1)];BW(m,'black',.16,.012,.08,(.6,.885,w/2-.09),BLK,r=.004);return m
FL=[(.86,.23,.25),(.95,.78,.2),(.93,.93,.9),(.62,.3,.7),(.95,.5,.62)]
def blooms(m,x0,x1,z0,z1,y,n,seed,cols=FL,h=(.16,.32),lf=2):
    g=rnd(seed)
    for i in range(n):
        x=x0+(x1-x0)*g.rand();z=z0+(z1-z0)*g.rand();H=h[0]+(h[1]-h[0])*g.rand();a=g.rand()*6.28;t=(x+.03*np.cos(a),y+H,z+.03*np.sin(a));T(m,'leafm',[(x,y,z),((x+t[0])/2,y+H*.6,(z+t[2])/2),t],.0022,4,(.12,.26,.07));c=cols[g.randint(len(cols))]
        o=M();[leaf(o,(0,0,0),k*.9+j*.45,.35+.45*j,.040-.010*j,.024,np.array(c)*(1-.1*j),.6,'oval',4,.1,mat='petal',ns=2) for j in(0,1) for k in range(7-3*j)];S(o,'petal',.008,(0,.006,0),(.85,.62,.12),n=8);m.merge(o,t,rx=.7*g.rand(),rz=.8*(g.rand()-.5))
        for k in range(lf):leaf(m,(x,y+H*.12*(k+1),z),a+k*2.4,.9,.11+.05*g.rand(),.032,G[g.randint(4)],1.1,'lance',4,ns=2)
def fbox(w=1.0,mat='oak',C=TK,seed=2,cols=FL,d=.3,h=.34):
    m=M();[BW(m,mat,w,h/3-.004,.022,(0,h/6+i*h/3,s*(d/2-.011)),C,r=.004,uvrot=True) for i in range(3) for s in(-1,1)];[BW(m,mat,.022,h/3-.004,d-.044,(s*(w/2-.011),h/6+i*h/3,0),C,r=.004) for i in range(3) for s in(-1,1)];[BW(m,mat,.04,h+.02,.04,(sx*(w/2-.01),h/2+.01,sz*(d/2-.01)),C,r=.004) for sx in(-1,1) for sz in(-1,1)];BW(m,'soil',w-.05,.01,d-.05,(0,h-.05,0),r=.002);blooms(m,-w/2+.07,w/2-.07,-d/2+.06,d/2-.06,h-.05,int(62*w),seed,cols);return m
def raisedb():   # vegetable bed: lettuces, tomatoes on canes
    m=fbox(1.5,d=.8,h=.42,cols=[(.93,.93,.9)],seed=9);m.p.pop('petal',None);m.p.pop('leafm',None);g=rnd(5)
    for i in range(5):
        x=-.6+i*.3
        for k in range(16):leaf(m,(x,.37,.22),k*2.4,1.25-.06*k,.12+.004*k,.12,(.30+.1*g.rand(),.48,.14),.9,'oval',5,.2,ns=3)
    for i in range(4):
        x=-.54+i*.36;cy(m,'bamboo',.007,.95,(x,.36,-.2));T(m,'leafm',[(x+.012,.36,-.19),(x-.01,.8,-.19),(x+.01,1.2,-.19)],.005,5,(.14,.28,.08))
        for k in range(13):leaf(m,(x,.46+.058*k,-.19),k*2.4,.5,.17-.005*k,.09,G[k%4],1.1,'fiddle',5,.2,ns=3)
        for k in range(6):S(m,'enamel',.024,(x+.055*np.cos(k*2.4),.55+.1*k,-.19+.055*np.sin(k*2.4)),(.80,.10,.06) if k<4 else (.6,.6,.15),n=14)
    return m
def boxball(k=1):
    m=M();pot(m,.2,.34,'stone',(.8,.78,.74));g=rnd(1);B0=np.array([0,.58,0]);S(m,'leafm',.22,tuple(B0),(.05,.13,.04))
    for i in range(1300):y=1-2*(i+.5)/1300;r=np.sqrt(1-y*y);a=i*2.39996;d=np.array([r*np.cos(a),y,r*np.sin(a)]);leaf(m,tuple(B0+d*(.215+.02*g.rand())),a+g.rand(),np.arcsin(y)+.6*(g.rand()-.5),.034,.02,G[g.randint(4)],.5,'oval',2,.2,ns=2)
    return m
def topiary():
    m=M();pot(m,.2,.36,'stone',(.8,.78,.74));g=rnd(1);H=1.25;L(m,'leafm',[(0,.36),(.20,.38),(.17,.7),(.02,.36+H-.05),(0,.36+H-.04)],C=(.05,.13,.04),n=20)
    for i in range(2000):t=1-np.sqrt((i+.5)/2000);R=.23*(1-t)+.012;a=i*2.39996;leaf(m,(R*np.cos(a),.38+t*H,R*np.sin(a)),a+g.rand()-.5,.35+.6*g.rand(),.042,.022,G[g.randint(4)],.5,'oval',2,.2,ns=2)
    return m
def surfb():
    m=M();u,v,F=grid(24,10);t=v;W=.27*np.sin(pi*np.clip(t*.94+.03,0,1)**.86)**.62;x=(u*2-1)*W;y=t*2.05;th=.028*np.sqrt(np.clip(1-(u*2-1)**4,0,1))*np.sin(pi*np.clip(t,.02,.98))**.4;z=.06*(t-.5)**2*4*(t>.5)+.02*(t-.5)**2
    st=np.where(np.abs(x)<.012,.35,1)[:,None]*np.where(((t>.60)&(t<.64)|(t>.67)&(t<.69))[:,None],np.array([[.25,.45,.6]]),np.array([[1,1,1.]]))
    for s in(1,-1):P=np.stack([x,y,z+s*th],1);n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);f=F if n[:,2].mean()*s>0 else F[:,::-1];m.add('gloss' if 'gloss' in() else 'enamel',P,f,np.stack([u,v],1),st,smooth(P,f))
    [BW(m,'black',.006,.12,.09,(k*.09,.2,-.06),BLK,rx=.4,r=.002) for k in(-1,0,1)];o=M();o.merge(m,(0,.02,0),rx=-.13);return o
def cooler():
    m=M();BW(m,'enamel',.6,.3,.36,(0,.17,0),r=.03,seg=.06);BW(m,'white',.62,.07,.38,(0,.355,0),r=.025,seg=.06);T(m,'white',[(-.31,.3,0),(-.34,.42,.0),(-.3,.47,0),(.3,.47,0),(.34,.42,0),(.31,.3,0)],.011,k=4);BW(m,'steel',.05,.05,.012,(0,.31,.186),r=.004);[cy(m,'steel',.02,.02,(s*.315,.3,0),rz=pi/2) for s in(-1,1)];return m
def birdb():
    m=M();C=(.78,.75,.70);L(m,'stone',[(0,0),(.2,0),(.2,.05),(.15,.08),(.085,.14),(.07,.3),(.085,.55),(.12,.62),(.3,.68),(.34,.74),(.33,.755),(.31,.75),(.2,.71),(0,.70)],C=C,n=44,sm=0);cy(m,'water',.29,.004,(0,.728,0),n=40)
    for a,q in((.4,.3),(2.6,-.5)):
        x,z=.325*np.cos(a),.325*np.sin(a);S(m,'matte',.03,(x,.79,z),(.36,.22,.15),sx=1.3);S(m,'matte',.02,(x+.03*np.cos(q),.82,z+.02),(.42,.26,.17));leaf(m,(x-.03,.79,z),pi,.1,.07,.025,(.22,.15,.11),.1,'blade',3,mat='matte')
    return m
def heater():
    m=M();cy(m,'steel',.23,.03,(0,0,0),n=40);cy(m,'steel',.17,.62,(0,.03,0),n=40);cy(m,'steel',.032,1.2,(0,.65,0));cy(m,'glow',.085,.2,(0,1.85,0),(1.,.36,.1),n=32);cy(m,'steel',.09,.03,(0,1.83,0));cy(m,'steel',.09,.02,(0,2.05,0));L(m,'steel',[(0,2.17),(.12,2.15),(.4,2.08),(.41,2.09),(.12,2.17),(0,2.2)],n=48);return m
def spole():   # festoon lights strung between two poles
    m=M();w=3.0;[(cy(m,'black',.02,2.4,(s*w/2,0,0),BLK),cy(m,'black',.16,.05,(s*w/2,0,0),BLK,n=36)) for s in(-1,1)];x=np.linspace(-w/2,w/2,31);y=2.36-.32*(1-(x/(w/2))**2);T(m,'black',list(zip(x,y,0*x)),.004,5,BLK)
    for i in range(1,30,3):cy(m,'black',.012,.035,(x[i],y[i]-.05,0),BLK);S(m,'glow',.024,(x[i],y[i]-.075,0),sy=1.2,n=14)
    return m
def slounge():   # poolside chaise
    m=M();[BW(m,'oak',.045,.05,1.95,(s*.31,.27,0),TK,r=.006) for s in(-1,1)];[BW(m,'oak',.05,.27,.05,(s*.31,.135,z),TK,r=.006) for s in(-1,1) for z in(-.62,.88)];slats(m,.6,1.25,.30,13,c=(0,.33));cush(m,.62,.08,1.24,(0,.345,.34),puff=.012);o=M();slats(o,.6,.72,0,8,c=(0,-.36));cush(o,.62,.08,.74,(0,.045,-.37),puff=.012);cush(o,.4,.08,.2,(0,.11,-.6),puff=.02);m.merge(o,(0,.30,-.28),rx=.72);BW(m,'oak',.6,.03,.04,(0,.3,-.93),TK,r=.004);T(m,'oak',[(0,.28,-.9),(0,.62,-.74)],.014,6,TK);return m
def cornh():
    m=M();o=M();BW(o,'enamel',.61,.022,1.2,(0,0,0),r=.004);cy(o,'black',.078,.003,(0,.0115,-.37),BLK,n=40);[BW(o,'oak',.02,.09,1.18,(s*.29,-.05,0),TK,r=.003) for s in(-1,1)];m.merge(o,(0,.2,0),rx=.18);[BW(m,'oak',.05,.26,.03,(s*.27,.13,-.54),TK,r=.004) for s in(-1,1)]
    for i,(x,z,c) in enumerate(((.05,.2,(.7,.16,.14)),(-.14,.02,(.7,.16,.14)),(.16,-.1,(.13,.25,.45)),(.42,.5,(.13,.25,.45)))):BW(m,'canvas',.15,.03,.15,(x,.236+z*-.182 if i<3 else .018,z),c,ry=i*.7,rx=.18 if i<3 else 0,r=.013,seg=.03,puff=.012)
    return m
def trellis():
    m=M();[BW(m,'oak',.022,1.75,.016,(x,.875,-.1),TK,r=.003) for x in np.linspace(-.42,.42,7)];[BW(m,'oak',.92,.022,.016,(0,y,-.085),TK,r=.003,uvrot=True) for y in np.linspace(.45,1.7,8)];b=fbox(1.0,cols=[(.95,.94,.9)],seed=7);b.p.pop('petal',None);b.p.pop('leafm',None);m.merge(b,(0,0,.04));g=rnd(4)
    for i in range(9):
        x=-.4+i*.1;p=curve([(x,.3,.02),(x+.05*np.sin(i),.8,-.07),(x+.1*np.sin(i*2.),1.2,-.07),(x+.12*np.cos(i*3.),1.55+.15*np.sin(i),-.07)],10);tube(m,'leafm',p,.004,5,(.2,.2,.08))
        for k in range(26):q=p[int((k+.5)/26*(len(p)-1))];leaf(m,q,k*2.4+i,.35-.5*g.rand(),.07+.03*g.rand(),.05,G[g.randint(4)],.9,'oval',4,.2,ns=2)
        for k in range(9):
            q=p[int((k+1)/10*(len(p)-1))]
            for j in range(6):leaf(m,(q[0]+.03*np.sin(k*3),q[1],q[2]+.035),j*1.05,.55,.05,.042,(.86,.28,.48),.6,'oval',3,.1,mat='petal',ns=2)
    return m
def cons(w=1.2,d=.3):   # slim hallway table
    m=M();BW(m,'oak',w,.03,d,(0,.80,0),r=.005,uvrot=True);BW(m,'oak',w-.12,.022,d-.05,(0,.22,0),r=.004,uvrot=True);[BW(m,'black',.022,.785,.022,(sx*(w/2-.05),.3925,sz*(d/2-.03)),BLK,r=.003) for sx in(-1,1) for sz in(-1,1)];[BW(m,'black',.018,.018,d-.06,(s*(w/2-.05),.20,0),BLK,r=.002) for s in(-1,1)];return m
def ledge(w=1.2):
    m=M();BW(m,'oak',w,.02,.1,(0,0,.05),r=.003,uvrot=True);BW(m,'oak',w,.08,.016,(0,.03,.008),r=.003,uvrot=True);BW(m,'oak',w,.03,.012,(0,.015,.096),r=.003,uvrot=True);return m
def gallery():   # five framed pictures in a row for a long wall
    m=M()
    for i,(p,w,h,y) in enumerate((('pic_tree',.34,.44,.02),('pic_art0',.44,.34,-.05),('pic_sea',.42,.56,.0),('pic_art2',.34,.44,.05),('pic_hills',.44,.34,-.03))):
        x=(i-2)*.54;[BW(m,'black',.018,h+.036,.022,(x+s*(w/2+.009),y,.011),BLK,r=.002) for s in(-1,1)];[BW(m,'black',w,.018,.022,(x,y+s*(h/2+.009),.011),BLK,r=.002) for s in(-1,1)];BW(m,'paper',w,h,.008,(x,y,.008),(1.02,1.02,1.));quad(m,p,w-.12,h-.12,(x,y,.0126),uv=1)
    return m
KIT5=[(*a,'f',g,f,t) for g,l in (('Seating',[('osofa','Outdoor loveseat','patio deck garden couch sofa teak',osofa,TF),('osofa3','Outdoor sofa','patio deck garden couch teak',O(osofa,n=3),TF),('olounge','Outdoor armchair','patio deck garden chair teak',O(osofa,n=1),TF),('adir','Adirondack chair','patio deck garden wood chair beach',adir,['#f4f2ec','#26374a','#5d7468','#c8453c','#8fb8c4','#e6c36a','#6b4a33','#17171a']),('ochair','Outdoor dining chair','patio deck garden teak',ochair,TF),('obench','Garden bench','patio deck outdoor hallway teak seat',obench,None),('slounge','Pool lounger','patio deck outdoor sun chaise',slounge,TF)]),
 ('Tables',[('odine','Outdoor dining table','patio deck garden teak',otable,None),('ocoff','Outdoor coffee table','patio deck garden teak low',O(otable,w=1.05,d=.6,h=.38,n=5,L_=(.06,.06)),None),('oside','Outdoor side table','patio deck garden teak small',O(otable,w=.48,d=.48,h=.46,n=4,L_=(.045,.045)),None),('picnic','Picnic table','patio deck garden outdoor bench',picnic,None),('hcons','Slim hallway table','console entry hall narrow',cons,None)]),
 ('Stuff',[('umbp','Patio umbrella','deck garden outdoor shade parasol',umbp,TF),('umbb','Beach umbrella','patio deck outdoor shade parasol',umbb,['#4f95a3','#c8453c','#e6c36a','#3a4659','#dd7d99']),('grill','Gas grill','patio deck outdoor barbecue bbq cooking',grill,None),('kgrill','Barrel charcoal grill','patio deck outdoor barbecue bbq cooking',kgrill,['#17171a','#9c2b2b','#26374a','#5d7468']),('pergo','Pergola','patio deck garden outdoor shade gazebo',pergo,None),('hottub','Hot tub','patio deck outdoor spa',hottub,None),('surfb','Surfboard','beach outdoor garage sport',surfb,['#f4f2ec','#8fb8c4','#e6c36a','#e8a9b6','#a9d3cf']),('cooler','Cooler','patio beach outdoor picnic ice',cooler,['#c8453c','#3f74a8','#5d7468','#e8a9b6','#e6c36a']),('birdb','Bird bath','garden patio outdoor',birdb,None),('cornh','Cornhole game','patio outdoor garden beanbag toss kids sport',cornh,['#8fb8c4','#f4f2ec','#26374a','#c8453c'])]),
 ('Plants',[('fbox','Flower box','garden patio deck outdoor planter flowers',fbox,None),('fbox2','Long flower box','garden patio deck outdoor planter flowers',O(fbox,w=1.7,seed=6),None),('fboxl','Lavender box','garden patio deck outdoor planter purple flowers',O(fbox,w=1.0,seed=4,cols=[(.45,.33,.68),(.52,.4,.75)]),None),('raisedb','Vegetable garden bed','garden patio deck outdoor tomato lettuce raised',raisedb,None),('boxball','Boxwood ball','garden patio deck outdoor bush topiary',boxball,None),('topiary','Cone topiary','garden patio deck outdoor bush tree entry',topiary,None),('trellis','Climbing roses','garden patio deck outdoor trellis flowers',trellis,None)]),
 ('Lamps',[('firep','Fire pit','patio deck outdoor garden campfire',firep,None),('heater','Patio heater','deck outdoor garden warm',heater,None),('spole','String lights on poles','patio deck outdoor garden festoon party',spole,None)])) for i,n,w,f,t in l for a in((i,n,w),)]+[('ledge','Picture ledge','hallway wall shelf frames','w','Storage',ledge,None),('gallry','Row of five pictures','hallway wall art frames gallery','w','Wall art',gallery,None)]
LAMP.update(firep=(0,1.5),heater=(0,1.1),spole=(0,2.2))
