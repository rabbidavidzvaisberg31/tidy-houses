"""Lights, food, dishes, plants and more furniture. Metres, front faces +Z, origin bottom centre (ceiling pieces hang down from y=0, wall pieces grow out from z=0)."""
import numpy as np; from make import *; import make as K; from kit import plate,bar,O,FR
rnd=np.random.RandomState
def B(m,mat,w,h,d,c,C=(1,1,1),**k):
    if k.get('r',.006)<=.009:k.setdefault('rs',1);k.setdefault('seg',9)
    return K.B(m,mat,w,h,d,c,C,**k)
def L(m,mat,pr,c=(0,0,0),C=(1,1,1),n=32,sm=0,fl=True,**k):   # turned shape; sm>0 smooths the outline
    if len(pr)>2 and pr[0][0]==0 and pr[-1][0]==0 and sum((u[0]+v[0])*(v[1]-u[1]) for u,v in zip(pr,pr[1:]))<0:pr=pr[::-1]   # a closed outline runs from the foot outward and up, so that its faces look out
    if sm:pr=curve(pr,sm)
    P,F,U=lathe(pr,n);return m.merge(M().add(mat,P,F,U,C,flat(P,F) if fl and not sm else None),c,**k)
def S(m,mat,r,c,C=(1,1,1),sy=1,n=18,sx=1,**k):
    P,F,U=lathe([(r*np.sin(a),-r*np.cos(a)) for a in np.linspace(0,pi,max(7,n*2//3))],n);P=P*[sx,sy,1];return m.merge(M().add(mat,P,F,U,C),c,**k)
def cy(m,mat,r,h,c,C=(1,1,1),r2=None,n=28,**k):return cyl(m,mat,r,h,c,r2,n,C,min(.003,h*.3,r*.3),**k)
def T(m,mat,p,r,n=8,C=(1,1,1),c=(0,0,0),k=0):return tube(m,mat,curve(p,k) if k else p,r,n,C,c)
def ring(m,mat,R,r,c,C=(1,1,1),n=40,rx=0,q=8):
    a=np.linspace(0,2*pi,n+1);o=M();tube(o,mat,np.stack([R*np.cos(a),0*a,R*np.sin(a)],1),r,q,C);return m.merge(o,c,rx=rx)
def ring4(w,d,y,r,m,mat,C=(1,1,1)):
    for p in([(-w/2,y,-d/2),(0,y,-d/2),(w/2,y,-d/2)],[(-w/2,y,d/2),(0,y,d/2),(w/2,y,d/2)],[(-w/2,y,-d/2),(-w/2,y,0),(-w/2,y,d/2)],[(w/2,y,-d/2),(w/2,y,0),(w/2,y,d/2)]):tube(m,mat,p,r,6,C)
bulb=lambda m,c,r=.04:S(m,'glow',r,c)
def quad(m,mat,w,h,c,C=(1,1,1),rx=0,ry=0,uv=None):
    u,v,F=grid(1,1);return m.merge(M().add(mat,np.stack([(u-.5)*w,(.5-v)*h,0*u],1),F[:,::-1],np.stack([u*w,v*h],1) if uv is None else np.stack([u,v],1),C),c,ry=ry,rx=rx)
# ---------- leaves
SH=dict(oval=lambda t:np.sin(pi*t**.8)**.85,lance=lambda t:np.sin(pi*t**.62)**1.1,blade=lambda t:np.minimum(1,(t*4+.45))*(1-t**5)**.8*(1-.25*t),heart=lambda t:np.where(t<.28,np.sqrt(np.clip(t/.28,0,1))*1.,np.clip((1-t)/.72,0,1)**.72),fiddle=lambda t:np.sin(pi*np.clip(t,0,1)**1.45)**.6*(.55+.45*t)+.12*(1-t)*np.sin(pi*t),grass=lambda t:(1-t**2.5)*np.minimum(1,t*9+.3),split=lambda t:np.where(t<.2,np.sqrt(np.clip(t/.2,0,1)),np.clip((1-t)/.8,0,1)**.6)*(1-.55*(np.sin(t*pi*9)>.55)*(t>.15)*(t<.9)))
def leaf(m,b,yaw,el,ln,w,C,droop=.8,sh='oval',nt=7,fold=.25,roll=0,mat='leafm',tip=None,ns=4):
    v,u,F=grid(nt,ns);t=v;s=u*2-1;e=el-droop*t;E=np.linspace(el,el-droop,33);cx=np.concatenate([[0],np.cumsum(np.cos(E[:-1]))])*ln/32;cyy=np.concatenate([[0],np.cumsum(np.sin(E[:-1]))])*ln/32;r=np.interp(t,np.linspace(0,1,33),cx);y=np.interp(t,np.linspace(0,1,33),cyy);W=SH[sh](t)*w/2;side=s*W;up=np.abs(s)*W*fold
    r=r-np.sin(e)*up;y=y+np.cos(e)*up+side*np.sin(roll);side=side*np.cos(roll);c,q=np.cos(yaw),np.sin(yaw);P=np.stack([r*c-side*q,y,r*q+side*c],1)+np.array(b)
    N=smooth(P,F);A=np.array(C,float);sd=(.82+.25*t+.1*np.abs(s))[:,None];X=A*sd
    if tip is not None:X=np.where((np.abs(s)>.72)[:,None],np.array(tip),X)
    return m.add(mat,np.concatenate([P+N*.0004,P-N*.0004]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([t,u],1)]*2)*.1,np.concatenate([X,X*1.1]),np.concatenate([N,-N]))
G=[(.07,.19,.05),(.10,.25,.06),(.05,.15,.05),(.14,.29,.08)]
def pot(m,r=.09,h=.15,mat='ceramic',C=(1,1,1),c=(0,0,0),t=.8,foot=0):
    if foot:
        for i in range(3):a=i*2.094;T(m,'oak',[(r*.75*np.cos(a),0,r*.75*np.sin(a)),(r*.72*np.cos(a),foot/2,r*.72*np.sin(a)),(r*.68*np.cos(a),foot+.01,r*.68*np.sin(a))],.011)
    c=(c[0],c[1]+foot,c[2]);L(m,mat,[(0,0),(r*t,0),(r*t+.004,.004),(r,h-.004),(r-.002,h),(r-.009,h),(r-.011,h*.86)],c,C,36);cy(m,'soil',r-.011,.004,(c[0],c[1]+h*.86,c[2]));return m
def snake(n=11,r=.1):
    m=M();pot(m,r,.17);g=rnd(3)
    for i in range(n):a=i*2.4;q=.055*np.sqrt(i/n);leaf(m,(q*np.cos(a),.14,q*np.sin(a)),a,1.35-.12*g.rand()-.02*i/n,.34+.32*g.rand()*(1-.3*i/n),.055,G[i%2],.12+.15*g.rand(),'blade',9,.35,mat='leafm',tip=(.55,.52,.16))
    return m
def treeish(h=1.35,n=34,ln=.26,w=.17,sh='fiddle',C=G,pr=.17,ph=.28,mat='ceramic',seed=1,trunks=1,rng=(.42,1)):
    m=M();pot(m,pr,ph,mat);g=rnd(seed)
    for k in range(trunks):
        x=.05*np.cos(k*2.1)*(trunks>1);z=.05*np.sin(k*2.1)*(trunks>1);H=h*(1-.14*k);bx,bz=x+.1*(g.rand()-.5),z+.1*(g.rand()-.5);p=curve([(x,ph*.8,z),((x+bx)/2+.02,ph+H*.3,z),(bx,ph+H*.65,bz),(bx+.02,ph+H,bz)],8);tube(m,'matte',p,.011,8,(.16,.10,.06));nn=n//trunks
        for i in range(nn):
            t=rng[0]+(rng[1]-rng[0])*(i+.5)/nn;q=p[int(t*(len(p)-1))];a=i*2.4+k;leaf(m,q,a,.75-.2*g.rand()+.45*t,ln*(1.12-.35*t)*(.85+.3*g.rand()),w*(1.1-.3*t),C[g.randint(len(C))],.9+.5*g.rand(),sh,8,.22,roll=.3*(g.rand()-.5))
    return m
def olive():   # gnarled trunk, then a loose round crown of twigs
    m=M();pot(m,.17,.28,'jute');g=rnd(4);p=curve([(0,.22,0),(.04,.5,.02),(-.03,.8,0),(.02,1.0,.03)],8);tube(m,'matte',p,.022,9,(.22,.17,.12));c=np.array([.02,1.32,.02])
    for i in range(44):
        a=i*2.4;y=1-2*(i+.5)/44;r=np.sqrt(1-y*y);d=np.array([r*np.cos(a)*.36,max(y,-.75)*.36,r*np.sin(a)*.36])*(.8+.4*g.rand());b=p[-1-(i%4)];e=c+d;w=curve([tuple(b),tuple((b+e)/2+[0,.05,0]),tuple(e)],6);tube(m,'matte',w,.0035,5,(.24,.2,.14))
        for j in range(20):t=.25+.75*(j+.5)/20;leaf(m,w[int(t*(len(w)-1))],a+j*2.4,.6-.9*g.rand(),.085*(.8+.4*g.rand()),.032,[(.24,.30,.19),(.32,.37,.25),(.18,.24,.14)][g.randint(3)],.4,'oval',3,ns=2)
    return m
def monstera():
    m=M();pot(m,.15,.24);g=rnd(5)
    for i in range(13):
        a=i*2.4;H=.32+.42*g.rand();R=.12+.24*g.rand();p=curve([(0,.2,0),(R*.3*np.cos(a),.2+H*.6,R*.3*np.sin(a)),(R*np.cos(a),.22+H,R*np.sin(a))],7);tube(m,'leafm',p,.006,6,(.12,.24,.07));leaf(m,p[-1],a,.25,.3+.09*g.rand(),.3,G[i%3],1.1,'split',30,.12,ns=6)
    return m
def vine(m,b,a,ln,n,C,w=.055,sh='heart',out=.12,g=None,lf=None):
    c,s=np.cos(a),np.sin(a);wv=g.rand()*6;p=curve([b,(b[0]+c*out*.6,b[1]+.05,b[2]+s*out*.6),(b[0]+c*out,b[1]-.03,b[2]+s*out),(b[0]+c*(out+.02*np.sin(wv)),b[1]-ln*.5,b[2]+s*(out+.02*np.cos(wv))),(b[0]+c*(out+.03*np.cos(wv)),b[1]-ln,b[2]+s*(out-.01))],10);tube(m,'leafm',p,.0022,5,(.13,.23,.07))
    for i in range(n):
        q=p[int((i+.6)/n*(len(p)-1))];y=a+(1.25 if i%2 else -1.25)+.7*(g.rand()-.5);k=1-.35*i/n;leaf(m,q,y,.15-.3*g.rand(),w*1.25*k,w*k,C[g.randint(len(C))],1.0,sh,6,.2,ns=3)
def hangpot(m,y,r=.11,h=.12,style='macrame',mat='ceramic',C=(1,1,1)):
    pot(m,r,h,mat,C,(0,y,0),.72)
    if style=='macrame':
        for i in range(4):
            a=i*pi/2+.4;c,s=np.cos(a),np.sin(a);T(m,'cotton',[(0,-.05,0),(r*.6*c,y+h+.18,r*.6*s),(r*1.05*c,y+h,r*1.05*s),(r*.85*c,y+.01,r*.85*s),(0,y-.03,0)],.0045,6,(.9,.84,.72),k=6)
            T(m,'cotton',[(r*1.05*c,y+h,r*1.05*s),(r*1.09*np.cos(a+pi/4),y+h*.7,r*1.09*np.sin(a+pi/4)),(r*1.05*np.cos(a+pi/2),y+h,r*1.05*np.sin(a+pi/2))],.004,6,(.9,.84,.72),k=5)
        S(m,'oak',.018,(0,-.06,0));L(m,'cotton',[(0,-.21),(.03,-.2),(.018,-.04),(.012,0),(0,0)],(0,y-.02,0),(.9,.84,.72),16)
    else:
        for i in range(3):a=i*2.094;c,s=np.cos(a),np.sin(a);tube(m,'brass' if style=='brass' else 'black',[(0,-.05,0),(r*.48*c,(y+h-.05)/2,r*.48*s),(r*.97*c,y+h-.005,r*.97*s)],.0025,6)
    T(m,'brass',[(0,-.05,0),(.012,-.03,0),(0,-.012,0),(0,0,0)],.003);cy(m,'white',.03,.01,(0,-.01,0))
def pothosh():
    m=M();hangpot(m,-.75);g=rnd(2)
    for i in range(13):vine(m,(.04*np.cos(i*2.4),-.645,.04*np.sin(i*2.4)),i*2.4,.16+.5*g.rand(),9,[(.10,.27,.06),(.17,.34,.09),(.33,.42,.14)],g=g)
    for i in range(9):leaf(m,(0,-.65,0),i*2.4,.95-.05*i,.13,.075,G[i%4],1.4,'heart')
    return m
def pearls():
    m=M();hangpot(m,-.6,.085,.09,'brass','stone');g=rnd(4)
    for i in range(24):
        a=i*2.4;R=.082+.01*g.rand();l=.18+.38*g.rand();c,s=np.cos(a),np.sin(a)
        for j in range(int(l/.017)):S(m,'leafm',.0075,(R*c+.004*g.randn(),-.51-j*.017+.01*(j==0),R*s+.004*g.randn()),(.16,.33,.12),n=6)
    return m
def spiderh():
    m=M();hangpot(m,-.62,.1,.11,'black','white');g=rnd(6)
    for i in range(44):leaf(m,(.02*np.cos(i),-.52,.02*np.sin(i)),i*2.4,1.2-.7*g.rand(),.28+.16*g.rand(),.016,(.42,.52,.24),1.9+.5*g.rand(),'grass',8,.4,tip=(.12,.29,.07))
    return m
def wallplant():
    m=M();L(m,'ceramic',[(0,-.12),(.05,-.115),(.085,-.03),(.09,.03),(.083,.03),(.07,-.02)],(0,0,.09),n=36,sm=4);cy(m,'soil',.078,.004,(0,.012,.09));B(m,'ceramic',.05,.09,.012,(0,-.01,.006));g=rnd(8)
    for i in range(9):vine(m,(.04*np.cos(i*.4+.05),.015,.1+.02*np.sin(i)),.12+i*.36,.15+.45*g.rand(),8,[(.10,.27,.06),(.15,.32,.09)],g=g,w=.05,out=.1)
    for i in range(6):leaf(m,(0,.015,.1),.3+i*.5,1.0,.11,.065,G[i%4],1.3,'heart')
    return m
def palm(n=13,h=1.3):
    m=M();pot(m,.17,.26,'rattan');g=rnd(9)
    for i in range(n):
        a=i*2.4;H=h*(.6+.4*g.rand());R=.25+.3*g.rand();p=curve([(.03*np.cos(a),.22,.03*np.sin(a)),(R*.25*np.cos(a),.25+H*.55,R*.25*np.sin(a)),(R*.7*np.cos(a),.25+H*.95,R*.7*np.sin(a)),(R*1.35*np.cos(a),.25+H*.85,R*1.35*np.sin(a))],9);tube(m,'leafm',p,.005,6,(.24,.33,.10))
        for j in range(12,len(p)):
            for s in(-1,1):leaf(m,p[j],a+s*(1.15-.3*(j-12)/16),.35,.2*(1-.45*abs(j-19)/9),.024,G[1+(i%2)*2],1.1,'lance',4,.3,ns=2)
    return m
def cactus():
    m=M();pot(m,.075,.11,'jute');
    def col(b,h,r,rx=0,rz=0):
        a=np.linspace(0,2*pi,45);v=np.linspace(0,1,12);A,V=np.meshgrid(a,v);R=r*(1+.13*np.cos(A*11))*np.sqrt(np.clip(1-np.clip((V-.72)/.28,0,1)**2,0,1));_,_,F=grid(44,11);P=np.stack([R*np.cos(A),V*h,R*np.sin(A)],-1).reshape(-1,3);m.merge(M().add('leafm',P,F[:,::-1],P[:,:2],(.12,.24,.10)),b,rx=rx,rz=rz)
        for i in range(11):
            for j in range(int(h/.028)):q=r*1.13;x=i*2*pi/11;S(m,'matte',.0022,(b[0]+q*np.cos(x),b[1]+.012+j*.027*.85,b[2]+q*np.sin(x)),(.8,.75,.55),n=5)
    col((0,.09,0),.3,.038);T(m,'leafm',[(.03,.2,0),(.075,.2,0),(.085,.24,0),(.085,.3,0)],.02,12,(.12,.24,.10),k=6);S(m,'leafm',.02,(.085,.3,0),(.12,.24,.10));return m
def aloe():
    m=M();pot(m,.08,.11,'plas',(.55,.26,.15))
    for i in range(20):k=i/20;leaf(m,(0,.095,0),i*2.4,.35+.95*k,.21-.05*k,.034,(.20,.34,.22),-.35,'grass',8,-.55)
    return m
def orchid():
    m=M();pot(m,.06,.11)
    for i in range(5):leaf(m,(0,.095,0),i*1.3,.5,.18,.06,(.07,.2,.06),1.3,'oval')
    for q in(0,1):
        s=1 if q else -1;p=curve([(0,.09,0),(.01*s,.3,.01),(.05*s,.48,.02),(.14*s,.53,.03),(.22*s,.47,.04)],8);tube(m,'leafm',p,.0028,6,(.16,.26,.10))
        for j in range(6):
            b=p[-1-j*3]+[0,-.014,.012];C=(.93,.88,.92) if q else (.93,.90,.93)
            for k in range(5):a=k*2*pi/5+pi/2;o=M();leaf(o,(0,0,0),0,.15,.036,.034 if k in(1,4) else .024,C,.3,'oval',5,.05,mat='petal');m.merge(o,b,rz=a,rx=0,ry=0)
            S(m,'petal',.007,(b[0],b[1],b[2]+.008),(.75,.12,.42),n=10)
    return m
def vase(m,r=.05,h=.2,mat='clear'):
    L(m,mat,[(0,0),(r*.8,.0),(r,.03),(r*.95,h*.55),(r*.6,h*.85),(r*.75,h)],sm=4)
    if mat=='clear':L(m,'water',[(0,.004),(r*.75,.006),(r*.93,.03),(r*.9,h*.5),(0,h*.5)],sm=3)
def tulips(C=(.86,.32,.28),n=11,seed=1):
    m=M();vase(m);g=rnd(seed)
    for i in range(n):
        a=i*2.4;R=.03+.1*np.sqrt(i/n);H=.33+.07*g.rand()-.35*R;e=np.array([R*np.cos(a),H,R*np.sin(a)]);p=curve([(0-.02*np.cos(a),.012,-.02*np.sin(a)),(.01*np.cos(a),.17,.01*np.sin(a)),e],7);tube(m,'leafm',p,.0032,6,(.18,.34,.10));c=np.array(C)*(.88+.24*g.rand())
        for k in range(6):leaf(m,e,k*pi/3+a,1.35 if k%2 else 1.2,.052,.036,c,-.45,'oval',5,.35,mat='petal')
        if i%2:leaf(m,p[7],a+1,1.2,.2,.032,(.17,.32,.13),1.1,'lance')
    return m
def rose(m,e,r,c,g):
    for ly,(n,el,k) in enumerate(((3,1.5,.55),(4,1.3,.75),(5,1.0,.95),(6,.6,1.05))):
        for i in range(n):leaf(m,e,i*2*pi/n+ly*.7,el,r*k,r*.95*k,np.array(c)*(.78+.08*ly),-.9 if ly<3 else -.4,'fiddle',5,.3,mat='petal',ns=3)
def roses(C=(.90,.72,.68),n=12,mat='ceramic'):
    m=M();vase(m,.06,.19,mat);g=rnd(7)
    for i in range(n):
        a=i*2.4;R=.115*np.sqrt((i+.3)/n);e=np.array([R*np.cos(a),.30-.6*R*R/.1+.02*g.rand(),R*np.sin(a)]);tube(m,'leafm',[(0,.1,0),e*[.5,.7,.5],e],.0028,6,(.14,.27,.09));rose(m,e,.042,np.array(C)*(.9+.2*g.rand()),g)
        for k in range(2):leaf(m,e-[0,.035,0],a+k*2.4,.3,.09,.045,G[i%3],.8)
    return m
def sunfl():
    m=M();vase(m,.06,.22,'enamel');g=rnd(3)
    for i in range(5):
        a=i*2*pi/5+.3;R=.09;e=np.array([R*np.cos(a),.42+.05*(i%2),R*np.sin(a)]);tube(m,'leafm',curve([(0,.05,0),(.02*np.cos(a),.25,.02*np.sin(a)),e],6),.005,6,(.2,.33,.1));o=M();cy(o,'matte',.026,.012,(0,0,0),(.13,.07,.03))
        for k in range(18):leaf(o,(.02*np.cos(k*.349),.004,.02*np.sin(k*.349)),k*.349,.25+.25*(k%2),.055,.018,(.95,.60,.05),.3,'lance',4,.1,mat='petal')
        m.merge(o,e,ry=-a+pi/2,rx=.75)
        for k in range(2):leaf(m,e-[0,.09+.05*k,0],a+k*3+1,.3,.13,.08,G[1],.9,'heart')
    return m
def herbs():
    m=M();B(m,'oak',.44,.012,.13,(0,.006,0));g=rnd(1)
    for j,(x,sh,l,w,C) in enumerate(((-.145,'oval',.036,.026,(.13,.33,.07)),(0,'lance',.05,.007,(.25,.36,.22)),(.145,'heart',.022,.02,(.17,.36,.09)))):
        pot(m,.055,.085,'ceramic',(1,1,1),(x,.012,0))
        for i in range(26):
            a=i*2.4;R=.045*np.sqrt(i/26);h=.05+.08*g.rand();e=np.array([x+R*1.3*np.cos(a),.085+h,R*1.3*np.sin(a)]);tube(m,'leafm',[(x+R*.6*np.cos(a),.08,R*.6*np.sin(a)),(e+[x+R*.6*np.cos(a),.08,R*.6*np.sin(a)])/2,e],.0013,4,(.2,.33,.1))
            for k in range(4):leaf(m,e-[0,.012*k,0],a+k*1.7,.5,l,w,np.array(C)*(.85+.3*g.rand()),.8,sh,4,.2,ns=2)
    return m
def lavender():
    m=M();pot(m,.075,.12,'alu');g=rnd(2)
    for i in range(46):
        a=i*2.4;R=.07*np.sqrt(i/46);h=.17+.09*g.rand();b=np.array([R*.6*np.cos(a),.1,R*.6*np.sin(a)]);e=np.array([R*1.9*np.cos(a),.1+h,R*1.9*np.sin(a)]);tube(m,'leafm',[b,(b+e)/2,e],.0014,4,(.32,.42,.28));leaf(m,b,a,1.2,.12,.007,(.35,.45,.33),.5,'grass',4,ns=2)
        for j in range(5):S(m,'petal',.0048,e+(e-b)*.045*(j-1),np.array((.36,.24,.62))*(.85+.3*g.rand()),n=6)
    return m
def terrarium():
    m=M();L(m,'clear',[(0,0),(.09,.0),(.125,.05),(.13,.12),(.09,.2),(.06,.22)],sm=5);L(m,'grain',[(0,.004),(.085,.006),(.118,.045),(0,.05)],C=(.7,.62,.5));L(m,'soil',[(0,.045),(.117,.045),(.124,.075),(0,.085)]);g=rnd(1)
    for j,(x,z) in enumerate(((-.05,.01),(.045,.03),(.01,-.05))):
        for i in range(16):leaf(m,(x,.075,z),i*2.4,.3+i*.06,.05-.0015*i,.016,[(.25,.4,.24),(.16,.33,.14),(.45,.35,.36)][j],-.4,'oval',4,.3,ns=2)
    cy(m,'oak',.058,.025,(0,.218,0));return m
def bonsai():
    m=M();B(m,'enamel',.3,.06,.2,(0,.045,0),(.25,.34,.42),r=.01);B(m,'soil',.28,.004,.18,(0,.075,0));T(m,'matte',[(-.03,.07,0),(-.06,.14,.01),(.03,.2,0),(.02,.28,-.01),(.07,.34,0)],.016,10,(.2,.13,.08),k=8);T(m,'matte',[(.01,.19,0),(-.06,.23,.02),(-.12,.25,.02)],.009,8,(.2,.13,.08),k=6);g=rnd(4)
    for c,r,n in(((.07,.36,0),.1,200),((-.13,.27,.02),.075,130),((.03,.3,.06),.05,70)):
        for i in range(n):v=g.randn(3);v/=np.linalg.norm(v);v[1]=abs(v[1])*.6;leaf(m,np.array(c)+v*r*[1,.8,.8],g.rand()*6.28,.5,.022,.012,G[g.randint(4)],.6,'oval',2,.1,ns=2)
    return m
def flower(kind):   # daisies in a painted pot
    m=M();pot(m,.075,.12,'enamel');g=rnd(5);C=dict(daisy=(.95,.94,.9),pinkd=(.88,.4,.55))[kind]
    for i in range(34):leaf(m,(.03*np.cos(i),.1,.03*np.sin(i)),i*2.4,1.0-.6*g.rand(),.1,.022,G[i%4],.7,'lance',4,ns=2)
    for i in range(15):
        a=i*2.4;R=.1*np.sqrt(i/15);e=np.array([R*np.cos(a),.24+.06*g.rand()-R*.4,R*np.sin(a)]);tube(m,'leafm',[(0,.1,0),e*[.5,.8,.5],e],.0016,4,(.17,.33,.1));o=M();S(o,'petal',.008,(0,.002,0),(.93,.62,.08),.5,10)
        for k in range(12):leaf(o,(0,0,0),k*pi/6,.2,.026,.009,C,.2,'oval',3,.1,mat='petal',ns=2)
        m.merge(o,e,ry=pi/2-a,rx=.5*R/.1)
    return m
# ---------- lights
def rose_c(m,r=.055,mat='brass'):cy(m,mat,r,.022,(0,-.022,0))
def drumsh(m,r,h,y,mat='shade',c=(0,0),r2=None):
    r2=r2 or r;P,F,U=lathe([(r,0),(r2,h)],48);p2,f2,u2=lathe([(r-.004,0),(r2-.004,h)],48);m.merge(M().add(mat,P,F,U).add(mat,p2,f2[:,::-1],u2),(c[0],y,c[1]))
    for q,yy in((r,0),(r2,h)):ring(m,mat,q,.0032,(c[0],y+yy,c[1]))
def fanx(n=3,mat='blade',R=.62,light=True,hub='white',w=.13,rod=.22):
    m=M();cy(m,hub,.065,.05,(0,-.05,0),n=36);cy(m,hub,.012,rod,(0,-.03-rod,0));y=-.03-rod;L(m,hub,[(0,-.10),(.07,-.1),(.105,-.08),(.11,-.04),(.07,0),(0,0)],(0,y,0),sm=4,n=40)
    for i in range(n):
        u,v,F=grid(18,4);r=.09+u*(R-.09);ww=w*(.62+.55*np.sin(np.clip(u*1.05,0,1)*pi*.62))*np.sqrt(np.clip(1-np.clip((u-.93)/.075,0,1)**2,.02,1));s=(v-.5)*ww;P=np.stack([r,y-.055+s*.22,s],1);N=smooth(P,F[:,::-1]);o=M().add(mat,np.concatenate([P+[0,.004,0],P-[0,.004,0]]),np.concatenate([F[:,::-1],F+len(P)]),np.concatenate([np.stack([r,s],1)]*2),(1,1,1),np.concatenate([N,-N]));m.merge(o,ry=i*2*pi/n)
    if light:L(m,'glow',[(0,-.155),(.05,-.15),(.085,-.125),(.09,-.1)],(0,y,0),sm=4,n=32)
    return m
def flush(r=.19):m=M();cy(m,'brass',r*.72,.03,(0,-.03,0),n=44);L(m,'glow',[(0,-.115),(r*.5,-.108),(r*.9,-.075),(r,-.04),(r*.85,-.022)],sm=5,n=44,C=(.9,.9,.9));return m
def drump():m=M();rose_c(m);cy(m,'brass',.004,.35,(0,-.36,0));drumsh(m,.26,.22,-.58,'shade');[bulb(m,(.07*np.cos(i*2.1),-.46,.07*np.sin(i*2.1)),.03) for i in range(3)];cy(m,'brass',.09,.008,(0,-.42,0));return m
def linear():
    m=M();B(m,'black',.5,.025,.06,(0,-.0125,0));[cy(m,'black',.0022,.55,(x,-.57,0)) for x in(-.2,.2)];B(m,'black',1.25,.03,.04,(0,-.585,0))
    for i in range(5):x=-.5+i*.25;cy(m,'brass',.018,.05,(x,-.65,0));S(m,'glow',.045,(x,-.69,0));
    return m
def cluster():
    m=M();cy(m,'brass',.15,.025,(0,-.025,0),n=44)
    for i,(h,r) in enumerate(((.5,.07),(.75,.09),(1.0,.075),(.62,.06),(.88,.065))):
        a=i*2*pi/5;x,z=.1*np.cos(a),.1*np.sin(a);cy(m,'black',.0018,h,(x,-h,z));cy(m,'brass',.014,.04,(x,-h-.035,z));S(m,'clear',r,(x,-h-.03-r,z),n=26);bulb(m,(x,-h-.02-r,z),.02)
    return m
def sputnik():
    m=M();rose_c(m);cy(m,'brass',.008,.4,(0,-.4,0));S(m,'brass',.05,(0,-.45,0))
    for i in range(14):
        y=1-2*(i+.5)/14;a=i*2.4;d=np.array([np.sqrt(1-y*y)*np.cos(a),y,np.sqrt(1-y*y)*np.sin(a)]);
        if d[1]>.9:continue
        c=np.array([0,-.45,0]);tube(m,'brass',[c+d*.04,c+d*.15,c+d*.27],.005,8);S(m,'glow',.026,c+d*.29)
    return m
def track():
    m=M();B(m,'black',1.3,.028,.04,(0,-.014,0))
    for i in range(4):x=-.48+i*.32;cy(m,'black',.006,.07,(x,-.09,0));o=M();cy(o,'black',.036,.12,(0,-.1,0),n=26);cy(o,'glow',.029,.004,(0,-.102,0));m.merge(o,(x,-.09,0),rx=[.5,-.4,.45,-.5][i])
    return m
def paperl():
    m=M();cy(m,'white',.045,.02,(0,-.02,0));cy(m,'black',.0022,.4,(0,-.42,0));y=np.linspace(-1,1,41);r=.24*np.sqrt(np.clip(1-y**2*.93,0,1))*(1+.022*np.cos(np.arange(41)*pi));L(m,'shade',np.stack([r,y*.21],1),(0,-.63,0),n=44,fl=False,C=(1.05,1.05,1.03));bulb(m,(0,-.63,0),.05);return m
def cage():m=M();rose_c(m,mat='black');cy(m,'black',.003,.55,(0,-.57,0));cy(m,'black',.022,.05,(0,-.61,0));bulb(m,(0,-.67,0),.035);[T(m,'black',[(.022*np.cos(a),-.61,.022*np.sin(a)),(.12*np.cos(a),-.7,.12*np.sin(a)),(.09*np.cos(a),-.8,.09*np.sin(a))],.0028,6) for a in np.arange(8)*pi/4];ring(m,'black',.12,.0028,(0,-.7,0));ring(m,'black',.09,.0028,(0,-.8,0));return m
def farmch():   # wheel light
    m=M();rose_c(m,mat='black');[T(m,'black',[(0,-.03,0),(.17*np.cos(a),-.28,.17*np.sin(a)),(.36*np.cos(a),-.55,.36*np.sin(a))],.004,6) for a in np.arange(4)*pi/2];o=M();L(o,'walnut',[(.33,-.02),(.39,-.02),(.39,.02),(.33,.02),(.33,-.02)],n=56);m.merge(o,(0,-.57,0))
    for i in range(8):a=i*pi/4+.39;x,z=.36*np.cos(a),.36*np.sin(a);cy(m,'black',.022,.012,(x,-.55,z));cy(m,'ceramic',.011,.07,(x,-.54,z));S(m,'glow',.014,(x,-.45,z),sy=1.7)
    return m
def sconce(k=0):
    m=M();cy(m,'brass' if k<2 else 'black',.05,.014,(0,0,0),rx=pi/2,n=32)
    if k==0:T(m,'brass',[(0,0,.01),(0,-.02,.07),(0,.03,.1)],.006,k=6);P=M();drumsh(P,.075,.12,0,'shade',r2=.055);m.merge(P,(0,.04,.1));bulb(m,(0,.09,.1),.022)
    elif k==1:T(m,'brass',[(0,0,.01),(0,0,.05),(0,0,.08)],.006);S(m,'glow',.065,(0,0,.14),C=(.92,.92,.92),n=26)
    else:cy(m,'black',.045,.22,(0,-.11,.07));cy(m,'glow',.036,.003,(0,.109,.07));cy(m,'glow',.036,.003,(0,-.112,.07));B(m,'black',.03,.05,.05,(0,0,.03))
    return m
def picl():m=M();B(m,'brass',.09,.05,.012,(0,0,.006));T(m,'brass',[(0,0,.01),(0,.06,.09),(0,.05,.16)],.006,k=6);cy(m,'brass',.02,.36,(-.18,.05,.17),rz=-pi/2);cy(m,'glow',.013,.34,(-.17,.038,.17),rz=-pi/2);return m
def strings():
    m=M();x=np.linspace(-1.1,1.1,45);y=-.13*np.abs(np.sin((x+1.1)/2.2*pi*3));p=np.stack([x,y,0*x+.02],1);tube(m,'black',p,.0025,5)
    for i in range(1,44,3):cy(m,'black',.007,.018,p[i]-[0,.02,0],n=10);S(m,'glow',.016,p[i]-[0,.036,0],sy=1.2,n=12)
    for i in(0,15,30,44):cy(m,'white',.006,.02,(p[i][0],p[i][1],0),rx=pi/2,n=10)
    return m
def neon(k):
    m=M();t=np.linspace(0,2*pi,60)
    if k=='heart':p=np.stack([.012*16*np.sin(t)**3,.012*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)),0*t+.03],1);C=(1,.18,.38)
    elif k=='moon':a=np.linspace(.75,2*pi-.75,40);b=np.linspace(2*pi-1.25,1.25,30);p=np.concatenate([np.stack([.2*np.cos(a),.2*np.sin(a)],1),np.stack([.055+.155*np.cos(b),.146*np.sin(b)],1)]);p=np.concatenate([p,p[:1]]);p=np.column_stack([p,0*p[:,0]+.03]);C=(1,.72,.2)
    elif k=='wave':x=np.linspace(-.3,.3,60);p=None;C=(.2,.62,1)
    if k=='wave':[tube(m,'neon',np.stack([x*(1-.12*j),.045*np.sin(x*21+j*.6)+.07-j*.075,0*x+.03],1),.0085,8,C) for j in range(3)]
    else:tube(m,'neon',p,.0085,8,C)
    B(m,'clear',.46 if k!='wave' else .68,.44 if k!='wave' else .34,.005,(0,0,.014));return m
def mushroom():m=M();L(m,'ceramic',[(0,0),(.07,0),(.075,.01),(.05,.07),(.045,.17),(0,.18)],sm=4);L(m,'shade',[(.04,.165),(.13,.17),(.15,.19),(.13,.25),(.07,.285),(0,.292)],sm=5,C=(1.05,.9,.75));bulb(m,(0,.2,0),.03);return m
def tripod():
    m=M();[tube(m,'oak',[(.27*np.cos(a),0,.27*np.sin(a)),(.15*np.cos(a),.6,.15*np.sin(a)),(.02*np.cos(a),1.2,.02*np.sin(a))],.014,10) for a in(pi/2,pi/2+2.094,pi/2+4.19)];cy(m,'brass',.035,.04,(0,1.17,0));cy(m,'brass',.007,.12,(0,1.2,0));shade(m,.23,.2,.27,1.28);bulb(m,(0,1.42,0),.035);return m
def torch():m=M();cy(m,'brass',.14,.018,(0,0,0),n=44);cy(m,'brass',.01,1.62,(0,.01,0));L(m,'glow',[(.02,0),(.1,.03),(.17,.09),(.166,.09),(.09,.036)],(0,1.62,0),sm=4,n=40,C=(.85,.85,.85));return m
def globefl():m=M();cy(m,'black',.13,.016,(0,0,0),n=44);cy(m,'black',.008,1.25,(0,.01,0));S(m,'glow',.11,(0,1.36,0),C=(.85,.85,.85),n=30);return m
def banker():m=M();cy(m,'brass',.09,.02,(0,0,0),n=40);T(m,'brass',[(0,.02,-.02),(0,.2,-.02),(0,.34,0),(0,.36,.05)],.008,k=6);o=M();a=np.linspace(-1.35,1.35,20);x=np.linspace(-.14,.14,2);A,X=np.meshgrid(a,x);P=np.stack([X,.075*np.cos(A)-.02,.085*np.sin(A)],-1).reshape(-1,3);_,_,F=grid(19,1);N=smooth(P,F);o.add('gloss',np.concatenate([P,P*.985]),np.concatenate([F[:,::-1],F+len(P)]),np.zeros((len(P)*2,2)),(.03,.22,.12));m.merge(o,(0,.33,.05));cy(m,'glow',.015,.2,(-.1,.345,.05),rz=-pi/2);return m
def tiffany():
    m=M();cy(m,'brass',.08,.02,(0,0,0),n=40);L(m,'brass',[(0,0),(.05,.0),(.02,.06),(.025,.14),(.012,.26),(0,.27)],(0,.015,0),sm=5);pr=curve([(.19,0),(.18,.05),(.13,.11),(.05,.15),(.02,.16)],6);n=48;P,F,U=lathe(pr,n);i=np.arange(len(P));c=(i%(n+1))//4;w=(i//(n+1))//4;pal=np.array([(.85,.35,.12),(.92,.7,.25),(.25,.48,.24),(.2,.4,.55),(.88,.8,.6)]);C=pal[(c*2+w*3)%5];Q=P[F.reshape(-1)];f=np.arange(len(Q)).reshape(-1,3);col=np.repeat(C[F[:,0]],3,0);N=smooth(P,F)[F.reshape(-1)];m.merge(M().add('shade',Q,f,Q[:,:2],col,N).add('shade',Q*.985,f[:,::-1],Q[:,:2],col,-N),(0,.27,0));bulb(m,(0,.34,0),.03)
    for q in(0,6,12,18):ring(m,'black',pr[min(q,len(pr)-1)][0],.0025,(0,.27+pr[min(q,len(pr)-1)][1],0),n=48,q=5)
    S(m,'brass',.012,(0,.445,0));return m
def lava():m=M();L(m,'alu',[(0,0),(.056,0),(.058,.008),(.058,.050),(.050,.058),(0,.058)]);L(m,'neon',[(0,.058),(.044,.058),(.046,.066),(.046,.350),(.044,.358),(0,.358)],C=(.55,.1,.5),sm=3);[S(m,'neon',r,(x,y,.02),(1,.35,.15),n=12) for x,y,r in((0,.10,.030),(.01,.19,.024),(-.008,.28,.018))];L(m,'alu',[(0,.356),(.050,.356),(.050,.392),(.044,.400),(0,.400)]);return m
def moonl():
    m=M();[T(m,'oak',[(.06*np.cos(a),0,.06*np.sin(a)),(.045*np.cos(a),.03,.045*np.sin(a)),(.055*np.cos(a),.05,.055*np.sin(a))],.006) for a in(0,2.1,4.2)];g=rnd(1);P,F,U=lathe([(.085*np.sin(a),-.085*np.cos(a)) for a in np.linspace(0,pi,40)],60);q=P/.085;h=0*P[:,0];s=1+0*h
    for _ in range(34):v=g.randn(3);v/=np.linalg.norm(v);r=.1+.28*g.rand()**2;d=np.linalg.norm(q-v,axis=1)/r;h-=.0035*np.exp(-d**4)*r*3;s-=.16*np.exp(-d**3)
    m.merge(M().add('shade',P*(1+h/.085)[:,None],F,U,np.stack([s,s,s*.97],1)*1.05),(0,.125,0));bulb(m,(0,.125,0),.02);return m
def lantern():m=M();cy(m,'black',.075,.012,(0,0,0),n=4,ry=pi/4);[B(m,'black',.008,.2,.008,(x*.048,.11,z*.048)) for x in(-1,1) for z in(-1,1)];[B(m,'clear',.09,.19,.002,(0,.108,z*.048)) for z in(-1,1)];[B(m,'clear',.002,.19,.09,(x*.048,.108,0)) for x in(-1,1)];cyl(m,'black',.08,.05,(0,.21,0),.02,4,(1,1,1),.001,ry=pi/4);T(m,'black',[(-.02,.255,0),(0,.3,0),(.02,.255,0)],.003,k=6);cy(m,'ceramic',.025,.07,(0,.012,0));S(m,'glow',.008,(0,.095,0),sy=2,n=10);return m
def ledstrip():m=M();B(m,'neon',1.2,.012,.012,(0,0,.008),(.75,.35,1));B(m,'white',1.22,.016,.004,(0,0,.002));return m
# ---------- food. b=box c=can
CART=lambda w,h,d,c,c2,c3=None:(lambda:cart(w,h,d,c,c2,c3))
def cart(w,h,d,c,c2,c3=None):   # printed box with a picture panel and a band
    m=M();B(m,'card',w,h,d,(0,h/2,0),c,r=.0015,seg=.2);z=d/2+.0005;B(m,'card',w*.86,h*.14,.0012,(0,h*.83,z),c2,r=.0004);cyl(m,'card',min(w,h)*.31,.0012,(0,h*.45,z-.0006),n=30,C=c3 or c2,rx=pi/2,bev=.0002)
    B(m,'card',w*.7,h*.045,.0012,(0,h*.1,z),c2,r=.0003)
    for s in(-1,1):B(m,'card',.0012,h*.5,d*.6,(s*(w/2+.0003),h*.5,0),c2,r=.0003)
    return m
def can(c,c2,r=.037,h=.105,m=None,at=(0,0,0)):
    m=m or M();L(m,'steel',[(0,.002),(r-.004,.002),(r-.002,0),(r,.003),(r-.001,.008),(r-.001,h-.008),(r,h-.003),(r-.002,h),(r-.005,h-.004),(0,h-.004)],at);cy(m,'card',r+.0004,h-.022,(at[0],at[1]+.011,at[2]),c,n=32);cy(m,'card',r+.0009,h*.3,(at[0],at[1]+h*.38,at[2]),c2,n=32);return m
def cans(cs):
    m=M();[can(c,d,m=m,at=((i-(len(cs)-1)/2)*.08 if i<3 else (i-3.5)*.08,0 if i<3 else .106,0)) for i,(c,d) in enumerate(cs)];return m
def soda(c,m=None,at=(0,0,0)):
    m=m or M();L(m,'card',[(.024,.004),(.031,.012),(.0325,.02),(.0325,.1),(.027,.114)],at,c,28);L(m,'steel',[(0,.007),(.022,.006),(.025,.0),(.027,.006),(.024,.004)],at);L(m,'steel',[(.027,.114),(.0275,.117),(.025,.118),(.024,.114),(0,.114)],at);B(m,'steel',.012,.0015,.02,(at[0],at[1]+.1165,at[2]),r=.0005);B(m,'card',.03,.05,.0015,(at[0],at[1]+.06,at[2]+.0322),(.95,.95,.93),r=.0005);return m
def sodas(c):m=M();[soda(c,m,((i%3-1)*.068,0,(i//3-.5)*.068)) for i in range(6)];return m
def btl(pr,mat,C,cap,capC,lab=None,labC=(1,1,1),sm=4,liq=None):
    m=M();L(m,mat,pr,C=C,sm=sm);top=pr[-1];cy(m,'plas',cap[0],cap[1],(0,top[1]-.004,0),capC,n=24)
    if liq:q=[(r*.94,max(.003,y)) for r,y in pr if y<top[1]*.86];L(m,'plas',[(0,.003)]+q[1:]+[(0,q[-1][1])],C=liq,sm=0)
    if lab:q=curve(pr,sm) if sm else np.array(pr);q=np.interp(np.linspace(lab[1],lab[1]+lab[2],20),q[:,1],q[:,0]);cy(m,'card',max(lab[0],q.max()+.0008),lab[2],(0,lab[1],0),labC,n=36)
    return m
def jug():   # gallon of milk
    m=M();B(m,'plas',.15,.17,.15,(0,.087,0),(.93,.93,.9),r=.024,seg=.03,rs=4);L(m,'plas',[(.073,0),(.066,.03),(.03,.075),(.021,.085),(.02,.1)],(0,.158,0),(.93,.93,.9),sm=4);cy(m,'plas',.022,.018,(0,.252,0),(.1,.32,.72));T(m,'plas',[(.045,.205,0),(.092,.2,0),(.09,.14,0),(.066,.1,0)],.011,10,(.93,.93,.9),k=6);B(m,'card',.09,.07,.0012,(0,.09,.0755),(.12,.36,.75),r=.0004);return m
def carton(c,c2,h=.2,w=.09):
    m=M();B(m,'card',w,h*.78,w,(0,h*.39,0),c,r=.002);P=np.array([[-w/2,0,w/2],[w/2,0,w/2],[w/2,0,-w/2],[-w/2,0,-w/2],[-w/2,h*.17,0],[w/2,h*.17,0]]);F=np.array([[0,1,5],[0,5,4],[2,3,4],[2,4,5],[1,2,5],[3,0,4]]);Q=P[F.reshape(-1)];n=np.repeat(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),3,0);n/=np.linalg.norm(n,axis=1,keepdims=True);m.merge(M().add('card',Q,np.arange(18).reshape(6,3),Q[:,:2],c2,n),(0,h*.78,0));B(m,'card',w,h*.07,.004,(0,h*.98,0),c2,r=.001);cy(m,'plas',.015,.012,(0,h*.86,w*.27),(.95,.95,.93),rx=.75,n=20);B(m,'card',w*.8,h*.3,.0012,(0,h*.4,w/2+.0004),c2,r=.0004);return m
def eggs():
    m=M();B(m,'matte',.3,.035,.105,(0,.0175,0),(.60,.57,.52),r=.008,seg=.05);[L(m,'matte',[(0,0),(.015,.004),(.021,.02),(.017,.042),(.006,.054),(0,.055)],(-.122+.049*(i%6),.026,(i//6-.5)*.05),[(.80,.58,.42),(.90,.84,.76)][(i*7)%3==0],14,sm=3) for i in range(12)];o=M();B(o,'matte',.3,.03,.105,(0,0,0),(.60,.57,.52),r=.008);m.merge(o,(0,.075,-.09),rx=-1.35);return m
def butter():m=M();B(m,'ceramic',.19,.012,.1,(0,.006,0),r=.005);B(m,'plas',.13,.032,.035,(0,.028,0),(.95,.82,.42),r=.003);return m
def cheese():
    m=M();a=np.linspace(-.35,.35,9);P=[[0,0,0]]+[[.12*np.sin(x),0,.12*np.cos(x)] for x in a];P=np.array(P);n=len(P);Q=np.concatenate([P,P+[0,.055,0]]);F=[[0,i+1,i] for i in range(1,n-1)]+[[n,n+i,n+i+1] for i in range(1,n-1)];sd=lambda a,b:[[a,b,b+n],[a,b+n,a+n]];F+=sum([sd(i,i+1) for i in range(1,n-1)],[])+sd(0,1)+sd(n-1,0);F=np.array(F);V=Q[F.reshape(-1)];nr=np.repeat(np.cross(V[1::3]-V[0::3],V[2::3]-V[0::3]),3,0);nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-12;f=np.arange(len(V)).reshape(-1,3);m.merge(M().add('plas',V,f,V[:,:2],(.95,.68,.20),nr),(0,.0,-.06));g=rnd(2);[S(m,'plas',.004+.007*g.rand(),(.042*(g.rand()-.5)*1.2,.0545,-.01+.05*g.rand()),(.72,.46,.10),.12,10) for _ in range(9)];return m
def yog(c=((.85,.3,.42),(.3,.42,.78),(.92,.66,.25),(.4,.62,.35))):
    m=M();[(L(m,'card',[(0,0),(.028,0),(.034,.07),(.036,.071),(.036,.074)],((i%2-.5)*.078,0,(i//2-.5)*.078),(.95,.95,.93)),cy(m,'steel',.0355,.0015,((i%2-.5)*.078,.074,(i//2-.5)*.078)),L(m,'card',[(.0302,.018),(.0338,.056)],((i%2-.5)*.078,0,(i//2-.5)*.078),k)) for i,k in enumerate(c)];return m
def bread():
    m=M();u,v,F=grid(44,26);a=v*2*pi;x=(u-.5)*.26;e=np.clip(1-np.abs(u*2-1)**9,0,1)**.5;b=.055+.008*np.abs(np.sin(u*pi*6))**.5;y=np.sin(a);P=np.stack([x,np.where(y>0,y*(b+.012),y*.045)*e+.045,np.cos(a)*.058*e*(1+.12*(y>0))],1);C=np.where((y>.1)[:,None],(.52,.26,.09),(.70,.43,.18))*(.85+.2*np.sin(u*pi*12)[:,None]**2);m.add('matte',P,F,np.stack([x,a*.05],1),C);return m
def sliced():
    m=bread();return m
def bagels(n=4):m=M();g=rnd(1);[ring(m,'matte',.031,.0195,((i%2-.5)*.1*(i<3),.019+.036*(i==3),(i//2-.5)*.1*(i<3)),(.66,.38,.14),26,q=14) for i in range(n)];[S(m,'matte',.0014,((i%2-.5)*.1*(i<3)+.031*np.cos(a),.0385+.036*(i==3),(i//2-.5)*.1*(i<3)+.031*np.sin(a)),(.95,.9,.75),n=5) for i in range(n) for a in g.rand(14)*6.28];return m
def donuts():
    m=M();cy(m,'ceramic',.12,.012,(0,0,0),n=44)
    for i,c in enumerate(((.92,.5,.62),(.22,.11,.06),(.95,.9,.82),(.92,.5,.62),(.22,.11,.06))):
        a=i*2*pi/5;x,z,y=(.066*np.cos(a),.066*np.sin(a),.03);ring(m,'matte',.022,.017,(x,y,z),(.72,.45,.2),26,q=12);ring(m,'plas',.022,.0155,(x,y+.0045,z),c,26,q=12);g=rnd(i);[B(m,'plas',.006,.002,.002,(x+.022*np.cos(t),y+.0205,z+.022*np.sin(t)),[(.95,.8,.2),(.3,.6,.9),(.95,.95,.95),(.4,.8,.5)][k%4],ry=t*3,r=.0008) for k,t in enumerate(g.rand(12)*6.28)]
    return m
def cupc():
    m=M()
    for i,c in enumerate(((.95,.72,.78),(.96,.93,.86),(.36,.2,.12),(.68,.84,.86))):
        x,z=(i%2-.5)*.085,(i//2-.5)*.085;L(m,'card',[(0,0),(.022,0),(.031,.036)],(x,0,z),[(.9,.86,.78),(.25,.4,.5)][i%2],24);p=[(np.array([(.031-.0028*k/2.2)*np.cos(k*.52),.037+k*.0019,(.031-.0028*k/2.2)*np.sin(k*.52)])) for k in range(25)];tube(m,'plas',np.array(p)*[.8,1,.8]+[x,0,z],.0095,10,c);S(m,'plas',.017,(x,.055,z),c,1.4);S(m,'gloss',.0085,(x,.09,z),(.7,.05,.08),n=12)
    return m
def bday():
    m=M();L(m,'ceramic',[(0,0),(.06,0),(.03,.02),(.025,.06),(.14,.075),(.14,.082),(0,.082)],n=48,sm=3);cy(m,'plas',.115,.09,(0,.082,0),(.96,.90,.86),n=56)
    for y,c in((.086,(.90,.52,.60)),(.172,(.90,.52,.60))):[S(m,'plas',.011,(.113*np.cos(a),y,.113*np.sin(a)),c,n=10) for a in np.arange(28)*2*pi/28]
    for i in range(7):a=i*2*pi/7;x,z=.06*np.cos(a),.06*np.sin(a);cy(m,'plas',.0032,.06,(x,.172,z),[(.4,.65,.85),(.95,.8,.35),(.6,.8,.6)][i%3],n=10);S(m,'led',.0045,(x,.241,z),sy=2,n=8)
    return m
def cookies():m=M();cy(m,'ceramic',.115,.012,(0,0,0),n=44);g=rnd(3);[(cy(m,'matte',.032,.011,(x,y,z),(.70,.44,.19),n=20),[S(m,'plas',.0042,(x+.024*np.cos(a)*r,y+.011,z+.024*np.sin(a)*r),(.16,.08,.04),.7,7) for a,r in zip(g.rand(8)*6.28,g.rand(8)**.5)]) for x,y,z in((-.05,.012,-.04),(.05,.012,-.045),(0,.012,.055),(-.06,.013,.045),(.06,.013,.03),(0,.023,0),(.02,.034,-.015))];return m
def pizza():
    m=M();B(m,'matte',.38,.004,.38,(0,.002,0),(.66,.5,.33));cy(m,'matte',.16,.012,(0,.004,0),(.80,.56,.28),n=56);ring(m,'matte',.153,.013,(0,.013,0),(.72,.45,.19),56,q=12);cy(m,'plas',.143,.004,(0,.014,0),(.90,.52,.16),n=48);g=rnd(5);[cy(m,'plas',.019,.004,(r*np.cos(a),.0165,r*np.sin(a)),(.62,.07,.03),n=18) for a,r in[(i*2.4,.115*np.sqrt((i+.5)/11)) for i in range(11)]];[leaf(m,(.11*g.rand()*np.cos(i*2.4),.02,.11*g.rand()*np.sin(i*2.4)),i,.1,.024,.015,(.12,.32,.08),.2,'oval',4) for i in range(9)];return m
def tomato(n=3,vine_=True):
    m=M();[(L(m,'gloss',[(0,.006),(.018,.0),(.032,.012),(.036,.028),(.028,.05),(.01,.054),(0,.05)],(p[0],0,p[1]),(.76,.10,.05),26,sm=4),[leaf(m,(p[0],.051,p[1]),k*1.256,.2,.022,.006,(.12,.3,.08),.5,'lance',4,ns=2) for k in range(5)]) for p in((-.037,.02),(.037,.022),(0,-.042))[:n]];return m
def pepper(C):m=M();a=np.linspace(0,2*pi,49);v=np.linspace(0,1,18);A,V=np.meshgrid(a,v);R=.038*np.interp(V,[0,.1,.35,.8,.95,1],[.3,.72,.88,1,.75,.18])*(1+.11*np.cos(A*4)*np.interp(V,[0,.2,.7,1],[1,.4,.5,1]));Y=.085*V-.012*np.exp(-((R/.012)**2))*(V>.8);_,_,F=grid(48,17);m.add('gloss',np.stack([R*np.cos(A),Y,R*np.sin(A)],-1).reshape(-1,3),F[:,::-1],np.zeros((A.size,2)),C);T(m,'leafm',[(0,.066,0),(.002,.085,0),(.01,.1,0)],.005,8,(.2,.4,.1),k=4);return m
def carrots():
    m=M();g=rnd(4)
    for i in range(6):
        x=-.05+.02*i;o=M();L(o,'plas',[(0,0),(.004,.02),(.011,.1),(.0135,.15),(.008,.16),(0,.161)],C=(.93,.38,.05),sm=3,n=16)
        for k in range(7):leaf(o,(0,.158,0),k*2.4,1.3,.1+.05*g.rand(),.02,G[1],.5,'grass',4,ns=2)
        m.merge(o,(x,.013+.02*(i%2)*0,.08+.01*g.rand()),rx=-pi/2,ry=.1*(g.rand()-.5))
    return m
def brocc():
    m=M();T(m,'leafm',[(0,0,0),(0,.05,0),(0,.08,0)],.019,12,(.42,.55,.24));g=rnd(2)
    for i in range(12):a=i*2.4;r=.05*np.sqrt(i/12);c=(r*np.cos(a),.115-r*.5,r*np.sin(a));T(m,'leafm',[(0,.05,0),(c[0]*.6,.08,c[2]*.6),c],.007,7,(.4,.54,.24));[S(m,'matte',.0062+.003*g.rand(),np.array(c)+(lambda v:v/np.linalg.norm(v)*[.021,.016,.021]*np.sign([1,v[1]*np.sign(v[1]+1e-9)+1,1]))(np.abs(g.randn(3))*np.sign(g.randn(3))*[1,1,1]+[0,.5,0]),(.09+.05*g.rand(),.22+.08*g.rand(),.06),n=6) for _ in range(26)]
    return m
def lettuce():m=M();g=rnd(1);S(m,'leafm',.055,(0,.06,0),(.45,.62,.22));[leaf(m,(.012*np.cos(i*2.4),.004+.003*g.rand(),.012*np.sin(i*2.4)),i*2.4,.35+.9*(1-i/40),.12+.02*g.rand(),.11,np.array((.26,.5,.12))*(1+.6*(1-i/40)),-1.0-.6*(1-i/40),'fiddle',9,-.35,roll=.3*g.randn(),ns=6) for i in range(40)];return m
def cucum():m=M();[L(m,'plas',[(0,0),(.012,.004),(.02,.03),(.021,.12),(.016,.19),(0,.2)],(x,.02,.1),(.07,.22,.05),16,sm=4,rx=-pi/2,ry=y) for x,y in((-.024,.04),(.024,-.06))];return m
def corn():
    m=M()
    for s in(-1,1):
        o=M();cy(o,'plas',.019,.16,(0,.02,0),(.93,.72,.18),n=20,r2=.013);[S(o,"gloss",.0066,((.0195-.006*j/18)*np.cos(k*.628+j*.31),.026+j*.0088,(.0195-.006*j/18)*np.sin(k*.628+j*.31)),(.95,.74,.2),n=6) for j in range(18) for k in range(10)];[leaf(o,(.012*np.cos(k),0,.012*np.sin(k)),k*1.57,1.45,.16,.06,(.42,.58,.2),.8 if k%2 else .25,'lance',7,-.3) for k in range(4)];m.merge(o,(s*.04,.024,.09),rx=-pi/2,ry=s*.08)
    return m
def punnet(C,r,n,seeds=False):
    m=M();w,d,h=.13,.1,.055;B(m,'clear',w,.003,d,(0,.0015,0));[B(m,'clear',w,h,.0025,(0,h/2,z*d/2)) for z in(-1,1)];[B(m,'clear',.0025,h,d,(x*w/2,h/2,0)) for x in(-1,1)];g=rnd(n)
    for i in range(n):
        lay=i*3//n;p=((g.rand()-.5)*(w-2.3*r),r+.004+lay*r*1.45,(g.rand()-.5)*(d-2.3*r))
        if seeds:o=M();L(o,'gloss',[(0,-r*1.2),(r*.5,-r*.75),(r*.95,r*.1),(r*.8,r*.6),(0,r*.75)],C=C,sm=3,n=14);[leaf(o,(0,r*.7,0),k*1.05,.2,r*.9,r*.35,(.15,.36,.08),.6,'lance',3,ns=2) for k in range(6)];m.merge(o,p,rx=g.rand()*3,ry=g.rand()*6)
        else:S(m,'plas',r,p,np.array(C)*(.8+.4*g.rand()),n=10)
    return m
def grapes(C=(.22,.06,.16)):m=M();g=rnd(3);T(m,'matte',[(0,.09,-.06),(0,.075,-.02),(0,.05,.06)],.0025,6,(.3,.24,.1),k=5);[S(m,'gloss',.0105,((1-t)*.042*np.cos(a)*q,.012+(1-t)*.045*(.5+.5*np.sin(a))*q+.004,-.045+.13*t),np.array(C)*(.8+.4*g.rand()),n=10) for t,a,q in[(i/52,i*2.4,.5+.5*g.rand()) for i in range(52)]];return m
def melon():
    m=M();P,F,U=lathe([(.115*np.sin(a),-.115*np.cos(a)) for a in np.linspace(0,pi,30)],64);a=np.arctan2(P[:,0],P[:,2]);s=np.clip(np.sin(a*9+.7*np.sin(P[:,1]*60))*1.4+.2,0,1)[:,None];C=np.array((.05,.16,.04))*s+np.array((.24,.42,.15))*(1-s);m.add('gloss',P*[1,1,1.2]+[0,.115,0],F,U,C);return m
def orange(C=(.93,.42,.04)):m=M();S(m,'plas',.038,(0,.037,0),C,.96,22);cy(m,'leafm',.004,.003,(0,.072,0),(.2,.33,.1),n=8);return m
def pine():
    m=M();P,F,U=lathe([(.052*np.sin(a)**.75,.085-.085*np.cos(a)) for a in np.linspace(.0001,pi-.0001,14)],28);m.add('matte',P,F,U,(.55,.32,.08))
    for j in range(11):
        t=(j+.5)/11*pi;r=.052*np.sin(t)**.75;[S(m,'plas',.0098,(r*np.cos(k*2*pi/13+j*.24),.085-.085*np.cos(t),r*np.sin(k*2*pi/13+j*.24)),(.66,.42,.10) if (k+j)%3 else (.52,.4,.12),.9,6) for k in range(13)]
    [leaf(m,(0,.163,0),i*2.4,.7+.8*i/26,.11+.02*(i%3),.02,(.2,.36,.17),.5,'grass',6,.4,ns=2) for i in range(26)];return m
def bag(c,c2,w=.15,h=.24,d=.09,soft=.02):   # soft bag of flour, chips, rice
    m=M();B(m,'card',w,h,d,(0,h/2,0),c,r=.02,seg=.03,puff=soft,wr=.004);B(m,'card',w*.72,h*.42,.012,(0,h*.5,d/2+soft*.62),c2,r=.005,seg=.04,puff=.002);B(m,'card',w*.98,.012,.012,(0,h+.002,0),c,r=.003);return m
def crisp(c,c2,w=.2,h=.28,d=.075):   # a puffed foil bag with crimped ends
    m=M();u,v,F=grid(30,40);x=u*2-1;e=np.clip(1-np.abs(x)**3.2,0,1)**.6;t=np.clip(np.minimum(v,1-v)/.22,0,1)**.7*(np.minimum(v,1-v)>.045)*np.clip((np.minimum(v,1-v)-.045)/.06,0,1)**.5
    z=d/2*e*(.04+.96*t)+.0018*np.sin(x*33+v*9)*e*(1-t)+.0016*np.sin(x*9+v*26)*e;X=x*w/2*(1-.07*np.sin(pi*v));Y=h*(1-v);r=np.hypot(x*1.0,(v-.52)*1.75);C=np.where((r<.55)[:,None],c2,np.where((np.abs(v-.2)<.045)[:,None],(.95,.93,.88),c))*1.;A=np.stack([X,Y,z+.0012],1);D=np.stack([X,Y,-z-.0012],1);m.add('plas',np.concatenate([A,D]),np.concatenate([F[:,::-1],F+len(A)]),np.concatenate([np.stack([u,v],1)]*2),np.concatenate([C,np.broadcast_to(np.array(c),C.shape)]));return m
def icec(c=(.93,.72,.78)):m=M();L(m,'card',[(0,0),(.045,0),(.054,.095),(.057,.096),(.058,.112),(0,.112)],C=(.95,.93,.88));L(m,'card',[(.0467,.015),(.0528,.08)],C=c);return m
def leftov(C=(.72,.32,.12)):m=M();B(m,'clear',.17,.065,.12,(0,.034,0),r=.012,seg=.05,rs=2);B(m,'grain',.155,.04,.105,(0,.026,0),C,r=.012);B(m,'plas',.18,.012,.13,(0,.071,0),(.35,.58,.62),r=.005);return m
def salad():m=M();L(m,'bamboo',[(0,0),(.05,0),(.1,.035),(.125,.085),(.119,.085),(.09,.036),(0,.012)],sm=4,n=44);g=rnd(5);[leaf(m,(.09*np.sqrt(g.rand())*np.cos(i*2.4),.045+.03*g.rand(),.09*np.sqrt(g.rand())*np.sin(i*2.4)),g.rand()*6,.8*g.rand(),.065,.05,G[1] if i%3 else (.3,.52,.13),1.2*g.rand()-.4,'fiddle',5,.3,ns=4) for i in range(46)];[S(m,'gloss',.012,(.06*np.cos(i*2.4),.08,.06*np.sin(i*2.4)),(.78,.12,.06),n=12) for i in range(6)];return m
def candyj():m=M();L(m,'clear',[(0,0),(.055,0),(.075,.03),(.075,.09),(.05,.125),(.052,.13)],sm=4,n=36);g=rnd(2);[S(m,'gloss',.0105,(q*np.cos(a),.013+.0135*(i//13),q*np.sin(a)),[(.85,.1,.12),(.95,.7,.1),(.15,.5,.8),(.2,.62,.25),(.93,.45,.1),(.6,.25,.65)][g.randint(6)],n=8) for i,(q,a) in enumerate([(.058*np.sqrt(g.rand()),g.rand()*6.28) for _ in range(84)])];L(m,'steel',[(0,.13),(.054,.13),(.056,.14),(.02,.15),(0,.17)],sm=3);return m
def lunchb():m=M();B(m,'plas',.2,.13,.09,(0,.065,0),(1,1,1),r=.018,seg=.05,rs=3);B(m,'black',.202,.004,.092,(0,.08,0),r=.002);T(m,'black',[(-.05,.125,0),(-.04,.16,0),(.04,.16,0),(.05,.125,0)],.006,k=6);return m
MIXC=[((.72,.10,.08),(.95,.93,.88)),((.16,.42,.22),(.95,.85,.4)),((.12,.28,.55),(.93,.9,.85)),((.9,.55,.12),(.55,.12,.06)),((.35,.2,.1),(.93,.85,.7))]
# ---------- dishes and kitchen things
def setp(C2=None):   # one place setting
    m=M()
    for r,y in((.135,0),(.1,.012)):L(m,'ceramic',[(0,0),(r*.55,0),(r*.62,.004),(r,.016),(r,.0185),(r*.6,.008),(0,.006)],(0,y,0),n=52)
    L(m,'ceramic',[(0,0),(.035,0),(.062,.02),(.075,.05),(.072,.05),(.057,.022),(0,.008)],(0,.02,0),n=40,sm=3)
    fork(m,(-.175,0,0));knife(m,(.17,0,0));spoon(m,(.2,0,0));return m
def fork(m,c,mat='steel',l=.19):T(m,mat,[(c[0],c[1]+.004,c[2]+l/2),(c[0],c[1]+.005,c[2]),(c[0],c[1]+.004,c[2]-l*.22)],.0032,6);B(m,mat,.022,.002,.02,(c[0],c[1]+.004,c[2]-l*.26),r=.0008);[B(m,mat,.0028,.0018,.045,(c[0]+x*.0063,c[1]+.005,c[2]-l*.41),r=.0006) for x in(-1.5,-.5,.5,1.5)]
def knife(m,c,mat='steel',l=.21):B(m,mat,.012,.004,.09,(c[0],c[1]+.003,c[2]+l*.27),r=.0015);B(m,mat,.017,.0016,.115,(c[0],c[1]+.003,c[2]-l*.22),r=.0006)
def spoon(m,c,mat='steel',l=.18):T(m,mat,[(c[0],c[1]+.004,c[2]+l/2),(c[0],c[1]+.005,c[2]),(c[0],c[1]+.004,c[2]-l*.25)],.003,6);S(m,mat,.018,(c[0],c[1]+.005,c[2]-l*.36),sy=.22,n=16,sx=.78)
def cutlery():
    m=K.tray((4,1),.34,.25,.05)
    for j,f in enumerate((fork,knife,spoon,fork)):[f(m,(-.1275+.085*j+(k%3-1)*.02,.007+.005*(k//3),0),l=(.19 if j<3 else .15)) for k in range(6)]
    return m
def crock():
    m=M();L(m,'ceramic',[(0,0),(.055,0),(.058,.005),(.058,.15),(.053,.15),(.052,.01),(0,.008)],n=40)
    for i,mt in enumerate(('oak','bamboo','black','steel','oak','plas')):
        a=i*1.05;b=np.array([.02*np.cos(a),.02,.02*np.sin(a)]);e=np.array([.075*np.cos(a),.29+.02*(i%3),.075*np.sin(a)]);C=(.75,.3,.25) if mt=='plas' else (1,1,1);tube(m,mt,[b,(b+e)/2,e],.0055,8,C);o=M();B(o,mt,.045,.07,.007,(0,.03,0),C,r=.003) if i%2 else S(o,mt,.026,(0,.025,0),C,1.35,14,.8);m.merge(o,e,ry=-a+pi/2,rx=.3)
    return m
def knifeb():m=M();B(m,'walnut',.1,.2,.13,(0,.115,0),rx=-.3,r=.005);B(m,'walnut',.1,.02,.17,(0,.01,.01));[B(m,'black',.014,.09,.02,((i%3-1)*.028,.235-.035*(i//3),-.048+.05*(i//3)),rx=-.3,r=.004) for i in range(6)];return m
def toaster():m=M();B(m,'enamel',.28,.18,.17,(0,.1,0),r=.035,seg=.05,rs=4);[B(m,'black',.2,.002,.028,(0,.1895,z)) for z in(-.03,.03)];B(m,'steel',.26,.02,.15,(0,.008,0));B(m,'black',.02,.03,.02,(.148,.13,0));cy(m,'steel',.014,.012,(.14,.06,0),rz=-pi/2,n=20);return m
def coffeem():m=M();B(m,'black',.2,.03,.26,(0,.015,0),r=.008);B(m,'enamel',.19,.33,.1,(0,.19,-.075),r=.01);B(m,'enamel',.2,.09,.24,(0,.31,-.005),r=.012);L(m,'clear',[(0,0),(.06,0),(.075,.04),(.07,.1),(.045,.13)],(0,.035,.045),sm=4);L(m,'gloss',[(0,.004),(.057,.004),(.071,.04),(.071,.065),(0,.065)],(0,.035,.045),(.07,.03,.015));T(m,'black',[(.05,.15,.045),(.11,.15,.045),(.115,.09,.045),(.07,.065,.045)],.007,k=6);B(m,'black',.12,.03,.004,(0,.31,.117));return m
def padc():   # a cordless game pad of our own design: a plain bar with rounded ends
    m=M();B(m,'plas',.165,.024,.072,(0,.016,0),r=.011,seg=.012,rs=4);[S(m,'plas',.026,(x,.016,.018),sy=.55,n=24) for x in(-.072,.072)]
    for x in(-.030,.030):cy(m,'black',.012,.004,(x,.027,.012),(.03,.03,.03),n=26);cy(m,'black',.004,.006,(x,.030,.012),(.03,.03,.03),n=14);cy(m,'black',.0095,.0035,(x,.036,.012),(.05,.05,.05),n=26)
    [B(m,'black',a,.004,b,(-.058,.029,-.008),(.05,.05,.05),r=.001) for a,b in((.022,.007),(.007,.022))];[B(m,'plas',.009,.005,.009,(.058+dx,.0285,-.008+dz),(.92,.90,.85),r=.002) for dx,dz in((-.0075,-.0075),(.0075,-.0075),(-.0075,.0075),(.0075,.0075))];[B(m,'black',.04,.009,.012,(x,.021,-.035),(.05,.05,.05),r=.003) for x in(-.05,.05)];return m
def consl():   # game console of our own design: low walnut-topped box
    m=M();B(m,'black',.30,.050,.21,(0,.031,0),(.05,.05,.055),r=.010,seg=.05,rs=3);B(m,'walnut',.296,.006,.206,(0,.058,0),r=.002);B(m,'gloss',.17,.004,.002,(-.03,.034,.1052),(.01,.01,.01));cy(m,'steel',.009,.004,(.115,.032,.1045),n=22,rx=pi/2);B(m,'led',.012,.0015,.001,(.09,.032,.1055),(.9,.95,1.));[cy(m,'black',.012,.006,(x,0,z),(.02,.02,.02),n=14) for x in(-.12,.12) for z in(-.08,.08)];return m
def mixer():   # our own shape: a square-shouldered bench mixer with twin beaters
    m=M();B(m,'enamel',.21,.035,.33,(0,.0175,0),r=.012,rs=3);B(m,'enamel',.13,.27,.085,(0,.165,-.118),r=.012,seg=.04,rs=3);B(m,'enamel',.125,.10,.30,(0,.335,-.01),r=.016,seg=.05,rs=3);B(m,'steel',.128,.012,.27,(0,.305,-.01),r=.004);[B(m,'black',.05,.004,.002,(0,.32+.012*i,.1405)) for i in range(4)]
    L(m,'clear',[(0,0),(.06,.0),(.095,.03),(.112,.13),(.116,.132),(.108,.128),(.09,.032),(0,.008)],(0,.037,.07),sm=2,n=40);[cy(m,'steel',.0045,.13,(x,.17,.07),n=10) for x in(-.028,.028)]
    for x in(-.028,.028):[T(m,'steel',[(x,.175,.07),(x+.024*np.cos(a),.14,.07+.024*np.sin(a)),(x+.02*np.cos(a),.08,.07+.02*np.sin(a)),(x,.058,.07)],.0022,8,k=5) for a in np.arange(4)*pi/2]
    [cy(m,'steel',.016,.012,(.0625,.335,z),n=24,rz=-pi/2) for z in(-.03,.05)];return m
def blender():m=M();L(m,'enamel',[(0,0),(.085,0),(.08,.05),(.06,.12),(0,.12)],sm=3);cy(m,'steel',.02,.015,(0,.06,.07),rx=pi/2-.3);L(m,'clear',[(0,.125),(.045,.125),(.055,.18),(.075,.36)],n=30);cy(m,'black',.078,.03,(0,.36,0));T(m,'clear',[(.07,.34,0),(.12,.33,0),(.115,.23,0),(.06,.21,0)],.008,k=6);return m
def airfry():m=M();B(m,'plas',.27,.3,.31,(0,.155,0),(1,1,1),r=.06,seg=.05,rs=5);B(m,'black',.2,.16,.02,(0,.11,.15),r=.02);B(m,'plas',.05,.03,.09,(0,.13,.19),(.08,.08,.08),r=.012);B(m,'gloss',.13,.05,.01,(0,.255,.146),(.02,.02,.025),r=.004,rx=-.25);return m
def dishrack():m=K.wire(.44,.11,.32);[cyl(m,'ceramic',.115,.006,(-.13+i*.045,.125,0),n=40,rz=pi/2+.1) for i in range(5)];[L(m,'clear',[(.034,0),(.037,.118),(.0345,.118),(.0315,.01),(0,.009)],(.15,.13,z),rx=pi,n=24) for z in(-.07,.05)];return m
def papert():m=M();cy(m,'walnut',.075,.015,(0,0,0),n=40);cy(m,'walnut',.008,.32,(0,.01,0));L(m,'cotton',[(.018,.0),(.056,.0),(.058,.003),(.058,.257),(.056,.26),(.018,.26)],(0,.017,0),(1.05,1.05,1.05));return m
def bakesh():m=M();B(m,'steel',.42,.003,.3,(0,.002,0),r=.001);ring4(.42,.3,.012,.006,m,'steel');return m
def mixb():m=M();[L(m,'enamel',[(0,0),(.4*r,0),(.85*r,.35*r),(r,.75*r),(r*.97,.75*r),(.82*r,.36*r),(0,.05*r)],(0,y,0),C,44,sm=4) for r,y,C in((.14,0,(1,1,1)),(.12,.035,(.93,.75,.6)),(.098,.066,(.62,.75,.75)))];return m
def teapot():m=M();L(m,'ceramic',[(0,0),(.045,0),(.08,.04),(.078,.085),(.045,.115),(0,.115)],sm=5,n=40);L(m,'ceramic',[(.042,.113),(.03,.125),(.008,.13),(.012,.145),(0,.15)],sm=3);T(m,'ceramic',[(.07,.045,0),(.11,.06,0),(.125,.11,0),(.14,.118,0)],.011,12,k=6);T(m,'ceramic',[(-.065,.1,0),(-.12,.105,0),(-.125,.05,0),(-.07,.035,0)],.008,10,k=6);return m
def trashp(h=.62):m=M();L(m,'enamel',[(0,.015),(.14,.015),(.145,.02),(.145,h),(0,h)],n=48);L(m,'enamel',[(.146,h+.003),(.146,h+.025),(.1,h+.05),(0,h+.06)],n=48,sm=3);cy(m,'black',.142,.018,(0,0,0),n=48);B(m,'steel',.06,.01,.06,(0,.02,.16),r=.004);return m
def canset():   # canisters in three sizes
    m=M();x=-.15
    for r,h in((.07,.2),(.06,.16),(.05,.125)):x+=r;L(m,'enamel',[(0,0),(r,0),(r,h),(0,h)],(x,0,0),n=40);cy(m,'oak',r+.001,.018,(x,h,0),n=40);S(m,'oak',.012,(x,h+.026,0));x+=r+.012
    return m
def bento():m=M();[B(m,'plas',.075,.05,.105,(x,.027,0),C,r=.01) for x,C in((-.04,(1,1,1)),(.04,(1,1,1)))];[S(m,'gloss',.013,(-.055+.028*i,.06,-.02+.03*(i%2)),(.75,.1,.06),n=12) for i in range(2)];B(m,'matte',.06,.02,.08,(.04,.055,0),(.78,.52,.24),r=.006);return m
def lazys():m=M();cy(m,'bamboo',.05,.018,(0,0,0));cy(m,'bamboo',.17,.014,(0,.018,0),n=60);ring(m,'bamboo',.166,.006,(0,.036,0),n=60);return m
def tiers():   # three-tier rolling cart
    m=M();w,d=.42,.32
    for y in(.12,.42,.74):B(m,'enamel',w,.008,d,(0,y,0));[B(m,'enamel',w,.06,.008,(0,y+.03,z*d/2)) for z in(-1,1)];[B(m,'enamel',.008,.06,d,(x*w/2,y+.03,0)) for x in(-1,1)]
    for x in(-1,1):
        for z in(-1,1):cy(m,'enamel',.011,.8,(x*(w/2-.005),.06,z*(d/2-.005)));o=M();cy(o,'black',.028,.02,(-.01,0,0),rz=-pi/2);m.merge(o,(x*(w/2-.005),.03,z*(d/2-.005)))
        T(m,'enamel',[(x*w/2,.86,-d/2),(x*w/2,.9,0),(x*w/2,.86,d/2)],.009,k=6)
    return m
def canrack():
    m=M();w,d=.42,.3
    for j in range(3):[tube(m,'black',[(-w/2,.03+j*.12+.02*(z>0)*-1,z*d/2),(0,.03+j*.12-.02*(z>0),z*d/2),(w/2,.03+j*.12-.02*(z>0),z*d/2)],.004,6) for z in(-1,-.4,.2,.8)];
    [tube(m,'black',[(x*w/2,0,z*d/2),(x*w/2,.18,z*d/2),(x*w/2,.37,z*d/2)],.005,6) for x in(-1,1) for z in(-1,1)]
    for j in range(3):[can(*MIXC[(i+j)%5],m=m,at=(0,0,0)) if 0 else m.merge(can(*MIXC[(i+j)%5]),(-.1+.21*(i//3)-.05,.068+j*.12-.008*(i%3),-.1+.08*(i%3)),rz=-pi/2) for i in range(6)]
    return m
exec(open('kit3.py').read())
exec(open(__file__.replace('kit2.py','kit4.py')).read());KIT2=[k for k in KIT2 if k[0] not in('piano','bagel')]+KIT4
exec(open(__file__.replace('kit2.py','kit5.py')).read());KIT2+=KIT5
exec(open(__file__.replace('kit2.py','kit6.py')).read());KIT2+=KIT6
exec(open(__file__.replace('kit2.py','kit7.py')).read());KIT2+=KIT7;KIT7A=list(KIT7)
exec(open(__file__.replace('kit2.py','kit8.py')).read());KIT2+=KIT8
exec(open(__file__.replace('kit2.py','kit9.py')).read());KIT2+=KIT9
exec(open(__file__.replace('kit2.py','kit10.py')).read());KIT2+=KIT10
exec(open(__file__.replace('kit2.py','kit11.py')).read());KIT2+=KIT11
for _k in('kit12.py','kit13.py','kit14.py','kit18.py','kit19.py','kit20.py','kit21.py','kit22.py','kit23.py','kit24.py','kit25.py','kit26.py','kit27.py','kit28.py','kit29.py','kit30.py','kit31.py','kit32.py','kit33.py','kit34.py','kit35.py','kit36.py','kit37.py','kit38.py','kit39.py','kit40.py','kit41.py','kit42.py','kit43.py','kit44.py','kit45.py'):exec(open(__file__.replace('kit2.py',_k)).read())
KIT2+=KIT12
exec(open(__file__.replace('kit2.py','kit46.py')).read())
exec(open(__file__.replace('kit2.py','kit47.py')).read())
exec(open(__file__.replace('kit2.py','kit48.py')).read())
exec(open(__file__.replace('kit2.py','kit49.py')).read())
exec(open(__file__.replace('kit2.py','kit50.py')).read())
exec(open(__file__.replace('kit2.py','kit51.py')).read())
exec(open(__file__.replace('kit2.py','kit52.py')).read())
exec(open(__file__.replace('kit2.py','kit53.py')).read())
exec(open(__file__.replace('kit2.py','kit54.py')).read())
exec(open(__file__.replace('kit2.py','kit55.py')).read())
exec(open(__file__.replace('kit2.py','kit56.py')).read())
exec(open(__file__.replace('kit2.py','kit57.py')).read())
exec(open(__file__.replace('kit2.py','kit58.py')).read())
exec(open(__file__.replace('kit2.py','kit59.py')).read())
exec(open(__file__.replace('kit2.py','kit60.py')).read())
exec(open(__file__.replace('kit2.py','kit61.py')).read())
exec(open(__file__.replace('kit2.py','kit62.py')).read())
exec(open(__file__.replace('kit2.py','kit64.py')).read())
exec(open(__file__.replace('kit2.py','kit65.py')).read())
exec(open(__file__.replace('kit2.py','kit66.py')).read())
exec(open(__file__.replace('kit2.py','kit67.py')).read())
exec(open(__file__.replace('kit2.py','kit68.py')).read())
exec(open(__file__.replace('kit2.py','kit69.py')).read())
exec(open(__file__.replace('kit2.py','kit71.py')).read())
exec(open(__file__.replace('kit2.py','kit74.py')).read())
exec(open(__file__.replace('kit2.py','kit76.py')).read())
exec(open(__file__.replace('kit2.py','kit78.py')).read())
exec(open(__file__.replace('kit2.py','kit79.py')).read())
exec(open(__file__.replace('kit2.py','kit80.py')).read())
HPEG={'h':{},'k':{},'s':{}};KM70={};N7=dict(globals());exec('\n'.join(open(__file__.replace('kit2.py','kit6.py')).read().split('def gshirt')[0].split('\n')[1:]),N7);N7['HSPOT']=HSPOT;exec(open(__file__.replace('kit2.py','kit70.py')).read(),N7)   # the clothes keep kit6's own helpers
exec(open(__file__.replace("kit2.py","kit77.py")).read(),N7)
exec(open(__file__.replace("kit2.py","kit81.py")).read(),N7)
exec(open(__file__.replace("kit2.py","kit82.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit83.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit84.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit85.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit86.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit87.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit88.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit89.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit90.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit91.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit92.py")).read(),N7);exec(open(__file__.replace("kit2.py","kit93.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit94.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit95.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit96.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit97.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit98.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit99.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit100.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit101.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit102.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit103.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit104.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit105.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit106.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit107.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit108.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit109.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit110.py")).read(),dict(N7));FEAST_=N7["FE"];RIT_=N7["RT"]
exec(open(__file__.replace("kit2.py","kit111.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit112.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit113.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit114.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit115.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit116.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit117.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit118.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit119.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit120.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit121.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit122.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit123.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit124.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit125.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit126.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit127.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit128.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit129.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit130.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit131.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit132.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit133.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit134.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit135.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit136.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit137.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit138.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit139.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit140.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit141.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit142.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit143.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit144.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit145.py")).read(),dict(N7));exec(open(__file__.replace("kit2.py","kit146.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit147.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit148.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit149.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit150.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit151.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit152.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit153.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit154.py")).read(),dict(N7))
exec(open(__file__.replace("kit2.py","kit155.py")).read(),dict(N7))
