"""Made for the desert ranch (runs in kit2's namespace, after kit20): 1950s walnut on thin tapered legs, turquoise and coral, brass rays, and cacti"""
WAL=(.52,.33,.20);TQ=(.30,.60,.60);COR=(.86,.40,.28);MUS=(.86,.60,.18);CRE=(.95,.91,.82);CAC=(.30,.44,.22);SGE=(.46,.58,.46)
DFA=['#5f9a9b','#d8784f','#d9a441','#e9e0cc','#7d8a5a','#4a4a48','#b9553f'];DWD=['#ffffff','#d9b48c','#7a5a44','#3d322c']
def tleg(m,x,z,h,sx,sz,C=WAL,r=.019,mat='oak'):   # a thin splayed leg, narrower at the foot, with a brass tip
    a=np.array((x,h,z));b=np.array((x+sx*.055*h/.3,0,z+sz*.055*h/.3));n=5;g=lambda t:tuple(a+(b-a)*t)
    for i in range(n):bar7(m,mat if i<n-1 else 'brass',g(i/n),g((i+1)/n),r*(1-.09*i),C if i<n-1 else (1,1,1),10)
def hair(m,x,z,h,sx,sz,C=IRN):   # a bent rod leg
    for q in(-1,1):T(m,'black',[(x+q*.045*sz*sx,h,z-q*.045),(x+sx*.03+q*.02*sz*sx,h*.4,z+sz*.03-q*.02),(x+sx*.05,.006,z+sz*.05)],.0055,7,C,k=5)
def legs4(m,w,d,h,f=tleg,**k):[f(m,sx*(w/2),sz*(d/2),h,sx,sz,**k) for sx in(-1,1) for sz in(-1,1)]
def dsofa(w=2.05):   # slim sofa: a thin walnut frame, a tight buttoned back
    m=M();D=.80;BW(m,'oak',w,.045,D-.06,(0,.235,.0),WAL,r=.008,uvrot=True);legs4(m,w-.26,D-.28,.215);n=3 if w>1.7 else 2;k=(w-.10)/n
    for i in range(n):
        x=(i-(n-1)/2)*k;cush(m,k-.008,.13,D-.12,(x,.325,.03),puff=.018);o=M();cush(o,k-.008,.42,.11,(0,0,0),puff=.02);[S(o,'linen',.011,(u*k*.26,v,.066),(.8,.8,.8),n=9) for u in(-1,0,1) for v in(-.08,.08)];m.merge(o,(x,.60,-D/2+.13),rx=-.16)
    for s in(-1,1):BW(m,'oak',.05,.035,D-.14,(s*(w/2-.0),.545,.01),WAL,r=.014);bar7(m,'oak',(s*(w/2-.03),.24,D/2-.14),(s*w/2,.54,D/2-.12),.014,WAL);bar7(m,'oak',(s*(w/2-.03),.24,-D/2+.14),(s*w/2,.54,-D/2+.10),.014,WAL)
    return m
def dlnch():   # open walnut armchair, two cushions
    m=M();C=WAL
    for s in(-1,1):T(m,'oak',[(s*.31,0,.33),(s*.315,.28,.29),(s*.32,.555,.25)],.018,10,C,k=5);T(m,'oak',[(s*.31,0,-.38),(s*.31,.30,-.27),(s*.31,.86,-.43)],.018,10,C,k=6);T(m,'oak',[(s*.325,.565,.31),(s*.335,.585,.12),(s*.33,.575,-.10),(s*.315,.60,-.33)],.021,10,C,k=6)
    [bar7(m,'oak',(-.31,y,z),(.31,y,z),.015,C) for y,z in((.30,.28),(.25,-.28),(.86,-.43),(.62,-.355))];[bar7(m,'oak',(x,.28,-.28),(x,.86,-.425),.008,C) for x in np.linspace(-.22,.22,6)]
    cush(m,.57,.12,.60,(0,.365,.0),rx=.08,puff=.022);cush(m,.55,.50,.11,(0,.665,-.285),rx=-.24,puff=.024);return m
def dbuck(h=.44):   # upholstered bucket chair on bent rods
    m=M();g=[];nu,nv=33,9
    P=[];U=[]
    for i in range(nu):
        a=-2.25+4.5*i/(nu-1);H=.30+.12*np.cos(a)**2*(np.cos(a)>0)
        for j in range(nv):t=j/(nv-1);r=.20+.075*t**.7;P.append((r*np.sin(a)*1.05,h+.02+H*t,-r*np.cos(a)));U.append((a*.25,H*t))
    P=np.array(P);F=np.array([[i*nv+j,i*nv+j+1,(i+1)*nv+j] for i in range(nu-1) for j in range(nv-1)]+[[(i+1)*nv+j,i*nv+j+1,(i+1)*nv+j+1] for i in range(nu-1) for j in range(nv-1)]);N=smooth(P,F);c=np.stack([P[:,0],0*P[:,0],P[:,2]],1)
    if (N*c).sum()<0:F=F[:,::-1];N=-N
    m.add('linen',P,F,np.array(U),(1,1,1),N).add('linen',P-N*.028,F[:,::-1],np.array(U),(.97,.97,.97),-N);top=[tuple(P[i*nv+nv-1]-N[i*nv+nv-1]*.014) for i in range(nu)];T(m,'linen',top,.0165,8);[T(m,'linen',[tuple(P[k*nv+j]-N[k*nv+j]*.014) for j in range(nv)],.0165,8) for k in(0,nu-1)]
    L(m,'linen',[(0,-.05),(.17,-.045),(.215,-.01),(.215,.045),(.17,.075),(0,.082)],(0,h,.01),n=36,sm=3);legs4(m,.24,.24,h-.03,hair);cy(m,'black',.17,.012,(0,h-.06,0),IRN,n=30);return m
def ddinc():   # dining chair: bent back rail, padded seat
    m=M();C=WAL
    for s in(-1,1):T(m,'oak',[(s*.215,0,.215),(s*.20,.43,.18)],.015,9,C);T(m,'oak',[(s*.20,0,-.25),(s*.19,.42,-.19),(s*.185,.80,-.27)],.0155,10,C,k=6)
    [bar7(m,'oak',a,b,.012,C) for a,b in(((-.20,.40,.18),(.20,.40,.18)),((-.19,.40,-.19),(.19,.40,-.19)),((-.20,.40,.18),(-.19,.40,-.19)),((.20,.40,.18),(.19,.40,-.19)))];cush(m,.44,.055,.43,(0,.445,-.005),puff=.012);nn=10
    for i in range(nn):
        t0,t1=i/nn*2-1,(i+1)/nn*2-1;x0,x1=t0*.215,t1*.215;z0,z1=-.275-.03*(1-t0*t0),-.275-.03*(1-t1*t1);o=M();BW(o,'oak',np.hypot(x1-x0,z1-z0)+.004,.15,.014,(0,0,0),C,r=.004);m.merge(o,((x0+x1)/2,.75,(z0+z1)/2),ry=-np.arctan2(z1-z0,x1-x0))
    return m
def dstoo():   # chrome counter stool with a vinyl seat
    m=M();L(m,'alu',[(0,0),(.20,0),(.205,.012),(.06,.035),(.03,.06),(.026,.55),(0,.55)],C=(1.1,1.1,1.1),n=44,sm=2);ring(m,'alu',.17,.009,(0,.22,0),(1.1,1.1,1.1));[bar7(m,'alu',(.025*np.cos(a),.22,.025*np.sin(a)),(.17*np.cos(a),.22,.17*np.sin(a)),.006,(1.1,1.1,1.1)) for a in np.arange(3)*2.094]
    L(m,'leather',[(0,.565),(.175,.565),(.19,.585),(.19,.63),(.165,.655),(0,.665)],n=44,sm=3);[ring(m,'alu',.19,.006,(0,y,0),(1.1,1.1,1.1),n=44) for y in(.578,.628)];return m
def dlawn():   # motel lawn chair: a pressed steel fan back on a springing tube
    m=M();n,q=29,7;P=[]
    for i in range(n):
        a=(i/(n-1)-.5)*pi*1.02;R=.36*(1+.055*abs(np.cos(a*7)))
        for j in range(q):t=j/(q-1);r=.05+(R-.05)*t;P.append((r*np.sin(a)*.92,.52+r*np.cos(a)*1.05,-.22-.16*r*np.cos(a)+.10*(np.sin(a)*t)**2+.012*np.cos(a*14)*t))
    P=np.array(P);F=np.array([[i*q+j,i*q+j+1,(i+1)*q+j] for i in range(n-1) for j in range(q-1)]+[[(i+1)*q+j,i*q+j+1,(i+1)*q+j+1] for i in range(n-1) for j in range(q-1)]);N=smooth(P,F)
    if N[:,2].mean()<0:F=F[:,::-1];N=-N
    U=P[:,:2];m.add('enamel',P,F,U,(1,1,1),N).add('enamel',P-N*.004,F[:,::-1],U,(1,1,1),-N);BW(m,'enamel',.54,.018,.50,(0,.40,.02),r=.03,rs=3,rx=.06);BW(m,'enamel',.50,.10,.012,(0,.46,-.215),r=.004,rx=-.15);W_=(1.15,1.15,1.12)
    for s in(-1,1):T(m,'enamel',[(s*.24,.40,-.22),(s*.29,.60,-.24),(s*.305,.655,-.10),(s*.305,.65,.18),(s*.30,.52,.31),(s*.29,.10,.30),(s*.28,.018,.20),(s*.28,.016,-.28)],.0135,9,(1.3,1.3,1.28),k=7)
    [bar7(m,'enamel',(-.28,y,z),(.28,y,z),.0125,(1.3,1.3,1.28)) for y,z in((.016,-.28),(.385,.26),(.385,-.20))];[bar7(m,'enamel',(s*.28,.385,.26),(s*.30,.44,.31),.0115,(1.3,1.3,1.28)) for s in(-1,1)];return m
def kid(n=60,a=1.,b=1.):   # a rounded bean outline
    t=np.arange(n)*2*pi/n;r=1+.16*np.cos(2*t)-.20*np.exp(-((t-pi/2+0)%(2*pi)-0 if 0 else np.minimum(abs(t-pi/2),2*pi-abs(t-pi/2)))**2/.30);return np.stack([a*r*np.cos(t),b*r*np.sin(t)],1)
def dcoff():m=M();p=kid(64,.56,.33);gon(m,'oak',p,.365,.39,WAL);gon(m,'oak',p*.985,.358,.366,tuple(np.array(WAL)*.8));[tleg(m,x,z,.36,sx,sz) for x,z,sx,sz in((-.40,.06,-1,.6),(.40,.06,1,.6),(0,-.22,0,-1))];return m
def dside(R=.23,h=.50):m=M();cy(m,'oak',R,.022,(0,h-.022,0),WAL,n=48);ring(m,'brass',R,.004,(0,h-.011,0),n=48);[hair(m,R*.62*np.cos(a),R*.62*np.sin(a),h-.02,np.cos(a),np.sin(a)) for a in np.arange(3)*2.094+.5];return m
def dtabl(w=1.75,d=.90):   # boat-shaped dining table
    m=M();n=17;x=np.linspace(-1,1,n);e=lambda s:[(q*w/2,s*(d/2-.07*q*q)) for q in x];p=np.array(e(1)[::-1]+e(-1))[::-1];gon(m,'oak',p,.715,.745,WAL);gon(m,'oak',p*[.96,.95],.70,.716,tuple(np.array(WAL)*.8));BW(m,'oak',w-.42,.06,.03,(0,.67,d/2-.16),WAL);BW(m,'oak',w-.42,.06,.03,(0,.67,-d/2+.16),WAL);[BW(m,'oak',.03,.06,d-.32,(s*(w/2-.21),.67,0),WAL) for s in(-1,1)];legs4(m,w-.44,d-.34,.70,r=.026);return m
def pull3(m,x,y,z):BW(m,'brass',.09,.010,.014,(x,y,z+.008),r=.003)
def dcred(w=1.9,h=.70):   # long low sideboard: two sliding doors of slats, drawers in the middle
    m=M();D=.44;C=WAL;b=.20;BW(m,'oak',w,.025,D,(0,h-.0125,0),C,r=.004,uvrot=True);BW(m,'oak',w,.025,D,(0,b+.0125,0),C,r=.004,uvrot=True);[BW(m,'oak',.025,h-b,D,(s*(w/2-.0125),(h+b)/2,0),C,r=.004) for s in(-1,1)];BW(m,'oak',w-.04,h-b-.03,.01,(0,(h+b)/2,-D/2+.01),C);legs4(m,w-.36,D-.14,b);H=h-b-.05;y=(h+b)/2;k=w/3
    for s in(-1,1):
        BW(m,'oak',k-.03,H,.012,(s*k,y,D/2-.035),tuple(np.array(C)*.7),r=.002);[BW(m,'oak',.012,H,.014,(s*k-k/2+.022+i*(k-.045)/21,y,D/2-.022),C,r=.003) for i in range(22)];cy(m,'brass',.022,.006,(s*(k-k*.36),y,D/2-.014),n=20,rx=pi/2);BW(m,'oak',.022,H,D-.04,(s*k/2,y,0),C,r=.002)
    for i in range(3):yy=b+.025+H/3*(i+.5);BW(m,'oak',k-.034,H/3-.008,.02,(0,yy,D/2-.018),C,r=.004,uvrot=True);pull3(m,0,yy+.02,D/2-.010)
    return m
def ddres(w=1.45,h=.80,nx=2,ny=3):   # drawers with a dished pull
    m=M();D=.46;C=WAL;b=.17;BW(m,'oak',w,h-b,D-.02,(0,(h+b)/2,-.01),C,r=.006,uvrot=True);legs4(m,w-.26,D-.14,b);kx=(w-.04)/nx;ky=(h-b-.04)/ny
    for i in range(nx):
        for j in range(ny):x=(i-(nx-1)/2)*kx;y=b+.02+(j+.5)*ky;BW(m,'oak',kx-.010,ky-.010,.02,(x,y,D/2-.012),tuple(np.array(C)*1.12),r=.004,uvrot=True);BW(m,'black',.16,.024,.004,(x,y+ky*.24,D/2-.001),(2,1.4,1.0),r=.002);BW(m,'brass',.16,.005,.010,(x,y+ky*.24+.014,D/2+.003),r=.002)
    return m
def ddivi(w=1.5,h=2.1):   # open shelves on poles, for between two rooms
    m=M();C=WAL
    for x in(-w/2,0,w/2):[cy(m,'black',.011,h,(x,0,z),IRN,n=12) for z in(-.13,.13)];[cy(m,'brass',.013,.03,(x,0,z),n=12) for z in(-.13,.13)]
    for y,a,b in((.30,-1,1),(.72,-1,1),(1.14,-1,0),(1.30,0,1),(1.62,-1,1),(2.0,-1,0)):BW(m,'oak',(b-a)*w/2+.05,.022,.32,((a+b)*w/4,y,0),C,r=.004,uvrot=True)
    BW(m,'oak',w/2-.03,.36,.30,(w/4,.51,0),C,r=.004);[BW(m,'enamel',w/4-.02,.34,.012,(w/4+s*w/8,.51,.153),TQ if s<0 else CRE,r=.004) for s in(-1,1)];[S(m,'brass',.011,(w/4+s*.03,.51,.168),n=10) for s in(-1,1)];return m
def ddesk():   # writing desk with a floating drawer box
    m=M();C=WAL;BW(m,'oak',1.25,.025,.60,(0,.735,0),C,r=.005,uvrot=True);BW(m,'oak',.42,.13,.50,(.36,.655,.0),C,r=.004);BW(m,'enamel',.40,.11,.012,(.36,.655,.252),COR,r=.004);pull3(m,.36,.665,.257);BW(m,'oak',.70,.11,.02,(-.22,.665,-.22),C);legs4(m,1.04,.40,.72,r=.022);return m
def dnigh():m=M();C=WAL;BW(m,'oak',.50,.022,.40,(0,.52,0),C,r=.004,uvrot=True);BW(m,'oak',.50,.022,.40,(0,.27,0),C,r=.004,uvrot=True);[BW(m,'oak',.022,.27,.40,(s*.239,.395,0),C,r=.004) for s in(-1,1)];BW(m,'oak',.46,.23,.01,(0,.395,-.19),C);BW(m,'enamel',.45,.11,.016,(0,.45,.19),CRE,r=.004);pull3(m,0,.46,.197);legs4(m,.36,.27,.26);return m
def dbedd(w=1.60,l=2.05):   # low walnut bed; the headboard runs out past both sides
    m=M();C=WAL;BW(m,'oak',w+.10,.09,l+.06,(0,.235,0),C,r=.008,uvrot=True);legs4(m,w-.30,l-.30,.20,r=.024);z=-l/2-.05;BW(m,'oak',w+1.0,.46,.03,(0,.62,z),C,r=.006,uvrot=True);[BW(m,'oak',.012,.42,.010,(-w/2-.46+i*(w+.92)/38,.62,z+.019),tuple(np.array(C)*1.1),r=.003) for i in range(39)];[BW(m,'oak',.05,.42,.03,(s*(w/2-.1),.28,z),C) for s in(-1,1)]
    b=K.bed(w-.02,l-.05);q=M()
    for mat,v in b.p.items():
        for P in v:
            if mat not in('oak','walnut') and P[0][:,1].min()>.2 and not(P[0][:,1].max()>.6 and np.ptp(P[0][:,2])<.22 and np.ptp(P[0][:,1])>.3):q.p.setdefault(mat,[]).append(P)
    return m.merge(q,(0,-.03,.02))
def dcone():   # floor lamp: three colored cones on one brass pole
    m=M();cy(m,'brass',.13,.018,(0,0,0),n=44);cy(m,'brass',.009,1.62,(0,.01,0),n=12);S(m,'brass',.016,(0,1.635,0),n=12)
    for i,(y,a,c) in enumerate(((1.55,.3,COR),(1.33,2.4,TQ),(1.11,4.5,MUS))):
        d=np.array((np.cos(a),0,np.sin(a)));e=d*.16+(0,y,0);bar7(m,'brass',(0,y,0),tuple(e),.006);o=M();L(o,'enamel',[(.018,.0),(.071,-.17),(.075,-.17),(.026,.02),(.018,.02)],C=c,n=30);S(o,'glow',.036,(0,-.12,0),n=14);S(o,'brass',.014,(0,.022,0),n=10);m.merge(o,tuple(e),rz=.35*d[0],rx=-.35*d[2])
    return m
def dtlam():   # ceramic lamp: a tall waisted base with a speckled drum shade
    m=M();L(m,'gloss',[(0,0),(.075,0),(.085,.02),(.10,.10),(.055,.24),(.045,.30),(.065,.38),(.05,.42),(0,.42)],C=(1,1,1),n=44,sm=4);[ring(m,'brass',r,.003,(0,y,0),n=40) for r,y in((.0855,.022),(.0495,.268))];cy(m,'brass',.009,.10,(0,.41,0));K.shade(m,.15,.18,.27,.50);bulb(m,(0,.60,0),.035);return m
def dpend(c=COR):   # cone pendant over a table
    m=M();cy(m,'brass',.05,.02,(0,-.02,0));cy(m,'black',.003,.62,(0,-.63,0));L(m,'enamel',[(.04,-.67),(.160,-.86),(.165,-.86),(.045,-.66),(.032,-.60),(.02,-.60)],C=(1,1,1),n=40);cy(m,'brass',.026,.05,(0,-.625,0),n=20);ring(m,'brass',.163,.004,(0,-.86,0),n=40);bulb(m,(0,-.79,0),.04);return m
def dbull():   # bullet wall light
    m=M();cy(m,'brass',.045,.014,(0,0,0),n=30,rx=pi/2);T(m,'brass',[(0,0,.01),(0,.0,.07),(0,-.01,.10)],.007,8,k=4);L(m,'enamel',[(0,.09),(.036,.05),(.052,-.07),(.056,-.07),(.052,0),(.040,.07),(.022,.11),(0,.115)],(0,-.01,.12),n=32,sm=2);S(m,'glow',.034,(0,-.045,.12),n=14);return m
def dclok():   # starburst clock
    m=M();n=24
    for i in range(n):a=i*2*pi/n;r=(.36,.24,.30)[i%3];bar7(m,'brass' if i%3 else 'oak',(.09*np.cos(a),.09*np.sin(a),.014),(r*np.cos(a),r*np.sin(a),.014),.0045 if i%3 else .008,(1,1,1) if i%3 else WAL,7);S(m,'brass',.010 if i%3 else .015,(r*np.cos(a),r*np.sin(a),.014),n=10)
    cy(m,'oak',.115,.022,(0,0,.004),WAL,n=44,rx=pi/2);cy(m,'enamel',.098,.006,(0,0,.026),CRE,n=44,rx=pi/2);[B(m,'black',.006,.018,.002,(.08*np.sin(a),.08*np.cos(a),.0335),IRN,rz=-a) for a in np.arange(12)*pi/6];[bar7(m,'black',(0,0,.036),(l*np.sin(a),l*np.cos(a),.036),.0026,IRN,6) for l,a in((.045,-1.05),(.068,1.05))];S(m,'brass',.007,(0,0,.036),n=9);return m
def drays():   # brass wall sculpture: overlapping leaves and rays
    m=M();g=rnd(5)
    for i in range(26):a=i*2*pi/26+g.uniform(-.06,.06);r0=.05;r=g.uniform(.24,.46);z=.012+.01*(i%3);bar7(m,'brass',(r0*np.cos(a)*1.5,r0*np.sin(a),z),(r*np.cos(a)*1.45,r*np.sin(a),z),.0035,(1,1,1),6);o=M();L(o,'brass',[(0,-.05),(.018,-.02),(.022,.01),(.012,.045),(0,.06)],C=((1,1,1),(.75,.95,.85),(1,.8,.6))[i%3],n=10);m.merge(o,(r*np.cos(a)*1.45,r*np.sin(a),z),rz=a-pi/2)
    S(m,'brass',.05,(0,0,.02),sy=1,n=20);return m
def dfrid():   # round-shouldered refrigerator
    m=M();w,h,d=.74,1.55,.66;BW(m,'enamel',w,h,d-.06,(0,h/2+.05,-.03),r=.075,rs=5);BW(m,'enamel',w-.02,h-.10,.06,(0,h/2+.055,d/2-.045),r=.05,rs=4);BW(m,'alu',w-.10,.012,.01,(0,1.15,d/2-.012),(1.1,1.1,1.1),r=.003);T(m,'alu',[(.27,.72,d/2-.015),(.27,.74,d/2+.035),(.27,1.02,d/2+.035),(.27,1.04,d/2-.015)],.012,10,(1.1,1.1,1.1),k=5);BW(m,'alu',.17,.045,.010,(0,1.32,d/2-.012),(1.1,1.1,1.1),r=.004);BW(m,'black',w-.12,.05,d-.12,(0,.03,-.02),IRN);return m
def drang():   # pastel range with four coils and a clock panel
    m=M();w,d=.76,.64;BW(m,'enamel',w,.84,d,(0,.46,0),r=.03,rs=4);BW(m,'enamel',w,.24,.09,(0,1.02,-d/2+.05),r=.03,rs=4);BW(m,'alu',w-.03,.012,d-.09,(0,.884,.03),(1.1,1.1,1.1),r=.004);BW(m,'black',w-.08,.05,d-.06,(0,.025,0),IRN)
    for x in(-.19,.19):
        for z in(-.12,.16):cy(m,'alu',.095,.006,(x,.889,z),(.7,.7,.7),n=30);[ring(m,'black',r,.006,(x,.899,z),(1.4,1.4,1.4),n=28) for r in(.03,.052,.074)]
    BW(m,'enamel',w-.09,.40,.02,(0,.50,d/2+.004),r=.012);BW(m,'black',.36,.17,.004,(0,.52,d/2+.015),(1,1,1),r=.006);BW(m,'alu',.50,.018,.02,(0,.665,d/2+.045),(1.1,1.1,1.1),r=.006);[B(m,'alu',.014,.014,.04,(s*.22,.665,d/2+.022),(1.1,1.1,1.1)) for s in(-1,1)];BW(m,'enamel',w-.09,.13,.016,(0,.18,d/2+.002),r=.008);BW(m,'alu',.24,.014,.018,(0,.20,d/2+.018),(1.1,1.1,1.1),r=.005)
    [cy(m,'alu',.022,.022,(x,.79,d/2),(1.1,1.1,1.1),n=20,rx=pi/2) for x in(-.27,-.16,.16,.27,0)];cy(m,'alu',.062,.010,(0,1.05,-d/2+.095),(1.1,1.1,1.1),n=30,rx=pi/2);cy(m,'enamel',.052,.004,(0,1.05,-d/2+.104),(1.5,1.5,1.5),n=30,rx=pi/2);[bar7(m,'black',(0,1.05,-d/2+.111),(a,1.05+b,-d/2+.111),.002,IRN,5) for a,b in((.02,.02),(-.005,.04))];return m
def dhifi():   # record player in a walnut cabinet on legs
    m=M();C=WAL;w,h,D,b=1.25,.72,.42,.20;BW(m,'oak',w,h-b,D,(0,(h+b)/2,0),C,r=.008,uvrot=True);legs4(m,w-.26,D-.14,b);z=D/2+.002
    for s in(-1,1):BW(m,'canvas',.40,.40,.006,(s*.39,.46,z),(.80,.68,.46),r=.004);[B(m,'brass',.004,.40,.004,(s*.39+q,.46,z+.005)) for q in(-.13,0,.13)]
    BW(m,'enamel',.32,.40,.006,(0,.46,z),CRE,r=.004);B(m,'glow',.24,.05,.003,(0,.60,z+.004),(.55,.42,.18));[cy(m,'brass',.024,.018,(x,.50,z+.003),n=22,rx=pi/2) for x in(-.09,0,.09)];[B(m,'black',.20,.006,.003,(0,.30+.022*i,z+.004),IRN) for i in range(6)]
    BW(m,'black',.38,.008,.34,(-.30,h+.004,0),(1.5,1.5,1.5),r=.003);cy(m,'black',.150,.010,(-.33,h+.008,0),(.7,.7,.7),n=48);[ring(m,'black',r,.0012,(-.33,h+.0185,0),(2.4,2.4,2.4),n=44,q=4) for r in(.13,.11,.09,.07)];cy(m,'enamel',.05,.0115,(-.33,h+.008,0),COR,n=30);cy(m,'alu',.004,.02,(-.33,h+.01,0));T(m,'alu',[(-.15,h+.035,-.12),(-.16,h+.035,.02),(-.21,h+.028,.10)],.006,8,k=5);cy(m,'alu',.02,.035,(-.15,h+.004,-.12));BW(m,'oak',w/2-.10,.015,D-.04,(.30,h+.008,0),C,r=.004);return m
def dfire():   # free-standing cone fireplace
    m=M();L(m,'enamel',[(0,.24),(.30,.24),(.40,.27),(.43,.32),(.43,.36),(.40,.36),(.36,.31),(0,.30)],n=48,sm=2);L(m,'black',[(0,.0),(.20,0),(.20,.02),(.07,.05),(.06,.24),(0,.24)],C=IRN,n=36);n=33;P=[];A=np.linspace(.95,2*pi-.95,n)
    for y,r in((.36,.425),(.86,.40),(1.02,.30),(1.30,.13),(1.42,.10)):P+=[(r*np.sin(a),y,r*np.cos(a)) for a in A]
    P=np.array(P);F=np.array([[i*n+j,i*n+j+1,(i+1)*n+j] for i in range(4) for j in range(n-1)]+[[(i+1)*n+j,i*n+j+1,(i+1)*n+j+1] for i in range(4) for j in range(n-1)]);N=smooth(P,F);c=P*[1,0,1]
    if (N*c).sum()<0:F=F[:,::-1];N=-N
    m.add('enamel',P,F,P[:,:2],(1,1,1),N).add('black',P-N*.012,F[:,::-1],P[:,:2],(1.2,1.2,1.2),-N)
    a=np.linspace(-.95,.95,17);Q=np.array([(r*np.sin(q),y,r*np.cos(q)) for y,r in((.90,.398),(1.02,.30),(1.30,.13),(1.42,.10)) for q in a]);k=17;F=np.array([[i*k+j,i*k+j+1,(i+1)*k+j] for i in range(3) for j in range(k-1)]+[[(i+1)*k+j,i*k+j+1,(i+1)*k+j+1] for i in range(3) for j in range(k-1)]);N=smooth(Q,F)
    if (N*(Q*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
    m.add('enamel',Q,F,Q[:,:2],(1,1,1),N).add('black',Q-N*.012,F[:,::-1],Q[:,:2],(1.2,1.2,1.2),-N);T(m,'black',[(.42*np.sin(q),.36+(.54 if abs(q)<.9 else .54),.42*np.cos(q)*.955) for q in a],.012,8,IRN);[bar7(m,'black',(s*.35,.35,.25),(s*.325,.90,.232),.012,IRN) for s in(-1,1)]
    cy(m,'enamel',.10,1.18,(0,1.42,0),n=32);[T(m,'matte',[(-.20,.36+y,z),(0,.375+y,z+.01),(.20,.355+y,z-.02)],.038,9,(.22,.14,.09),k=4) for y,z in((0,.06),(0,-.07),(.065,0))]
    for i in range(9):q=i*.7;L(m,'glow',[(0,0),(.022,.02),(.024,.06),(.010,.13),(0,.19)],(.12*np.cos(q)*(i%3)/2,.43,.05*np.sin(q)),(1.0,.42,.08),n=9,sm=2)
    return m
# ---------- desert plants and yard
def rib21(m,pts,n=11,k=.16,C=CAC):
    pts=np.array(pts,float);t=np.linspace(0,len(pts)-1,(len(pts)-1)*3+1);i0=np.minimum(t.astype(int),len(pts)-2);f=(t-i0)[:,None];p0=pts[np.maximum(i0-1,0)];p1=pts[i0];p2=pts[i0+1];p3=pts[np.minimum(i0+2,len(pts)-1)];pts=.5*(2*p1+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3);q=2*n;P=[];F=[];CC=[]
    for i,p in enumerate(pts):
        d=pts[min(i+1,len(pts)-1),:3]-pts[max(i-1,0),:3];d/=np.linalg.norm(d)+1e-9;u=np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(d,u)
        for j in range(q):a=2*pi*j/q;P.append(p[:3]+(u*np.cos(a)+v*np.sin(a))*max(p[3],.004)*(1 if j%2 else 1-k));CC.append((1.18,1.18,1.12) if j%2 else (.62,.66,.62))
    for i in range(len(pts)-1):
        for j in range(q):a=i*q+j;b=i*q+(j+1)%q;F+=[[a,b,b+q],[a,b+q,a+q]]
    k0=len(P);P.append(pts[-1,:3]);CC.append((1,1,.9));F+=[[k0-q+j,k0-q+(j+1)%q,k0] for j in range(q)];P,F=np.array(P),np.array(F);N=smooth(P,F);ax=np.concatenate([np.repeat(pts[:,:3],q,0),pts[-1:,:3]-[[0,.1,0]]])
    if (N*(P-ax)).sum()<0:F=F[:,::-1];N=-N
    m.add('matte',P,F,P[:,:2],np.array(CC)*C,N)
def dstem(h,r):return [(0,y*h,0,q*r) for y,q in((0,.84),(.08,.92),(.35,1),(.7,1),(.9,.82),(.97,.55),(1,.2))]
def dsagu(h=3.4,arms=2,base=0.,r=.19,m=None):
    m=m or M();rib21(m,[(x,y+base,z,q) for x,y,z,q in dstem(h,r)],12)
    for i in range(arms):s=(1,-1,1)[i];a=(.25,.1,1.5)[i];y0=base+h*(.40,.50,.34)[i];up=h*(.34,.24,.30)[i];R=r*2.1;w=r*.66;c,q=s*np.cos(a),np.sin(a);rib21(m,[(c*l,y,q*l,k) for l,y,k in((r*.5,y0,w*.8),(R*.75,y0+.01,w),(R,y0+R*.45,w),(R,y0+up*.6,w),(R,y0+up*.93,w*.8),(R,y0+up,w*.2))],9)
    [S(m,'petal',r*.15,(r*.35*np.cos(a),base+h+r*.06,r*.35*np.sin(a)),CRE,n=8) for a in np.arange(5)*1.256];return m
def dbarr(r=.26,m=None,c=(0,0,0)):
    m=m or M();o=M();rib21(o,[(0,0,0,r*.72),(0,r*.35,0,r*.98),(0,r*.95,0,r),(0,r*1.45,0,r*.74),(0,r*1.62,0,r*.3)],14,.13)
    [S(o,'petal',r*.10,(r*.34*np.cos(a),r*1.60,r*.34*np.sin(a)),(.95,.42,.12),n=8) for a in np.arange(8)*.785];[bar7(o,'matte',(r*.99*np.cos(a),y*r,r*.99*np.sin(a)),(r*1.12*np.cos(a),(y+.06)*r,r*1.12*np.sin(a)),.0025,(.85,.70,.42),4) for a in np.arange(14)*2*pi/14+pi/28*1 for y in(.35,.6,.85,1.1)];return m.merge(o,c)
def dagav(s=.62,C=SGE,m=None,c=(0,0,0)):
    m=m or M();o=M();[leaf(o,(0,.02,0),i*2.39996,.22+1.15*(i/30)**1.1,s*(.72+.35*(1-i/40)),s*.17,C,droop=.12,sh='lance',nt=6,fold=.55,mat='leafm',tip=(.40,.28,.16)) for i in range(31)];return m.merge(o,c)
def dpear(s=.24,m=None,c=(0,0,0),seed=3):   # prickly pear
    m=m or M();o=M();g=rnd(seed)
    def pad(p,a,t,r,lv):
        q=M();L(q,'matte',[(0,-.14),(.55,-.12),(.86,-.05),(.95,0),(.86,.05),(.55,.12),(0,.14)],C=tuple(np.array(CAC)*(.95+.18*lv)),n=26,sm=2,k=r);w=M();w.merge(q,(0,r,0),rx=pi/2);x=M();x.merge(w,(0,0,0),rz=t);o.merge(x,tuple(p),ry=a);up=np.array((-np.sin(t)*np.cos(a),np.cos(t),np.sin(t)*np.sin(a)))
        if lv<2:[pad(p+up*r*1.78+np.array((np.cos(a),0,-np.sin(a)))*r*(j-(.5 if lv else 1))*.75,a+g.uniform(-.7,.7),t*.4+(-(j-(.5 if lv else 1)))*.55+g.uniform(-.15,.15),r*g.uniform(.70,.86),lv+1) for j in range(2 if lv else 3)]
        else:[S(o,'petal',.028,tuple(p+up*r*1.95+np.array((np.cos(a),0,-np.sin(a)))*r*q_*.45),(COR,(.62,.12,.22))[int(g.integers(2)) if hasattr(g,'integers') else 0],sy=1.4,n=8) for q_ in(-.7,0,.7)]
    pad(np.array((0,-.02,0)),.3,.05,s,0);pad(np.array((s*.9,-.02,.08)),1.5,-.25,s*.8,1);return m.merge(o,c)
def docot(h=2.4,m=None):
    m=m or M();g=rnd(4)
    for i in range(13):
        a=i*2*pi/13+g.uniform(-.2,.2);l=g.uniform(.40,.85);hh=h*g.uniform(.8,1.05);p=lambda t:(np.cos(a)*l*t**1.3,hh*t,np.sin(a)*l*t**1.3);pts=[p(t) for t in np.linspace(0,1,7)];[bar7(m,'matte',pts[j],pts[j+1],.015*(1-.09*j),(.42,.38,.27),6) for j in range(6)]
        for j in range(24):t=.14+.034*j;b=p(t);leaf(m,b,j*2.4,.5,.10,.045,(.36,.52,.20),sh='oval',nt=2,ns=2)
        e=pts[-1];[S(m,'petal',.016,(e[0]+.012*np.cos(k*2.4),e[1]+.018*k,e[2]+.012*np.sin(k*2.4)),(.86,.16,.08),n=6) for k in range(6)]
    return m
def rock21(m,c,r,sq=.62,C=(.46,.25,.16),seed=1):
    g=rnd(seed);k=g.uniform(0,9,3);n=18;u,v=np.meshgrid(np.linspace(0,pi,n+1),np.linspace(0,2*pi,2*n+1),indexing='ij');q=np.stack([np.sin(u)*np.cos(v),np.cos(u),np.sin(u)*np.sin(v)],-1).reshape(-1,3);q=np.sign(q)*np.abs(q)**.72;f=1+.13*np.sin(q[:,0]*3.1+k[0])+.11*np.sin(q[:,2]*4.3+k[1])+.09*np.sin(q[:,1]*6+k[2])+.035*np.sin(q[:,0]*11+q[:,1]*9+k[1])+.03*np.sin(q[:,2]*13+k[2]);P=q*(r*f)[:,None]*[1.15,sq,.9]+[c[0],c[1]+r*sq*.55,c[2]];w=2*n+1
    F=np.array([[i*w+j,i*w+j+1,(i+1)*w+j] for i in range(n) for j in range(2*n)]+[[(i+1)*w+j,i*w+j+1,(i+1)*w+j+1] for i in range(n) for j in range(2*n)]);N=smooth(P,F)
    if (N*(P-P.mean(0))).sum()<0:F=F[:,::-1];N=-N
    m.add('matte',P,F,P[:,[0,2]],np.array(C)*(1+.18*np.sin(P[:,1]*28+k[0]))[:,None],N)
def drock():m=M();rock21(m,(0,0,0),.42);rock21(m,(.50,0,.20),.24,seed=2,C=(.52,.30,.20));rock21(m,(-.34,0,.34),.17,seed=3);return m
def dbed():m=M();rock21(m,(-.55,0,-.12),.30,seed=5);rock21(m,(.62,0,.22),.22,seed=6,C=(.52,.30,.20));rock21(m,(.1,0,.42),.14,seed=8);o=M();dsagu(1.5,1,r=.12,m=o);m.merge(o,(.05,0,-.22));dbarr(.19,m,(-.22,0,.28));dagav(.40,m=m,c=(.66,0,-.24));dpear(.13,m,(-.95,0,.18));return m
def dbowl():   # a low bowl of small cacti for a table
    m=M();L(m,'gloss',[(0,.02),(.07,0),(.13,.03),(.17,.09),(.162,.092),(.12,.05),(0,.045)],C=(1,1,1),n=44,sm=3);cy(m,'soil',.150,.012,(0,.068,0),(1.6,1.3,1.0),n=36);dbarr(.040,m,(-.07,.075,.03));dbarr(.030,m,(.03,.075,.085));dagav(.10,m=m,c=(.075,.075,-.01));o=M();dsagu(.24,2,r=.020,m=o);m.merge(o,(-.01,.075,-.06));rock21(m,(.02,.075,.03),.022);return m
def dplnt(kind=0):   # bullet planter on thin legs
    m=M();o=M();L(o,'gloss',[(0,-.02),(.07,0),(.15,.12),(.185,.30),(.172,.30),(.13,.14),(0,.10)],C=(1,1,1),n=44,sm=3);m.merge(o,(0,.24,0));cy(m,'soil',.168,.014,(0,.50,0),(1.5,1.2,1.0),n=36);[T(m,'black',[(.10*np.cos(a),.28,.10*np.sin(a)),(.17*np.cos(a),.26,.17*np.sin(a)),(.21*np.cos(a),0,.21*np.sin(a))],.0075,7,IRN,k=4) for a in np.arange(3)*2.094+.5]
    if kind==0:dagav(.36,m=m,c=(0,.50,0))
    elif kind==1:o=M();dsagu(.85,2,r=.075,m=o);m.merge(o,(0,.50,0));dbarr(.05,m,(.10,.51,.07))
    else:dpear(.13,m,(-.03,.52,0))
    return m
def dscrn(nx=4,ny=6,s=.30):   # a free-standing breeze block screen
    m=M();BW(m,'concr',nx*s+.14,.10,.26,(0,.05,0),(1.5,1.45,1.35),r=.008);C=(1.02,.98,.90)
    for i in range(nx):
        for j in range(ny):
            x,y=(i-(nx-1)/2)*s,.10+(j+.5)*s
            for q in(-1,1):BW(m,'matte',s-.004,.034,.13,(x,y+q*(s/2-.019),0),C,r=.004);BW(m,'matte',.034,s-.07,.13,(x+q*(s/2-.019),y,0),C,r=.004)
            o=M();ring(o,'matte',.088,.017,(0,0,0),C,n=22,rx=pi/2,q=6);m.merge(o,(x,y,0));[bar7(m,'matte',(x+.10*a,y+.10*b,0),(x+.125*a,y+.125*b,0),.016,C,6) for a in(-1,1) for b in(-1,1)]
    BW(m,'concr',nx*s+.08,.05,.20,(0,.125+ny*s,0),(1.5,1.45,1.35),r=.008);return m
def dfirp():   # a round fire bowl on a block ring
    m=M();L(m,'concr',[(0,0),(.42,0),(.44,.02),(.44,.30),(.46,.33),(.46,.38),(.34,.38),(.32,.30),(0,.28)],C=(1.5,1.4,1.28),n=52);g=rnd(2);[rock21(m,(.26*np.cos(a)*k,.27,.26*np.sin(a)*k),.055,seed=i+3,C=(.30,.24,.21)) for i,(a,k) in enumerate((q*.9,.4+.6*(q%3)/2) for q in range(13))];[L(m,'glow',[(0,0),(.03,.03),(.035,.08),(.014,.19),(0,.27)],(.16*np.cos(i*1.3)*(i%3)/2,.32,.16*np.sin(i*1.3)*(i%3)/2),(1.0,.42,.08),n=9,sm=2) for i in range(10)];return m
DS='Desert modern'
add12(DS,'Seating',[('dsofa','Walnut-frame sofa','couch buttoned slim 1950s midcentury living',dsofa,DFA),('dsof2','Walnut-frame loveseat','sofa couch buttoned 1950s midcentury',O(dsofa,w=1.42),DFA),('dlnch','Spindle-back lounge chair','armchair walnut 1950s midcentury living',dlnch,DFA),('dbuck','Bucket chair on wire legs','barrel chair 1950s midcentury desk vanity',dbuck,DFA),('ddinc','Bent-back dining chair','walnut 1950s midcentury kitchen',ddinc,DFA),('dstoo','Chrome counter stool','diner vinyl bar stool 1950s kitchen',dstoo,DFA),('dlawn','Shell-back lawn chair','metal motel patio chair 1950s porch retro',dlawn,['#5f9a9b','#d8784f','#e6c36a','#f4f2ec','#8fb58a'])])
add12(DS,'Tables',[('dcoff','Bean-shaped coffee table','walnut kidney 1950s midcentury living',dcoff,DWD),('dside','Round wire-leg side table','walnut end table 1950s midcentury',dside,DWD),('dtabl','Boat-shaped dining table','walnut 1950s midcentury',dtabl,DWD),('ddesk','Walnut writing desk','office study 1950s midcentury',ddesk,DWD),('dnigh','Walnut night table','nightstand bedside 1950s midcentury bedroom',dnigh,DWD)])
add12(DS,'Storage',[('dcred','Long walnut credenza','sideboard buffet tv stand slatted 1950s midcentury living dining',dcred,DWD),('ddres','Wide walnut dresser','drawers bedroom 1950s midcentury',ddres,DWD),('dtall','Tall walnut dresser','drawers chest bedroom 1950s midcentury',O(ddres,w=.85,h=1.18,nx=1,ny=5),DWD),('ddivi','Room divider shelves','open bookcase poles 1950s midcentury living',ddivi,DWD)])
add12(DS,'Beds',[('dbedd','Walnut platform bed','queen bedroom sleep wide headboard 1950s midcentury',dbedd,DFA)])
add12(DS,'Lamps',[('dcone','Three-cone floor lamp','light standing colored 1950s midcentury living',dcone),('dtlam','Waisted ceramic lamp','light table 1950s midcentury bedroom living',dtlam,['#5f9a9b','#d8784f','#d9a441','#e9e0cc','#7d8a5a'])])
add12(DS,'Lamps',[('dpend','Cone pendant','light ceiling 1950s midcentury kitchen dining',dpend,DFA)],'c')
add12(DS,'Lamps',[('dbull','Bullet wall light','sconce 1950s midcentury bedroom hallway',dbull,DFA)],'w')
add12(DS,'Wall art',[('dclok','Starburst clock','wall clock 1950s midcentury kitchen living',dclok),('drays','Brass sunburst sculpture','wall metal leaves 1950s midcentury living',drays)],'w')
add12(DS,'Kitchen',[('dfrid','Round-top refrigerator','fridge retro 1950s kitchen',dfrid,['#9cc7c0','#f0c9b8','#f1e2ae','#f4f2ec','#d8784f']),('drang','Pastel electric range','stove oven retro 1950s kitchen',drang,['#9cc7c0','#f0c9b8','#f1e2ae','#f4f2ec','#d8784f'])])
add12(DS,'Music',[('dhifi','Hi-fi record cabinet','record player stereo radio console 1950s midcentury living',dhifi,DWD)])
add12(DS,'Heating and cooling',[('dfire','Cone fireplace','freestanding wood stove 1960s midcentury living',dfire,['#d8784f','#f4f2ec','#3b3a3a','#5f9a9b'])])
add12(DS,'Plants',[('dbowl','Bowl of small cacti','succulent dish garden desert table',dbowl,DFA),('dpla','Agave in a bullet planter','succulent pot 1950s midcentury desert',dplnt,DFA),('dplc','Saguaro in a bullet planter','cactus pot 1950s midcentury desert',O(dplnt,kind=1),DFA),('dplp','Prickly pear in a bullet planter','cactus pot 1950s midcentury desert',O(dplnt,kind=2),DFA)])
add12(DS,'Garden',[('gsagu','Saguaro cactus','desert yard tall arms',dsagu),('gsagl','Giant saguaro cactus','desert yard tall arms',O(dsagu,h=5.2,arms=3,r=.26)),('gsags','Young saguaro cactus','desert yard',O(dsagu,h=1.9,arms=0,r=.16)),('gbarr','Barrel cactus','desert yard round',dbarr),('gagav','Agave','century plant succulent desert yard',dagav),('gpear','Prickly pear cactus','desert yard pads fruit',dpear),('gocot','Ocotillo','desert yard red flowers',docot),('grock','Red desert rocks','boulders stones yard',drock),('gdbed','Desert garden bed','cactus agave rocks yard planting',dbed),('gscrn','Breeze block screen','concrete privacy wall patio 1950s midcentury',dscrn),('gfirb','Round concrete fire bowl','fire pit patio yard',dfirp)])
KM21={i:'linen' for i in 'dsofa dsof2 dlnch dbuck ddinc dbedd'.split()};KM21.update({i:'oak' for i in 'dcoff dside dtabl ddesk dnigh dcred ddres dtall ddivi dhifi'.split()});KM21.update({i:'enamel' for i in 'dlawn dpend dbull dfrid drang dfire'.split()});KM21.update({i:'gloss' for i in 'dtlam dbowl dpla dplc dplp'.split()});KM21['dstoo']='leather'
LAMP.update(dcone=(2,1.4),dtlam=(2,1.0),dpend=(2,1.9),dbull=(2,.7),dfire=(0,1.4),gfirb=(0,2.0))
