"""Outdoor sports and play (kit7's namespace)."""
KIT7=[]
BLU=(.05,.22,.55);TEA=(.07,.42,.42)
def net7(m,p,q,h,sag=.02,k=.10,C=WHT,r=.0022,top=True):   # a square-mesh net hung between two points, h tall
    p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);n=max(2,round(l/k));v=max(2,round(h/k));f=lambda t,y:tuple(p+(q-p)*t-[0,sag*4*t*(1-t)+y,0])
    for i in range(n+1):bar7(m,'enamel',f(i/n,0),f(i/n,h),r,C,3)
    for j in range(v+1):T(m,'enamel',[f(t,h*j/v) for t in np.linspace(0,1,5)],r,3,C)
    if top:T(m,'enamel',[f(t,0) for t in np.linspace(0,1,9)],.014,6,C)
def grid7(m,a,b,c,d,n,k,C=WHT,r=.0025):   # netting across any four corners a-b-c-d
    a,b,c,d=(np.array(x,float) for x in(a,b,c,d));f=lambda s,t:tuple((a*(1-s)+b*s)*(1-t)+(d*(1-s)+c*s)*t)
    [bar7(m,'enamel',f(i/n,0),f(i/n,1),r,C,3) for i in range(n+1)];[bar7(m,'enamel',f(0,j/k),f(1,j/k),r,C,3) for j in range(k+1)]
def hoop(h=3.05,wall=False,kid=False):
    m=M();s=.72 if kid else 1.;z0=0 if wall else -.1;y=0 if wall else h
    if not wall:
        X(m,'plas',.62*s+.1,.16,.95*s,(0,.10,-.95),DGR,.05,seg=.12);[wheel7(m,(q*.22,.08,-.50),.08,.04) for q in(-1,1)];T(m,'black',[(0,.12,-1.05),(0,h*.62,-1.0),(0,h+.05,-.72)],.045,12,BLK,k=6);[bar7(m,'black',(q*.05,h+.0-e,-.78),(q*.05,h+.42-e,-.13),.016,BLK) for q in(-1,1) for e in(0,.35)];[bar7(m,'black',(q*.18,.18,-.62),(0,h*.42,-1.02),.018,BLK) for q in(-1,1)]
    bz=.10 if wall else -.10
    if wall:[bar7(m,'black',(q*.2,e,0),(q*.2,e,bz),.018,BLK) for q in(-1,1) for e in(.12,.52)]
    X(m,'enamel' if not kid else 'plas',1.35*s,.88*s,.03,(0,y+.36*s,bz),(.88,.88,.88));Z=bz+.018;L_=lambda x0,y0,x1,y1,c:X(m,"gloss",abs(x1-x0)*s+.045,abs(y1-y0)*s+.045,.004,((x0+x1)/2*s,y+(y0+y1)/2*s,Z),c)
    for c,(x,a,b) in((RED,(.29,.06,.50)),(DGR,(.655,-.06,.78))):[L_(q*x,a,q*x,b,c) for q in(-1,1)];[L_(-x,a_,x,a_,c) for a_ in(a,b)]
    R=.225;cz=bz+.15+R;o=M();ring(o,'gloss',R,.010,(0,y,cz),ORG,34);X(o,'gloss',.16,.09,.13,(0,y-.03,bz+.08),ORG);m.merge(o);k=12
    for i in range(k):
        for sg in(-1,1):T(m,'enamel',[((R*(1-.42*t**.8))*np.cos(i*2*pi/k+sg*t*1.2),y-.42*t,cz+(R*(1-.42*t**.8))*np.sin(i*2*pi/k+sg*t*1.2)) for t in np.linspace(0,1,7)],.0035,4,WHT)
    return m
def goal(w=2.4,h=1.6,d=1.0,C=WHT,r=.035,n=20):
    m=M();f=[(-w/2,0,0),(-w/2,h,0),(w/2,h,0),(w/2,0,0)];[bar7(m,'enamel',f[i],f[i+1],r,C,12) for i in range(3)];[S(m,'enamel',r,f[i],C,n=10) for i in(1,2)];b=[(-w/2,0,-d),(-w/2,h,-d*.3),(w/2,h,-d*.3),(w/2,0,-d)];[bar7(m,'enamel',b[i],b[i+1],r*.6,C) for i in range(3)];bar7(m,'enamel',b[0],b[3],r*.6,C);[bar7(m,'enamel',f[i],b[i],r*.6,C) for i in range(4)]
    grid7(m,b[0],b[3],b[2],b[1],n,round(n*h/w));grid7(m,f[1],f[2],b[2],b[1],n,3)
    for i,j in((0,1),(3,2)):grid7(m,f[i],b[i],b[j],f[j],round(n*d/w),round(n*h/w))
    return m
def vball(w=4.5,h=2.24,nh=.9,b=False):
    m=M();[cy(m,'alu',.035,h+.05,(s*w/2,0,0),n=14) for s in(-1,1)];[L(m,'plas',[(.0,.10),(.13,.08),(.16,0)][::-1],(s*w/2,0,0),DGR,20) for s in(-1,1)];net7(m,(-w/2,h,0),(w/2,h,0),nh,.06,.12 if not b else .09);[bar7(m,'jute',(s*w/2,h,0),(s*(w/2+.8),0,z),.004,n=4) for s in(-1,1) for z in(-.6,.6)]
    if b:   # rackets and a shuttlecock on the ground
        for k,(x,z) in enumerate(((.5,.7),(-.5,.8))):racq(m,(x,.02,z),1.0+k)
        L(m,'enamel',[(.0,.0),(.012,.005),(.013,.02),(.030,.07)],(0,.03,.95),WHT,14)
    else:S(m,'gloss',.105,(.9,.105,.7),(.93,.88,.62),n=22);
    return m
def racq(m,c,ry,C=RED,r=.11,l=.67):
    o=M();a=np.linspace(0,2*pi,28);T(o,'gloss',[(r*.86*np.cos(t),0,l-r-.02+r*1.12*np.sin(t)) for t in a],.007,6,C);[bar7(o,'enamel',(x,0,l-r-.02-1.05*np.sqrt(r*r-x*x*1.3)),(x,0,l-r-.02+1.05*np.sqrt(r*r-x*x*1.3)),.0012,WHT,3) for x in np.linspace(-r*.7,r*.7,9)];[bar7(o,'enamel',(-.86*np.sqrt(max(0,r*r-(z/1.12)**2)),0,l-r-.02+z),(.86*np.sqrt(max(0,r*r-(z/1.12)**2)),0,l-r-.02+z),.0012,WHT,3) for z in np.linspace(-r*.9,r*.9,11)];bar7(o,'alu',(0,0,.17),(0,0,l-2.1*r-.02),.005);bar7(o,'plas',(0,0,0),(0,0,.18),.014,DGR);m.merge(o,c,ry=ry)
def tennis():
    m=M();w=4.8;[cy(m,'enamel',.045,1.07,(s*w/2,0,0),GRN,n=14) for s in(-1,1)];net7(m,(-w/2,1.04,0),(w/2,1.04,0),.98,.10,.09,DGR,.0024);T(m,'enamel',[(x*w/2,1.045-.10*(1-x*x),0) for x in np.linspace(-1,1,11)],.028,6,WHT);X(m,'enamel',.05,.92,.012,(0,.47,0),WHT);racq(m,(1.0,.02,.6),.6,BLU,.14,.68);racq(m,(-1.0,.02,.7),-.5,RED,.14,.68);[S(m,'gloss',.033,p,(.72,.82,.12),n=14) for p in((.6,.033,.9),(-.4,.033,.75),(.75,.033,1.0))];return m
def tramp(R=1.5,net=True,h=.75):
    m=M();n=8;ring(m,'steel',R,.03,(0,h,0),n=48);cy(m,'black',R*.80,.012,(0,h-.012,0),(.6,.6,.62),n=44);L(m,'plas',[(R*1.03,h+.005),(R*1.02,h+.035),(R*.83,h+.035),(R*.81,h+.004)],C=BLU,n=48)
    for i in range(n//2):a=i*pi/2+.4;T(m,'steel',[(R*np.cos(a-.3),h,R*np.sin(a-.3)),(R*np.cos(a-.28),.05,R*np.sin(a-.28)),(R*np.cos(a),.03,R*np.sin(a)),(R*np.cos(a+.28),.05,R*np.sin(a+.28)),(R*np.cos(a+.3),h,R*np.sin(a+.3))],.024,8,k=4)
    if net:
        H=h+1.8
        for i in range(n):a=i*2*pi/n;bar7(m,'plas',(R*1.02*np.cos(a),h-.2,R*1.02*np.sin(a)),(R*1.02*np.cos(a),H,R*1.02*np.sin(a)),.026,BLU)
        k=72;[bar7(m,'black',(R*.98*np.cos(i*2*pi/k),h+.03,R*.98*np.sin(i*2*pi/k)),(R*.98*np.cos(i*2*pi/k),H-.03,R*.98*np.sin(i*2*pi/k)),.0022,BLK,3) for i in range(k)];[ring(m,'black',R*.98,.0022,(0,h+.05+i*.118,0),BLK,36,q=3) for i in range(15)];ring(m,'plas',R*.98,.012,(0,H-.03,0),BLU,40,q=5);[bar7(m,'steel',(s*.2,0,R+.35),(s*.2,h,R+.02),.014) for s in(-1,1)];[X(m,'steel',.4,.02,.05,(0,.2+.22*i,R+.26-.10*i)) for i in range(3)]
    return m
def pingp():
    m=M();[X(m,'enamel',1.52,.025,1.365,(0,.75,s*.6875),BLU) for s in(-1,1)];[X(m,'enamel',.02,.002,2.74,(x,.7635,0),WHT) for x in(-.75,0,.75)];[X(m,'enamel',1.52,.002,.02,(0,.7635,s*1.36),WHT) for s in(-1,1)];[X(m,'alu',1.46,.05,.03,(0,.715,s*z)) for s in(-1,1) for z in(.05,1.3)];[bar7(m,'alu',(x,0,s*z),(x,.72,s*z),.022) for x in(-.62,.62) for s in(-1,1) for z in(.3,1.15)];[bar7(m,'alu',(-.62,.15,s*.3),(.62,.15,s*.3),.012) for s in(-1,1)];o=M();net7(o,(-.88,.915,0),(.88,.915,0),.14,.003,.03,WHT,.0012,False);m.merge(o);X(m,'enamel',1.78,.012,.006,(0,.915,0),WHT);[bar7(m,'black',(s*.88,.74,0),(s*.88,.92,0),.008,BLK) for s in(-1,1)]
    for s,c in((-1,RED),(1,(.05,.05,.05))):o=M();cy(o,'matte',.078,.012,(0,0,0),c,n=26);X(o,'oak',.028,.02,.10,(0,.006,.12),TK,.008);m.merge(o,(s*.35,.765,s*.95),ry=s*.8)
    S(m,'gloss',.02,(.1,.783,.6),WHT,n=12);return m
def tether():m=M();L(m,'plas',[(.0,.14),(.24,.12),(.27,0)][::-1],C=DGR,n=26);cy(m,'alu',.026,2.7,(0,0,0),n=14);T(m,'enamel',[(0,2.68,0),(.35,1.9,.1),(.52,1.18,.15)],.006,5,WHT);S(m,'gloss',.115,(.55,1.07,.16),YEL,n=20);return m
def bocce():
    m=M();[S(m,'gloss',.054,(x,.054,z),c,n=18) for x,z,c in((0,0,RED),(.13,.05,RED),(-.16,.2,RED),(.3,-.15,RED),(-.1,-.22,GRN),(.21,.24,GRN),(-.32,-.05,GRN),(.05,.36,GRN))];S(m,'gloss',.025,(.02,.025,.13),WHT,n=12);return m
def croq():
    m=M();[T(m,'enamel',[(s*.06+x,0,z),(s*.06+x,.28,z),(x,.32,z),(-s*.06+x,.28,z),(-s*.06+x,0,z)],.006,6,WHT,k=5) for x,z in((-.6,.5),(.6,.5),(0,0),(-.6,-.5),(.6,-.5)) for s in(1,)];CC=[RED,BLU,YEL,GRN]
    for z in(-.95,.95):cy(m,'oak',.018,.42,(0,0,z),TK,n=12);[cy(m,'gloss',.0195,.035,(0,.20+.05*i,z),CC[i],n=12) for i in range(4)]
    for i,c in enumerate(CC):x=-.9+.12*i;S(m,'gloss',.046,(x,.046,.95),c,n=18);o=M();bar7(o,'oak',(0,.08,0),(0,.92,0),.012,TK);cy(o,'oak',.035,.22,(0,.045,-.11),TK,rx=pi/2,n=16);[cy(o,'gloss',.0362,.02,(0,.045,z),c,rx=pi/2,n=16) for z in(-.095,.075)];m.merge(o,(x,0,.72),rx=-.12)
    return m
def boat(l=3.2,w=.62,h=.32,C=RED,kind='kayak'):
    m=M();u,v,F=grid(34,16);t=v;W=w/2*np.sin(pi*np.clip(t,.002,.998))**(.62 if kind=='kayak' else .55);a=(u-.5)*pi;ends=(np.abs(t*2-1))**3*(.16 if kind=='kayak' else .30);D=h*(.35+.65*np.sin(pi*t)**.4)
    x=W*np.sin(a)/1;x=np.sign(x)*W*np.abs(np.sin(a))**.75;y=h-D*np.cos(a)**.8*1.0+ends;z=(t-.5)*l;P=np.stack([x,y,z],1);N=smooth(P,F);F=F if N[:,1].mean()<0 else F[:,::-1];N=smooth(P,F);m.add('gloss',P,F,np.stack([u,v*4],1),C,N)
    if kind=='kayak':
        y2=h+ends+.09*np.cos(a)*np.sin(pi*t);P2=np.stack([x,y2,z],1);hole=((P2[:,2]-.12)/.45)**2+(P2[:,0]/.20)**2<1;F2=F[:,::-1];keep=~hole[F2].all(1);N2=smooth(P2,F2);m.add('gloss',P2,F2[keep],np.stack([u,v*4],1),C,N2);o=M();a_=np.linspace(0,2*pi,30);T(m,'black',[(.205*np.cos(q),h+.105-.02*abs(np.cos(q)),.12+.46*np.sin(q)) for q in a_],.012,6,BLK);X(m,'black',.34,.02,.62,(0,.07,.12),(.2,.2,.2));X(m,'plas',.32,.05,.30,(0,.12,-.02),DGR,.02);X(m,'plas',.30,.26,.05,(0,.26,-.22),DGR,.02,rx=-.2)
        bar7(m,'alu',(-.95,h+.17,.45),(.95,h+.17,.45),.014);[X(m,'plas',.42,.16,.012,(s*1.12,h+.17,.45),(.86,.55,.05),.005) for s in(-1,1)]
    else:
        m.add('gloss',P-N*.012,F[:,::-1],np.stack([u,v*4],1),TK if kind=='canoe' else C,-N);[T(m,'oak',[(s*w/2*np.sin(pi*np.clip(q,.002,.998))**.55,h+.30*abs(q*2-1)**3,(q-.5)*l) for q in np.linspace(0,1,21)],.014,6,TK) for s in(-1,1)];[X(m,'oak',w*.93*np.sin(pi*q)**.55,.02,.24 if j else .05,(0,h-.05,(q-.5)*l),TK) for q,j in((.24,1),(.5,0),(.74,1))]
        o=M();bar7(o,'oak',(0,0,-.65),(0,0,.45),.014,TK);X(o,'oak',.17,.012,.46,(0,0,.62),TK,.005);X(o,'oak',.10,.022,.03,(0,0,-.66),TK);m.merge(o,(.05,h-.02,.1),ry=.12)
    return m
def supb():
    m=M();u,v,F=grid(24,10);t=v;W=.38*np.sin(pi*np.clip(t*.92+.05,0,1))**.38;x=(u*2-1)*W;z=(t-.5)*3.1;e=np.clip(1-(u*2-1)**6,0,1)
    for s in(1,-1):P=np.stack([x,.09+s*.055*np.sqrt(e)+.12*np.clip(-t*4+1,0,1)**2,z],1);f=F;N=smooth(P,f);f=f if N[:,1].mean()*s>0 else f[:,::-1];C=np.where((np.abs(x)<.26)[:,None]&((t>.38)&(t<.85))[:,None],np.array((.20,.26,.28)),np.array((.90,.90,.88)));C=np.where(((np.abs(t-.2)<.02)|(np.abs(t-.26)<.01))[:,None],np.array(TEA),C);m.add('enamel',P,f,np.stack([u,v],1),C,smooth(P,f))
    X(m,'black',.012,.12,.14,(0,.03,1.25),BLK);bar7(m,'alu',(.18,.165,-.9),(.18,.165,.75),.014);X(m,'plas',.18,.012,.42,(.18,.17,.95),TEA,.005);X(m,'plas',.10,.025,.03,(.18,.165,-.92),DGR);return m
def ramp7(w=1.6,h=.75):   # skate quarter pipe
    m=M();n=14;R=1.25;a=np.linspace(0,np.arccos(1-h/R),n);p=np.stack([R*np.sin(a[-1])-R*np.sin(a),h*0+R*(1-np.cos(a))],1);p=[(R*np.sin(q),R*(1-np.cos(q))) for q in a];
    for i in range(n-1):(z0,y0),(z1,y1)=p[i],p[i+1];sheet7(m,'floor1',[(-w/2,y0+.01,-z0),(w/2,y0+.01,-z0),(w/2,y1+.01,-z1),(-w/2,y1+.01,-z1)],(.95,.85,.7),.02)
    zt=p[-1][0];X(m,'floor1',w,.03,.6,(0,h,-zt-.3),(.95,.85,.7));bar7(m,'steel',(-w/2,h+.02,-zt),(w/2,h+.02,-zt),.025)
    for s in(-1,1):
        for i in range(n-1):(z0,y0),(z1,y1)=p[i],p[i+1];sheet7(m,'oak',[(s*(w/2-.01),0,-z0),(s*(w/2-.01),0,-z1),(s*(w/2-.01),y1,-z1),(s*(w/2-.01),y0,-z0)][:4] if y0>.002 else [(s*(w/2-.01),0,-z0),(s*(w/2-.01),0,-z1),(s*(w/2-.01),y1,-z1)],TK,.02)
        X(m,'oak',.02,h,.6,(s*(w/2-.01),h/2,-zt-.3),TK)
    X(m,'oak',w,h,.02,(0,h/2,-zt-.59),TK);return m
def rail7():m=M();bar7(m,'steel',(-1.1,.38,0),(1.1,.38,0),.03,YEL);[bar7(m,'black',(s*.8,0,0),(s*.8,.36,0),.025,BLK) for s in(-1,1)];[X(m,'black',.08,.02,.4,(s*.8,.01,0),BLK) for s in(-1,1)];return m
def putt():
    m=M();o=oval(1.7,1.0,44,.10,3);gon(m,'matte',o*1.10,0,.018,(.10,.22,.05));gon(m,'matte',o,.0,.024,(.17,.36,.09));cy(m,'black',.054,.003,(.85,.024,.1),BLK,n=20);cy(m,'enamel',.008,1.3,(.85,.02,.1),WHT,n=8);sheet7(m,'canvas',[(.86,1.30,.1),(1.14,1.20,.1),(.86,1.08,.1)],RED,.006);S(m,'gloss',.021,(-.6,.045,-.1),WHT,n=12);T(m,'steel',[(-.72,.05,-.05),(-.74,.5,.02),(-.76,.9,.10)],.006,6);X(m,'steel',.03,.03,.11,(-.71,.045,-.09));bar7(m,'black',(-.755,.70,.06),(-.76,.92,.105),.012,BLK);return m
def golfb():
    m=M();L(m,'canvas',[(0,0),(.13,0),(.13,.04),(.115,.1),(.115,.78),(.135,.84),(.135,.88),(.11,.88),(.11,.80),(0,.80)],C=(.10,.20,.34),n=26);X(m,'canvas',.19,.34,.09,(0,.30,.13),(.12,.24,.40),.03,seg=.08);X(m,'canvas',.15,.12,.07,(0,.60,.13),(.12,.24,.40),.025,seg=.05);T(m,'canvas',[(-.12,.75,.02),(-.20,.55,.02),(-.12,.25,.02)],.016,6,DGR,k=5);g=rnd(2)
    for i in range(9):
        a=i*2.4;x,z=.07*np.cos(a)*(.5+.5*g.rand()),.07*np.sin(a)*(.5+.5*g.rand());H=.98+.14*g.rand();bar7(m,'steel',(x*.5,.6,z*.5),(x*1.2,H,z*1.2),.005,n=5)
        if i<3:S(m,'gloss',.052,(x*1.2,H+.02,z*1.2+.02),[RED,BLK,WHT][i],sy=.75,n=16)
        else:X(m,'steel',.018,.05,.075,(x*1.2,H+.02,z*1.2+.025),r=.006,rx=.3)
    [bar7(m,'black',(s*.08,.80,.10),(s*.16,0,.30),.007,BLK,5) for s in(-1,1)];return m
def dome7(R=1.35):
    m=M();n=8;CC=[RED,YEL,BLU];L_=[(0,R),(R*.48,R*.87),(R*.84,R*.54),(R,0)];P=[[(0,R*1.0,0)]*n]+[[(r*np.cos((i+.5*(j%2))*pi/4),y,r*np.sin((i+.5*(j%2))*pi/4)) for i in range(n)] for j,(r,y) in enumerate(L_[1:],1)]
    for j in range(1,4):
        for i in range(n):
            if j<3:bar7(m,'enamel',P[j][i],P[j][(i+1)%n],.02,CC[j%3])
            if j==1:bar7(m,'enamel',P[0][0],P[1][i],.02,CC[0])
            else:bar7(m,'enamel',P[j-1][i],P[j][i],.02,CC[(j+1)%3]);bar7(m,'enamel',P[j-1][i],P[j][(i-1)%n] if j%2==0 else P[j][(i+1)%n],.02,CC[(j+1)%3])
            if j<3:S(m,'plas',.035,P[j][i],DGR,n=10)
    S(m,'plas',.045,P[0][0],DGR,n=12);return m
def swings(n=2,C=CED):
    m=M();w=1.5*n+.3;h=2.2;[beam(m,'oak',(s*(w/2+.12),0,z*.95),(s*w/2,h,0),.09,.09,C) for s in(-1,1) for z in(-1,1)];X(m,'oak',w+.2,.12,.10,(0,h+.02,0),C);[beam(m,'oak',(s*(w/2+.08),.75,-.62),(s*(w/2+.08),.75,.62),.05,.08,C) for s in(-1,1)]
    for i in range(n):
        x=(i-(n-1)/2)*1.4;[bar7(m,'steel',(x+q*.24,h-.04,0),(x+q*.22,.52,.02),.007,n=5) for q in(-1,1)]
        if i==2:X(m,'gloss',.34,.30,.05,(x,.68,-.14),RED,.02,rx=-.1);X(m,'gloss',.34,.05,.32,(x,.50,0),RED,.02);X(m,'gloss',.34,.05,.05,(x,.72,.15),RED,.02);[X(m,'gloss',.04,.22,.30,(x+q*.17,.60,0),RED,.02) for q in(-1,1)]
        else:u=np.linspace(-1,1,9);[X(m,'plas',.055,.022,.17,(x+q*.21,.50+.05*q*q-.03,.02),(BLU if i==0 else GRN),.008,rz=.24*q) for q in u]
    return m
def slide7():
    m=M();h=1.5;[bar7(m,'steel',(s*.22,0,-.62),(s*.22,h+.55,-.30),.02,RED) for s in(-1,1)];[X(m,'steel',.42,.02,.08,(0,.25+.25*i,-.57+.045*i)) for i in range(6)];X(m,'gloss',.48,.03,.36,(0,h,-.16),YEL);[T(m,'steel',[(s*.22,h+.55,-.30),(s*.22,h+.55,-.05),(s*.24,h+.1,.05)],.016,7,RED,k=5) for s in(-1,1)]
    u,v,F=grid(24,8);t=v;y=h-(h-.18)*np.clip(3*t**2-2*t**3,0,1);z=2.5*t;q=(u-.5);P=np.stack([q*.50,y+.12*np.abs(q*2)**6,z],1);N=smooth(P,F);F=F if N[:,1].mean()>0 else F[:,::-1];N=smooth(P,F);m.add('gloss',P,F,np.stack([u,v],1),YEL,N);m.add('gloss',P-N*.014,F[:,::-1],np.stack([u,v],1),np.array(YEL)*.9,-N);[bar7(m,'steel',(s*.18,0,1.35),(s*.18,.80,1.25),.016,RED) for s in(-1,1)];return m
def seesaw():m=M();[beam(m,'oak',(s*.16,0,z*.35),(s*.10,.55,0),.07,.07,CED) for s in(-1,1) for z in(-1,1)];o=M();X(o,'oak',2.8,.06,.22,(0,0,0),CED);[(X(o,'gloss',.34,.03,.26,(s*1.2,.045,0),c),T(o,'steel',[(s*.92,.03,-.12),(s*.92,.26,-.12),(s*.92,.30,0),(s*.92,.26,.12),(s*.92,.03,.12)],.012,7,k=4)) for s,c in((-1,RED),(1,BLU))];m.merge(o,(0,.57,0),rz=.27);return m
def sandb():
    m=M();w=1.6;[X(m,'oak',w,.24,.05,(0,.12,s*(w/2-.025)),CED) for s in(-1,1)];[X(m,'oak',.05,.24,w-.1,(s*(w/2-.025),.12,0),CED) for s in(-1,1)]
    for a in range(4):o=M();X(o,'oak',w+.12,.025,.17,(0,.25,w/2-.04),CED);m.merge(o,(0,0,0),ry=a*pi/2)
    u,v,F=grid(26,26);g=rnd(4);x=(u-.5)*(w-.1);z=(v-.5)*(w-.1);y=.15+.02*np.sin(x*9+1)*np.cos(z*7)+.16*np.exp(-((x+.35)**2+(z+.3)**2)/.03);P=np.stack([x,y,z],1);N=smooth(P,F);F=F if N[:,1].mean()>0 else F[:,::-1];m.add('matte',P,F,np.stack([u,v],1),(.70,.56,.36),smooth(P,F));L(m,'gloss',[(.055,0),(.075,.14),(.072,.14),(.053,.005),(0,.005)],(.32,.16,.18),RED,20);T(m,'enamel',[(.25,.30,.18),(.32,.38,.18),(.39,.30,.18)],.004,5,WHT,k=5);o=M();bar7(o,'gloss',(0,0,0),(0,0,.14),.010,BLU);X(o,'gloss',.06,.01,.09,(0,0,-.05),BLU);m.merge(o,(.05,.185,.35),ry=.7);[cy(m,'matte',.055,.09,(x_,.14,z_),(.62,.49,.30),r2=.045,n=16) for x_,z_ in((-.1,-.45),(.12,-.42))];return m
def archr():
    m=M();[beam(m,'oak',(s*.42,0,.12),(s*.10,1.65,-.05),.045,.06,TK) for s in(-1,1)];beam(m,'oak',(0,0,-.70),(0,1.55,-.08),.045,.06,TK);X(m,'oak',.75,.05,.05,(0,.55,.09),TK);o=M()
    for i,(r,c) in enumerate(((.46,(.70,.55,.30)),(.42,WHT),(.34,(.04,.04,.045)),(.255,(.06,.32,.60)),(.17,RED),(.085,(.90,.72,.10)))):cy(o,'jute' if i==0 else 'matte',r,.12 if i==0 else .004,(0,0 if i==0 else .118+.0025*i,0),c if i else (1,.85,.55),n=40)
    m.merge(o,(0,1.02,.045),rx=1.45)
    for x,y in((.03,1.06),(-.09,1.15),(.17,.9)):bar7(m,'oak',(x,y,.17),(x+.02,y+.05,.75),.004,TK,5);[X(m,'petal',.003 if k else .035,.035 if k else .003,.07,(x+.02,y+.05,.72),RED) for k in(0,1)]
    return m
def discg():
    m=M();L(m,'concr',[(.24,0),(.24,.04),(0,.05)],n=24,C=(.8,.8,.78));cy(m,'steel',.024,1.42,(0,0,0),n=12);[ring(m,'steel',r,.006,(0,y,0),n=30,q=5) for r,y in((.33,.72),(.33,.56),(.05,.50),(.27,1.36),(.20,1.38))];[T(m,'steel',[(.33*np.cos(a),.72,.33*np.sin(a)),(.33*np.cos(a),.56,.33*np.sin(a)),(.05*np.cos(a),.50,.05*np.sin(a))],.003,4) for a in np.arange(22)*2*pi/22];L(m,'gloss',[(.29,1.36),(.29,1.46),(.285,1.46),(.285,1.36)],C=YEL,n=30)
    for r0,k in((.27,14),(.18,8)):[T(m,'steel',[(r0*np.cos(a),1.36,r0*np.sin(a)),(r0*.62*np.cos(a),1.0,r0*.62*np.sin(a)),(.04*np.cos(a),.62,.04*np.sin(a))],.005,4) for a in np.arange(k)*2*pi/k]
    [L(m,'gloss',[(.104,.0),(.108,.012),(.09,.022),(0,.024)],p,c,24) for p,c in(((.55,0,.35),RED),((.1,.51,.08),BLU))];return m
def pullb():m=M();[bar7(m,'black',(s*.62,0,0),(s*.62,2.3,0),.035,BLK) for s in(-1,1)];[X(m,'black',.10,.05,1.0,(s*.62,.025,0),BLK) for s in(-1,1)];[bar7(m,'black',(s*.62,.05,z*.42),(s*.62,.62,0),.022,BLK) for s in(-1,1) for z in(-1,1)];bar7(m,'steel',(-.62,2.28,0),(.62,2.28,0),.017);[(bar7(m,'black',(s*.62,1.15,0),(s*.32,1.15,.42),.022,BLK),bar7(m,'plas',(s*.36,1.15,.36),(s*.32,1.15,.42),.024,DGR)) for s in(-1,1)];return m
def monkb():
    m=M();h=2.05;l=2.6;[beam(m,'oak',(x*.5,0,z*l/2),(x*.5,h,z*l/2),.09,.09,CED) for x in(-1,1) for z in(-1,1)];[beam(m,'oak',(x*.5,h+.03,-l/2-.05),(x*.5,h+.03,l/2+.05),.09,.10,CED) for x in(-1,1)];[bar7(m,'steel',(-.5,h+.03,z),(.5,h+.03,z),.017,RED) for z in np.linspace(-l/2+.25,l/2-.25,8)];[bar7(m,'steel',(-.5,y,s*l/2),(.5,y,s*l/2),.017,YEL) for y in(.4,.8,1.2,1.6) for s in(-1,1)];return m
def chess7():
    m=M();n=8;s=.32
    for i in range(n):
        for j in range(n):X(m,'plas',s-.004,.02,s-.004,((i-3.5)*s,.01,(j-3.5)*s),(.045,.045,.05) if (i+j)%2 else (.80,.79,.75),seg=9)
    B0=[(.10,0),(.10,.03),(.06,.07)];top=dict(p=[(.035,.20),(.06,.23),(.055,.30),(0,.335)],r=[(.055,.33),(.085,.36),(.085,.45),(.055,.45),(.055,.42),(0,.42)],n=[(.05,.24),(.07,.28),(0,.29)],b=[(.035,.36),(.065,.40),(.055,.48),(.015,.55),(.015,.57),(0,.575)],q=[(.04,.44),(.07,.50),(.09,.60),(.06,.59),(.02,.64),(0,.65)],k=[(.045,.48),(.07,.54),(.075,.64),(0,.66)])
    for c,(C,r0,r1) in enumerate(((WHT,7,6),((.05,.05,.055),0,1))):
        for i,k in enumerate('rnbqkbnr'):
            for r,q in((r0,k),(r1,'p')):
                x,z=(i-3.5)*s,(r-3.5)*s;L(m,'plas',B0+top[q],(x,.02,z),C,18)
                if q=='n':sheet7(m,'plas',[(x,.28,z-.05),(x,.28,z+.05),(x,.42,z+.02),(x,.52,z-.0)],C,.05);sheet7(m,'plas',[(x,.52,z),(x,.50,z-.07*(1 if c==0 else -1)),(x,.40,z-.10*(1 if c==0 else -1)),(x,.38,z-.02)],C,.05)
                if q=='k':X(m,'plas',.02,.09,.02,(x,.71,z),C);X(m,'plas',.06,.02,.02,(x,.72,z),C)
    return m
def horsh():
    m=M();[(X(m,'oak',.7,.10,.05,(x,.05,.35),CED),X(m,'oak',.7,.10,.05,(x,.05,-.35),CED),X(m,'oak',.05,.10,.75,(x-.35,.05,0),CED),X(m,'oak',.05,.10,.75,(x+.35,.05,0),CED),X(m,'matte',.66,.05,.66,(x,.03,0),(.62,.49,.32)),cy(m,'steel',.013,.42,(x,0,0),n=10)) for x in(-1.4,1.4)];o=lambda c,p,r,ry=0:m.merge(T(M(),'steel',[(.075*np.cos(a),0,.09*np.sin(a)) for a in np.linspace(-.9,pi+.9,18)],.010,6,c) or M(),p,ry=ry)
    for p,c,ry in(((-1.38,.07,.02),RED,.4),((-1.2,.07,.2),BLU,2),((1.42,.07,0),BLU,1.),((1.2,.07,-.2),RED,4)):q=M();T(q,'steel',[(.075*np.cos(a),0,.09*np.sin(a)) for a in np.linspace(-.9,pi+.9,18)],.010,6,c);m.merge(q,p,ry=ry)
    return m
def laddt():m=M();[bar7(m,'enamel',(s*.32,0,-.18),(s*.32,1.0,0),.018,WHT) for s in(-1,1)];[bar7(m,'enamel',(s*.32,0,.30),(s*.32,1.0,0),.018,WHT) for s in(-1,1)];[bar7(m,'enamel',(-.32,y,.3*(1-y)),(.32,y,.3*(1-y)),.018,c) for y,c in((1.0,RED),(.67,WHT),(.34,BLU))];[(S(m,'gloss',.034,(x,1.0-.14*q,.035*q0),c,n=12),bar7(m,'jute',(x,1.01,0),(x,.86,.03),.004,n=4)) for x,c in((-.1,RED),(.14,BLU)) for q,q0 in((1,1),)];return m
def pbox():
    m=M();x0,h=0,.62;X(m,'oak',1.0,.06,.6,(0,.03,0),TK)
    for i,(w,y) in enumerate(((.95,.12),(.85,.37),(.75,.62))):[beam(m,'oak',(-w/2,y+q,s*.24),(w/2,y+q,s*.24),.03,.10,TK) for q in(-.05,.07) for s in(-1,1)];[X(m,'oak',.03,.22,.48,(s*w/2,y,0),TK) for s in(-1,1)]
    X(m,'leather',.78,.09,.52,(0,.79,0),(.14,.13,.12),.03,seg=.1);return m
def hocky():
    m=goal(1.83,1.22,.8,RED,.03,18)
    for x,ry in((.4,.3),(-.35,-.2)):o=M();beam(o,'oak',(0,.05,0),(0,1.4,-.25),.022,.03,(.25,.25,.27));beam(o,'black',(0,.04,0),(.30,.03,.02),.02,.07,BLK);m.merge(o,(x,0,.55),ry=ry)
    cy(m,'black',.038,.025,(.1,0,.75),BLK,n=20);return m
def pitchn():
    m=M();w,h=2.1,2.1;f=[(-w/2,0,0),(-w/2,h,0),(w/2,h,0),(w/2,0,0)];[bar7(m,'black',f[i],f[i+1],.022,BLK) for i in range(3)];[bar7(m,'black',(s*w/2,0,0),(s*w/2,0,-1.1),.022,BLK) for s in(-1,1)];[bar7(m,'black',(s*w/2,0,-1.1),(s*w/2,h*.8,0),.016,BLK) for s in(-1,1)];grid7(m,(-w/2,.05,0),(w/2,.05,0),(w/2,h,0),(-w/2,h,0),24,24,DGR);[bar7(m,'enamel',a,b,.012,RED,5) for a,b in(((-.25,.55,.03),(.25,.55,.03)),((-.25,1.15,.03),(.25,1.15,.03)),((-.25,.55,.03),(-.25,1.15,.03)),((.25,.55,.03),(.25,1.15,.03)))]
    gon(m,'enamel',[(-.21,1.35),(.21,1.35),(.21,1.55),(0,1.75),(-.21,1.55)],0,.015,WHT);o=M();L(o,'oak',[(.0,0),(.026,.004),(.014,.03),(.013,.35),(.033,.62),(.035,.80),(.02,.85),(0,.855)],C=TK,n=18);m.merge(o,(.42,.034,1.3),rz=pi/2,ry=.4);S(m,'gloss',.037,(.1,.037,1.0),WHT,n=14);return m
def poolf(kind='ring'):
    m=M()
    if kind=='ring':
        a=np.linspace(0,2*pi,41)
        for i in range(8):T(m,'gloss',[(.36*np.cos(t),.13,.36*np.sin(t)) for t in np.linspace(i*pi/4,(i+1)*pi/4,8)],.13,16,[(.92,.35,.45),WHT][i%2])
    else:   # flamingo
        C=(.93,.42,.52);T(m,'gloss',[(.40*np.cos(t),.15,.46*np.sin(t)) for t in np.linspace(0,2*pi,36)],.15,16,C);T(m,'gloss',[(0,.2,.48),(0,.55,.66),(0,.85,.55),(0,1.02,.66),(0,.98,.82)],.085,14,C,k=8);S(m,'gloss',.115,(0,1.0,.72),C,n=18);T(m,'gloss',[(0,.98,.80),(0,.95,.92),(0,.87,.95)],.045,10,(.06,.06,.065),k=4);[S(m,'gloss',.018,(s*.095,1.04,.76),BLK,n=10) for s in(-1,1)];[leaf(m,(s*.40,.28,-.05),pi+(0 if s<0 else pi)*0-pi/2+s*.4,.7,.5,.3,np.array(C)*.95,.6,'oval',6,.3,mat='gloss') for s in(-1,1)]
    return m
def plog():m=M();cy(m,'enamel',.06,2.2,(0,0,-1.1),(.95,.85,.15),rx=pi/2,n=16);return m
add7('Outdoor sports',[('bhoop','Basketball hoop','yard driveway sport full size',hoop),('bhook','Kids basketball hoop','yard driveway sport small',OO(hoop,2.0,kid=True)),('socgl','Soccer goal, large','yard sport football net',OO(goal,3.6,2.0,1.4,n=30)),('socgs','Soccer goal, small','yard sport football net kids',goal),('hocgl','Street hockey goal and sticks','driveway yard sport net',hocky),('volly','Volleyball net','yard beach sport',vball),('badmn','Badminton net','yard sport rackets shuttlecock',OO(vball,4.2,1.55,.76,True)),('tennn','Tennis net and rackets','yard sport court',tennis),('pingp','Outdoor ping-pong table','yard patio sport table tennis',pingp),('bbnet','Baseball pitching net','yard sport bat batting softball',pitchn),
 ('trmpl','Trampoline with net','yard sport large jump',OO(tramp,1.8)),('trmps','Small trampoline','yard sport kids jump',OO(tramp,.75,False,.32)),('tethr','Tetherball','yard sport',tether),('bocce','Bocce balls','yard sport lawn game',bocce),('croqt','Croquet set','yard sport lawn game mallet',croq),('horsh','Horseshoe pits','yard sport lawn game',horsh),('laddt','Ladder toss','yard sport lawn game',laddt),('archr','Archery target','yard sport arrows',archr),('discg','Disc golf basket','yard sport frisbee',discg),('puttg','Putting green','yard sport golf',putt),('golfb','Golf bag','garage sport clubs',golfb),('gchss','Giant chess set','yard patio game',chess7),
 ('kayak','Kayak and paddle','beach water sport boat',OO(boat,3.0),['#c8453c','#e6c36a','#4f95a3','#5d7468']),('canoe','Canoe and paddle','beach water sport boat',OO(boat,4.2,.86,.36,(.10,.28,.16),'canoe'),['#15442a','#9c2b2b','#26374a','#d2b48c']),('supbd','Paddleboard and paddle','beach water sport sup',supb),('skram','Skateboard quarter pipe','driveway sport ramp',ramp7),('skral','Skateboard grind rail','driveway sport',rail7),('pullb','Pull-up and dip station','yard exercise gym sport',pullb),('monkb','Monkey bars','yard kids exercise climbing',monkb),('plybx','Plyometric box','yard exercise gym jump',pbox)])
add7('Outdoor sports',[('hoopw','Basketball hoop for the wall','garage driveway sport',OO(hoop,wall=True))],'w')
add7('Play',[('swngs','Swing set','yard kids playground',swings),('swng3','Triple swing set with baby seat','yard kids playground',OO(swings,3)),('slid7','Slide','yard kids playground',slide7),('seesw','Seesaw','yard kids playground',seesaw),('sandb','Sandbox','yard kids playground pail',sandb),('cdome','Climbing dome','yard kids playground jungle gym',dome7),('pring','Pool ring','pool float swim',poolf),('pflam','Flamingo pool float','pool float swim',OO(poolf,'flamingo'))])
KIT11=KIT7

TREES7={k[0] for k in KIT7A if k[0][0]=='t' and k[4]=='Garden'}|{'shgre','shaza','shfor','hydrb','hydrp','hydrw','roser','rosew','rosep','grasp','grasr','sunfr','flbed','flbdr','flbdl','flbdt','arbor'}
for k in list(FENCE):
    if k.endswith('g'):FENCE[k+'_o']=FENCE[k]
YARD7={i:'s' for i in SINK};YARD7.update({k[0]:'r' if k[0] in ROOFLAY else 'u' for k in KIT10 if k[4]=='Roof'})
KEEP7=set(YARD7)|set(FENCE)|{'strgl','flags','flagp'}
