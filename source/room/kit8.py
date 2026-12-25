"""Yard structures, tools, lights, driveway, roof things and fences (runs in kit7's namespace)."""
KIT7=[]
def X(m,mat,w,h,d,c,C=(1,1,1),r=.005,**k):   # a plain board or block, light to draw
    k.setdefault('seg',max(.25,max(w,h,d)/5));K.B(m,mat,w,h,d,c,C,r=min(r,min(w,h,d)*.45),rs=1,**k);return m
def bar7(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a)+b)/2),b],r,n,C)
def beam(m,mat,a,b,w,t,C=(1,1,1)):   # a square board from one point to another
    a,b=np.array(a,float),np.array(b,float);d=b-a;l=np.linalg.norm(d);d/=l;s=np.cross([0,1,0],d);s=np.array([1.,0,0]) if np.linalg.norm(s)<1e-3 else s/np.linalg.norm(s);u=np.cross(d,s);c=[a+s*x*w/2+u*y*t/2 for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];e=[p+d*l for p in c];P=[];F=[];N=[];U=[]
    for i in range(4):j=(i+1)%4;q=[c[i],c[j],e[j],e[i]];k=len(P);P+=q;n=np.cross(q[1]-q[0],q[3]-q[0]);n/=np.linalg.norm(n);N+=[n]*4;F+=[[k,k+1,k+2],[k,k+2,k+3]];U+=[(0,0),(.1,0),(.1,l),(0,l)]
    for q,n in((c[::-1],-d),(e,d)):k=len(P);P+=list(q);N+=[n]*4;F+=[[k,k+1,k+2],[k,k+2,k+3]];U+=[(0,0),(.1,0),(.1,.1),(0,.1)]
    return m.add(mat,np.array(P),np.array(F),np.array(U),C,np.array(N))
def sheet7(m,mat,pts,C=(1,1,1),t=.02,k=1.):   # a flat four-cornered panel with thickness (roof slopes and the like)
    p=np.array(pts,float);n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);n=n if n[1]>=0 else -n;a=p[1]-p[0];a/=np.linalg.norm(a);b=np.cross(n,a);uv=lambda q:np.stack([(q-p[0])@a*k,(q-p[0])@b*k],1)
    for s in(1,-1):
        q=p+n*t/2*s;F=np.array([[0,i,i+1] for i in range(1,len(p)-1)]);f=np.cross(q[1]-q[0],q[2]-q[0])@n*s;m.add(mat,q,F if f>0 else F[:,::-1],uv(q),C,np.tile(n*s,(len(p),1)))
    for i in range(len(p)):
        j=(i+1)%len(p);q=np.array([p[i]-n*t/2,p[j]-n*t/2,p[j]+n*t/2,p[i]+n*t/2]);w=np.cross(q[1]-q[0],q[3]-q[0]);w/=np.linalg.norm(w);F=np.array([[0,1,2],[0,2,3]]);o=(q.mean(0)-p.mean(0))@w
        m.add(mat,q,F if o>0 else F[:,::-1],np.array([(0,0),(.1,0),(.1,.02),(0,.02)]),C,np.tile(w*np.sign(o),(4,1)))
    return m
def shing(m,x0,x1,y0,z0,y1,z1,C=(.22,.21,.21),n=None,mat='matte'):   # courses of shingles up a slope from (y0,z0) to (y1,z1)
    l=np.hypot(y1-y0,z1-z0);n=n or int(l/.16);g=rnd(3);u=np.array([y1-y0,z1-z0])/l;nn=np.array([abs(z1-z0),-(y1-y0)*np.sign(z1-z0)])/l
    for i in range(n):
        k=int((x1-x0)/.28);e=np.linspace(x0,x1,k+1);o=.14*(i%2)
        for j in range(k+(i%2)):
            a=max(x0,x0+j*(x1-x0)/k-o);b=min(x1,a+(x1-x0)/k if j or not i%2 else x0+(x1-x0)/k-o)-.006
            if b-a<.02:continue
            q=[];[q.append((x,y0+u[0]*s*l/n+nn[0]*h,z0+u[1]*s*l/n+nn[1]*h)) for x,s,h in((a,i,.030),(b,i,.030),(b,i+1.05,.016),(a,i+1.05,.016))];P=np.array(q);f=np.cross(P[1]-P[0],P[2]-P[0]);w=np.array([0,nn[0],nn[1]]);F=np.array([[0,1,2],[0,2,3]]);F=F if f@w>0 else F[:,::-1];m.add(mat,P,F,P[:,[0,2]],np.array(C)*(.8+.4*g.rand()),np.tile(w,(4,1)))
            P=np.array([q[0],q[1],(q[1][0],q[1][1]-nn[0]*.022,q[1][2]-nn[1]*.022),(q[0][0],q[0][1]-nn[0]*.022,q[0][2]-nn[1]*.022)]);w=np.array([0,-u[0],-u[1]]);f=np.cross(P[1]-P[0],P[2]-P[0]);m.add(mat,P,F[:] if (f@w>0)==(F[0][1]==1) else F[:,::-1],P[:,[0,2]],np.array(C)*.6,np.tile(w,(4,1)))
def gable(m,w,d,h0,h1,ov=.15,C=(.22,.21,.21),deck=TK):   # two shingled slopes, ridge along x
    k=(h1-h0)/(d/2);e=d/2+ov
    for s in(-1,1):
        q=[(-w/2-ov,h1,0),(w/2+ov,h1,0),(w/2+ov,h1-k*e,s*e),(-w/2-ov,h1-k*e,s*e)];sheet7(m,'oak',q,deck,.03);shing(m,-w/2-ov,w/2+ov,h1-k*e,s*e,h1,0,C)
    X(m,'matte',w+2*ov+.01,.03,.16,(0,h1+.03,0),np.array(C)*.8)
def clad(m,w,h,c,mat='shiplap',C=(1,1,1),t=.03,ry=0,k=.12):   # a boarded wall centred at c, its bottom at c.y
    o=M();n=max(1,round(w/k))
    for i in range(n):X(o,mat,w/n-.006,h,t,((i+.5)*w/n-w/2,h/2,0),C,seg=9)
    m.merge(o,c,ry=ry)
def shed(w=2.4,d=1.8,h=1.95,wall='oak',C=(.80,.74,.66),R=(.16,.17,.18),trim=WHT,DC=(.20,.28,.30),win=True):
    m=M();X(m,'concr',w+.1,.10,d+.1,(0,.05,0),(.75,.75,.73));y=.10;dw=1.0
    for s in(-1,1):clad(m,(w-dw)/2,h,(s*(w+dw)/4,y,d/2-.02),wall,C)
    clad(m,dw,h-1.78,(0,y+1.78,d/2-.02),wall,C);clad(m,w,h,(0,y,-d/2+.02),wall,C)
    for s in(-1,1):
        clad(m,d-.06,h,(s*(w/2-.02),y,0),wall,C,ry=s*pi/2);n=12
        for i in range(n):q=(i+.5)/n*2-1;H=.62*(1-abs(q));X(m,wall,.03,H,d/n-.005,(s*(w/2-.02),y+h+H/2,q*d/2),C,seg=9)
        [X(m,'enamel',.07,h,.07,(s*w/2,y+h/2,z*d/2),trim) for z in(-1,1)]
    gable(m,w,d,y+h,y+h+.62,.16,R)
    for s in(-1,1):   # double doors with a cross
        X(m,'enamel',dw/2-.01,1.74,.04,(s*dw/4,y+.88,d/2),DC);[X(m,'enamel',dw/2-.03,.07,.02,(s*dw/4,y+q,d/2+.026),trim) for q in(.06,.88,1.70)];[X(m,'enamel',.07,1.74,.02,(s*dw/4+e*(dw/4-.045),y+.88,d/2+.026),trim) for e in(-1,1)];beam(m,'enamel',(s*.04,y+.1,d/2+.03),(s*(dw/2-.05),y+.84,d/2+.03),.02,.06,trim);cy(m,'black',.012,.09,(s*.06,y+.86,d/2+.06),BLK)
        X(m,'enamel',.07,1.84,.05,(s*(dw/2+.03),y+.92,d/2+.01),trim)
    X(m,'enamel',dw+.2,.08,.05,(0,y+1.82,d/2+.01),trim)
    if win:
        for s in(-1,1):
            x=s*(w+dw)/4;ww=min(.42,(w-dw)/2-.16);X(m,'clear',ww,.5,.012,(x,y+1.25,d/2+.004));[X(m,'enamel',ww+.1,.05,.04,(x,y+1.25+q*.27,d/2+.01),trim) for q in(-1,1)];[X(m,'enamel',.05,.56,.04,(x+q*(ww/2+.02),y+1.25,d/2+.01),trim) for q in(-1,1)];X(m,'enamel',.02,.5,.02,(x,y+1.25,d/2+.012),trim);X(m,'enamel',ww,.02,.02,(x,y+1.25,d/2+.012),trim)
            o=X(X(M(),'oak',ww+.06,.13,.16,(0,.065,0),DC),'soil',ww+.02,.01,.12,(0,.13,0));blooms(o,-ww/2,ww/2,-.05,.05,.12,9,3+s,h=(.08,.18),lf=2);m.merge(o,(x,y+.80,d/2+.10))
    return m
def greenh(w=2.0,d=2.8,h=1.7):
    m=M();X(m,'brick',w,.32,.10,(0,.16,-d/2+.05));[X(m,'brick',.10,.32,d,(s*(w/2-.05),.16,0)) for s in(-1,1)];[X(m,'brick',w/2-.42,.32,.10,(s*(w/4+.21),.16,d/2-.05)) for s in(-1,1)];H=h+.55;C=(.10,.20,.16)
    for s in(-1,1):
        n=5
        for i in range(n+1):z=-d/2+i*d/n;X(m,'enamel',.035,h-.3,.035,(s*(w/2-.03),.32+(h-.32)/2,z),C);beam(m,'enamel',(s*(w/2-.03),h,z),(0,H,z),.03,.03,C)
        X(m,'enamel',.04,.04,d,(s*(w/2-.03),h,0),C);sheet7(m,'clear',[(s*(w/2-.03),h+.02,-d/2),(s*(w/2-.03),h+.02,d/2),(0,H+.02,d/2),(0,H+.02,-d/2)],t=.006);X(m,'clear',.006,h-.32,d,(s*(w/2-.03),.32+(h-.32)/2,0))
        for z in(-1,1):   # ends: glass between posts, open door at the front
            for x in(.42,w/2-.03):top=h+(H-h)*(1-x/(w/2));X(m,'enamel',.035,top-.0,.035,(s*x,top/2,z*(d/2)),C)
            sheet7(m,'clear',[(s*.42,.32,z*d/2),(s*(w/2-.03),.32,z*d/2),(s*(w/2-.03),h,z*d/2),(s*.42,h+(H-h)*(1-.42/(w/2)),z*d/2)],t=.006)
    X(m,'enamel',.05,.05,d+.04,(0,H,0),C);[X(m,'enamel',w,.04,.04,(0,h,z*d/2),C) for z in(-1,1)];sheet7(m,'clear',[(-.42,.32,-d/2),(.42,.32,-d/2),(.42,h,-d/2),(-.42,h,-d/2)],t=.006)
    for s in(-1,1):
        X(m,'oak',.46,.03,d-.4,(s*(w/2-.32),.78,-.1),TK);[X(m,'oak',.05,.78,.05,(s*(w/2-.32)+e*.18,.39,z),TK) for e in(-1,1) for z in(-d/2+.35,d/2-.55)]
        for i in range(5):o=M();pot(o,.10,.16,'terra',(1,1,1));[leaf(o,(0,.14,0),k*2.4,1.3-.05*k,.20+.1*(i%3)/2,.06,G[k%4],.8,'fiddle',4,.2,ns=2) for k in range(12)];m.merge(o,(s*(w/2-.32),.795,-d/2+.45+i*.46))
    return m
def gazebo(R=1.7,h=2.2):
    m=M();n=8;p=[(R*np.cos((i+.5)*pi/4),R*np.sin((i+.5)*pi/4)) for i in range(n)];gon(m,'oak',[(x*1.06,z*1.06) for x,z in p],0,.16,TK);H=h+.95
    for i in range(24):x=-R+.07+i*R*2/24;l=np.sqrt(max(0,(R*.99)**2-x*x));X(m,'oak',R*2/24-.008,.02,l*2*.95,(x,.168,0),TK,seg=9)
    for i in range(n):
        a,b=np.array(p[i]),np.array(p[(i+1)%n]);X(m,'enamel',.10,h,.10,(a[0],.16+h/2,a[1]),WHT,ry=-(i+.5)*pi/4);beam(m,'enamel',(a[0],.16+h-.05,a[1]),(b[0],.16+h-.05,b[1]),.06,.14,WHT)
        q=[(a[0]*1.14,h+.10,a[1]*1.14),(b[0]*1.14,h+.10,b[1]*1.14),(b[0]*.02,H+.16,b[1]*.02),(a[0]*.02,H+.16,a[1]*.02)];sheet7(m,'oak',q,(.95,.93,.9),.03)
        for k in range(9):
            t0,t1=k/9,(k+1.12)/9;f=lambda t,e:tuple(np.array((e[0]*(1.16-1.14*t),h+.115+.03+(.96)*t,e[1]*(1.16-1.14*t))));t1=min(t1,1);sheet7(m,'matte',[f(t0,a),f(t0,b),f(t1,b),f(t1,a)],np.array((.23,.22,.22))*(.85+.3*((i*7+k*5)%9)/9),.012)
        if i!=1:
            [beam(m,'enamel',(a[0],y,a[1]),(b[0],y,b[1]),.05,.06,WHT) for y in(.30,1.02)];[X(m,'enamel',.03,.68,.03,(a[0]+(b[0]-a[0])*(j+.5)/9,.66,a[1]+(b[1]-a[1])*(j+.5)/9),WHT,seg=9) for j in range(9)]
        for e,o in((a,b),(b,a)):beam(m,'enamel',(e[0],h-.35,e[1]),(e[0]+(o[0]-e[0])*.24,h+.05,e[1]+(o[1]-e[1])*.24),.03,.05,WHT)
    cy(m,'enamel',.12,.2,(0,H+.10,0),WHT);S(m,'enamel',.07,(0,H+.36,0),WHT);return m
def playh():
    m=M();[X(m,'oak',.10,2.0,.10,(x,1.0,z),CED) for x in(-.65,.65) for z in(-.6,.6)];slats(m,1.4,1.3,1.10,10,C=CED);w=1.4
    for z in(-.6,.6):
        for i in range(8):
            if z>0 and i in(3,4):continue
            X(m,'oak',.15,.62,.02,((i-3.5)*.17,1.43,z),CED,seg=9)
    for x in(-.65,.65):[X(m,'oak',.02,.62,.15,(x,1.43,(i-3)*.17),CED,seg=9) for i in range(7) if not(x>0 and i in(2,3,4))]
    for s in(-1,1):sheet7(m,'canvas',[(-.8,2.72,0),(.8,2.72,0),(.8,2.0,s*.78),(-.8,2.0,s*.78)],(.16,.36,.24),.02)
    X(m,'oak',1.6,.07,.05,(0,2.69,0),CED);[beam(m,'oak',(x,2.0,s*.6),(x,2.68,0),.04,.07,CED) for x in(-.65,.65) for s in(-1,1)]
    for i in range(5):X(m,'oak',.42,.04,.09,(0,.2+.21*i,1.05-.09*i),CED)
    [beam(m,'oak',(s*.22,0,1.16),(s*.22,1.15,.62),.035,.09,CED) for s in(-1,1)]
    u,v,F=grid(20,8);t=v;y=1.12-1.0*(3*t**2-2*t**3)*1.0;xx=.65+2.0*t;w_=(u-.5)*.5;up=.13*np.abs(u*2-1)**6;P=np.stack([xx,y+up,w_],1);N=smooth(P,F);F=F if N[:,1].mean()>0 else F[:,::-1];N=smooth(P,F);m.add('gloss',P,F,np.stack([u,v],1),(.86,.62,.08),N);m.add('gloss',P-N*.014,F[:,::-1],np.stack([u,v],1),(.80,.56,.07),-N);bar7(m,'steel',(1.9,.0,.18),(1.9,.42,.18),.016);bar7(m,'steel',(1.9,.0,-.18),(1.9,.42,-.18),.016)
    return m
def dogh():
    m=M();w,d,h=.72,.92,.56;C=(.62,.22,.16);X(m,'oak',w+.06,.06,d+.06,(0,.05,0),TK)
    for x in(-1,1):clad(m,d,h,(x*(w/2-.015),.08,0),'enamel',C,.02,pi/2)
    clad(m,w,h+.0,(0,.08,-d/2+.01),'enamel',C,.02);a=.17
    [X(m,'enamel',(w-2*a)/2,h,.02,(s*(w/2+a)/2,.08+h/2,d/2-.01),C) for s in(-1,1)];X(m,'enamel',2*a,h-.42,.02,(0,.08+.42+(h-.42)/2,d/2-.01),C)
    for z in(-1,1):
        P=[(-w/2,.08+h,z*(d/2-.01)),(w/2,.08+h,z*(d/2-.01)),(0,.08+h+.30,z*(d/2-.01))];sheet7(m,'enamel',P,C,.02)
    X(m,'black',2*a,.42,.01,(0,.29,d/2-.05),(.3,.3,.3))
    o=M();gable(o,d,w,.08+h,.08+h+.30,.09);m.merge(o,(0,.02,0),ry=pi/2);X(m,'enamel',.26,.07,.012,(0,.70,d/2+.01),WHT);return m
def coop():
    m=M();[X(m,'oak',.06,.5,.06,(x,.25,z),CED) for x in(-.55,.55) for z in(-.4,.4)];X(m,'oak',1.2,.03,.9,(0,.5,0),CED);clad(m,1.16,.75,(0,.5,-.42),'enamel',(.74,.24,.18));clad(m,1.16,.75,(0,.5,.42),'enamel',(.74,.24,.18));[clad(m,.82,.75,(s*.57,.5,0),'enamel',(.74,.24,.18),ry=pi/2) for s in(-1,1)];gable(m,1.2,.9,1.25,1.62,.1)
    for s in(-1,1):sheet7(m,'enamel',[(s*.57,1.25,-.42),(s*.57,1.25,.42),(s*.57,1.60,0)],(.74,.24,.18),.02)
    X(m,'enamel',.3,.4,.03,(-.2,.78,.44),WHT);X(m,'black',.24,.34,.032,(-.2,.78,.443));beam(m,'oak',(-.2,.55,.46),(-.2,0,1.15),.26,.02,TK);[X(m,'oak',.24,.02,.03,(-.2,.08+.08*i,1.05-.102*i),TK) for i in range(6)];X(m,'clear',.3,.24,.012,(.28,.92,.44));[X(m,'enamel',.36,.03,.03,(.28,.92+s*.13,.44),WHT) for s in(-1,1)]
    for k,(x,z,C) in enumerate(((.35,.95,(.55,.24,.10)),(.62,.75,(.90,.88,.82)),(.1,1.3,(.20,.13,.10)))):
        o=M();S(o,'petal',.10,(0,.17,0),C,sy=.85,sx=1.25);S(o,'petal',.045,(.12,.29,0),C);cy(o,'petal',.035,.1,(.10,.2,0),C);[leaf(o,(-.09,.18,0),pi+.25*j,.9,.13,.05,C,.3,'oval',3,mat='petal',ns=2) for j in(-1,0,1)];S(o,'gloss',.014,(.12,.335,0),(.75,.06,.05));L(o,'gloss',[(.012,0),(0,.03)],(.16,.29,0),(.88,.55,.08),n=8,rz=-pi/2);[bar7(o,'gloss',(0,.09,s*.03),(0,0,s*.035),.006,(.85,.55,.12),5) for s in(-1,1)];m.merge(o,(x,0,z),ry=k*2.1)
    return m
def carport(w=3.3,d=5.4,h=2.4):
    m=M();[X(m,'oak',.14,h,.14,(x*(w/2-.1),h/2,z*(d/2-.35)),TK) for x in(-1,1) for z in(-1,0,1)];[X(m,'oak',.09,.22,d,(x*(w/2-.1),h+.10,0),TK) for x in(-1,1)];[X(m,'oak',w+.3,.14,.05,(0,h+.27,(i-4)*(d-.2)/8),TK) for i in range(9)];X(m,'alu',w+.4,.03,d+.2,(0,h+.36,0),(.35,.36,.38));[X(m,'alu',.03,.03,d+.2,((i-5)*.34,h+.385,0),(.35,.36,.38),seg=9) for i in range(11)]
    [beam(m,'oak',(x*(w/2-.1),h-.45,z*(d/2-.35)),(x*(w/2-.5),h+.2,z*(d/2-.35)),.06,.08,TK) for x in(-1,1) for z in(-1,1)];return m
def arbor():
    m=M();[X(m,'enamel',.07,2.05,.07,(x*.62,1.02,z*.25),WHT) for x in(-1,1) for z in(-1,1)];[X(m,'enamel',.03,.03,.46,(x*.62,.25+.22*i,0),WHT,seg=9) for x in(-1,1) for i in range(8)];[X(m,'enamel',.025,1.8,.03,(x*.62,1.0,0),WHT,seg=9) for x in(-1,1)]
    for z in(-1,1):
        q=[(.72*np.cos(a),2.0+.42*np.sin(a),z*.25) for a in np.linspace(0,pi,13)];[beam(m,'enamel',q[i],q[i+1],.04,.09,WHT) for i in range(12)]
    [X(m,'enamel',.05,.03,.62,(.73*np.cos(a),2.0+.43*np.sin(a)+.05,0),WHT,rz=a-pi/2,seg=9) for a in np.linspace(.15,pi-.15,9)]
    g=rnd(4);Q=[];
    for i in range(1300):
        s=g.rand();a=s*pi;x,y=(.74*np.cos(a),2.0+.45*np.sin(a)) if g.rand()<.5 else ((1 if g.rand()<.5 else -1)*.66,2.0*g.rand());Q.append((x+.05*g.randn(),y+.04*g.randn(),.24*g.randn()*.8))
    Q=np.array(Q);many(m,'leafm',Q,g.randn(1300,3)+[0,-.2,0],.075,.05,np.array(G)[g.randint(4,size=1300)]*(.6+.5*g.rand(1300,1)),None,1)
    for q in Q[::26]:
        k=np.arange(13);e=1.2-.09*k;many(m,'petal',np.tile(q+[0,.02,0],(13,1)),np.stack([np.cos(k*2.4)*np.cos(e),np.sin(e),np.sin(k*2.4)*np.cos(e)],1),.045,.035,np.tile([(.90,.55,.62),(.95,.80,.82)][int(q[0]*50)%2],(13,1))*(.8+.02*k)[:,None],None,3)
    return m
def beeh():
    m=M();[X(m,'oak',.05,.3,.05,(x*.2,.15,z*.17),TK) for x in(-1,1) for z in(-1,1)];y=.3
    for i,(h,C) in enumerate(((.05,WHT),(.24,(.95,.90,.72)),(.24,WHT),(.17,(.62,.76,.80)),(.17,WHT))):X(m,'enamel',.46,h-.006,.40,(0,y+h/2,0),C);y+=h;[X(m,'black',.10,.025,.004,(0,y-.05,s*.201)) for s in((-1,1) if h>.1 else ())]
    X(m,'black',.34,.02,.01,(0,.345,.20));X(m,'enamel',.5,.05,.44,(0,y+.02,0),WHT);X(m,'alu',.51,.012,.45,(0,y+.05,0));g=rnd(2);[S(m,'petal',.009,(.3*g.randn()*.5,.4+.5*g.rand(),.28+.2*g.rand()),(.80,.52,.08),n=6) for _ in range(14)];return m
def statue_urn():
    m=M();C=(.62,.60,.56);X(m,'stone',.46,.08,.46,(0,.04,0),C);X(m,'stone',.36,.62,.36,(0,.39,0),C);X(m,'stone',.44,.07,.44,(0,.735,0),C);L(m,'stone',[(.10,.77),(.12,.80),(.05,.85),(.06,.90),(.17,1.02),(.20,1.15),(.24,1.22),(.23,1.23),(.18,1.20),(0,1.18)],n=30,sm=3,C=C);cy(m,'soil',.18,.01,(0,1.17,0));blooms(m,-.12,.12,-.12,.12,1.17,26,5,[(.90,.45,.58),(.93,.93,.9)],(.10,.24),3);return m
def sundial():
    m=M();C=(.62,.60,.56);L(m,'stone',[(0,0),(.20,0),(.20,.05),(.13,.10),(.08,.2),(.10,.45),(.075,.7),(.14,.82),(.22,.85),(.22,.90),(0,.90)],n=30,sm=2,C=C);cy(m,'brass',.18,.012,(0,.90,0),n=40);sheet7(m,'brass',[(0,.912,-.10),(0,.912,.10),(0,1.05,-.10)],t=.008);[X(m,'black',.006,.002,.03,(.15*np.sin(a),.9135,.15*np.cos(a)),ry=a,seg=9) for a in np.arange(12)*pi/6];return m
def stepst(n=5):
    m=M();g=rnd(2)
    for i in range(n):gon(m,'stone',oval(.23,.19,18,.10,i,2.4)+[.05*(-1)**i,(i-(n-1)/2)*.55],0,.035,np.array((.56,.54,.50))*(.85+.3*g.rand()))
    return m
def paving(w=2.4,d=1.6,mat='stone',C=(.66,.63,.58)):
    m=M();g=rnd(1);n,k=round(w/.4),round(d/.4)
    for i in range(k):
        for j in range(n):X(m,mat,w/n-.012,.035,d/k-.012,((j+.5)*w/n-w/2,.0175,(i+.5)*d/k-d/2),np.array(C)*(.85+.25*g.rand()),.006,seg=9)
    return m
def pdeck(w=3.0,d=2.4):
    m=M();[X(m,'oak',w-.03,.024,d/17-.01,(0,.128,(i-8)*d/17),TK) for i in range(17)];[X(m,'oak',w,.11,.03,(0,.06,s*(d/2-.02)),TK) for s in(-1,1)];[X(m,'oak',.03,.11,d,(s*(w/2-.02),.06,0),TK) for s in(-1,1)];X(m,'black',w-.1,.004,d-.1,(0,.10,0));return m
def bfeed():
    m=M();cy(m,'black',.014,1.7,(0,0,0),BLK);X(m,'oak',.30,.02,.24,(0,1.70,0),CED);X(m,'clear',.14,.18,.10,(0,1.80,0));X(m,'gloss',.13,.10,.09,(0,1.765,0),(.55,.40,.20));[X(m,'oak',.015,.2,.13,(s*.08,1.81,0),CED) for s in(-1,1)]
    for s in(-1,1):sheet7(m,'oak',[(-.17,2.02,0),(.17,2.02,0),(.17,1.90,s*.16),(-.17,1.90,s*.16)],CED,.015)
    o=M();S(o,'petal',.035,(0,.04,0),(.70,.08,.06),sy=.85,sx=1.3);S(o,'petal',.022,(.04,.075,0),(.70,.08,.06));leaf(o,(-.03,.04,0),pi,.2,.08,.02,(.5,.06,.05),.1,'oval',2,mat='petal');L(o,'gloss',[(.007,0),(0,.018)],(.06,.075,0),(.88,.5,.08),n=6,rz=-pi/2);m.merge(o,(.12,1.71,.08),ry=.6);return m
def bench_sw():
    m=M();[beam(m,'oak',(s*.95,0,z*.55),(s*.95,1.95,0),.08,.08,CED) for s in(-1,1) for z in(-1,1)];X(m,'oak',2.2,.10,.10,(0,1.96,0),CED);[X(m,'oak',.05,.06,.75,(s*.95,.75,0),CED) for s in(-1,1)];[X(m,'oak',1.4,.02,.08,(0,.45,-.18+i*.09),CED) for i in range(5)];[X(m,'oak',1.4,.08,.02,(0,.58+.10*i,-.25-.02*i),CED) for i in range(4)];[X(m,'oak',.05,.03,.45,(s*.67,.68,-.02),CED) for s in(-1,1)];[X(m,'oak',.04,.28,.04,(s*.67,.55,.18),CED) for s in(-1,1)];[bar7(m,'steel',(s*.72,.45,z),(s*.72,1.92,0),.006,n=5) for s in(-1,1) for z in(.18,-.22)];return m
def hammk(C=(.86,.83,.76)):
    m=M();
    for s in(-1,1):T(m,'oak',[(s*.6,.06,0),(s*1.1,.25,0),(s*1.5,1.15,0)],.045,10,CED,k=6)
    X(m,'oak',2.0,.09,.09,(0,.07,0),CED);[X(m,'oak',.09,.09,1.1,(s*.75,.045,0),CED) for s in(-1,1)];u,v,F=grid(24,12);x=(v-.5)*2.0;z=(u-.5)*1.05*(1-.25*np.abs(v*2-1)**3);y=.52+.42*np.abs(v*2-1)**2+.12*np.abs(u*2-1)**2;P=np.stack([x,y,z],1);N=smooth(P,F);F=F if N[:,1].mean()>0 else F[:,::-1];N=smooth(P,F);st=np.where((np.floor(u*9)%2==0)[:,None],np.array(C),np.array((.28,.42,.52)));[m.add('canvas',P+N*.004*s,F if s>0 else F[:,::-1],np.stack([u*2,v*4],1),st,N*s) for s in(1,-1)];[X(m,'oak',.03,.03,.85,(s*1.0,.94,0),CED) for s in(-1,1)];[bar7(m,'jute',(s*1.0,.94,z),(s*1.47,1.12,0),.004,n=4) for s in(-1,1) for z in np.linspace(-.38,.38,6)];return m
add7('Garden',[('shedw','Garden shed','yard tool storage building',shed),('shedb','Barn-style shed','yard tool storage building red',OO(shed,2.8,2.0,2.05,'enamel',(.55,.13,.10),(.20,.20,.20),WHT,(.55,.13,.10))),('sheds','Small tool shed','yard storage building',OO(shed,1.6,1.2,1.85,'enamel',(.55,.62,.58),(.20,.20,.20),WHT,(.92,.92,.90),False)),('greeh','Greenhouse','yard glass plants building',greenh),('gazeb','Gazebo','yard building octagon white',gazebo),('playh','Playhouse with slide','yard kids tower fort',playh),('dogho','Doghouse','yard pet dog house',dogh),('coop','Chicken coop','yard hens chickens farm',coop),('carpt','Carport','driveway car shelter',carport),
 ('arbor','Rose arbor','yard garden arch entrance climbing',arbor),('beehv','Beehive','yard honey bees',beeh),('urnpl','Stone urn on a pedestal','yard garden planter statue flowers',statue_urn),('sundl','Sundial','yard garden stone clock',sundial),('steps','Stepping stones','yard garden path',stepst),('stepl','Long stepping stone path','yard garden path',OO(stepst,9)),('pavst','Stone patio, small','yard garden path paving terrace',paving),('pavsl','Stone patio, large','yard garden paving terrace',OO(paving,4,3.2)),('pavbr','Brick path','yard garden paving walk',OO(paving,1.2,2.8,'brick',(1,1,1))),('pavwd','Wood deck platform','yard garden terrace low',pdeck),('bfeed','Bird feeder','yard garden cardinal',bfeed),('pswin','Porch swing on a frame','yard garden bench seat',bench_sw),('hammk','Hammock on a stand','yard garden seat',hammk,TF)])
KIT8=KIT7
