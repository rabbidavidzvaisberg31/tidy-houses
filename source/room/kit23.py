"""Gothic Revival (runs in kit2's namespace, after kit22): Gothic Revival oak, pointed arches, iron rings of candles, carved stone"""
DOK=(.36,.22,.13);LST=(1.45,1.38,1.24);IR3=(.07,.068,.07);GFA=['#7a2436','#2f4468','#2f5d46','#8a6a2f','#4a3560','#6b6f75','#d9cfba'];GWD=['#ffffff','#c9a27a','#6b5140','#3a3230'];GPT=['#4a5a52','#33475c','#6b2f33','#e6dfcf','#3b3a3a','#7d7a5c']
def gon(m,mat,pts,y0,y1,C=(1,1,1)):   # a flat shape with thickness, closed on both faces, the grain running true
    p=np.array(pts,float);n=len(p);a2=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]);p=p if a2<0 else p[::-1];c=p.mean(0);P=[];N=[];F=[];Q=[]
    for y,e in((y1,1),(y0,-1)):k=len(P);P+=[(c[0],y,c[1])]+[(x,y,z) for x,z in p];N+=[(0,e,0)]*(n+1);Q+=[(q[2],q[0]) for q in P[k:]];F+=[[k,k+1+i,k+1+(i+1)%n] for i in range(n)]
    for i in range(n):a,b=p[i],p[(i+1)%n];d=b-a;l=np.hypot(*d)+1e-9;nn=(-d[1]/l,0,d[0]/l);k=len(P);P+=[(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])];N+=[nn]*4;Q+=[(0,y0),(l,y0),(l,y1),(0,y1)];F+=[[k,k+1,k+2],[k,k+2,k+3]]
    P,N,F=np.array(P,float),np.array(N,float),np.array(F);q=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=(q*N[F[:,0]]).sum(1)<0;F[bad]=F[bad][:,::-1];m.add(mat,P,F,np.array(Q,float),C,N)
def spand(m,mat,p,top,D,C,c=(0,0,0)):   # the solid part above a pointed opening: front, back and the curve underneath
    p=np.array(p);n=len(p);x,y,z=c
    for e in(1,-1):P=np.r_[np.c_[p[:,0],p[:,1],np.full(n,e*D/2)],np.c_[p[:,0],np.full(n,top),np.full(n,e*D/2)]];F=np.array([[i,i+1,n+i+1] for i in range(n-1)]+[[i,n+i+1,n+i] for i in range(n-1)]);F=F[:,::-1] if (np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])[2]*e)<0 else F;m.add(mat,P+[x,y,z],F,P[:,:2],C,np.tile((0,0,float(e)),(2*n,1)))
    s=np.gradient(p,axis=0);s/=np.linalg.norm(s,axis=1,keepdims=True);nn=np.c_[-s[:,1],s[:,0],0*s[:,0]];nn=nn*np.where((nn[:,1]>0)[:,None],-1,1);P=np.r_[np.c_[p,np.full(n,D/2)],np.c_[p,np.full(n,-D/2)]];N_=np.r_[nn,nn];F=np.array([[i,i+1,n+i+1] for i in range(n-1)]+[[i,n+i+1,n+i] for i in range(n-1)]);q=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);b=(q*N_[F].mean(1)).sum(1)<0;F[b]=F[b][:,::-1];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];m.add(mat,P+[x,y,z],F,np.c_[np.r_[l,l],P[:,2]],C,N_)
def aout(w,h,n=9,k=1.):   # a pointed arch outline: foot, springing, point
    R=w*k;c=w/2-R;e=np.arccos(np.clip((0-c)/R,-1,1));H=R*np.sin(e);ys=h-H;t=np.linspace(0,e,n);r=[(c+R*np.cos(a),ys+R*np.sin(a)) for a in t];return [(w/2,0)]+r+[(-x,y) for x,y in r[::-1][1:]]+[(-w/2,0)]
def aplate(m,mat,w,h,t,c,C=(1,1,1),k=1.):   # a solid pointed plate facing +z
    o=M();p=np.array(aout(w,h,k=k));gon(o,mat,np.stack([p[:,0],-p[:,1]],1)[::-1],0,t,C);m.merge(o,c,rx=pi/2)
def amould(m,mat,w,h,c,r=.008,C=(1,1,1),k=1.):x,y,z=c;T(m,mat,[(x+a,y+b,z) for a,b in aout(w,h,k=k)],r,7,C)
def apan(m,w,h,c,n,C=DOK,mat='oak',D=None,r=.007):   # a board with n pointed arches carved in it
    x,y,z=c;s=w/n;BW(m,mat,w,h,.018,(x,y,z-.004),C,r=.003,uvrot=True);D=D or tuple(np.array(C)*.62)
    for i in range(n):u=x-w/2+s*(i+.5);aplate(m,mat,s*.74,h*.84,.004,(u,y-h*.42,z+.006),D);amould(m,mat,s*.76,h*.86,(u,y-h*.42,z+.010),r,C);amould(m,mat,s*.52,h*.60,(u,y-h*.42+.01,z+.009),r*.6,C) if s>.16 else None
def finl(m,x,y,z,s=1.,C=DOK,mat='oak'):L(m,mat,[(0,0),(.020*s,0),(.026*s,.012*s),(.014*s,.022*s),(.022*s,.045*s),(.026*s,.060*s),(.016*s,.085*s),(.004*s,.115*s),(0,.118*s)],(x,y,z),C,n=14,sm=1)
def bpost(m,x,z,h,w=.055,C=DOK,f=1):BW(m,'oak',w,h,w,(x,h/2,z),C,r=.006);[BW(m,'oak',w+.018,.022,w+.018,(x,y,z),C,r=.005) for y in(h*.55,h-.02)];finl(m,x,h,z,f,C) if f else None
def gopew(w=1.5):
    m=M();C=DOK
    for s in(-1,1):
        o=M();p=np.array([(.24,0),(.24,.40),(.20,.46),(.20,.62),(.12,.70),(-.10,.76),(-.16,1.0),(-.20,1.06),(-.25,1.0),(-.25,0)]);gon(o,'oak',np.stack([p[:,0],-p[:,1]],1),0,.045,C);q=M();q.merge(o,(0,0,0),rx=pi/2);m.merge(q,(s*(w/2)-(.045 if s>0 else 0),0,0),ry=-pi/2);o=M();amould(o,'oak',.20,.42,(0,0,0),.007,tuple(np.array(C)*1.25));m.merge(o,(s*(w/2+.002),.12,-.02),ry=s*pi/2)
    BW(m,'oak',w-.08,.035,.42,(0,.43,.0),C,r=.008,uvrot=True);BW(m,'oak',w-.08,.52,.025,(0,.72,-.20),C,r=.005,rx=-.12,uvrot=True);BW(m,'oak',w-.06,.05,.05,(0,.985,-.235),C,r=.012);BW(m,'oak',w-.08,.10,.02,(0,.36,.17),C,r=.004);cush(m,w-.14,.055,.38,(0,.475,.01),puff=.012);return m
def gosof(w=1.75,n=3):
    m=M();C=DOK;D=.74;BW(m,'oak',w,.10,D-.04,(0,.31,0),C,r=.01,uvrot=True);k=(w-.10)/n
    for s in(-1,1):bpost(m,s*(w/2-.03),D/2-.05,.62,.06,f=.8);bpost(m,s*(w/2-.03),-D/2+.04,1.12,.06,f=1.1);cush(m,.075,.07,D-.18,(s*(w/2-.03),.635,-.01),puff=.01);BW(m,'oak',.03,.24,D-.12,(s*(w/2-.03),.48,0),C,r=.004)
    for i in range(n):
        x=(i-(n-1)/2)*k;cush(m,k-.012,.15,D-.12,(x,.43,.03),puff=.025);h=.86 if i==(n-1)/2 else .74
        aplate(m,'oak',k-.008,h,.05,(x,.34,-D/2+.01),C,1.1);o=M();p=np.array(aout(k-.11,h-.12,k=1.1));gon(o,'linen',np.stack([p[:,0],-p[:,1]],1)[::-1],0,.045);m.merge(o,(x,.38,-D/2+.055),rx=pi/2);amould(m,'oak',k-.09,h-.10,(x,.37,-D/2+.062),.013,tuple(np.array(C)*1.2),1.1);finl(m,x,.34+h-.015,-D/2+.035,.9)
    BW(m,'oak',w-.10,.05,.02,(0,.24,D/2-.05),C,r=.004);return m
def goarm():
    m=M();C=DOK;w,D=.68,.66;BW(m,'oak',w-.06,.08,D-.06,(0,.33,0),C,r=.008)
    for s in(-1,1):bpost(m,s*(w/2-.03),D/2-.03,.66,.055,f=0);bpost(m,s*(w/2-.03),-D/2+.03,1.22,.055,f=1.1);BW(m,'oak',.07,.035,D-.02,(s*(w/2-.03),.675,.01),C,r=.012);BW(m,'oak',.022,.03,D-.10,(s*(w/2-.03),.14,0),C)
    aplate(m,'oak',w-.10,.92,.035,(0,.36,-D/2+.02),C,1.15);o=M();p=np.array(aout(w-.21,.76,k=1.15));gon(o,'linen',np.stack([p[:,0],-p[:,1]],1)[::-1],0,.045);m.merge(o,(0,.40,-D/2+.055),rx=pi/2);amould(m,'oak',w-.19,.78,(0,.39,-D/2+.060),.012,tuple(np.array(C)*1.2),1.15);finl(m,0,1.265,-D/2+.038,1.1);cush(m,w-.12,.13,D-.10,(0,.425,.02),puff=.025);return m
def godin():
    m=M();C=DOK
    for s in(-1,1):bpost(m,s*.20,.19,.43,.04,f=0);bpost(m,s*.20,-.19,1.02,.04,f=.75);BW(m,'oak',.018,.03,.36,(s*.20,.16,0),C)
    BW(m,'oak',.44,.05,.42,(0,.42,0),C,r=.006);cush(m,.42,.05,.40,(0,.465,.005),puff=.014);BW(m,'oak',.38,.035,.022,(0,.56,-.19),C,r=.004);[amould(m,'oak',.17,.44,(q*.092,.57,-.19),.010,C,1.1) for q in(-1,1)];amould(m,'oak',.36,.50,(0,.57,-.19),.012,C,1.0);ring(m,'oak',.040,.008,(0,.955,-.19),C,n=18,rx=pi/2);BW(m,'oak',.38,.018,.02,(0,.16,.0),C);return m
def gotab(w=2.2,d=.92):
    m=M();C=DOK;k=5;[BW(m,'oak',w,.045,d/k-.002,(0,.735,(i-(k-1)/2)*d/k),tuple(np.array(C)*(.93+.05*(i%3))),r=.004,uvrot=True) for i in range(k)];BW(m,'oak',.09,.05,d+.01,(w/2-.02,.734,0),C,r=.006) if 0 else BW(m,'oak',w-.03,.040,d-.03,(0,.7355,0),C,uvrot=True)
    for s in(-1,1):
        x=s*(w/2-.36);BW(m,'oak',.10,.08,d-.10,(x,.04,0),C,r=.012);BW(m,'oak',.09,.07,d-.16,(x,.675,0),C,r=.010);[bpost(m,x,q*.17,.66,.085,f=0) for q in(-1,1)];o=M();amould(o,'oak',.25,.52,(0,0,0),.016,C,1.1);m.merge(o,(x,.10,0),ry=pi/2)
        [BW(m,'oak',.07,.03,.16,(x,.63,q*.30),C,r=.006,rx=q*.5) for q in(-1,1)]
    BW(m,'oak',w-.72,.10,.045,(0,.20,0),C,r=.008,uvrot=True);return m
def gocof():m=M();C=DOK;w,d,h=1.15,.62,.42;BW(m,'oak',w+.06,.04,d+.06,(0,h,0),C,r=.010,uvrot=True);BW(m,'oak',w-.02,h-.08,d-.02,(0,(h-.02)/2+.03,0),C);[apan(m,w-.12,h-.14,(0,h/2+.02,d/2),5)];o=M();apan(o,w-.12,h-.14,(0,h/2+.02,d/2),5);m.merge(o,(0,0,0),ry=pi);[(lambda o:(apan(o,d-.12,h-.14,(0,h/2+.02,w/2),3),m.merge(o,(0,0,0),ry=s*pi/2)))(M()) for s in(-1,1)];[BW(m,'oak',.07,h,.07,(a*(w/2-.03),h/2,b*(d/2-.03)),C,r=.008) for a in(-1,1) for b in(-1,1)];return m
def goside(h=.62):
    m=M();C=DOK;a=np.arange(8)*pi/4+pi/8;P=np.stack([.27*np.cos(a),-.27*np.sin(a)],1);gon(m,'oak',P,h-.03,h,C);gon(m,'oak',P*.93,h-.075,h-.03,tuple(np.array(C)*.85));bpost(m,0,0,h-.07,.075,f=0);[(lambda o:(T(o,'oak',[(.02,.24,0),(.12,.20,0),(.19,.09,0),(.24,.02,0)],.020,8,C,k=5),m.merge(o,(0,0,0),ry=q)))(M()) for q in np.arange(4)*pi/2+pi/4];return m
def goshl(w=1.15,h=2.15):
    m=M();C=DOK;D=.36;BW(m,'oak',w,.55,D,(0,.275,0),C,r=.005,uvrot=True);apan(m,w-.10,.42,(0,.29,D/2+.004),4);BW(m,'oak',w,h-.55,.02,(0,(h+.55)/2,-D/2+.01),tuple(np.array(C)*.8));BW(m,'oak',w+.05,.035,D+.04,(0,.565,.01),C,r=.008);BW(m,'oak',w+.07,.05,D-.01,(0,h,.03),C,r=.010)
    for x in(-w/2+.02,0,w/2-.02):BW(m,'oak',.04,h-.57,D-.06,(x,(h+.57)/2,-.03),C,r=.004)
    [BW(m,'oak',w-.05,.022,D-.08,(0,y,-.03),C,r=.003,uvrot=True) for y in(.93,1.28,1.63)];k=w/2-.03
    for s in(-1,1):
        x=s*(w/4-.005);W=k-.02;p=aout(W,.40,k=1.05);Y=h-.02
        spand(m,'oak',p[1:-1],.43,.022,C,(x,Y-.44,D/2-.059))
        amould(m,'oak',W-.004,.40,(x,Y-.44,D/2-.045),.010,tuple(np.array(C)*1.2),1.05)
    [finl(m,s*w/2,h+.02,D/2-.04,1.1) for s in(-1,1)];return m
def gosid(w=1.7,h=.92,n=4):m=M();C=DOK;D=.48;BW(m,'oak',w-.02,h-.10,D-.03,(0,h/2+.02,-.01),C,uvrot=True);BW(m,'oak',w+.06,.045,D+.05,(0,h-.022,.0),C,r=.010,uvrot=True);BW(m,'oak',w+.02,.09,D,(0,.045,0),C,r=.010);k=w/n;[(apan(m,k-.03,h-.38,((i-(n-1)/2)*k,.41,D/2-.018),1,r=.010),BW(m,'oak',k-.03,.13,.018,((i-(n-1)/2)*k,h-.125,D/2-.018),tuple(np.array(C)*1.1),r=.004,uvrot=True),S(m,'brass',.012,((i-(n-1)/2)*k,h-.125,D/2+.0),n=10),S(m,'brass',.011,((i-(n-1)/2)*k+(k*.38 if i%2==0 else -k*.38),.46,D/2),n=10)) for i in range(n)];[BW(m,'oak',.05,h-.06,.05,(s*(w/2-.02),h/2,D/2-.02),C,r=.008) for s in(-1,1)];return m
def gobed(w=1.60,l=2.05):
    m=M();C=DOK;z=-l/2-.03;[bpost(m,s*(w/2+.05),z,1.45,.085,f=1.6) for s in(-1,1)];[bpost(m,s*(w/2+.05),l/2+.03,.78,.085,f=1.3) for s in(-1,1)];BW(m,'oak',w+.02,1.0,.035,(0,.72,z),C,r=.004,uvrot=True);n=5;k=(w-.02)/n
    [(aplate(m,'oak',k-.02,.78,.012,((i-(n-1)/2)*k,.42,z+.014),tuple(np.array(C)*.7)),amould(m,'oak',k-.02,.80,((i-(n-1)/2)*k,.42,z+.026),.011,tuple(np.array(C)*1.2))) for i in range(n)];aplate(m,'oak',w*.62,.52,.035,(0,1.18,z-.017),C,.72);amould(m,'oak',w*.58,.48,(0,1.19,z+.022),.012,tuple(np.array(C)*1.2),.72);ring(m,'oak',.10,.012,(0,1.40,z+.020),tuple(np.array(C)*1.2),n=26,rx=pi/2);[ring(m,'oak',.038,.007,(.048*np.cos(a),1.40+.048*np.sin(a),z+.020),tuple(np.array(C)*1.2),n=16,rx=pi/2) for a in np.arange(4)*pi/2+pi/4];finl(m,0,1.685,z,1.4)
    BW(m,'oak',w+.02,.40,.03,(0,.44,l/2+.03),C,r=.004,uvrot=True);apan(m,w-.02,.34,(0,.44,l/2+.05),7);[BW(m,'oak',.035,.16,l,(s*(w/2+.05),.30,0),C,r=.006) for s in(-1,1)];b=K.bed(w-.02,l-.05);q=M()
    for mat,v in b.p.items():
        for P in v:
            if mat not in('oak','walnut') and P[0][:,1].min()>.2 and not(P[0][:,1].max()>.6 and np.ptp(P[0][:,2])<.22 and np.ptp(P[0][:,1])>.3):q.p.setdefault(mat,[]).append(P)
    return m.merge(q,(0,.05,0))
def gonig():m=M();C=DOK;w,h,D=.48,.64,.40;BW(m,'oak',w,h-.08,D-.02,(0,h/2,-.01),C);BW(m,'oak',w+.05,.035,D+.04,(0,h-.017,0),C,r=.008,uvrot=True);BW(m,'oak',w+.02,.07,D,(0,.035,0),C,r=.008);apan(m,w-.06,.36,(0,.27,D/2-.012),2);BW(m,'oak',w-.06,.10,.016,(0,.525,D/2-.012),tuple(np.array(C)*1.1),r=.004,uvrot=True);S(m,'brass',.011,(0,.525,D/2+.004),n=10);return m
def gowar(w=1.25,h=2.15):m=M();C=DOK;D=.58;BW(m,'oak',w,h-.14,D-.03,(0,h/2,-.015),C,uvrot=False);BW(m,'oak',w+.08,.07,D+.05,(0,h-.035,.0),C,r=.012,uvrot=True);BW(m,'oak',w+.05,.12,D+.02,(0,.06,0),C,r=.010);[apan(m,w/2-.06,h-.62,(s*(w/4-.012),h/2+.14,D/2-.022),2,r=.010) for s in(-1,1)];[apan(m,w/2-.06,.26,(s*(w/4-.012),.30,D/2-.022),1) for s in(-1,1)];[BW(m,'brass',.022,.13,.010,(s*.035,h*.52,D/2-.004),r=.004) for s in(-1,1)];[BW(m,'oak',.06,h-.10,.05,(s*(w/2-.02),h/2,D/2-.02),C,r=.008) for s in(-1,1)];[finl(m,s*w/2,h,D/2-.02,1.3) for s in(-1,0,1)];[amould(m,'oak',w/2-.04,.20,(s*w/4,h-.01,D/2-.01),.014,C,.8) for s in(-1,1)];return m
def golec():   # reading stand with an open book
    m=M();C=DOK;a=np.arange(8)*pi/4+pi/8;gon(m,'oak',np.stack([.24*np.cos(a),-.24*np.sin(a)],1),0,.06,C);bpost(m,0,0,.98,.11,f=0);[(lambda o:(amould(o,'oak',.085,.55,(0,.20,.057),.006,tuple(np.array(C)*1.25)),m.merge(o,(0,0,0),ry=q)))(M()) for q in np.arange(4)*pi/2];o=M();BW(o,'oak',.58,.025,.42,(0,0,0),C,r=.006,uvrot=True);BW(o,'oak',.58,.05,.02,(0,.03,.205),C,r=.005)
    for s in(-1,1):
        q=M();BW(q,'leather' if 0 else 'matte',.19,.010,.29,(0,0,0),(.30,.08,.08),r=.003);BW(q,'paper',.18,.022,.275,(-.002*s,.015,0),(1,.96,.86),r=.006);[B(q,'black',.135,.0008,.004,(0,.0268,-.10+.022*i),(.6,.5,.4)) for i in range(10)];o.merge(q,(s*.094,.022,.0),rz=s*.10)
    m.merge(o,(0,1.04,.02),rx=.42);return m
def cndl(m,x,y,z,h=.075,r=.010):cy(m,'ceramic',r,h,(x,y,z),(1.0,.96,.86),n=14);L(m,'glow',[(0,0),(.006,.007),(.007,.016),(.003,.032),(0,.040)],(x,y+h,z),(1.,.72,.34),n=9,sm=1)
def gochn(R=.55,two=True):   # iron rings of candles on chains
    m=M();H=1.10;cy(m,'black',.06,.03,(0,-.03,0),IR3,n=24)
    for r,y,n in((R,-H,12),(R*.55,-H+.30,6)) if two else((R,-H,8),):
        [BW(m,'black',2*pi*r/36*1.06,.045,.010,(r*np.sin(a),y,r*np.cos(a)),IR3,r=.001,ry=a) for a in np.arange(36)*2*pi/36]
        for i in range(n):a=i*2*pi/n;c,s=np.cos(a),np.sin(a);x,z=(r+.045)*c,(r+.045)*s;T(m,'black',[(r*c,y,r*s),((r+.03)*c,y-.02,(r+.03)*s),(x,y+.012,z)],.005,6,IR3,k=4);L(m,'black',[(0,0),(.022,.004),(.026,.014),(.023,.014),(0,.006)],(x,y+.010,z),IR3,n=16);cndl(m,x,y+.016,z);aplate(m,'black',.05,.07,.004,(r*c,y+.02,r*s),IR3) if 0 else None
        for i in range(4 if r==R else 3):a=i*2*pi/(4 if r==R else 3)+.26;bar7(m,'black',(r*np.cos(a),y+.02,r*np.sin(a)),(.02*np.cos(a),-.28 if r==R else -.30,.02*np.sin(a)),.0045,IR3,6)
    [ring(m,'black',.022,.004,(0,-.05-.040*i,0),IR3,n=14,rx=pi/2) if i%2 else (lambda o:(ring(o,'black',.022,.004,(0,0,0),IR3,n=14,rx=pi/2),m.merge(o,(0,-.05-.040*i,0),ry=pi/2)))(M()) for i in range(6)];return m
JWL=[(.16,.28,.85),(.85,.12,.12),(1.,.72,.22),(.18,.60,.32),(.52,.26,.70)]
def golan():   # six-sided lantern with colored panes, on a chain
    m=M();cy(m,'black',.05,.02,(0,-.02,0),IR3,n=20);cy(m,'black',.004,.46,(0,-.48,0),IR3);y0,y1=-1.0,-.62;r=.13;A=np.arange(6)*pi/3
    for i,a in enumerate(A):
        c,s=np.cos(a),np.sin(a);bar7(m,'black',(r*c,y0,r*s),(r*c,y1,r*s),.007,IR3,7);bar7(m,'black',(r*c,y1,r*s),(.02*c,-.49,.02*s),.006,IR3,7);b=a+pi/6;q=r*np.cos(pi/6);o=M();w=r*.98;BW(o,'clear',w,y1-y0-.01,.004,(0,0,q),JWL[i%5],r=.001);amould(o,'black',w*.92,y1-y0-.04,(0,-(y1-y0)/2+.01,q+.003),.004,IR3,1.);[BW(o,'black',w+.006,.018,.014,(0,h,q),IR3,r=.003) for h in(-(y1-y0)/2,(y1-y0)/2)];m.merge(o,(0,(y0+y1)/2,0),ry=b)
        P=[(r*c,y1,r*s),(r*np.cos(a+pi/3),y1,r*np.sin(a+pi/3)),(.02*np.cos(a+pi/3),-.49,.02*np.sin(a+pi/3)),(.02*c,-.49,.02*s)];m.add('black',np.array(P+P),np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7]]),np.zeros((8,2)),IR3,np.array([[c,.6,s]]*4+[[-c,-.6,-s]]*4))
    cy(m,'black',.03,.02,(0,y0,0),IR3);cndl(m,0,y0+.02,0,.12,.016);finl(m,0,y0-.06,0,.55,IR3,'black');return m
def goscn():   # iron wall bracket with two candles
    m=M();aplate(m,'black',.11,.34,.012,(0,-.16,0),IR3);amould(m,'black',.09,.29,(0,-.145,.014),.004,(.2,.2,.2))
    for s in(-1,1):T(m,'black',[(0,-.08,.01),(s*.05,-.12,.06),(s*.11,-.08,.09),(s*.115,-.02,.09)],.006,8,IR3,k=6);L(m,'black',[(0,0),(.028,.004),(.034,.018),(.031,.018),(0,.006)],(s*.115,-.02,.09),IR3,n=18);cndl(m,s*.115,-.012,.09,.10,.012)
    return m
def gofla():   # standing candelabra
    m=M();H=1.42;[T(m,'black',[(0,.16,0),(.10*np.cos(a),.13,.10*np.sin(a)),(.20*np.cos(a),.02,.20*np.sin(a)),(.24*np.cos(a),.012,.24*np.sin(a))],.010,8,IR3,k=6) for a in np.arange(3)*2.0944+.5];cy(m,'black',.012,H-.12,(0,.13,0),IR3,n=14);[S(m,'black',.026,(0,y,0),IR3,sy=.7,n=14) for y in(.17,.75,1.18)]
    for i in range(5):x=(i-2)*.13;y=H-.04-.05*abs(i-2);T(m,'black',[(0,1.12,0),(x*.6,1.10,0),(x,1.18,0),(x,y,0)],.007,8,IR3,k=6) if i!=2 else None;L(m,'black',[(0,0),(.030,.004),(.036,.016),(.033,.016),(0,.006)],(x,y,0),IR3,n=18);cndl(m,x,y+.008,0,.12,.012)
    return m
def gotlp():   # table lamp: a small leaded shade on an iron column
    m=M();L(m,'black',[(0,0),(.09,0),(.095,.012),(.05,.03),(.02,.05),(.014,.09),(.020,.12),(.013,.16),(.012,.38),(0,.38)],C=IR3,n=32,sm=2);n=8;y0,y1=.34,.52;r0,r1=.19,.045
    for i in range(n):
        a,b=i*2*pi/n,(i+1)*2*pi/n;q=lambda r,y,t:(r*np.cos(t),y,r*np.sin(t));rm=r1+(r0-r1)*.72;ym=y1+(y0-y1)*.72
        for (ra,ya,rb,yb),C in(((r0,y0,rm,ym),JWL[i%2]),((rm,ym,r1,y1),(1.0,.84,.50))):P=[q(ra,ya,a),q(ra,ya,b),q(rb,yb,b),q(rb,yb,a)];nn=np.array([np.cos((a+b)/2),.7,np.sin((a+b)/2)]);nn/=np.linalg.norm(nn);m.add('shade' if 0 else 'glow',np.array(P+P),np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7]]),np.zeros((8,2)),tuple(np.array(C)*.62),np.array([nn]*4+[-nn]*4))
        bar7(m,'black',q(r0,y0,a),q(r1,y1,a),.0035,IR3,6);bar7(m,'black',q(r0,y0,a),q(r0,y0,b),.0045,IR3,6);bar7(m,'black',q(rm,ym,a),q(rm,ym,b),.003,IR3,6)
    cy(m,'black',.048,.012,(0,y1-.004,0),IR3,n=20);finl(m,0,y1+.006,0,.5,IR3,'black');return m
def gofir(w=1.7,h=1.55):   # carved stone chimneypiece, a fire under a pointed arch
    m=M();C=LST;D=.46;W=.98;k=1.15;p=aout(W,.98,k=k);[BW(m,'concr',(w-W)/2,h-.22,D,(s*(w+W)/4,(h-.22)/2,0),C,r=.012) for s in(-1,1)]
    spand(m,'concr',p[1:-1],h-.22,D,C)
    ys=p[1][1];BW(m,'concr',w+.10,.10,D+.10,(0,h-.17,.02),C,r=.020);BW(m,'concr',w+.18,.07,D+.16,(0,h-.085,.03),C,r=.018);BW(m,'concr',w+.24,.05,D+.20,(0,h-.025,.03),C,r=.012);[amould(m,'concr',W+.03+q,.98+.02+q*.7,(0,0,D/2+.004),.022,C,k) for q in(0,.10)]
    for s in(-1,1):
        x=s*(w/2-.13);BW(m,'concr',.26,.16,.12,(x,.08,D/2+.03),C,r=.010);L(m,'concr',[(0,.16),(.075,.16),(.08,.19),(.055,.22),(.052,.92),(.075,.96),(.085,1.02),(.10,1.10),(.10,1.16),(0,1.16)],(x,0,D/2+.02),C,n=20)
        ring(m,'concr',.085,.013,(s*.50,1.13,D/2+.006),C,n=26,rx=pi/2);[ring(m,'concr',.033,.008,(s*.50+.040*np.cos(a),1.13+.040*np.sin(a),D/2+.006),C,n=14,rx=pi/2) for a in np.arange(4)*pi/2+pi/4]
    BW(m,'brick' if 0 else 'black',W+.02,1.02,.03,(0,.50,-D/2+.03),(.9,.8,.75));[BW(m,'black',.02,.9,D-.04,(s*(W/2+.0),.45,0),(.9,.8,.75)) for s in(-1,1)];BW(m,'concr',w+.10,.05,D+.42,(0,.025,.20),C,r=.010)
    for q in(-1,1):bar7(m,'black',(q*.24,.10,-.12),(q*.24,.10,.12),.012,IR3);T(m,'black',[(q*.24,.05,.12),(q*.24,.12,.13),(q*.24,.24,.12)],.011,8,IR3);S(m,'brass',.024,(q*.24,.26,.12),n=12)
    [T(m,'matte',[(-.30,.15+y,z),(0,.165+y,z+.01),(.31,.145+y,z-.01)],.045,9,(.24,.15,.10),k=4) for y,z in((0,.06),(0,-.06),(.08,0))]
    import kit2;kit2.flames0(m,0,.24,.0,.46)
    return m
def gotap():   # woven hanging: a border, a field of small diamonds and an oak tree
    m=M();w,h=1.1,1.75;F=(.20,.10,.13);BW(m,'wool',w,h,.012,(0,-h/2,.018),F,r=.003,uvrot=True);G_=(.72,.55,.26);[BW(m,'wool',w-2*e,.014,.004,(0,y,.026),G_) for e in(.05,.10) for y in(-e,-h+e)];[BW(m,'wool',.014,h-2*e,.004,(s*(w/2-e),-h/2,.026),G_) for e in(.05,.10) for s in(-1,1)]
    for i in range(7):
        for j in range(12):
            x=(i-3)*.128+(.064 if j%2 else 0);y=-.17-.125*j
            if abs(x)<.42 and not(abs(x)<.30 and -1.42<y<-.42):BW(m,'wool',.026,.026,.003,(x,y,.0255),G_,rz=pi/4)
    T(m,'wool',[(0,-1.40,.026),(.01,-1.15,.027),(-.01,-.95,.027)],.022,7,(.42,.28,.16),k=4);g=rnd(8)
    for i in range(6):a=i*pi/5+.0;T(m,'wool',[(0,-1.05,.027),(.13*np.cos(a),-.93+.12*np.sin(a),.027),(.21*np.cos(a),-.86+.22*np.sin(a),.027)],.009,6,(.42,.28,.16),k=4)
    for i in range(60):a=g.uniform(0,2*pi);r=.27*np.sqrt(g.uniform(0,1));o=M();S(o,'wool',.030,(0,0,0),((.30,.42,.22),(.42,.50,.25),(.62,.50,.20))[i%3],sy=1.4,n=8);q=M();[q.p.setdefault(mt,[]).append((P[0]*[1,1,.14],)+tuple(P[1:])) for mt,v in o.p.items() for P in v];m.merge(q,(r*np.cos(a),-.78+r*.95*np.sin(a),.028),rz=g.uniform(0,3))
    bar7(m,'black',(-w/2-.06,.015,.022),(w/2+.06,.015,.022),.012,IR3);[S(m,'black',.022,(s*(w/2+.07),.015,.022),IR3,n=12) for s in(-1,1)];[BW(m,'wool',.07,.05,.020,(x,.005,.020),F) for x in np.linspace(-w/2+.08,w/2-.08,6)];return m
def gopan(w=.55,h=1.05):   # leaded window saved from the building, framed to hang
    m=M();q=.03;p=aout(w-.03,h-.03);ys=p[1][1];o=M();amould(m,'oak',w,h,(0,-h/2,.018),.020,DOK);BW(m,'oak',w+.04,.04,.036,(0,-h/2,.018),DOK,r=.006);cols,rows=4,7
    for i in range(cols):
        for j in range(rows):
            x0,x1=(-.5+i/cols)*(w-.03),(-.5+(i+1)/cols)*(w-.03);y0,y1=(h-.03)*j/rows,(h-.03)*(j+1)/rows
            f=lambda x:next((b0+(b1-b0)*((x-a0)/(a1-a0)) for (a0,b0),(a1,b1) in zip(p[1:-2],p[2:-1]) if min(a0,a1)-1e-9<=x<=max(a0,a1)+1e-9 and abs(a1-a0)>1e-9),ys)
            X=np.linspace(x0,x1,4)
            for a,b in zip(X[:-1],X[1:]):
                ta,tb=min(y1,f(a)),min(y1,f(b))
                if ta<=y0+.002 and tb<=y0+.002:continue
                P=[(a,y0-h/2,.018),(b,y0-h/2,.018),(b,max(tb,y0)-h/2,.018),(a,max(ta,y0)-h/2,.018)];C=JWL[(i*(1 if j%2 else 2)+j)%5] if (i in(0,3) or j in(0,3,6)) else (.92,.95,.84);m.add('clear',np.array(P),np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),C,np.array([[0,0,1.]]*4))
    [bar7(m,'black',((-.5+i/cols)*(w-.03),-h/2,.018),((-.5+i/cols)*(w-.03),-h/2+(h-.03 if i==2 else p[4][1]),.018),.0035,IR3,6) for i in range(1,cols)];[bar7(m,'black',(-w/2+.01,-h/2+(h-.03)*j/rows,.018),(w/2-.01,-h/2+(h-.03)*j/rows,.018),.0035,IR3,6) for j in range(1,rows) if (h-.03)*j/rows<ys+.05]
    ring(m,'black',.014,.0025,(0,h/2+.032,.018),IR3,n=14,rx=pi/2);return m
def gocan():m=M();[(L(m,'black',[(0,0),(.045,0),(.048,.008),(.018,.022),(.010,.04),(.014,h*.5),(.009,h*.55),(.012,h-.02),(.030,h-.01),(.032,h),(0,h)],(x,0,z),IR3,n=22,sm=1),cndl(m,x,h,z,c,.011)) for x,z,h,c in((-.085,.02,.17,.13),(.0,-.04,.26,.15),(.085,.03,.12,.10))];return m
def cbody(m,mat,w,top,d,z,snk):   # the body of a floor cabinet from .10 up; under a sink it stops below the bowl, with only its sides and back above
    y1=.62 if snk else top;BW(m,mat,w,y1-.10,d,(0,(y1+.10)/2,z),r=.003)
    if snk:[BW(m,mat,.018,top-.60,d,(s*(w/2-.009),(top+.60)/2,z),r=.002) for s in(-1,1)];BW(m,mat,w-.02,top-.60,.018,(0,(top+.60)/2,z-d/2+.009),r=.002)
def gobas(w=.60,k='door'):   # kitchen cabinet: pointed panels under a slab of stone
    m=M();h=.90;D=.60;z=D/2-.02;cbody(m,'enamel',w,h-.04,D-.05,-.025,k=='sink');BW(m,'black',w-.02,.10,D-.12,(0,.05,-.03),IR3)
    if k!='sink':BW(m,'concr',w,.045,D+.02,(0,h-.0225,0),(1.15,1.12,1.05),r=.006)
    q=w/2 if w>.5 else w;n=2 if w>.5 else 1;H=h-.18 if k!='sink' else .50
    if k=='draw':
        H=h-.17;[(BW(m,'enamel',w-.012,H*f-.008,.02,(0,.115+H*(o+f/2),z),r=.004),[amould(m,'enamel',H*f*.62,(w-.09),(0,0,0),.004) for _ in()],T(m,'black',[(-.045,.115+H*(o+f/2)+.012,z+.010),(-.035,.115+H*(o+f/2)-.012,z+.026),(.035,.115+H*(o+f/2)-.012,z+.026),(.045,.115+H*(o+f/2)+.012,z+.010)],.005,7,IR3,k=5)) for f,o in((.42,0),(.32,.42),(.26,.74))]
    else:
        y=.112+H/2
        for i in range(n):x=(i-(n-1)/2)*q;BW(m,'enamel',q-.010,H,.018,(x,y,z),r=.003);aplate(m,'enamel',q*.66,H*.84,.003,(x,y-H*.42,z+.009),(.80,.80,.80));amould(m,'enamel',q*.68,H*.86,(x,y-H*.43,z+.012),.008);ring(m,'black',.013,.0028,(x+(1 if i==0 else -1)*(q/2-.035),y+H*.05,z+.014),IR3,n=14,rx=pi/2)
    if k=='sink':
        sw=w-.06;G=(1.25,1.2,1.1);[BW(m,'concr',.03,.045,D+.02,(s*(w/2-.015),h-.0225,0),(1.15,1.12,1.05),r=.004) for s in(-1,1)];BW(m,'concr',w,.045,.09,(0,h-.0225,-D/2+.035),(1.15,1.12,1.05),r=.004);BW(m,'concr',sw,.25,.05,(0,h-.125,D/2+.015),G,r=.012);BW(m,'concr',sw,.24,.03,(0,h-.13,-D/2+.09),G);[BW(m,'concr',.035,.24,D-.09,(s*(sw/2-.017),h-.13,.05),G) for s in(-1,1)];BW(m,'concr',sw,.02,D-.09,(0,h-.24,.05),G);cy(m,'black',.022,.004,(0,h-.231,.05),IR3,n=20);[(lambda o:(apan(o,sw/2-.04,.18,(0,0,0),2,G,'concr',tuple(np.array(G)*.8),.004),m.merge(o,(s*sw/4,h-.125,D/2+.036))))(M()) for s in(-1,1)]
        T(m,'black',[(0,h,-D/2+.045),(0,h+.24,-D/2+.045),(0,h+.33,-D/2+.09),(0,h+.31,-D/2+.18),(0,h+.25,-D/2+.195)],.011,10,IR3,k=7);[(cy(m,'black',.014,.05,(s*.10,h,-D/2+.045),IR3,n=14),bar7(m,'black',(s*.10-.03,h+.052,-D/2+.045),(s*.10+.03,h+.052,-D/2+.045),.005,IR3)) for s in(-1,1)]
    return m
def gorng(w=.95):   # black iron range with brass rails
    m=M();D=.66;h=.90;BW(m,'black',w,h-.16,D-.04,(0,h/2+.05,-.02),IR3,r=.010);BW(m,'black',w+.03,.04,D+.02,(0,h-.02,0),(.11,.11,.115),r=.010);[L(m,'black',[(0,0),(.03,0),(.035,.02),(.02,.06),(.03,.13),(0,.13)],(a*(w/2-.07),0,b*(D/2-.09)),IR3,n=14) for a in(-1,1) for b in(-1,1)];z=D/2-.035
    for x,q in((-w*.20,.50),(w*.29,.32)):BW(m,'black',q,.42,.022,(x,.47,z),(.13,.13,.135),r=.010);amould(m,'brass',q*.70,.33,(x,.295,z+.013),.005,k=.8);bar7(m,'brass',(x-q*.34,.655,z+.045),(x+q*.34,.655,z+.045),.008);[bar7(m,'brass',(x+s*q*.30,.655,z+.01),(x+s*q*.30,.655,z+.045),.006) for s in(-1,1)]
    BW(m,'black',w-.05,.09,.02,(0,.195,z),(.13,.13,.135),r=.006);bar7(m,'brass',(-w/2+.03,.845,D/2+.035),(w/2-.03,.845,D/2+.035),.009);[bar7(m,'brass',(s*(w/2-.06),.845,D/2-.03),(s*(w/2-.06),.845,D/2+.035),.007) for s in(-1,1)];[(cy(m,'brass',.017,.024,(x,.765,z+.002),n=16,rx=pi/2)) for x in np.linspace(-w*.40,w*.40,6)]
    for x in(-w*.31,0,w*.31):
        for q in(-.14,.13):[ring(m,'black',r,.005,(x,h+.012,q),(.05,.05,.052),n=24) for r in(.045,.085)];[bar7(m,'black',(x+.02*np.cos(a),h+.014,q+.02*np.sin(a)),(x+.10*np.cos(a),h+.014,q+.10*np.sin(a)),.005,(.05,.05,.052),6) for a in np.arange(4)*pi/2]
    BW(m,'black',w+.03,.26,.03,(0,h+.12,-D/2+.02),IR3,r=.006);BW(m,'black',w+.03,.02,.14,(0,h+.255,-D/2+.075),(.11,.11,.115),r=.006);bar7(m,'brass',(-w/2,h+.30,-D/2+.14),(w/2,h+.30,-D/2+.14),.006);[bar7(m,'brass',(s*(w/2-.02),h+.26,-D/2+.14),(s*(w/2-.02),h+.30,-D/2+.14),.005) for s in(-1,1)];return m
def gowst():m=M();C=DOK;w,h,D=.72,.80,.48;BW(m,'oak',w-.04,h-.19,D-.04,(0,h/2+.05,-.01),C,uvrot=True);BW(m,'concr',w+.03,.045,D+.03,(0,h-.0225,0),(1.15,1.12,1.05),r=.008);apan(m,w-.10,h-.34,(0,h/2+.02,D/2-.026),3);[BW(m,'oak',.055,h-.05,.055,(a*(w/2-.02),(h-.05)/2,b*(D/2-.025)),C,r=.008) for a in(-1,1) for b in(-1,1)];L(m,'concr',[(0,0),(.09,0),(.16,.045),(.195,.115),(.198,.13),(.18,.13),(.145,.06),(.06,.022),(0,.018)],(0,h,.03),(1.45,1.38,1.26),n=48,sm=2);T(m,'black',[(0,h,-.185),(0,h+.23,-.185),(0,h+.275,-.14),(0,h+.255,-.06),(0,h+.23,-.055)],.010,9,IR3,k=6);[(cy(m,'black',.013,.04,(s*.10,h,-.185),IR3,n=14),bar7(m,'black',(s*.10-.026,h+.044,-.185),(s*.10+.026,h+.044,-.185),.0045,IR3)) for s in(-1,1)];return m
def goivy():   # carved stone planter with trailing ivy
    m=M();a=np.arange(8)*pi/4+pi/8;P=lambda r:np.stack([r*np.cos(a),-r*np.sin(a)],1);gon(m,'concr',P(.20),0,.07,LST);gon(m,'concr',P(.11),.07,.24,LST);gon(m,'concr',P(.23),.24,.52,LST);gon(m,'concr',P(.255),.52,.57,LST);[(lambda o:(amould(o,'concr',.12,.21,(0,.275,.214),.007,LST),m.merge(o,(0,0,0),ry=q)))(M()) for q in np.arange(8)*pi/4+pi/2];cy(m,'soil',.215,.01,(0,.565,0),(1.5,1.2,1.0),n=24);g=rnd(5)
    for i in range(16):
        q=i*2.4;l=g.uniform(.18,.50);p=lambda t:(np.cos(q)*(.10+.19*min(1,t*1.6)),.58+.10*np.sin(min(1,t*1.6)*pi)-max(0,t-.45)*l*1.8,np.sin(q)*(.10+.19*min(1,t*1.6)));pts=[p(t) for t in np.linspace(0,1,7)];T(m,'leafm',pts,.0028,5,(.22,.30,.14))
        for j in range(9):b=p(.1+.1*j);[leaf(m,b,q+s*1.3+g.uniform(-.3,.3),g.uniform(-.2,.5),.062,.052,((.15,.30,.12),(.22,.38,.16))[j%2],droop=.4,nt=2,ns=2) for s in(-1,1)]
    return m
def gobel():   # the old tower bell on an oak stand
    m=M();C=DOK;[(BW(m,'oak',.09,.07,.62,(s*.36,.035,0),C,r=.010),BW(m,'oak',.08,.92,.08,(s*.36,.52,0),C,r=.008),[BW(m,'oak',.05,.34,.05,(s*.36,.20,q*.15),C,r=.006,rx=-q*.7) for q in(-1,1)]) for s in(-1,1)];BW(m,'oak',.86,.09,.09,(0,1.0,0),C,r=.010);BW(m,'oak',.72,.06,.05,(0,.16,0),C,r=.006);L(m,'brass',[(.0,.90),(.05,.90),(.09,.885),(.12,.83),(.135,.70),(.155,.58),(.20,.48),(.255,.425),(.260,.405),(.240,.405),(.185,.47),(.135,.60),(.10,.82),(0,.85)],C=(.62,.50,.34),n=52,sm=3);[ring(m,'brass',r,.004,(0,y,0),(.62,.50,.34),n=48) for r,y in((.137,.70),(.140,.675),(.235,.445))];BW(m,'black',.10,.07,.05,(0,.93,0),IR3,r=.006);cy(m,'black',.010,.36,(0,.44,0),IR3);S(m,'black',.038,(0,.43,0),IR3,n=16);return m
def goben(w=1.3):m=M();C=LST;BW(m,'concr',w,.09,.44,(0,.435,0),C,r=.014);[(BW(m,'concr',.16,.35,.36,(s*(w/2-.20),.215,0),C,r=.012),BW(m,'concr',.22,.06,.42,(s*(w/2-.20),.03,0),C,r=.010),(lambda o:(amould(o,'concr',.22,.27,(0,.08,.0),.012,C),m.merge(o,(s*(w/2-.20)+s*.083,0,0),ry=s*pi/2)))(M())) for s in(-1,1)];return m
def gopin():   # a stone pinnacle for the garden
    m=M();C=LST;BW(m,'concr',.40,.14,.40,(0,.07,0),C,r=.012);BW(m,'concr',.28,.62,.28,(0,.45,0),C,r=.008);[(lambda o:(amould(o,'concr',.17,.48,(0,.18,.141),.010,C),aplate(o,'concr',.30,.24,.05,(0,.74,.125),C,.9),m.merge(o,(0,0,0),ry=q)))(M()) for q in np.arange(4)*pi/2]
    P=[(-.13,.80,-.13),(.13,.80,-.13),(.13,.80,.13),(-.13,.80,.13),(0,1.62,0)]
    for i in range(4):q=np.array([P[i],P[(i+1)%4],P[4]]);n=np.cross(q[2]-q[0],q[1]-q[0]);n/=np.linalg.norm(n);m.add('concr',q,np.array([[0,2,1]]) if np.cross(q[2]-q[0],q[1]-q[0])@n>0 else np.array([[0,1,2]]),q[:,:2],C,np.tile(n,(3,1)))
    for y in(.98,1.16,1.34):r=.13*(1.62-y)/.82;[S(m,'concr',.030,(a*r,y,b*r),C,n=9) for a in(-1,1) for b in(-1,1)]
    S(m,'concr',.045,(0,1.63,0),C,n=14);[S(m,'concr',.032,(.055*np.cos(a),1.60,.055*np.sin(a)),C,n=10) for a in np.arange(4)*pi/2];return m
DG='Gothic'
add12(DG,'Seating',[('go_pew','Oak pew','bench long seat entry dining',gopew,GFA),('go_sof','Triple-arch settee','sofa couch carved revival living',gosof,GFA),('go_sof2','Double-arch settee','sofa loveseat couch carved revival living',O(gosof,w=1.25,n=2),GFA),('go_arm','Tall arch armchair','chair carved throne revival living',goarm,GFA),('go_din','Tracery dining chair','chair carved revival',godin,GFA)])
add12(DG,'Tables',[('go_tab','Refectory table','dining long trestle oak revival',gotab,GWD),('go_cof','Carved chest table','coffee table oak revival living',gocof,GWD),('go_sid','Eight-sided side table','end table oak revival',goside,GWD),('go_nig','Arched night table','nightstand bedside oak revival bedroom',gonig,GWD),('go_lec','Reading stand with a book','lectern podium oak office study revival',golec,GWD)])
add12(DG,'Storage',[('go_shl','Pointed-arch bookcase','shelves library oak revival study',goshl,GWD),('go_sbd','Carved sideboard','buffet cabinet oak revival dining living',gosid,GWD),('go_war','Carved wardrobe','armoire closet oak revival bedroom',gowar,GWD)])
add12(DG,'Beds',[('go_bed','Arched oak bed','queen bedroom sleep tall headboard carved revival',gobed,GFA)])
add12(DG,'Lamps',[('go_chn','Two-tier candle ring chandelier','light ceiling iron great hall dining living',gochn),('go_chs','Candle ring chandelier','light ceiling iron dining kitchen',O(gochn,R=.38,two=False)),('go_lan','Colored-glass lantern','light ceiling hanging iron entry hallway',golan)],'c')
add12(DG,'Lamps',[('go_scn','Two-candle wall bracket','light sconce iron hallway',goscn)],'w')
add12(DG,'Lamps',[('go_fla','Standing candelabra','floor light candles iron living',gofla),('go_tlp','Leaded-shade lamp','table light stained glass iron bedroom study',gotlp)])
add12(DG,'Wall art',[('go_tap','Oak tree tapestry','wall hanging woven wool living bedroom',gotap),('go_pan','Saved stained-glass window','wall colored glass leaded',gopan)],'w')
add12(DG,'Little things',[('go_can','Iron candlesticks','candles table mantel dining living',gocan)])
add12(DG,'Kitchen',[('go_bas','Arched base cabinet','counter stone kitchen',gobas,GPT),('go_drw','Stone-top drawer cabinet','counter drawers kitchen',O(gobas,w=.50,k='draw'),GPT),('go_snk','Carved stone sink','basin counter kitchen',O(gobas,w=.90,k='sink'),GPT),('go_rng','Iron and brass range','stove oven kitchen black',gorng)])
add12(DG,'Bathroom',[('go_wst','Stone bowl washstand','vanity sink bathroom oak',gowst,GWD)])
add12(DG,'Heating and cooling',[('go_fir','Stone arch fireplace','chimneypiece mantel hearth fire living great hall',gofir)])
add12(DG,'Plants',[('go_ivy','Ivy in a carved planter','trailing plant stone pot entry living outdoor',goivy)])
add12(DG,'Garden',[('go_ben','Carved stone bench','garden seat yard outdoors',goben),('go_pin','Stone pinnacle','garden ornament yard outdoors statue',gopin)])
add12(DG,'Music',[('go_bel','Old tower bell','bronze bell stand entry living',gobel)])
KM23={i:'linen' for i in 'go_pew go_sof go_sof2 go_arm go_din go_bed'.split()};KM23.update({i:'oak' for i in 'go_tab go_cof go_sid go_nig go_lec go_shl go_sbd go_war go_wst'.split()});KM23.update({i:'enamel' for i in 'go_bas go_drw go_snk'.split()})
LAMP.update(go_chn=(2,2.6),go_chs=(2,1.8),go_lan=(2,1.2),go_scn=(2,.9),go_fla=(2,1.3),go_tlp=(2,.9),go_fir=(0,1.6),go_can=(0,.6))
