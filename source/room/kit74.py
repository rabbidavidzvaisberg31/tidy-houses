"""For round rooms and tall libraries: bookcases that follow a curved wall or reach the ceiling, a ladder that rolls along a brass rail, a round bed, screen windows with a bend in them, and a heavy round-cornered door for an underground house (kit2's namespace, after kit71). Our own designs."""
K74=len(KIT12);WN4,BR4,DK4=(.60,.42,.28),(.86,.66,.34),(.05,.053,.058);RW4=3.93   # RW4: the curve of the silo's round walls
BKC=[(.34,.09,.07),(.08,.17,.12),(.09,.13,.25),(.40,.25,.12),(.62,.50,.32),(.15,.08,.06),(.46,.36,.16),(.22,.24,.26),(.60,.55,.46),(.28,.14,.20),(.12,.26,.30),(.52,.20,.10)]
def arcb(m,mat,R0,R1,t0,t1,y0,y1,z0,C=(1,1,1),n=10,ends=True,top=True,bot=True):   # a board that follows a circle round (0,z0): from radius R0 to R1, angle 0 straight back
    t=np.linspace(t0,t1,n+1);p=lambda r,y:np.c_[r*np.sin(t),0*t+y,z0-r*np.cos(t)];nr=np.c_[np.sin(t),0*t,-np.cos(t)];V=[];N=[];U=[];F=[];k=0
    def strip(A,B,nn,ua,ub):   # two rows of points
        nonlocal k
        V.extend([A,B]);N.extend([nn,nn]);U.extend([ua,ub]);q=np.cross(B[0]-A[0],A[1]-A[0])@nn[0]
        for i in range(n):a,b,c,d=k+i,k+i+1,k+n+1+i,k+n+2+i;F.extend([[a,c,b],[b,c,d]] if q>0 else [[a,b,c],[b,d,c]])
        k+=2*(n+1)
    Rm=(R0+R1)/2;u=lambda v:np.c_[Rm*t,0*t+v]
    strip(p(R0,y0),p(R0,y1),-nr,u(y0),u(y1));strip(p(R1,y0),p(R1,y1),nr,u(y0),u(y1))
    if top:strip(p(R0,y1),p(R1,y1),np.tile((0,1.,0),(n+1,1)),u(R0),u(R1))
    if bot:strip(p(R0,y0),p(R1,y0),np.tile((0,-1.,0),(n+1,1)),u(R0),u(R1))
    if ends:
        for e,sg in((0,-1),(-1,1)):
            Q=np.array([p(R0,y0)[e],p(R1,y0)[e],p(R1,y1)[e],p(R0,y1)[e]]);nn=np.array([np.cos(t[e]),0,np.sin(t[e])])*sg;b=len(np.concatenate(V));V.append(Q);N.append(np.tile(nn,(4,1)));U.append(np.array([(0,y0),(R1-R0,y0),(R1-R0,y1),(0,y1)]));F.extend([[b,b+1,b+2],[b,b+2,b+3]] if np.cross(Q[1]-Q[0],Q[2]-Q[0])@nn>0 else [[b,b+2,b+1],[b,b+3,b+2]]);k=b+4
    m.add(mat,np.concatenate(V),np.array(F),np.concatenate(U),C,np.concatenate(N))
def shelf4(place,L_,y,H,g,d=.20):   # a row of books from 0 to L_: place(x) says where a book's back stands and which way it faces; now and then a gap, a stack or a leaning one
    V=[];N=[];U=[];C=[];F=[];b=0;x=.012;GB=[]
    def bk(P,yaw,w,h,dd,c,lean=0,flat_=False):
        nonlocal b
        a=np.array([(-w/2,0),(-w/2,-.006),(-w*.28,0),(w*.28,0),(w/2,-.006)])[1:];cs,sn=np.cos(yaw),np.sin(yaw);rt=np.array([cs,0,-sn]);fw=np.array([sn,0,cs]);up=np.array([0,1.,0]);
        if lean:up,rt=up*np.cos(lean)+rt*np.sin(lean),rt*np.cos(lean)-up*np.sin(lean)
        if flat_:up,rt=rt,up
        f=[P+rt*q[0]+fw*q[1] for q in a]
        for i in range(3):
            nn=fw+rt*(-.5,0,.5)[i];nn/=np.linalg.norm(nn);Q=[f[i],f[i+1],f[i+1]+up*h,f[i]+up*h];V.extend(Q);N.extend([nn]*4);U.extend([(0,0),(w,0),(w,h),(0,h)]);C.extend([c]*4);s_=np.cross(Q[1]-Q[0],Q[2]-Q[0])@nn;F.extend([[b,b+1,b+2],[b,b+2,b+3]] if s_>0 else [[b,b+2,b+1],[b,b+3,b+2]]);b+=4
        pg=(.82,.77,.66)
        for Q,nn,c_ in(([f[0]+up*h,f[3]+up*h,f[3]+up*h-fw*dd,f[0]+up*h-fw*dd],up,pg),([f[0],f[0]-fw*dd,f[0]-fw*dd+up*h,f[0]+up*h],-rt,c),([f[3],f[3]-fw*dd,f[3]-fw*dd+up*h,f[3]+up*h],rt,c),*([([f[0]-fw*(dd-.004),f[3]-fw*(dd-.004),f[3]-fw*(dd-.004)+up*(h-.003),f[0]-fw*(dd-.004)+up*(h-.003)],-fw,pg)] if getattr(shelf4,'rear',0) else [])):
            V.extend(Q);N.extend([nn]*4);U.extend([(0,0),(dd,0),(dd,h),(0,h)]);C.extend([c_]*4);s_=np.cross(Q[1]-Q[0],Q[2]-Q[0])@nn;F.extend([[b,b+1,b+2],[b,b+2,b+3]] if s_>0 else [[b,b+2,b+1],[b,b+3,b+2]]);b+=4
        if g.rand()<.42:
            for q in((.80,.12) if g.rand()<.5 else (.72,)):GB.append((P+up*h*q+fw*.0012,rt,up,fw,w*.60,.010 if q!=.72 else h*.13))
    while x<L_-.03:
        r=g.rand()
        if r<.035 and x<L_-.30:x+=g.uniform(.06,.16);continue
        if r<.075 and x<L_-.32:   # a stack lying down
            yy=y
            for _ in range(g.randint(2,5)):
                w=g.uniform(.022,.042);P,a=place(x+.13);c=np.array(BKC[g.randint(len(BKC))])*g.uniform(.8,1.15);o=P+np.array([0,yy+w/2,0])-np.array([np.cos(a),0,-np.sin(a)])*.11;bk(o,a,w,.22,d*.8,c,flat_=True);yy+=w+.001
            x+=.27;continue
        s_=g.randint(len(BKC));n_=g.randint(2,8);col=np.array(BKC[s_])*g.uniform(.8,1.15);same=g.rand()<.35;hh=g.uniform(.62,.93)*H;w=g.uniform(.020,.046)
        for _ in range(n_):
            if not same:w=g.uniform(.016,.050);hh=g.uniform(.58,.93)*H;col=np.array(BKC[g.randint(len(BKC))])*g.uniform(.75,1.15)
            if x+w>L_-.012:x=L_;break
            P,a=place(x+w/2);bk(P+np.array([0,y,0])+np.array([np.sin(a),0,np.cos(a)])*g.uniform(-.012,.004),a,w,hh,d*g.uniform(.8,1.),col);x+=w+.0015
    m=M();m.add('leather',np.array(V),np.array(F),np.array(U),np.array(C),np.array(N))
    if GB:
        Q=[];NN=[];FF=[]
        for i,(p,rt,up,fw,w,h) in enumerate(GB):Q+=[p-rt*w/2-up*h/2,p+rt*w/2-up*h/2,p+rt*w/2+up*h/2,p-rt*w/2+up*h/2];NN+=[fw]*4;q=i*4;FF+=[[q,q+1,q+2],[q,q+2,q+3]] if np.cross(rt,up)@fw>0 else [[q,q+2,q+1],[q,q+3,q+2]]
        m.add('brass',np.array(Q),np.array(FF),np.array(Q)[:,:2]*0,(.95,.80,.50),np.array(NN))
    return m
def rail4(m,P,out,k=9):   # the brass rail a ladder rolls on, with its brackets
    T(m,'brass',P,.0135,9,BR4)
    for i in np.linspace(0,len(P)-1,k).round().astype(int):p=np.array(P[i],float);o=np.array(out(i),float);T(m,'brass',[tuple(p),tuple(p-o*.055)],.008,7,BR4);S(m,'brass',.019,tuple(p),BR4,n=10)
def lbcrv(H=2.72,arc=30.,rail=True,seed=3,ys=None,D=.34):   # a bookcase that follows a round wall
    m=M();R1=RW4;R0=R1-D;a=np.radians(arc/2);z0=R1-D/2-.05;g=rnd(seed);arcb(m,'oak',R1-.018,R1-.002,-a,a,.04,H-.02,z0,WN4,14,False,False,False)
    arcb(m,'oak',R0+.03,R1-.02,-a,a,0,.09,z0,np.array(WN4)*.75,14,True,False,False);ys=ys or ([.09,.47,.84,1.20,1.55,1.89,2.22] if H>2 else [.09,.45]);top=H-.10
    for y in ys+[top]:arcb(m,'oak',R0+.006 if y>ys[0] else R0-.004,R1-.018,-a,a,y,y+.028,z0,WN4,14)
    arcb(m,'oak',R0-.035,R1,-a-.010,a+.010,H-.072,H,z0,WN4,14);arcb(m,'oak',R0-.018,R1,-a-.005,a+.005,H-.10,H-.072,z0,np.array(WN4)*.85,14,bot=True)
    nb=max(2,round(arc/10));pt=lambda r,t,y:np.array([r*np.sin(t),y,z0-r*np.cos(t)])
    for i in range(nb+1):
        t=-a+2*a*i/nb;w=.034 if i in(0,nb) else .026;t=np.clip(t,-a+w/2/R0,a-w/2/R0);r=(R0+R1-.02)/2;b8(o:=M(),'oak',w,H-.10,D-.022,0,(H-.10)/2,0,WN4,r=.003);m.merge(o,tuple(pt(r,t,0)),ry=-t)
        o=M();b8(o,'oak',.046,H-.12,.012,0,(H-.12)/2+.01,0,WN4,r=.004);m.merge(o,tuple(pt(R0-.004,np.clip(t,-a+.023/R0,a-.023/R0),0)),ry=-t)
    for i in range(nb):
        t0=-a+2*a*i/nb+.022/R0;t1=-a+2*a*(i+1)/nb-.022/R0;rb=R0+.035;L_=(t1-t0)*rb
        for j,y in enumerate(ys):
            hh=(ys+[top])[j+1]-y-.028;y_=y+.028
            if g.rand()<.13 and j and H>2:   # a thing to look at instead
                t=(t0+t1)/2;_obj4(m,pt(rb+.10,t,y_),-t,g,hh);
                if L_>.5:
                    for u0,u1 in((t0,t-.13/rb),(t+.13/rb,t1)):m.merge(shelf4(lambda x,u0=u0:(pt(rb,u0+x/rb,0),-(u0+x/rb)),(u1-u0)*rb,y_,hh,g))
                continue
            m.merge(shelf4(lambda x,t0=t0:(pt(rb,t0+x/rb,0),-(t0+x/rb)),L_,y_,hh,g))
    if rail:
        t=np.linspace(-a,a,25);rail4(m,[tuple(pt(R0-.065,q,2.31)) for q in t],lambda i:(-np.sin(t[i]),0,np.cos(t[i])),4)
        for q in np.linspace(-a,a,nb+1)[1:-1]:o=M();T(o,'brass',[(0,1.98,.012),(0,2.02,.05),(0,2.0,.09)],.006,7,BR4,k=4);S(o,'glow',.022,(0,1.985,.092),n=10);m.merge(o,tuple(pt(R0-.004,q,0)),ry=-q)
    return m
def _obj4(m,p,a,g,hh):   # a small thing among the books
    o=M();k=g.randint(5)
    if k==0:S(o,'gloss',.085,(0,.15,0),(.16,.30,.36),n=20);ring(o,'brass',.092,.004,(0,.15,0),BR4,n=28,rx=pi/2-.4);cY(o,'brass',.045,.012,0,0,0,BR4);cY(o,'brass',.007,.06,0,.01,0,BR4)
    elif k==1:L(o,'ceramic',[(0,0),(.045,0),(.075,.06),(.070,.12),(.035,.17),(.030,.20),(.040,.215),(.034,.215),(.024,.20),(0,.19)],(0,0,0),(.62,.30,.16),sm=3,n=24)
    elif k==2:b8(o,'oak',.20,.16,.014,0,.08,0,(.2,.13,.08),r=.003);pb9(o,'matte',.16,.12,.004,0,.08,.008,(.70,.62,.48));pb9(o,'matte',.10,.05,.004,.01,.07,.0095,(.28,.36,.34))
    elif k==3:L(o,'brass',[(0,0),(.05,0),(.05,.012),(.012,.03),(.010,.10),(.026,.12),(.026,.13),(0,.13)],(0,0,0),BR4,sm=2,n=20);cY(o,'soap' if 0 else 'matte',.011,.075,0,.13,0,(.90,.86,.76),n=12)
    else:
        for i in range(3):b8(o,'leather',.20-.015*i,.034,.15,.004*i,.017+.035*i,0,BKC[(3*i+1)%12],r=.003)
        S(o,'stone',.040,(0,.142,0),(.7,.68,.64),sy=.9,n=14)
    m.merge(o,tuple(p),ry=a,k=min(1,hh/.25))
def lbstr(W=1.50,H=2.72,D=.34,rail=True,seed=5):   # the same, straight, for a flat wall
    m=M();g=rnd(seed);b8(m,'oak',W-.02,H-.06,.016,0,H/2-.02,-D/2+.010,WN4,r=.002);b8(m,'oak',W-.03,.09,D-.04,0,.045,-.01,np.array(WN4)*.75,r=.004);ys=[.09,.47,.84,1.20,1.55,1.89,2.22];top=H-.10
    for y in ys+[top]:b8(m,'oak',W-.01,.028,D-.016,0,y+.014,.0,WN4,r=.003)
    b8(m,'oak',W+.05,.072,D+.05,0,H-.036,.015,WN4,r=.010);b8(m,'oak',W+.02,.03,D+.02,0,H-.086,.005,np.array(WN4)*.85,r=.005);nb=2
    for i in range(nb+1):
        x=(-W/2+.017,0,W/2-.017)[i];b8(m,'oak',.030,H-.10,D-.018,x,(H-.10)/2,-.002,WN4,r=.003);b8(m,'oak',.048,H-.12,.012,np.clip(x,-W/2+.024,W/2-.024),(H-.12)/2+.01,D/2-.006,WN4,r=.004)
    for i in range(nb):
        x0=-W/2+i*W/2+.030;L_=W/2-.056
        for j,y in enumerate(ys):
            hh=(ys+[top])[j+1]-y-.028
            if g.rand()<.13 and j:
                _obj4(m,np.array([x0+L_/2,y+.028,D/2-.13]),0,g,hh)
                for q in(0,L_/2+.13):m.merge(shelf4(lambda x,q=q,x0=x0:(np.array([x0+q+x,0,D/2-.035]),0),L_/2-.13,y+.028,hh,g))
                continue
            m.merge(shelf4(lambda x,x0=x0:(np.array([x0+x,0,D/2-.035]),0),L_,y+.028,hh,g))
    if rail:
        rail4(m,[(x,2.31,D/2+.060) for x in np.linspace(-W/2,W/2,13)],lambda i:(0,0,1),3)
        for x in(-W/4,W/4):T(m,'brass',[(x,2.50,D/2),(x,2.53,D/2+.07),(x,2.50,D/2+.13)],.006,7,BR4,k=4);S(m,'glow',.022,(x,2.485,D/2+.132),n=10)
    return m
def lblad(H=2.34):   # a ladder that hangs on the rail and rolls along it
    m=M();L_=.62;zt,zb=-L_/2,L_/2-.05;W=.44;pt=lambda q:(zb+(zt-zb)*q,.10+(H-.10)*q)
    for s in(-1,1):
        z1,y1=pt(0);z2,y2=pt(1);l=np.hypot(z2-z1,y2-y1);o=M();b8(o,'oak',.030,l,.078,0,l/2,0,WN4,r=.007);m.merge(o,(s*W/2,y1,z1),rx=np.arctan2(z2-z1,y2-y1))
        T(m,'brass',[(s*W/2,y2-.05,z2+.01),(s*W/2,y2+.02,z2-.015),(s*W/2,y2+.032,z2-.045),(s*W/2,y2+.005,z2-.070)],.009,8,BR4,k=5);cX(m,'brass',.024,.016,s*W/2,y2-.004,z2-.040,BR4,n=20)
        cX(m,'black',.048,.026,s*(W/2+.030),.048,z1+.018,DK4,n=26);cX(m,'brass',.026,.030,s*(W/2+.030),.048,z1+.018,BR4,n=18);b8(m,'brass',.010,.13,.040,s*(W/2+.012),.095,z1+.010,BR4,r=.003)
        T(m,'brass',[(s*(W/2+.022),1.05,pt(.42)[0]+.05),(s*(W/2+.022),1.10,pt(.43)[0]+.10),(s*(W/2+.022),1.75,pt(.73)[0]+.10),(s*(W/2+.022),1.80,pt(.75)[0]+.05)],.010,9,BR4,k=4)
    for i in range(7):q=(.30*(i+1)-.02)/(H-.10);z,y=pt(q);b8(m,'oak',W-.02,.026,.115,0,y,z+.012,WN4,r=.006);b8(m,'brass',W-.10,.004,.020,0,y+.0145,z+.052,BR4,r=.001)
    return m
def rnbed(R=1.08):   # a round bed with a curved, padded headboard
    m=M();cY(m,'oak',R-.16,.10,0,0,0,DK4,n=48);cY(m,'oak',R+.05,.17,0,.10,0,WN4,n=64);L(m,'cotton',[(0,.27),(R-.05,.27),(R-.01,.30),(R,.36),(R-.01,.44),(R-.06,.485),(0,.495)],(0,0,0),(.92,.90,.86),sm=2,n=64)
    # the cover: a smooth cap that hangs a little over the edge at the foot and is folded back below the pillows
    nu,nv=56,18;u,v,F=grid(nu,nv);zt=-.32;x=(u-.5)*2;zz=zt+(R+.022-zt)*v;half=np.sqrt(np.maximum(0,(R+.022)**2-zz**2));X=x*half;rr=np.hypot(X,zz);k=np.clip((rr-(R-.10))/.122,0,1);Y=.512-.10*k**2.2+.006*np.sin(X*7+zz*5)*(1-k);P=np.c_[X,Y,zz];m.add('linen',P,F if np.cross(P[F[len(F)//2,1]]-P[F[len(F)//2,0]],P[F[len(F)//2,2]]-P[F[len(F)//2,0]])[1]>0 else F[:,::-1],np.c_[X,zz],(1,1,1))
    a0=np.arcsin(zt/(R+.02));t=np.linspace(a0,pi-a0,60);sk=np.array([[(r*np.cos(q),y,r*np.sin(q)) for q in t] for r,y in((R+.020,.415),(R+.034+.004,.33),(R+.030,.24))]);sheet7(m,'linen',sk,(1,1,1),.010)
    w=np.sqrt((R+.01)**2-zt**2);sheet7(m,'cotton',np.array([[(s*w*(1-.02*abs(i-1)),.520+.010*(i==1),zt-.02+.15*i/2) for s in np.linspace(-1,1,15)] for i in range(3)]),(.95,.94,.91),.014)
    a=np.radians(74);RH=R+.07
    for i in range(7):
        t0=-a+2*a*i/7+.006;t1=-a+2*a*(i+1)/7-.006;n=6;ts=np.linspace(t0,t1,n+1);pf=lambda r,y:np.array([(r*np.sin(q),y,-r*np.cos(q)) for q in ts]);k=np.sin(np.linspace(0,pi,n+1))**.6
        G=np.array([[((RH+.0-.045*e*k[j])*np.sin(ts[j]),y,-(RH-.045*e*k[j])*np.cos(ts[j])) for j in range(n+1)] for y,e in((.27,.2),(.34,.8),(.62,1),(.92,1),(1.04,.8),(1.09,.15))]);sheet7(m,'linen',G,(.86,.86,.86),.012)
    arcb(m,'oak',RH+.004,RH+.045,-a-.02,a+.02,.10,1.11,0,WN4,28)
    for x_,z_,r_ in((-.40,-.62,.10),(.40,-.62,-.10)):
        for dy,dz,C in((0,-.03,(.97,.96,.94)),(.10,.09,(.80,.80,.80))):
            o=M();uu,vv,F_=grid(16,12);e=(1-(2*uu-1)**4)**.5*(1-(2*vv-1)**4)**.5
            for s in(1,-1):P_=np.c_[(uu-.5)*.62,s*.085*e,(vv-.5)*.40];o.add('cotton' if C[0]>.9 else 'linen',P_,F_ if (np.cross(P_[F_[0,1]]-P_[F_[0,0]],P_[F_[0,2]]-P_[F_[0,0]])[1]>0)==(s>0) else F_[:,::-1],np.c_[uu*.6,vv*.4],C)
            m.merge(o,(x_,.60+dy,z_+dz-.02),ry=r_*2,rx=.38+.25*(dy>0))
    return m
def _rscr(p,A=42.,H_=1.16):   # a screen window that bends with the wall
    def f():
        m=M();R1=RW4;a=np.radians(A/2);z0=R1-.05;n=28;t=np.linspace(-a,a,n+1);r=R1-.035;u,v,F=grid(n,1);q=-a+2*a*u;P=np.c_[r*np.sin(q),(.5-v)*H_,z0-r*np.cos(q)];nr=np.c_[-np.sin(q),0*q,np.cos(q)];m.add('pic_'+p,P,F if np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])@nr[0]>0 else F[:,::-1],np.stack([u,v],1),(1,1,1),nr)
        arcb(m,'black',R1-.030,R1-.004,-a-.005,a+.005,-H_/2-.01,H_/2+.01,z0,DK4,20)
        for y0,y1 in((-H_/2-.085,-H_/2),(H_/2,H_/2+.085)):arcb(m,'gloss',R1-.082,R1-.004,-a-.022,a+.022,y0,y1,z0,(.86,.86,.84),20)
        for e in(-1,1):arcb(m,'gloss',R1-.082,R1-.004,min(e*a,e*(a+.022)),max(e*a,e*(a+.022)),-H_/2,H_/2,z0,(.86,.86,.84),1)
        for i in range(1,5):x=-a+2*a*i/5;arcb(m,'gloss',R1-.066,R1-.030,x-.004,x+.004,-H_/2,H_/2,z0,(.86,.86,.84),1)
        arcb(m,'gloss',R1-.17,R1-.004,-a-.035,a+.035,-H_/2-.115,-H_/2-.080,z0,(.86,.86,.84),20);return m
    return f
def _bls(n,op):   # a heavy steel door with rounded corners, a wheel and sliding bolts; n: 0 one leaf, 1 and 2 a pair
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=1 if n==0 else 2;w=W/L_
    for i in range(L_):
        s=1 if i==0 else -1;x=-W/2 if s>0 else W/2;o=M();g=w-.012;c=s*w/2;T_=.11
        def slab(rad,g_,h_,d,z,C,mat='gloss',cx_=c,cy_=H/2):   # a plate with round corners
            q=[(cx_+sx*(g_/2-rad)+rad*np.cos(t),cy_+sy*(h_/2-rad)+rad*np.sin(t)) for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for t in a0+np.linspace(0,pi/2,7)];k=len(q);q=np.array(q)
            for e in(1,-1):P=np.c_[np.vstack([[cx_,cy_],q]),np.full(k+1,z+e*d/2)];F=np.array([[0,j+1,(j+1)%k+1] for j in range(k)]);o.add(mat,P,F if e>0 else F[:,::-1],P[:,:2],C,np.tile((0,0,float(e)),(k+1,1)))
            nn=np.roll(q,-1,0)-np.roll(q,1,0);nn=np.c_[nn[:,1],-nn[:,0],0*nn[:,0]];nn/=np.linalg.norm(nn,axis=1,keepdims=True);P=np.vstack([np.c_[q,np.full(k,z-d/2)],np.c_[q,np.full(k,z+d/2)]]);F=np.array([f for j in range(k) for f in([j,(j+1)%k,k+j],[(j+1)%k,k+(j+1)%k,k+j])]);o.add(mat,P,F,P[:,[1,2]],C,np.vstack([nn,nn]))
        slab(.05,g,H-.004,T_,0,(1,1,1));slab(.11,g-.13,H-.15,T_+.045,0,(.92,.92,.92));slab(.09,g-.26,H-.30,T_+.062,0,(1,1,1))
        for z in(1,-1):
            Z=z*(T_/2+.031);f=lambda q,z=z:z*q
            for y in(.28,H-.28):b8(o,'gloss',g-.30,.075,.030,c,y,z*(T_/2+.040),(.86,.86,.86),r=.008)
            for y in(.62,H/2+.02,H-.60):   # the sliding bolts at the free side
                X=c+s*(g/2-.10);cX(o,'steel',.024,.20,X,y,z*(T_/2+.050),(.78,.79,.81),n=18);b8(o,'gloss',.055,.10,.05,X-s*.06,y,z*(T_/2+.045),(.80,.80,.80),r=.008)
            R=min(.19,g*.24);y0=H/2+.02;o2=M();ring(o2,'steel',R,.0145,(0,0,.075),(.80,.81,.83),n=44,rx=pi/2,q=9);cZ(o2,'steel',.040,.090,0,0,0,(.70,.71,.73),n=24);cZ(o2,'steel',.050,.014,0,0,.078,(.80,.81,.83),n=24)
            for k in range(5):t=2*pi*k/5+.3;T(o2,'steel',[(.03*np.cos(t),.03*np.sin(t),.075),(R*np.cos(t),R*np.sin(t),.075)],.0095,7,(.80,.81,.83))
            o.merge(o2,(c,y0,z*(T_/2+.028)),ry=0 if z>0 else pi)
            for q in range(10):
                for e in(-1,1):S(o,'steel',.0085,(c+e*(g/2-.032),.12+(H-.24)*q/9,z*(T_/2+.001)),(.70,.71,.73),n=8)
            T(o,'steel',[(c-s*(g/2-.17),.95,z*(T_/2+.030)),(c-s*(g/2-.17),.97,z*(T_/2+.085)),(c-s*(g/2-.17),1.23,z*(T_/2+.085)),(c-s*(g/2-.17),1.25,z*(T_/2+.030))],.012,9,(.78,.79,.81),k=4) if 0 else None
        for y in(.36,H/2,H-.36):cY(o,'steel',.026,.20,s*.016,y-.10,T_/2+.012,(.70,.71,.73),n=16);b8(o,'steel',.15,.13,.020,s*.095,y,T_/2+.010,(.70,.71,.73),r=.006)
        m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
WT4=['#ffffff','#c98f60','#5a3524','#2b2523','#e9e4d6','#4f6f63'];FT4=['#d9d2c5','#5f7f73','#2f3f5b','#b8674a','#efece6','#5a4a5c'];_k4='silo round room underground bunker'
add12('Underground','Storage',[('lb_crv','Curved bookcase to the ceiling','library shelves tall books brass rail '+_k4,lbcrv,WT4),('lb_cr2','Curved bookcase to the ceiling, other books','library shelves tall brass rail '+_k4,lambda:lbcrv(seed=17),WT4),('lb_crl','Low curved bookcase','library shelves books '+_k4,lambda:lbcrv(.92,30.,False,8),WT4)])
add12('Classic','Storage',[('lb_str','Bookcase to the ceiling with a brass rail','library shelves tall books wall ladder',lbstr,WT4),('lb_st2','Narrow bookcase to the ceiling','library shelves tall books brass rail ladder',lambda:lbstr(.96,seed=12),WT4),('lb_lad','Rolling library ladder','wheels brass rail books steps',lblad,WT4)])
add12('Underground','Beds',[('rn_bed','Round bed with a curved headboard','circle double king '+_k4,rnbed,FT4)])
add12('Underground','Electronics',[('rn_sc1','Wide curved screen window with a view of the sea','fake window panorama '+_k4,_rscr('vsea')),('rn_sc2','Wide curved screen window with a view of a forest','fake window panorama '+_k4,_rscr('vfor'))],'w')
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drblst'+x_+('_o' if o_ else ''),'Heavy round-cornered steel door with a wheel' if not(j_ or o_) else '',('blast vault airtight ship bunker safe '+_k4+' doorway door') if not(j_ or o_) else '','d','Doors',OO(_bls,j_,bool(o_)),['#6d7a74','#8c9094','#b9742f','#3b4a57','#a5392f','#e6e4dc']))
LAMP.update(lb_crv=(1.985,.35),lb_cr2=(1.985,.35),lb_str=(2.485,.35),lb_st2=(2.485,.35))
KM74={'rn_bed':'linen','rn_sc1':'gloss','rn_sc2':'gloss'};KM74.update({'drblst'+x_+o_:'gloss' for x_ in('','w','q') for o_ in('','_o')});KIT2+=KIT12[K74:]
