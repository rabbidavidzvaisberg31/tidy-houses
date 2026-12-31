"""Made for the mountain lodge (runs in kit2's namespace, after kit23): peeled logs, slabs with the bark edge, field stone, antler, iron and wool"""
PIN=(1.04,.84,.60);BRK=(.42,.29,.20);END=(1.25,1.02,.74);LFA=['#7c3a2a','#3f5340','#8a6d3f','#2f3e55','#6b4a35','#a89a80','#4a4a48'];LWD=['#ffffff','#c9a27a','#8a6a4c','#5b4636'];LPT=['#4c5c46','#7c3a2a','#2f3e55','#d8c8a4','#3b3a38','#8a6d3f'];IR4=(.075,.07,.068);FST=(1.0,.92,.80);ANT=(1.0,.86,.64)
def lgk(m,a,b,r,r2=None,C=PIN,n=12,mat='oak',cap=True,wob=.05,sd=0,ends=END):   # a peeled log: not quite round, not quite straight, pale at the cut ends
    a,b=np.array(a,float),np.array(b,float);r2=r2 or r;d=b-a;l=np.linalg.norm(d);d/=l;u=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u);g=rnd(int(abs(a.sum()*37+b.sum()*91)*10)%9973+sd);k=max(2,min(7,int(l/.16)+1));t=np.arange(n+1)*2*pi/n;w=g.normal(size=(k+1,2))*r*wob*1.2;w[0]=w[-1]=0;P=[];N=[];U=[];F=[]
    bump=1+wob*np.sin(t*2+g.uniform(0,6))+wob*.6*np.sin(t*3+g.uniform(0,6));bump[-1]=bump[0]
    for i in range(k+1):
        s=i/k;R=(r+(r2-r)*s)*bump*(1+g.uniform(-wob,wob)*.7);c=a+d*l*s+u*w[i,0]+v*w[i,1];q=np.cos(t)[:,None]*u+np.sin(t)[:,None]*v;P+=list(c+q*R[:,None]);N+=list(q);U+=list(np.c_[t*r,np.full(n+1,l*s)])
    for i in range(k):
        for j in range(n):x=i*(n+1)+j;F+=[[x,x+1,x+n+2],[x,x+n+2,x+n+1]]
    P,N,F=np.array(P),np.array(N),np.array(F);x=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((x*N[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F);m.add(mat,P,F,np.array(U),C,N)
    if cap:
        for i,e in((0,-1),(k,1)):
            c=P[i*(n+1):i*(n+1)+n];o=c.mean(0);Q=np.r_[[o],c];f=np.array([[0,1+j,1+(j+1)%n] for j in range(n)]);x=np.cross(Q[f[0,1]]-Q[0],Q[f[0,2]]-Q[0]);f=f if x@(d*e)>0 else f[:,::-1];m.add(mat,Q,f,np.c_[(Q-o)@u,(Q-o)@v],tuple(np.array(C)*ends),np.tile(d*e,(n+1,1)))
def slab4(m,w,d,h,y,C=PIN,sd=1,live=(1,1)):   # a thick plank whose long edges keep the shape of the tree
    g=rnd(sd);x=np.linspace(-w/2,w/2,15);f=lambda s:s*d/2*(1-.05+.07*np.sin(x*3.1+g.uniform(0,6))+.03*np.sin(x*9+g.uniform(0,6))) if live[0 if s<0 else 1] else np.full(15,s*d/2);A,B_=f(-1),f(1);p=np.r_[np.c_[x,A],np.c_[x[::-1],B_[::-1]]];o=M();gon(o,'oak',p[:,[0,1]],y-h,y,C);m.merge(o)
    for z,s in((A,-1),(B_,1)):
        if live[0 if s<0 else 1]:T(m,'oak',[(a,y-h*.55,b-s*h*.18) for a,b in zip(x,z)],h*.46,8,BRK)
def lcush(m,w,h,d,c,**k):cush(m,w,h,d,c,**{**dict(puff=.03),**k})
def losof(w=2.05,n=3):
    m=M();D=.88;R=.062
    for s in(-1,1):
        x=s*w/2;lgk(m,(x,0,D/2-.07),(x,.68,D/2-.07),R);lgk(m,(x,0,-D/2+.07),(x,.90,-D/2+.05),R);lgk(m,(x,.62,D/2+.04),(x,.70,-D/2-.03),R*.95);lgk(m,(x,.24,D/2-.06),(x,.24,-D/2+.06),R*.8);[lgk(m,(x,.25,z),(x,.66,z-.01),.026,cap=False) for z in(-.16,.0,.16)]
    for y,z,r in((.24,D/2-.07,R*.95),(.26,-D/2+.08,R*.8),(.84,-D/2+.05,R*.9)):lgk(m,(-w/2-.09,y,z),(w/2+.09,y,z),r)
    BW(m,'oak',w-.08,.03,D-.16,(0,.29,0),PIN,uvrot=True);k=(w-.14)/n
    for i in range(n):x=(i-(n-1)/2)*k;lcush(m,k-.012,.17,D-.20,(x,.385,.03));o=M();lcush(o,k-.012,.46,.17,(0,0,0));m.merge(o,(x,.67,-D/2+.20),rx=-.20)
    return m
def loarm():return losof(.78,1)
def lodin():
    m=M();[lgk(m,(s*.19,0,.18),(s*.18,.44,.17),.024) for s in(-1,1)];[lgk(m,(s*.19,0,-.20),(s*.185,.98,-.26),.025) for s in(-1,1)]
    for y in(.16,.30):[lgk(m,(s*.187,y,.18),(s*.187,y,-.20),.015,cap=False) for s in(-1,1)];lgk(m,(-.19,y+.04,.18),(.19,y+.04,.18),.015,cap=False)
    for y,z in((.58,-.215),(.74,-.235),(.90,-.255)):lgk(m,(-.20,y,z),(.20,y,z),.021)
    [lgk(m,(x,.585,-.217),(x,.89,-.253),.012,cap=False) for x in(-.09,0,.09)];[lgk(m,p,q,.022) for p,q in(((-.21,.43,.18),(.21,.43,.18)),((-.21,.43,-.20),(.21,.43,-.20)),((-.185,.43,.2),(-.185,.43,-.22)),((.185,.43,.2),(.185,.43,-.22)))]
    lcush(m,.38,.045,.37,(0,.462,-.01),puff=.012);return m
def lostl(h=.66):
    m=M();C=rnd(3)
    for i in range(3):a=i*2.0944+.5;lgk(m,(.19*np.cos(a),0,.19*np.sin(a)),(.10*np.cos(a),h-.06,.10*np.sin(a)),.026)
    for i in range(3):a=i*2.0944+.5;b=a+2.0944;lgk(m,(.165*np.cos(a),.20,.165*np.sin(a)),(.165*np.cos(b),.20,.165*np.sin(b)),.013,cap=False)
    lgk(m,(0,h-.08,0),(0,h,0),.185,.19,BRK,22,wob=.02,ends=(3.0,3.3,3.2));return m
def lorck():   # rocker of bent twigs
    m=M();C=(.62,.42,.27)
    for s in(-1,1):
        x=s*.29;T(m,'oak',[(x,.10,.46),(x,.03,.24),(x,.022,0),(x,.035,-.26),(x,.13,-.52)],.020,9,C,k=5);lgk(m,(x,.03,.22),(x,.62,.24),.018,C=C);lgk(m,(x,.03,-.18),(x,.50,-.20),.018,C=C);T(m,'oak',[(x,.60,.32),(x+s*.02,.625,.10),(x,.62,-.12),(x*.93,.60,-.26)],.020,9,C,k=5);T(m,'oak',[(x,.20,.22),(x,.42,.05),(x,.58,-.15)],.011,7,C,k=4)
    T(m,'oak',[(-.29,.38,-.20),(-.29,.85,-.33),(-.20,1.10,-.40),(0,1.19,-.42),(.20,1.10,-.40),(.29,.85,-.33),(.29,.38,-.20)],.019,9,C,k=6)
    for x in np.linspace(-.22,.22,7):T(m,'oak',[(x,.40,-.20),(x*1.02,.72,-.285),(x*.92,1.17-abs(x)*.75,-.415+abs(x)*.05)],.0095,7,C,k=4)
    [T(m,'oak',[(-.29,y,z),(0,y,z-.045),(.29,y,z)],.012,7,C,k=4) for y,z in((.62,-.26),(.88,-.335))];[lgk(m,(-.30,y,z),(.30,y,z),.017,C=C) for y,z in((.38,.23),(.38,-.20),(.18,.22),(.18,-.18))]
    for z in np.linspace(-.17,.21,10):lgk(m,(-.29,.392,z),(.29,.392,z),.012,C=C,cap=False,n=8)
    lcush(m,.50,.07,.42,(0,.435,.02));return m
def lobnc(w=1.35):
    m=M();n=14;a=np.linspace(0,pi,n);p=np.stack([.19*np.cos(a),-.17*np.sin(a)],1);o=M();gon(o,'oak',p,-w/2,w/2,BRK);q=M();q.merge(o,(0,0,0),rz=pi/2);m.merge(q,(0,.44,0),rx=0) if 0 else None
    g=M();P=[];N=[];F=[];U=[]
    for i,x in enumerate((-w/2,w/2)):P+=[(x,.44-.17*np.sin(t),.19*np.cos(t)) for t in a];N+=[(0,-np.sin(t),np.cos(t)) for t in a];U+=[(t*.18,x) for t in a]
    F=[[j,j+1,n+j+1] for j in range(n-1)]+[[j,n+j+1,n+j] for j in range(n-1)];P,N,F=np.array(P),np.array(N,float),np.array(F);x=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((x*N[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F);m.add('oak',P,F,np.array(U),BRK,N)
    for e in(-1,1):
        Q=np.array([(e*w/2,.44,0)]+[(e*w/2,.44-.17*np.sin(t),.19*np.cos(t)) for t in a]);f=np.array([[0,1+j,2+j] for j in range(n-1)]);f=f if np.cross(Q[1]-Q[0],Q[2]-Q[0])[0]*e>0 else f[:,::-1];m.add('oak',Q,f,Q[:,[2,1]],tuple(np.array(PIN)*END),np.tile((e*1.,0,0),(len(Q),1)))
    BW(m,'oak',w-.002,.008,.378,(0,.441,0),(1.1,.88,.62),r=.002,uvrot=True);[lgk(m,(s*(w/2-.20),0,z*.16),(s*(w/2-.22),.36,z*.09),.036) for s in(-1,1) for z in(-1,1)];return m
def lotab(w=2.1,d=.95):
    m=M();k=4;[slab4(m,w,d/k-.004,.055,.76,tuple(np.array(PIN)*(.92+.05*(i%3))),i+3,(i==0,i==k-1)) if 0 else BW(m,'oak',w,.05,d/k-.004,(0,.735,(i-1.5)*d/k),tuple(np.array(PIN)*(.92+.05*(i%3))),r=.006,uvrot=True) for i in range(k)]
    BW(m,'oak',w-.04,.052,d-.04,(0,.732,0),PIN,uvrot=True)   # nothing falls between the planks
    for z in(-1,1):T(m,'oak',[(x,.735,z*(d/2+.004+.008*np.sin(x*7+z))) for x in np.linspace(-w/2+.01,w/2-.01,13)],.026,8,BRK)
    for x in(-1,1):[lgk(m,(x*(w/2-.22),0,z*(d/2-.15)),(x*(w/2-.24),.70,z*(d/2-.17)),.062) for z in(-1,1)];lgk(m,(x*(w/2-.23),.62,-d/2+.06),(x*(w/2-.23),.62,d/2-.06),.045);lgk(m,(x*(w/2-.225),.18,-d/2+.10),(x*(w/2-.225),.18,d/2-.10),.036)
    lgk(m,(-w/2+.12,.18,0),(w/2-.12,.18,0),.040);return m
def locof():m=M();slab4(m,1.25,.66,.075,.43,PIN,4);[lgk(m,(s*.42,0,z*.20),(s*.40,.36,z*.17),.055) for s in(-1,1) for z in(-1,1)];[lgk(m,(s*.41,.14,-.24),(s*.41,.14,.24),.030) for s in(-1,1)];return m
def losid():m=M();lgk(m,(0,0,0),(0,.50,0),.215,.195,BRK,26,wob=.045,ends=(3.0,3.3,3.2));[ring(m,'oak',r,.0014,(0,.5005,0),(.72,.52,.33),n=36) for r in(.04,.075,.11,.145)];return m
def dfront(m,x,y,w,h,z,n=1):BW(m,'oak',w,h,.022,(x,y,z),tuple(np.array(PIN)*1.05),r=.004,uvrot=True);[lgk(m,(x+q*w*.5-.04,y,z+.030),(x+q*w*.5+.04,y,z+.030),.009,C=BRK) for q in((0,) if n==1 else (-.5,.5))]
def lonig():m=M();w,h,D=.52,.62,.42;[lgk(m,(a*w/2,0,b*D/2),(a*w/2,h-.02,b*D/2),.034) for a in(-1,1) for b in(-1,1)];BW(m,'oak',w-.02,h-.12,D-.02,(0,h/2+.05,0),PIN,uvrot=True);BW(m,'oak',w+.12,.04,D+.10,(0,h,0),PIN,r=.012,uvrot=True);dfront(m,0,.47,w-.09,.16,D/2-.004);dfront(m,0,.27,w-.09,.20,D/2-.004);return m
def lodrs(w=1.35,h=.92):m=M();D=.50;[lgk(m,(a*w/2,0,b*D/2),(a*w/2,h-.02,b*D/2),.046) for a in(-1,1) for b in(-1,1)];BW(m,'oak',w-.02,h-.13,D-.02,(0,h/2+.055,0),PIN,uvrot=True);slab4(m,w+.16,D+.12,.05,h+.03,PIN,6,(0,1));[dfront(m,s*(w/4-.012),y,w/2-.075,.21,D/2-.004) for s in(-1,1) for y in(.24,.48,.72)];lgk(m,(-w/2,.10,D/2),(w/2,.10,D/2),.028,cap=False);return m
def loshl(w=1.1,h=2.0):
    m=M();D=.36;[lgk(m,(a*w/2,0,b*D/2),(a*w/2,h+(.06 if b<0 else 0),b*D/2),.040) for a in(-1,1) for b in(-1,1)];[BW(m,'oak',w-.02,.03,D+.03,(0,y,0),tuple(np.array(PIN)*c),r=.006,uvrot=True) for y,c in((.16,1),(.60,.95),(1.02,1),(1.44,.96),(1.86,1))];[lgk(m,(-w/2-.05,y,-D/2),(w/2+.05,y,-D/2),.022) for y in(.36,.80,1.22,1.64,2.0)]
    for s in(-1,1):[lgk(m,(s*w/2,y,-D/2-.04),(s*w/2,y,D/2+.05),.022) for y in(.12,.56,.98,1.40,1.82)]
    return m
def lowar(w=1.25,h=2.05):m=M();D=.58;[lgk(m,(a*w/2,0,b*D/2),(a*w/2,h,b*D/2),.050) for a in(-1,1) for b in(-1,1)];BW(m,'oak',w-.02,h-.20,D-.03,(0,h/2+.02,0),PIN);k=6;[BW(m,'oak',(w-.11)/k-.006,h-.34,.02,((i-2.5)*(w-.11)/k,h/2+.02,D/2-.008),tuple(np.array(PIN)*(.95+.06*(i%3))),r=.004) for i in range(k)];[lgk(m,(-w/2-.09,y,z),(w/2+.09,y,z),.042) for y,z in((h-.08,D/2),(h-.08,-D/2),(.12,D/2))];[BW(m,'oak',w/2-.10,.10,.018,(s*w/4,y,D/2+.008),tuple(np.array(PIN)*.9),r=.004,uvrot=True) for s in(-1,1) for y in(.36,h-.32)];[lgk(m,(s*.05,h*.44,D/2+.03),(s*.05,h*.56,D/2+.03),.011,C=BRK) for s in(-1,1)];return m
def bedding(m,w,l,y,dy=0,fold=(.86,.80,.68)):   # mattress, two pillows, a cover folded back, a striped wool blanket at the foot
    BW(m,'linen',w,.20,l,(0,y+.10,0),(1.6,1.55,1.45) if 0 else (1,1,1),r=.05) if 0 else BW(m,'canvas',w,.20,l,(0,y+.10,0),(1.25,1.22,1.15),r=.05,seg=.3);BW(m,'linen',w+.05,.16,l*.70,(0,y+.145,l*.15),r=.05,seg=.3);BW(m,'canvas',w+.03,.05,.24,(0,y+.225,-l*.20),(1.25,1.22,1.15),r=.022,seg=.2,puff=.006)
    n=2 if w>1.2 else 1;[(lambda o:(BW(o,'canvas',w/n-.10,.15,.42,(0,0,0),(1.3,1.27,1.2),r=.06,seg=.09,puff=.03,wr=.006),m.merge(o,((i-(n-1)/2)*w/n,y+.265,-l/2+.24),rx=.22)))(M()) for i in range(n)]
    for z,c,q in((l*.33,(.62,.50,.33),.42),(l*.33-.10,(.42,.10,.07),.05),(l*.33+.10,(.42,.10,.07),.05),(l*.33-.02,(.10,.12,.13),.03),(l*.33+.02,(.10,.12,.13),.03)):BW(m,'wool',w+.075+(.004 if q<.1 else 0),.17+(.004 if q<.1 else 0),q,(0,y+.158,z),c,r=.05,seg=.3)
def lobed(w=1.60,l=2.05):
    m=M();z=-l/2-.06;[lgk(m,(s*(w/2+.08),0,z),(s*(w/2+.08),1.32,z),.075,.068) for s in(-1,1)];[lgk(m,(s*(w/2+.08),0,l/2+.06),(s*(w/2+.08),.80,l/2+.06),.072,.066) for s in(-1,1)]
    for y,r in((.40,.050),(1.18,.058)):lgk(m,(-w/2-.17,y,z),(w/2+.17,y,z),r)
    T(m,'oak',[(-w/2-.02,1.20,z),(-w*.28,1.42,z),(0,1.50,z),(w*.28,1.42,z),(w/2+.02,1.20,z)],.050,11,PIN,k=6);[lgk(m,(x,.42,z),(x,1.20+.27*(1-(x/(w/2))**2) if abs(x)<w*.45 else 1.2,z),.026,cap=False) for x in np.linspace(-w/2+.08,w/2-.08,9)]
    for y,r in((.34,.048),(.70,.052)):lgk(m,(-w/2-.17,y,l/2+.06),(w/2+.17,y,l/2+.06),r)
    [lgk(m,(x,.35,l/2+.06),(x,.70,l/2+.06),.024,cap=False) for x in np.linspace(-w/2+.10,w/2-.10,8)];[lgk(m,(s*(w/2+.07),.32,z),(s*(w/2+.07),.32,l/2+.06),.052,cap=False) for s in(-1,1)];BW(m,'oak',w,.03,l,(0,.34,0),PIN);bedding(m,w,l,.355);return m
def lobnk(w=.95,l=1.95,H=1.72):   # two beds, one over the other, and a ladder
    m=M();X,Z=w/2+.07,l/2+.07
    for a in(-1,1):
        for b in(-1,1):lgk(m,(a*X,0,b*Z),(a*X,H,b*Z),.060,.055)
    for y in(.30,1.18):
        [lgk(m,(s*X,y,-Z-.10),(s*X,y,Z+.10),.044) for s in(-1,1)];[lgk(m,(-X-.10,y+.04,s*Z),(X+.10,y+.04,s*Z),.040) for s in(-1,1)];BW(m,'oak',w,.03,l,(0,y+.02,0),PIN);bedding(m,w,l,y+.035)
        for s in(-1,1):lgk(m,(-X-.08,y+.44,s*Z),(X+.08,y+.44,s*Z),.036);[lgk(m,(x,y+.05,s*Z),(x,y+.43,s*Z),.018,cap=False) for x in(-.24,0,.24)]
    lgk(m,(-X,1.52,-Z-.08),(-X,1.52,Z+.08),.036);lgk(m,(X,1.52,-Z-.08),(X,1.52,.38),.036);lgk(m,(X,1.16,.38),(X,1.60,.38),.036);[lgk(m,(X,1.2,z),(X,1.52,z),.018,cap=False) for z in(-.62,-.28,.06)];[lgk(m,(-X,1.2,z),(-X,1.52,z),.018,cap=False) for z in(-.62,-.28,.06,.40,.74)]
    for z in(.46,.84):lgk(m,(X+.26,0,z),(X+.03,1.42,z),.030)
    for i in range(5):y=.22+.245*i;x=X+.26-.23*y/1.42;lgk(m,(x,y,.42),(x,y,.88),.021)
    return m
def flame4(m,x,y,z,s=1.):L(m,'glow',[(0,0),(.012*s,.010*s),(.015*s,.026*s),(.008*s,.052*s),(0,.070*s)],(x,y,z),(1.,.80,.50),n=10,sm=1)
def lochn(R=.52):   # an old wagon wheel with lamps round the rim
    m=M();H=.95;cy(m,'black',.06,.03,(0,-.03,0),IR4,n=24);[BW(m,'oak',2*pi*R/40*1.05,.075,.055,(R*np.sin(a),-H,R*np.cos(a)),(.62,.44,.28),r=.004,ry=a) for a in np.arange(40)*2*pi/40];[BW(m,'black',2*pi*R/40*1.06,.060,.006,((R+.031)*np.sin(a),-H,(R+.031)*np.cos(a)),IR4,r=.001,ry=a) for a in np.arange(40)*2*pi/40]
    L(m,'oak',[(0,-.09),(.05,-.09),(.075,-.05),(.075,.05),(.05,.09),(0,.09)],(0,-H,0),(.62,.44,.28),n=20);[lgk(m,(.06*np.cos(a),-H,.06*np.sin(a)),((R-.02)*np.cos(a),-H,(R-.02)*np.sin(a)),.019,C=(.66,.47,.30),cap=False,n=9) for a in np.arange(10)*2*pi/10]
    for i in range(8):a=i*pi/4+.2;x,z=(R-.0)*np.cos(a),(R-.0)*np.sin(a);cy(m,'black',.026,.016,(x,-H+.038,z),IR4,n=16);cy(m,'ceramic',.013,.075,(x,-H+.054,z),(1,.95,.84),n=12);flame4(m,x,-H+.128,z)
    for i in range(4):a=i*pi/2+.6;bar7(m,'black',(R*np.cos(a),-H+.04,R*np.sin(a)),(.02*np.cos(a),-.30,.02*np.sin(a)),.0055,IR4,6)
    bar7(m,'black',(0,-.32,0),(0,-.03,0),.008,IR4);return m
def antler(m,o,a,up=1.,s=1.,f=1,C=ANT):   # one shed antler: a curved beam with tines
    o=np.array(o,float);e=np.array([np.cos(a),0,np.sin(a)]);sd=np.array([-np.sin(a),0,np.cos(a)])*f;Y=np.array([0,1.,0])*up;B_=[o,o+(e*.14-Y*.05+sd*.02)*s,o+(e*.30+Y*.00+sd*.07)*s,o+(e*.41+Y*.14+sd*.10)*s,o+(e*.43+Y*.32+sd*.06)*s];p=curve([tuple(q) for q in B_],3);n=len(p)
    for i in range(n-1):bar7(m,'ceramic',tuple(p[i]),tuple(p[i+1]),(.019-.011*i/n)*s,tuple(np.array(C)*(.80+.25*i/n)),7)
    S(m,'ceramic',.026*s,tuple(o),tuple(np.array(C)*.62),sy=.6,n=10)
    for t,l,w in((.22,.17,.3),(.48,.21,-.2),(.70,.17,.2)):q=np.array(p[int(t*(n-1))]);T(m,'ceramic',[tuple(q),tuple(q+(Y*.55*l+e*.30*l+sd*w*l)*s),tuple(q+(Y*l+e*.32*l+sd*w*l*.6)*s)],.0085*s,6,C,k=3)
def loant():   # shed antlers wired into a ring of light
    m=M();H=.80;cy(m,'black',.06,.03,(0,-.03,0),IR4,n=24);[ring(m,'black',.020,.004,(0,-.05-.036*i,0),IR4,n=12,rx=pi/2) if i%2 else (lambda o:(ring(o,'black',.020,.004,(0,0,0),IR4,n=12,rx=pi/2),m.merge(o,(0,-.05-.036*i,0),ry=pi/2)))(M()) for i in range(10)];lgk(m,(0,-H-.12,0),(0,-H+.38,0),.030,C=(.5,.34,.22))
    for i in range(7):a=i*2*pi/7;antler(m,(.03*np.cos(a),-H-.05,.03*np.sin(a)),a,1.,1.05,1 if i%2 else -1)
    for i in range(5):a=i*2*pi/5+.4;antler(m,(.03*np.cos(a),-H+.18,.03*np.sin(a)),a,1.,.62,1 if i%2 else -1)
    for i in range(7):a=i*2*pi/7+.32;x,z=.36*np.cos(a),.36*np.sin(a);T(m,'black',[(.03*np.cos(a),-H-.02,.03*np.sin(a)),(.2*np.cos(a),-H-.06,.2*np.sin(a)),(x,-H+.02,z)],.005,6,IR4,k=4);cy(m,'black',.022,.012,(x,-H+.02,z),IR4,n=14);cy(m,'ceramic',.011,.07,(x,-H+.032,z),(1,.95,.84),n=12);flame4(m,x,-H+.10,z)
    return m
def pane4(m,w,h,c,ry=0,C=(1.0,.70,.34)):o=M();BW(o,'glow',w,h,.004,(0,0,0),C,r=.001);[BW(o,'black',w+.012,.010,.012,(0,q*h/2,0),IR4,r=.002) for q in(-1,1)];[BW(o,'black',.010,h,.012,(q*w/2,0,0),IR4,r=.002) for q in(-1,1)];m.merge(o,c,ry=ry)
def firs4(m,w,h,z,n=2):   # little iron fir trees in front of the glass
    for i in range(n):
        x=(i-(n-1)/2)*w/n;s=h*(.80 if i%2 else .62)
        for j in range(3):y=-h/2+s*(.14+.27*j);r=w/n*.42*(1-.26*j);P=np.array([(x-r,y,z),(x+r,y,z),(x,y+s*.36,z)]);m.add('black',np.r_[P,P],np.array([[0,1,2],[3,5,4]]),np.zeros((6,2)),IR4,np.array([[0,0,1.]]*3+[[0,0,-1.]]*3))
        BW(m,'black',.008,s*.2,.003,(x,-h/2+s*.08,z),IR4)
def lolan(drop=.55,s=1.):   # iron lantern with amber glass and fir trees cut from sheet iron
    m=M();w,h=.17*s,.25*s;cy(m,'black',.05,.02,(0,-.02,0),IR4,n=20) if drop else None;bar7(m,'black',(0,-drop,0),(0,-.01,0),.004,IR4,6) if drop else None;y=-drop-.10-h/2
    for i in range(4):
        a=i*pi/2;q=w/2;pane4(m,w-.01,h,(q*np.sin(a),y,q*np.cos(a)),a);o=M();firs4(o,w-.02,h,.004);m.merge(o,(q*np.sin(a),y,q*np.cos(a)),ry=a);P=[(-w/2-.02,y+h/2,w/2+.02),(w/2+.02,y+h/2,w/2+.02),(.02,y+h/2+.085,.02),(-.02,y+h/2+.085,.02)];o=M();o.add('black',np.array(P+P)-[0,0,0],np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),np.zeros((8,2)),IR4,np.array([[0,.6,.8]]*4+[[0,-.6,-.8]]*4));m.merge(o,(0,0,0),ry=a)
    BW(m,'black',w+.03,.012,w+.03,(0,y-h/2-.004,0),IR4,r=.003);cy(m,'black',.024,.03,(0,y+h/2+.078,0),IR4,n=16);return m
def loscn():m=M();lgk(m,(0,-.20,.045),(0,.16,.045),.045,C=PIN);o=lolan(0,.72);m.merge(o,(0,.02,.175));T(m,'black',[(0,.05,.08),(0,.13,.115),(0,.11,.170),(0,.02,.175)],.006,7,IR4,k=5);cy(m,'black',.010,.05,(0,-.01,.175),IR4,n=10);return m
def shade4(m,y,r0,r1,h):   # a parchment shade laced at the edges
    L(m,'shade',[(r0,0),(r1,h)],(0,y,0),(1.0,.84,.60),n=36);[ring(m,'leather' if 0 else 'matte',r,.004,(0,q,0),(.30,.18,.10),n=36) for r,q in((r0,y),(r1,y+h))]
def lotlp():m=M();lgk(m,(0,0,0),(0,.045,0),.105,.10,BRK,22,wob=.03,ends=(3.0,3.3,3.2));lgk(m,(0,.045,0),(0,.34,0),.040,.036,(1.5,1.4,1.2),14,wob=.05);[BW(m,'black',.030,.004,.004,(.034*np.sin(a),y,.034*np.cos(a)),(.25,.2,.16),ry=a) for a,y in((0,.10),(1.3,.16),(2.6,.12),(3.8,.21),(5.0,.26),(.6,.29),(4.4,.08))];cy(m,'brass',.010,.06,(0,.34,0),n=10);shade4(m,.36,.17,.10,.20);return m
def loflo():m=M();[lgk(m,(.25*np.cos(a),.02,.25*np.sin(a)),(0,.30,0),.024) for a in np.arange(3)*2.0944];lgk(m,(0,.16,0),(0,1.36,0),.034,.028);cy(m,'brass',.010,.08,(0,1.36,0),n=10);shade4(m,1.40,.23,.14,.26);return m
def loski():   # old wooden skis, crossed, with bamboo poles
    m=M()
    for s in(-1,1):
        o=M();P=[(0,-.86,0),(0,.60,0),(0,.76,.012),(0,.88,.045),(0,.95,.095)]
        for a,b in zip(P[:-1],P[1:]):q=M();a,b=np.array(a),np.array(b);BW(q,'oak',.085,np.linalg.norm(b-a)+.012,.012,(0,0,0),(1.0,.62,.34),r=.003);o.merge(q,tuple((a+b)/2),rx=np.arctan2(b[2]-a[2],b[1]-a[1]))
        BW(o,'leather',.10,.05,.03,(0,-.06,.018),(.35,.20,.12),r=.008);BW(o,'black',.075,.12,.012,(0,-.10,.010),IR4,r=.003);m.merge(o,(s*.0,-.92,.016+.03*(s>0)),rz=s*.40)
        o=M();lgk(o,(0,-.62,0),(0,.60,0),.011,C=(1.25,1.0,.62),n=8);ring(o,'leather',.055,.005,(0,-.52,0),(.35,.20,.12),n=18);BW(o,'leather',.028,.12,.028,(0,.55,0),(.30,.17,.10),r=.010);m.merge(o,(s*.02,-.92,.065),rz=-s*.72)
    return m
def losno():   # a pair of snowshoes: bent ash frames laced with rawhide
    m=M()
    for s in(-1,1):
        o=M();F=[(0,-.50),(-.03,-.30),(-.11,-.02),(-.125,.22),(-.08,.40),(0,.46),(.08,.40),(.125,.22),(.11,-.02),(.03,-.30),(0,-.50)];p=curve([(x,y,0) for x,y in F],6);T(o,'oak',[tuple(q) for q in p],.011,8,(1.0,.72,.42));q=np.array(p)[:,:2];w=lambda y:max([abs(a) for a,b in q if abs(b-y)<.03]+[0])
        for y in(-.10,.24):BW(o,'oak',2*w(y),.022,.012,(0,y,0),(1.0,.72,.42),r=.003)
        for y0,y1,k in((-.10,.24,9),(.24,.42,5),(-.32,-.10,6)):
            for i in range(k+1):
                for e in(-1,1):
                    y=y0+(y1-y0)*i/k;yy=y+e*(y1-y0)*.45
                    if yy<y0 or yy>y1:continue
                    bar7(o,'ceramic',(-w(y)*.97,y,0),(w(yy)*.97,yy,0),.0022,(1.0,.80,.52),5)
        BW(o,'leather',.13,.03,.010,(0,.02,.012),(.40,.22,.12),r=.004);BW(o,'leather',.03,.11,.010,(0,-.02,.012),(.40,.22,.12),r=.004);m.merge(o,(s*.165,-.50,.018),rz=s*-.16)
    return m
def looar():
    m=M()
    for s in(-1,1):
        o=M();lgk(o,(0,-.40,0),(0,.62,0),.014,C=(1.1,.80,.48),n=9);p=np.array([(.0,-.40),(.050,-.46),(.082,-.60),(.080,-.86),(.050,-.95),(0,-.97),(-.050,-.95),(-.080,-.86),(-.082,-.60),(-.050,-.46)]);q=M();gon(q,'oak',np.stack([p[:,0],-p[:,1]],1),0,.012,(1.1,.80,.48));o.merge(q,(0,0,-.006),rx=pi/2);BW(o,'matte',.150,.10,.0145,(0,-.80,0),(.42,.09,.06),r=.002);BW(o,'matte',.155,.018,.0147,(0,-.72,0),(.85,.78,.62),r=.002);BW(o,'oak',.075,.024,.022,(0,.63,0),(1.1,.80,.48),r=.008);m.merge(o,(0,-.70,.018+.024*(s>0)),rz=s*.34)
    return m
def lohok(w=1.0):   # a log with antler tips for coats
    m=M();lgk(m,(-w/2,-.08,.045),(w/2,-.08,.045),.045);n=5
    for i in range(n):x=(i-2)*w/5.4;T(m,'ceramic',[(x,-.09,.08),(x,-.13,.14),(x+.01,-.09,.185),(x+.012,-.015,.195)],.011,8,ANT,k=5);S(m,'ceramic',.011,(x+.012,-.015,.195),ANT,n=8);S(m,'ceramic',.019,(x,-.088,.086),tuple(np.array(ANT)*.7),n=10)
    return m
def lofir(w=2.10,H=5.08):   # the great chimney breast: field stone up to the ceiling, a log across it, a raised hearth
    m=M();D=.52;W,h=1.05,.92;y0=.32;C=FST;r=.012;q=(w-W)/2;b=lambda ww,hh,d,c,C=C,**k:BW(m,'fstone',ww,hh,d,c,C,r=r,seg=4,**k)
    [b(q,h+.10,D,(s*(w+W)/4,y0+(h+.10)/2-.0,0)) for s in(-1,1)];b(w,1.60-y0-h-.0,D,(0,(1.60+y0+h)/2,0)) if 0 else b(W+.01,.44,D,(0,y0+h+.24,0));[b(q,.36,D,(s*(w+W)/4,y0+h+.28,0)) for s in(-1,1)];b(w+.24,y0,D+.44,(0,y0/2,.22));BW(m,'fstone',w+.30,.06,D+.50,(0,y0+.0,.22),(.70,.66,.60),r=.018,seg=4)
    y1=y0+h+.46;ww=w-.22;b(ww,H-y1,D-.10,(0,(H+y1)/2,-.05));lgk(m,(-w/2-.14,y1+.02,D/2+.02),(w/2+.14,y1+.02,D/2+.02),.105,.10,PIN,18,wob=.03);BW(m,'oak',w+.10,.05,D+.10,(0,y1+.085,.03),PIN,r=.012,uvrot=True);[b(.17,.20,.26,(s*(w/2-.22),y1-.17,D/2+.06)) for s in(-1,1)]
    BW(m,'black',W+.02,h+.04,.03,(0,y0+h/2,-D/2+.04),(.9,.8,.75));[BW(m,'black',.02,h,D-.05,(s*(W/2+.006),y0+h/2,-.01),(.9,.8,.75)) for s in(-1,1)];BW(m,'black',W,.02,D-.05,(0,y0+h+.01,-.01),(.9,.8,.75))
    n=9
    for i in range(n):   # stones standing over the fire opening
        x=(i-(n-1)/2)*(W+.22)/n;BW(m,'fstone',(W+.22)/n-.012,.26+.03*(i%2),.05,(x,y0+h+.13,D/2+.018),tuple(np.array(C)*(.86+.10*((i*5)%3))),r=.014)
    for q_ in(-1,1):bar7(m,'black',(q_*.28,y0+.10,-.14),(q_*.28,y0+.10,.14),.012,IR4);T(m,'black',[(q_*.28,y0,.14),(q_*.28,y0+.12,.15),(q_*.28,y0+.30,.14)],.012,8,IR4)
    [T(m,'matte',[(-.36,y0+.16+y,z),(0,y0+.175+y,z+.01),(.37,y0+.155+y,z-.01)],.050,9,(.24,.15,.10),k=4) for y,z in((0,.07),(0,-.06),(.09,0))]
    import kit2;kit2.flames0(m,0,y0+.25,.0,.54)
    return m
def cbody(m,mat,w,top,d,z,snk):   # the body of a floor cabinet from .10 up; under a sink it stops below the bowl, with only its sides and back above
    y1=.62 if snk else top;BW(m,mat,w,y1-.10,d,(0,(y1+.10)/2,z),r=.003)
    if snk:[BW(m,mat,.018,top-.60,d,(s*(w/2-.009),(top+.60)/2,z),r=.002) for s in(-1,1)];BW(m,mat,w-.02,top-.60,.018,(0,(top+.60)/2,z-d/2+.009),r=.002)
def lobas(w=.60,k='door'):
    m=M();h=.90;D=.60;z=D/2-.02;cbody(m,'enamel',w,h-.04,D-.05,-.025,k=='sink');BW(m,'black',w-.02,.10,D-.12,(0,.05,-.03),IR4);H=h-.17
    if k!='sink':BW(m,'oak',w,.05,D+.03,(0,h-.025,.0),(.95,.72,.48),r=.006,uvrot=True)
    pull=lambda x,y,v=0:lgk(m,(x-(0 if v else .055),y-(.055 if v else 0),z+.030),(x+(0 if v else .055),y+(.055 if v else 0),z+.030),.0085,C=PIN)
    if k=='draw':[(BW(m,'enamel',w-.012,H*f-.008,.02,(0,.115+H*(o+f/2),z),r=.004),pull(0,.115+H*(o+f/2))) for f,o in((.42,0),(.32,.42),(.26,.74))]
    else:
        HH=H if k!='sink' else .50;n=2 if w>.5 else 1;q=w/n
        for i in range(n):x=(i-(n-1)/2)*q;[BW(m,'enamel',(q-.012)/3-.003,HH,.018,(x+(j-1)*(q-.012)/3,.112+HH/2,z),(.97+.03*(j%2),)*3,r=.003) for j in range(3)];[BW(m,'enamel',q-.05,.06,.010,(x,.112+HH*f,z+.013),r=.003) for f in(.14,.86)];pull(x+(1 if i==0 else -1)*(q/2-.045),.112+HH*.55,1)
    if k=='sink':
        CP=(.95,.52,.32);sw=w-.06;BW(m,'oak',.03,.05,D+.03,(-w/2+.015,h-.025,0),(.95,.72,.48));BW(m,'oak',.03,.05,D+.03,(w/2-.015,h-.025,0),(.95,.72,.48));BW(m,'oak',w,.05,.10,(0,h-.025,-D/2+.04),(.95,.72,.48),uvrot=True);BW(m,'brass',sw,.26,.035,(0,h-.128,D/2+.018),CP,r=.010);BW(m,'brass',sw,.25,.02,(0,h-.13,-D/2+.095),CP);[BW(m,'brass',.02,.25,D-.09,(s*(sw/2-.01),h-.13,.05),CP) for s in(-1,1)];BW(m,'brass',sw,.02,D-.09,(0,h-.245,.05),CP)
        T(m,'black',[(0,h,-D/2+.045),(0,h+.24,-D/2+.045),(0,h+.33,-D/2+.09),(0,h+.31,-D/2+.18),(0,h+.25,-D/2+.195)],.011,10,IR4,k=7);[(cy(m,'black',.014,.05,(s*.10,h,-D/2+.045),IR4,n=14),bar7(m,'black',(s*.10-.03,h+.052,-D/2+.045),(s*.10+.03,h+.052,-D/2+.045),.005,IR4)) for s in(-1,1)]
    return m
def loshf(w=1.1):   # two plank shelves on log brackets
    m=M()
    for y in(-.02,-.42):BW(m,'oak',w,.045,.27,(0,y,.140),PIN,r=.008,uvrot=True)
    for s in(-1,1):x=s*(w/2-.16);lgk(m,(x,-.62,.028),(x,.05,.028),.026);[lgk(m,(x,y-.17,.045),(x,y-.02,.21),.019) for y in(-.02,-.42)]
    return m
def lowst():m=M();w,h,D=.80,.80,.50;[lgk(m,(a*w/2,0,b*D/2),(a*w/2,h-.03,b*D/2),.036) for a in(-1,1) for b in(-1,1)];BW(m,'oak',w,h-.36,D-.03,(0,h/2+.13,0),PIN,uvrot=True);slab4(m,w+.14,D+.10,.055,h+.01,PIN,9,(0,1));dfront(m,0,.58,w-.10,.20,D/2-.006,2);BW(m,'oak',w,.025,D-.02,(0,.16,0),PIN,uvrot=True);CP=(.95,.52,.32);L(m,'brass',[(0,0),(.09,0),(.16,.045),(.20,.115),(.205,.13),(.19,.13),(.150,.06),(.06,.020),(0,.018)],(0,h+.01,.03),CP,n=36,sm=1);T(m,'black',[(0,h,-.20),(0,h+.24,-.20),(0,h+.30,-.15),(0,h+.26,-.06)],.010,10,IR4,k=7);return m
def lobea():   # a black bear cut from one log, holding a sign that says nothing
    m=M();C=(.40,.26,.17);D=(.30,.19,.12);lgk(m,(0,0,0),(0,.10,0),.27,.26,BRK,22,wob=.05,ends=(2.2,2.4,2.3))
    def E(c,r,s=(1,1,1),C=C,rx=0,rz=0):o=M();S(o,'oak',r,(0,0,0),C,n=22);q=M();[q.p.setdefault(mt,[]).append((P[0]*np.array(s),)+tuple(P[1:])) for mt,v in o.p.items() for P in v];m.merge(q,c,rx=rx,rz=rz)
    E((0,.42,-.02),.21,(1,1.35,.92));E((0,.70,.0),.155,(1.05,1.1,.95));E((0,.94,.03),.135,(1.0,.95,1.0));E((0,.905,.145),.070,(1,.8,1.15),(.62,.44,.30));S(m,'black',.022,(0,.925,.215),(.05,.05,.05),sy=.8,n=12);[(S(m,'black',.012,(s*.050,.975,.135),(.05,.05,.05),n=10),E((s*.095,1.05,.0),.045,(1,1,.55))) for s in(-1,1)]
    for s in(-1,1):E((s*.125,.20,.06),.10,(1,1.5,1.05),D);E((s*.13,.11,.16),.075,(1,.6,1.5),D);E((s*.185,.60,.10),.060,(1,1.0,2.6),D,rx=.55);S(m,'oak',.055,(s*.165,.53,.245),D,n=14)
    BW(m,'oak',.44,.15,.03,(0,.53,.275),PIN,r=.012,uvrot=True);return m
def loadi():   # slatted chair for the deck, broad arms
    m=M();C=(1,1,1);p='enamel'
    for s in(-1,1):BW(m,p,.024,.52,.09,(s*.30,.26,.30),C,r=.004);BW(m,p,.024,.10,.98,(s*.275,.235,-.06),C,r=.004,rx=-.20);BW(m,p,.13,.022,.76,(s*.335,.535,.02),C,r=.010);BW(m,p,.024,.62,.07,(s*.295,.30,-.36),C,r=.004)
    for i in range(6):BW(m,p,.54,.020,.080,(0,.375-.030*i+(.010 if i==0 else 0),.34-.092*i),C,r=.005,rx=-.20)
    for i in range(5):x=(i-2)*.112;h=.86-.035*abs(i-2)**1.6;o=M();BW(o,p,.102,h,.018,(0,h/2,0),C,r=.008);m.merge(o,(x*1.0,.20,-.20),rx=-.42,rz=-x*.16)
    BW(m,p,.60,.07,.022,(0,.52,-.37),C,r=.004,rx=-.42);BW(m,p,.52,.06,.022,(0,.86,-.525),C,r=.004,rx=-.42);return m
def losld():   # a toboggan leaning by the door: lie it down or stand it up
    m=M();C=(1.05,.74,.42)
    for i in range(4):T(m,'oak',[((i-1.5)*.10,.030,-.75),((i-1.5)*.10,.030,.50),((i-1.5)*.10,.06,.66),((i-1.5)*.10,.17,.76),((i-1.5)*.10,.28,.72),((i-1.5)*.10,.31,.62)],.010,6,C,k=6);BW(m,'oak',.094,.012,1.32,((i-1.5)*.10,.032,-.10),C,r=.003)
    [BW(m,'oak',.42,.022,.035,(0,.050,z),(.80,.54,.32),r=.005,uvrot=True) for z in(-.70,-.40,-.10,.20,.46)];BW(m,'oak',.42,.022,.03,(0,.31,.62),(.80,.54,.32),r=.005,uvrot=True);[T(m,'jute',[(s*.18,.075,z) for z in(-.70,-.40,-.10,.20,.46)]+[(s*.18,.31,.62)],.006,6,(1,.9,.7)) for s in(-1,1)];lcush(m,.36,.05,.95,(0,.085,-.18),puff=.012);return m
DL='Rustic lodge'
add12(DL,'Seating',[('lo_sof','Log-frame sofa','couch three seat cabin mountain living',losof,LFA),('lo_lov','Log-frame loveseat','sofa couch two seat cabin mountain living',O(losof,w=1.42,n=2),LFA),('lo_arm','Log-frame armchair','chair cabin mountain living',loarm,LFA),('lo_din','Peeled-pole chair','dining chair cabin mountain',lodin,LFA),('lo_stl','Tree-slice stool','bar counter stool cabin kitchen',lostl),('lo_rck','Bent-twig rocker','rocking chair cabin porch living',lorck,LFA),('lo_bnc','Half-log bench','seat entry mud room porch cabin',lobnc)])
add12(DL,'Tables',[('lo_tab','Plank table on log legs','dining long cabin mountain',lotab,LWD),('lo_tb2','Small plank table','kitchen dining square cabin',O(lotab,w=1.25,d=.82),LWD),('lo_cof','Live-edge coffee table','slab cabin mountain living',locof,LWD),('lo_sid','Tree-stump side table','end table cabin living',losid),('lo_nig','Log night table','nightstand bedside drawers cabin bedroom',lonig,LWD)])
add12(DL,'Storage',[('lo_drs','Log dresser','drawers chest cabin bedroom',lodrs,LWD),('lo_shl','Log bookcase','shelves cabin living study',loshl,LWD),('lo_war','Log wardrobe','armoire closet cabin bedroom',lowar,LWD)])
add12(DL,'Storage',[('lo_shf','Shelves on log brackets','wall shelf cabin kitchen living',loshf,LWD),('lo_hok','Coat rack with antler hooks','hooks entry mud room cabin hallway',lohok)],'w')
add12(DL,'Beds',[('lo_bed','Log bed','queen bedroom sleep cabin mountain',lobed,LFA),('lo_bnk','Log bunk beds with a ladder','kids bunk room bedroom sleep cabin twin',lobnk,LFA)])
add12(DL,'Lamps',[('lo_chn','Wagon-wheel chandelier','light ceiling cabin dining great room living',lochn),('lo_ant','Shed-antler chandelier','light ceiling cabin great room living',loant),('lo_lan','Fir tree lantern','light ceiling hanging iron amber cabin entry hallway',lolan),('lo_la2','Fir tree lantern, close to the ceiling','light ceiling short iron amber cabin entry hallway bedroom',O(lolan,drop=.10))],'c')
add12(DL,'Lamps',[('lo_scn','Log and lantern wall light','sconce iron amber cabin hallway',loscn)],'w')
add12(DL,'Lamps',[('lo_tlp','Birch lamp','table light cabin bedroom living',lotlp),('lo_flo','Log floor lamp','standing light cabin living',loflo)])
add12(DL,'Wall art',[('lo_ski','Old wooden skis','crossed skis poles wall cabin mountain winter',loski),('lo_sno','Pair of snowshoes','wall cabin mountain winter',losno),('lo_oar','Crossed paddles','canoe wall cabin lake',looar)],'w')
add12(DL,'Kitchen',[('lo_bas','Plank-door base cabinet','counter wood cabin kitchen',lobas,LPT),('lo_drw','Plank-top drawer cabinet','counter drawers cabin kitchen',O(lobas,w=.50,k='draw'),LPT),('lo_snk','Copper farm sink','basin counter cabin kitchen',O(lobas,w=.90,k='sink'),LPT)])
add12(DL,'Bathroom',[('lo_wst','Log washstand with copper bowl','vanity sink cabin bathroom',lowst,LWD)])
add12(DL,'Heating and cooling',[('lo_fir','Field stone fireplace, two stories','chimney hearth mantel fire tall great room cabin living',lofir),('lo_fi2','Field stone fireplace','chimney hearth mantel fire cabin living bedroom',O(lofir,w=1.85,H=2.66))])
add12(DL,'Garden',[('lo_adi','Slatted deck chair','lake chair wood seat porch yard outdoors cabin',loadi,LPT)])
add12(DL,'Art and sculpture',[('lo_bea','Carved wooden bear','statue sculpture log porch entry cabin yard outdoors',lobea)])
add12(DL,'Sports',[('lo_sld','Toboggan','sled snow winter wood',losld,LFA)])
KM24={i:'linen' for i in 'lo_sof lo_lov lo_arm lo_din lo_rck lo_bed lo_bnk lo_sld'.split()};KM24.update({i:'oak' for i in 'lo_tab lo_tb2 lo_cof lo_nig lo_drs lo_shl lo_war lo_shf lo_wst'.split()});KM24.update({i:'enamel' for i in 'lo_bas lo_drw lo_snk lo_adi'.split()})
LAMP.update(lo_chn=(2,2.6),lo_ant=(2,2.6),lo_lan=(2,1.2),lo_la2=(2,1.2),lo_scn=(2,.9),lo_tlp=(2,.9),lo_flo=(2,1.3),lo_fir=(0,2.0),lo_fi2=(0,1.8))
