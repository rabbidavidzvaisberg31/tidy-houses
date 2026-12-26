# ---------- furniture and things for every room (read in by kit2.py)
def legs(m,w,d,h,mat='oak',r=.018,r2=.026,inx=.05):
    for x in(-1,1):
        for z in(-1,1):cy(m,mat,r,h,(x*(w/2-inx),0,z*(d/2-inx)),r2=r2)
def officech():
    m=M()
    for i in range(5):a=i*2*pi/5;T(m,'alu',[(0,.1,0),(.16*np.cos(a),.09,.16*np.sin(a)),(.29*np.cos(a),.065,.29*np.sin(a))],.016);S(m,'black',.028,(.29*np.cos(a),.03,.29*np.sin(a)),n=14)
    cy(m,'alu',.025,.34,(0,.09,0));B(m,'linen',.5,.08,.48,(0,.47,0),r=.035,seg=.06,puff=.015,rs=3);B(m,'black',.3,.03,.3,(0,.42,0));B(m,'linen',.46,.56,.06,(0,.86,-.25),r=.028,seg=.06,rx=-.12,puff=.012,rs=3);T(m,'black',[(0,.42,-.1),(0,.45,-.28),(0,.75,-.3)],.02,k=6)
    for s in(-1,1):T(m,'black',[(s*.2,.43,0),(s*.29,.46,0),(s*.29,.64,-.02)],.013,k=6);B(m,'black',.07,.025,.26,(s*.29,.655,.02),r=.011,rs=3)
    return m
def gamech():
    m=M()
    for i in range(5):a=i*2*pi/5;T(m,'black',[(0,.1,0),(.17*np.cos(a),.09,.17*np.sin(a)),(.32*np.cos(a),.065,.32*np.sin(a))],.02);S(m,'black',.03,(.32*np.cos(a),.03,.32*np.sin(a)),n=14)
    cy(m,'black',.03,.32,(0,.09,0));B(m,'black',.54,.1,.5,(0,.46,0),r=.04,seg=.06,puff=.01,rs=3);[B(m,'enamel',.09,.13,.5,(s*.24,.49,0),r=.04,seg=.06,rs=3) for s in(-1,1)];o=M();B(o,'black',.4,.84,.09,(0,.42,0),r=.04,seg=.07,puff=.015,rs=3);[B(o,'enamel',.1,.6,.13,(s*.23,.4,.03),r=.045,seg=.06,rs=3) for s in(-1,1)];B(o,'enamel',.3,.12,.05,(0,.72,.06),r=.022,rs=3);m.merge(o,(0,.5,-.22),rx=-.16)
    for s in(-1,1):cy(m,'black',.02,.2,(s*.31,.46,0));B(m,'black',.09,.03,.28,(s*.31,.67,.02),r=.013,rs=3)
    return m
def vanityt():
    m=M();B(m,'white',1.0,.13,.42,(0,.69,0),r=.004,seg=.15);[B(m,'white',.31,.1,.016,(-.325+.325*i,.69,.214),r=.003) for i in range(3)];[S(m,'brass',.011,(-.325+.325*i,.69,.232),n=12) for i in range(3)];legs(m,1.0,.42,.63,'white',.014,.022,.04)
    B(m,'white',.72,.62,.02,(0,1.09,-.18),r=.004);B(m,'mirror',.6,.5,.006,(0,1.09,-.168),r=.001,seg=1)
    for i in range(5):y=.86+.115*i;[S(m,'glow',.02,(s*.33,y,-.163),n=14) for s in(-1,1)]
    return m
def console(mat='oak'):m=M();B(m,mat,1.2,.03,.34,(0,.785,0),r=.003,uvrot=True);B(m,mat,1.12,.02,.3,(0,.2,0),r=.002,uvrot=True);[B(m,'black',.022,.77,.022,(x*.57,.385,z*.14),r=.002) for x in(-1,1) for z in(-1,1)];return m
def tvst():
    m=M();w,h,d=1.7,.42,.4;y=.13;legs(m,w,d,y+.01,'oak',inx=.12)
    for q in(0,h):B(m,'white',w,.022,d,(0,y+.011+q*(h-.022)/h,0),r=.002,seg=.1)
    for x in(-w/2+.011,-.28,.28,w/2-.011):B(m,'white',.022,h,d-.02,(x,y+h/2,-.01),r=.002,seg=.1)
    B(m,'white',w-.03,h-.03,.01,(0,y+h/2,-d/2+.008),r=.001,seg=.1);B(m,'white',.55,.018,d-.03,(0,y+h/2,-.01),r=.002,seg=.1);[(B(m,'oak',.54,h-.05,.018,(s*.565,y+h/2,d/2-.012),r=.002,seg=.1),cy(m,'brass',.011,.018,(s*.34,y+h/2,d/2),rx=pi/2)) for s in(-1,1)];return m
def barcart():
    m=M()
    for y in(.2,.68):B(m,'clear',.7,.008,.38,(0,y,0));ring4(.72,.4,y,.008,m,'brass');ring4(.72,.4,y+.07,.005,m,'brass')
    for x in(-1,1):
        for z in(-1,1):cy(m,'brass',.01,.72,(x*.36,.06,z*.2));o=M();cy(o,'black',.045,.022,(-.011,0,0),rz=-pi/2,n=24);m.merge(o,(x*.36,.045,z*.2))
        T(m,'brass',[(x*.36,.76,-.2),(x*.42,.86,0),(x*.36,.76,.2)],.01,k=6)
    return m
def buffet():
    m=M();w,h,d=1.6,.68,.44;y=.16;B(m,'white',w,h,d,(0,y+h/2,0),r=.004,seg=.12);B(m,'oak',w+.04,.028,d+.03,(0,y+h+.014,0),r=.004,uvrot=True);legs(m,w,d,y+.01,'oak',inx=.08)
    for i in range(4):x=-w/2+w*(i+.5)/4;B(m,'white',w/4-.012,.14,.018,(x,y+h-.09,d/2),r=.003,seg=.1);B(m,'white',w/4-.012,h-.2,.018,(x,y+h/2-.075,d/2),r=.003,seg=.1);S(m,'brass',.012,(x,y+h-.09,d/2+.018),n=12);S(m,'brass',.012,(x+(.14 if i%2==0 else -.14),y+.38,d/2+.018),n=12)
    return m
def keys(m,w,y,z,n=52,l=.15):
    k=w/n
    for i in range(n):B(m,'gloss',k-.0012,.016,l,(-w/2+k*(i+.5),y,z),(.9,.89,.85),r=.001)
    for i in range(n-1):
        if (i%7) not in(1,4):B(m,'black',k*.55,.014,l*.62,(-w/2+k*(i+1),y+.013,z-l*.18),r=.002)
def piano():
    m=M();G_=(1,1,1);B(m,'enamel',1.5,1.1,.32,(0,.61,-.12),G_,r=.006,seg=.3);B(m,'enamel',1.54,.03,.38,(0,1.18,-.11),G_,r=.006);B(m,'enamel',1.5,.1,.3,(0,.64,.19),G_,r=.006);[B(m,'enamel',.08,.2,.3,(s*.71,.74,.19),G_,r=.01) for s in(-1,1)];[B(m,'enamel',.07,.6,.07,(s*.71,.3,.29),G_,r=.008) for s in(-1,1)];B(m,'enamel',1.5,.06,.36,(0,.03,-.1),G_,r=.006)
    keys(m,1.3,.7,.235);B(m,'enamel',1.34,.2,.02,(0,.84,.06),G_,rx=-.15);B(m,'paper',.42,.28,.004,(0,1.0,.062),(1.05,1.05,1.03),rx=-.12);[B(m,'brass',.03,.012,.1,(x,.06,.12)) for x in(-.09,0,.09)];return m
def pbench():m=M();B(m,'black',.76,.05,.34,(0,.45,0));B(m,'leather',.74,.06,.32,(0,.485,0),(.06,.06,.065),r=.025,puff=.012,rs=3);legs(m,.76,.34,.44,'black',.018,.024,.04);return m
def keyb():m=M();B(m,'black',.98,.09,.3,(0,.79,0),r=.01);keys(m,.9,.835,.065,36,.13);[T(m,'black',[(s*.4,0,.18),(0,.38,0),(-s*.4,.745,-.05)],.014,k=4) for s in(-1,1)];[T(m,'black',[(s*.4,.012,-.2),(s*.4,.012,0),(s*.4,.012,.2)],.014) for s in(-1,1)];return m
def bunk(top=True,desk_=False):
    m=M();w,l=1.0,2.0;H=1.72
    for x in(-1,1):
        for z in(-1,1):B(m,'white',.07,H,.07,(x*(w/2+.035),H/2,z*(l/2+.035)),r=.006)
    ys=[1.22] if desk_ else [.3,1.22]
    for y in ys:
        for x in(-1,1):B(m,'white',.03,.14,l,(x*(w/2+.035),y,0),r=.004,seg=.2);
        for z in(-1,1):B(m,'white',w,.14,.03,(0,y,z*(l/2+.035)),r=.004,seg=.2)
        B(m,'cotton',w-.02,.16,l-.02,(0,y+.1,0),(.95,.95,.94),r=.05,seg=.12,puff=.008,rs=3);B(m,'linen',w+.015,.1,l*.66,(0,y+.165,l*.16),r=.045,seg=.07,puff=.018,wr=.006,rs=3);m.merge(pil(.62,.42,3),(0,y+.27,-l/2+.27),rx=-1.35)
    for y in(1.45,1.62):
        for x in(-1,1):B(m,'white',.025,.07,l*(.72 if x>0 else 1),(x*(w/2+.035),y,-l*.14 if x>0 else 0),r=.004,seg=.2)
        for z in(-1,1):B(m,'white',w,.07,.025,(0,y,z*(l/2+.035)),r=.004,seg=.2)
    for z in(.56,.92):B(m,'white',.035,1.72,.05,(w/2+.09,.86,z),r=.005)
    for i in range(5):B(m,'white',.03,.035,.34,(w/2+.09,.28+.28*i,.74),r=.004)
    if desk_:B(m,'oak',w,.03,1.3,(0,.74,-.3),r=.003);B(m,'white',w,.72,.03,(0,.37,.34),r=.003);[B(m,'white',.3,.02,1.25,(-w/2+.17,1.0,-.3),r=.003)]
    return m
def crib():
    m=M();w,l=.7,1.32
    for x in(-1,1):
        for z in(-1,1):B(m,'white',.045,.92,.045,(x*l/2,.46,z*w/2),r=.006)
    for y in(.24,.89):
        for z in(-1,1):B(m,'white',l,.05,.03,(0,y,z*w/2),r=.005)
        for x in(-1,1):B(m,'white',.03,.05,w,(x*l/2,y,0),r=.005)
    for z in(-1,1):[cy(m,'white',.008,.62,(x,.26,z*w/2),n=12) for x in np.linspace(-l/2+.08,l/2-.08,14)]
    for x in(-1,1):[cy(m,'white',.008,.62,(x*l/2,.26,z),n=12) for z in np.linspace(-w/2+.08,w/2-.08,7)]
    B(m,'cotton',l-.05,.12,w-.05,(0,.4,0),(.97,.97,.95),r=.04,seg=.1,puff=.006,rs=3);B(m,'knit',l*.5,.03,w-.08,(.26,.475,0),r=.014,seg=.06,wr=.006,rs=3);return m
def canopy():
    m=K.bed();w,l=1.72,2.16
    for x in(-1,1):
        for z in(-1,1):B(m,'oak',.05,2.15,.05,(x*w/2,1.075,z*l/2),r=.005)
        B(m,'oak',.045,.045,l,(x*w/2,2.13,0),r=.005)
    for z in(-1,1):B(m,'oak',w,.045,.045,(0,2.13,z*l/2),r=.005,uvrot=True)
    return m
def platform():
    m=M();w,l=1.55,2.02;B(m,'oak',w+.14,.07,l+.1,(0,.2,0),r=.006,uvrot=True);B(m,'oak',w+.3,.62,.045,(0,.52,-l/2-.05),r=.006,uvrot=True);legs(m,w,l,.18,'oak',.022,.03,.1);B(m,'cotton',w,.22,l,(0,.34,0),(.95,.95,.94),r=.06,seg=.1,puff=.01,rs=3);B(m,'linen',w+.05,.13,l*.72,(0,.425,l*.145),r=.055,seg=.06,puff=.022,wr=.008,rs=3);[m.merge(pil(.66,.44,s+5),(s*w/4,.52,-l/2+.24),rx=-1.1) for s in(-1,1)];return m
def beanbag():m=M();P,F,U=lathe(curve([(0,0),(.32,.0),(.42,.1),(.4,.28),(.27,.47),(.13,.62),(.05,.7),(0,.71)],9),64);a=np.arctan2(P[:,2],P[:,0]);f=1+.022*np.sin(a*6+P[:,1]*5)+.016*np.sin(a*11-P[:,1]*17);t=np.clip(P[:,1]/.71,0,1);P=P*np.stack([f,1-0*f,f],1);P[:,2]-=.12*t**1.4;P[:,1]-=.12*np.exp(-((P[:,0]**2+(P[:,2]-.12)**2)/.05))*(t>.4);return m.add('cord',P,F,U)
def swing():   # hanging egg chair
    m=M();c=np.array([0,-1.35,0]);T(m,'black',[(0,0,0),(0,-.3,0),(0,-.72,0)],.006);cy(m,'black',.05,.02,(0,-.02,0));R=.52
    dome=lambda th,ph:c+np.array([R*np.sin(th)*np.cos(ph),.66*np.cos(th),.46*np.sin(th)*np.sin(ph)])
    for i in range(25):
        ph=pi*.92+(pi*1.16)*i/24;T(m,'rattan',[dome(t,ph) for t in np.linspace(.02,pi-.02,20)],.0065,6)
    for j in range(1,15):t=j*pi/15;T(m,'rattan',[dome(t,pi*.92+(pi*1.16)*k/20) for k in range(21)],.0055,6)
    T(m,'rattan',[dome(t,pi*.92) for t in np.linspace(.02,pi-.02,24)],.018);T(m,'rattan',[dome(t,pi*2.08) for t in np.linspace(.02,pi-.02,24)],.018)
    B(m,'linen',.66,.13,.5,(0,-1.78,-.03),r=.06,seg=.05,puff=.03,wr=.005,rs=3);B(m,'linen',.6,.5,.12,(0,-1.5,-.27),r=.055,seg=.05,puff=.03,wr=.005,rx=-.15,rs=3);return m
def ubench():m=M();B(m,'velvet',1.2,.13,.42,(0,.41,0),r=.05,seg=.06,puff=.016,rs=3);legs(m,1.2,.42,.35,'brass',.009,.014,.08);return m
def stott():m=M();B(m,'linen',.8,.32,.46,(0,.18,0),r=.02,seg=.08,puff=.004,rs=3);B(m,'linen',.82,.09,.48,(0,.39,0),r=.035,seg=.06,puff=.014,rs=3);return m
def chaise():
    m=M();B(m,'velvet',1.6,.2,.68,(0,.32,0),r=.07,seg=.07,puff=.02,wr=.003,rs=3);B(m,'velvet',.24,.5,.68,(-.72,.6,0),r=.1,seg=.06,puff=.02,rz=.22,rs=3);B(m,'velvet',1.0,.36,.16,(-.28,.56,-.27),r=.07,seg=.06,puff=.015,rs=3);P,F,U=lathe(curve([(0,-.28),(.07,-.28),(.09,-.2),(.09,.2),(.07,.28),(0,.28)],5),30);m.merge(M().add('velvet',P,F,U),(-.52,.5,.05),rx=pi/2);legs(m,1.6,.68,.23,'walnut',.014,.026,.12);return m
def wing():
    m=M();B(m,'linen',.7,.18,.66,(0,.36,.02),r=.06,seg=.05,puff=.02,wr=.003,rs=3);B(m,'linen',.66,.78,.15,(0,.76,-.28),r=.065,seg=.05,puff=.02,rx=-.12,rs=3)
    for s in(-1,1):B(m,'linen',.11,.52,.28,(s*.34,.87,-.17),r=.05,seg=.05,rs=3,ry=s*-.12);B(m,'linen',.13,.3,.62,(s*.34,.48,.0),r=.06,seg=.05,puff=.01,rs=3)
    B(m,'linen',.68,.16,.6,(0,.25,0),r=.02,seg=.08);legs(m,.68,.62,.19,'walnut',.014,.024,.05);return m
def recl():
    m=M();B(m,'leather',.62,.2,.62,(0,.34,.06),(.36,.2,.12),r=.08,seg=.05,puff=.03,wr=.004,rs=3);B(m,'leather',.6,.7,.2,(0,.74,-.27),(.36,.2,.12),r=.09,seg=.05,puff=.035,wr=.006,rx=-.2,rs=3);[B(m,'leather',.19,.44,.82,(s*.38,.36,.0),(.36,.2,.12),r=.08,seg=.06,puff=.014,rs=3) for s in(-1,1)];B(m,'leather',.62,.3,.1,(0,.2,.36),(.36,.2,.12),r=.04,rs=3);B(m,'black',.8,.1,.7,(0,.06,-.02));return m
def ktable():
    m=M();cy(m,'white',.38,.025,(0,.48,0),n=56);[T(m,'oak',[(.3*np.cos(a),0,.3*np.sin(a)),(.27*np.cos(a),.25,.27*np.sin(a)),(.24*np.cos(a),.485,.24*np.sin(a))],.018) for a in np.arange(4)*pi/2+pi/4];return m
def kchair():
    m=M();B(m,'oak',.3,.022,.28,(0,.27,0),r=.008);[T(m,'oak',[(x*.14,0,z*.13),(x*.12,.14,z*.11),(x*.11,.27,z*.1)],.012) for x in(-1,1) for z in(-1,1)];[T(m,'oak',[(s*.12,.27,-.12),(s*.125,.4,-.135),(s*.13,.52,-.15)],.011) for s in(-1,1)];B(m,'white',.3,.13,.018,(0,.49,-.148),r=.008,rx=-.1);return m
def bear():
    m=M();q=lambda r,c,**k:S(m,'teddy',r,c,**k);q(.095,(0,.1,0),sy=1.12,n=26);q(.075,(0,.262,.01),n=24);q(.028,(0,.247,.075),n=16)
    for s in(-1,1):q(.027,(s*.055,.325,0),n=16);T(m,'teddy',[(s*.075,.16,.01),(s*.12,.12,.04),(s*.125,.075,.07)],.03,14,k=6);S(m,'teddy',.031,(s*.125,.072,.072),n=14);T(m,'teddy',[(s*.05,.035,.03),(s*.08,.035,.09),(s*.09,.04,.14)],.037,14,k=6);S(m,'teddy',.04,(s*.09,.045,.148),n=16);S(m,'gloss',.0075,(s*.028,.278,.08),(.02,.015,.012),n=10)
    S(m,'gloss',.011,(0,.257,.1),(.03,.02,.015),.75,10);return m
def bunny():
    m=M();q=lambda r,c,**k:S(m,'terry',r,c,**k);q(.075,(0,.08,0),sy=1.15,n=22);q(.06,(0,.205,.01),n=22)
    for s in(-1,1):o=M();S(o,'terry',.022,(0,.06,0),sy=2.9,n=16);S(o,'velvet',.014,(0,.06,.011),(1.1,.75,.75),3.0,14);m.merge(o,(s*.03,.245,0),rz=-s*.16);q(.027,(s*.05,.03,.075),sy=.8,n=14);q(.02,(s*.072,.11,.035),sy=1.5,n=14);S(m,'gloss',.006,(s*.023,.218,.062),(.02,.015,.012),n=10)
    S(m,'velvet',.0075,(0,.2,.069),(1,.5,.5),.8,10);q(.024,(0,.05,-.075),n=14);return m
def blocks():
    m=M();g=rnd(3);cs=[(.80,.25,.2),(.93,.72,.25),(.25,.5,.72),(.35,.6,.4),(.9,.86,.78)]
    for i,(x,y,z,r) in enumerate(((-.07,0,0,.1),(.0,0,.02,-.2),(.07,0,-.01,.3),(-.035,.05,.01,.2),(.036,.05,.0,-.1),(0,.1,.005,.4))):B(m,'matte',.05,.05,.05,(x,y+.025,z),cs[i%5],r=.003,ry=r)
    return m
def easel():
    m=M();[T(m,'oak',[(s*.3,0,.02+.24*0),(s*.24,.55,-.09),(s*.18,1.1,-.2)],.014) for s in(-1,1)];[T(m,'oak',[(s*.3,0,-.46),(s*.24,.55,-.33),(s*.18,1.1,-.21)],.014) for s in(-1,1)];o=M();B(o,'white',.52,.6,.015,(0,.3,0),r=.004);B(o,'oak',.56,.03,.07,(0,-.02,.03));B(o,'paper',.44,.5,.003,(0,.3,.009),(1.1,1.1,1.08));m.merge(o,(0,.47,-.04),rx=-.2);[cy(m,'enamel',.022,.05,(x,.475,.02),c) for x,c in((-.16,(.9,.3,.25)),(-.09,(.95,.75,.2)),(-.02,(.25,.5,.8)),(.05,(.35,.65,.4)))];return m
def teepee():
    m=M();H=1.55;b=.6;top=np.array([0,1.38,0]);cs=[np.array([x*b,0,z*b]) for x,z in((-1,1),(1,1),(1,-1),(-1,-1))]
    for c in cs:d=top-c;T(m,'oak',[c,c+d*.6,c+d*1.16],.014)
    for i in range(4):
        a,b_=cs[i],cs[(i+1)%4];u,v,F=grid(18,18);v2=v*.93;P=a+(b_-a)*u[:,None];P=P+(top-P)*v2[:,None]
        if i==0:   # open flap in front
            for s in(0,1):lo_=(u*.5*(1-.55*(1-v)**1.3)) if s==0 else 1-(1-u)*.5*(1-.55*(1-v)**1.3);Q=a+(b_-a)*lo_[:,None];Q=Q+(top-Q)*v2[:,None];Q[:,2]+=.02*np.sin(lo_*40)*(1-v);n=Q*[1,1,1]+[0,0,-.004];m.add('canvas',np.concatenate([Q,n]),np.concatenate([F,F[:,::-1]+len(Q)]),np.concatenate([Q[:,:2]]*2))
        else:n=P-(P-[0,.5,0])*.006;P=P+0;m.add('canvas',np.concatenate([P,n]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([u*1.2,v*1.5],1)]*2))
    return m
def worldg():
    m=M();cy(m,'walnut',.09,.02,(0,0,0),n=40);cy(m,'brass',.012,.07,(0,.02,0));a=np.linspace(-1.95,1.95,30);o=M();tube(o,'brass',np.stack([.135*np.cos(a)*1,.135*np.sin(a),0*a],1),.005,8);P,F,U=lathe([(.12*np.sin(t),-.12*np.cos(t)) for t in np.linspace(0,pi,50)],100);q=P/.12;g=rnd(12);h=sum(np.sin(q@(g.randn(3)*f)+g.rand()*6)/f**.8 for f in(1.6,2.3,3.1,4.5,6,8,11) for _ in range(3));L_=h>np.percentile(h,66);C=np.where(L_[:,None],np.array((.40,.46,.22))*(1+.25*np.tanh(h)[:,None]),(.13,.34,.48));C=np.where((np.abs(q[:,1])>.93)[:,None],(.85,.87,.88),C);o.add('gloss',P,F,U,C);m.merge(o,(0,.225,0),rz=-.4);return m
def monitor(w=.62,h=.36,curved=0,pic='pic_hills'):
    m=M();B(m,'black',.24,.012,.18,(0,.006,0),r=.004);B(m,'black',.05,.2,.02,(0,.1,-.04));B(m,'black',w,h,.022,(0,.14+h/2,0),r=.004,seg=.3);quad(m,pic,w-.014,h-.018,(0,.142+h/2,.0114),uv=1);return m
def kbmouse():
    m=M();B(m,'white',.36,.014,.125,(-.06,.008,0),r=.005);[B(m,'white',.0195,.006,.0195,(-.215+.0222*i,.0175,-.044+.0222*j),(1.1,1.1,1.1) if (i+j*3)%9 else (.8,.55,.5),r=.002) for i in range(15) for j in range(5)];S(m,'white',.034,(.2,.012,0),sy=.55,sx=.8,n=18);return m
def pctower():
    m=M();B(m,'black',.21,.45,.42,(0,.235,0),r=.004);B(m,'clear',.004,.4,.38,(.1075,.24,0));[ring(m,'led',.052,.004,(0,.1+.125*i,.2115),[(.2,.6,1),(.7,.3,1),(1,.3,.6)][i],rx=pi/2,n=36) for i in range(3)];return m
def tablet():m=M();B(m,'black',.18,.007,.25,(0,.0035,0),r=.003);u,v,F=grid(1,1);m.add('pic_sea',np.stack([(u-.5)*.165,0*u+.0074,(v-.5)*.235],1),F[:,::-1],np.stack([u,v],1));return m
def phone():m=M();B(m,'enamel',.074,.008,.152,(0,.004,0),r=.0035);u,v,F=grid(1,1);m.add('pic_tree',np.stack([(u-.5)*.068,0*u+.0083,(v-.5)*.144],1),F[:,::-1],np.stack([u,v],1));return m
def speaker():m=M();B(m,'walnut',.2,.34,.22,(0,.17,0),r=.004);B(m,'black',.18,.32,.006,(0,.17,.111));[(cy(m,'black',r,.008,(0,y,.112),rx=pi/2,n=36),ring(m,'alu',r,.003,(0,y,.118),rx=pi/2),S(m,'black',r*.45,(0,y,.113),(1.8,1.8,1.8),n=16)) for r,y in((.066,.12),(.03,.26))];return m
def smartsp():m=M();B(m,'oak',.15,.012,.085,(0,.006,0),r=.004,rs=2);B(m,'linen',.142,.075,.078,(0,.05,0),r=.014,seg=.02,rs=4);B(m,'oak',.146,.006,.082,(0,.09,0),r=.0025);[cy(m,'black',.005,.002,(x,.0925,0),n=14) for x in(-.03,0,.03)];return m
def turnt():m=M();B(m,'walnut',.44,.08,.35,(0,.06,0),r=.006,uvrot=True);cy(m,'gloss',.15,.006,(-.05,.105,0),(.015,.015,.017),n=60);cy(m,'card',.05,.0015,(-.05,.111,0),(.75,.3,.2),n=30);cy(m,'alu',.004,.02,(-.05,.108,0),n=10);cy(m,'alu',.025,.03,(.16,.1,-.11));T(m,'alu',[(.16,.135,-.11),(.15,.13,.02),(.07,.118,.09)],.004,k=6);B(m,'black',.02,.008,.035,(.06,.117,.1),ry=-.6);[cy(m,'black',.02,.02,(x*.18,0,z*.13)) for x in(-1,1) for z in(-1,1)];return m
def records():
    m=M();g=rnd(4);x=-.12
    for i in range(18):t=.0095+.004*g.rand();B(m,'card',t-.001,.315,.315,(x+t/2,.16,0),BK[g.randint(len(BK))],r=.001,seg=.4);x+=t+.0012
    return m
def printer():m=M();B(m,'plas',.42,.15,.34,(0,.08,0),r=.02,rs=3);B(m,'gloss',.2,.004,.09,(-.06,.156,.09),(.03,.03,.035));B(m,'paper',.215,.2,.004,(0,.21,-.14),(1.1,1.1,1.1),rx=-.3);B(m,'black',.26,.02,.02,(0,.06,.17));B(m,'paper',.215,.003,.12,(0,.052,.21),(1.1,1.1,1.1));return m
def fireplace():
    m=M();B(m,'white',1.5,.07,.3,(0,1.115,0),r=.008);[B(m,'white',.24,1.08,.22,(s*.58,.54,-.03),r=.006) for s in(-1,1)];B(m,'white',1.0,.28,.2,(0,.94,-.03),r=.006);B(m,'black',.92,.8,.02,(0,.4,-.12));B(m,'stone',1.5,.03,.5,(0,.015,.1),r=.004);[B(m,'black',.03,.8,.14,(s*.45,.41,-.05)) for s in(-1,1)];[m.merge(cyl(M(),'matte',.045,.5,(0,-.25,0),C=(.16,.10,.06)),(x,y,z),rz=pi/2+r) for x,y,z,r in((0,.09,-.05,.05),(.02,.1,.02,-.06),(-.01,.18,-.015,.12))];g=rnd(2)
    [leaf(m,(-.2+.4*i/11,.14+.03*g.rand(),-.02+.03*g.randn()*.5),g.rand()*6,1.5,.2+.16*g.rand(),.07,(1.,.45+.3*g.rand(),.12),-.3,'lance',6,.2,mat='neon') for i in range(12)];return m
def screenf():
    m=M()
    for i in range(3):
        o=M();[B(o,'oak',.03,1.7,.025,(x,.85,0)) for x in(-.215,.215)];[B(o,'oak',.4,.03,.025,(0,y,0),uvrot=True) for y in(.12,.6,1.1,1.685)];B(o,'linen',.4,1.56,.004,(0,.9,0),(1.1,1.08,1.02),seg=.3);a=(.5,-.5,.5)[i];m.merge(o,((i-1)*.45*np.cos(.5),0,0),ry=a)
    return m
def cornersh():m=M();[B(m,'oak',.36,.02,.09,(0,.05+.3*i,-.13)) and None for i in range(0)];[(cy(m,'oak',.018,1.6,(x,0,z))) for x,z in((-.17,-.17),(.17,-.17),(-.17,.17))];[m.merge(tri_(.4),(0,.1+.36*i,0)) for i in range(5)];return m
def tri_(s,t=.02,mat='oak'):
    a=np.linspace(0,pi/2,14);p=[(-s/2,-s/2)]+[(-s/2+s*np.cos(x)*.99,-s/2+s*np.sin(x)*.99) for x in a];p=np.array(p);n=len(p);T_=np.column_stack([p[:,0],np.full(n,t),p[:,1]]);D=T_*[1,0,1];F=np.array([[0,i+1,i] for i in range(1,n-1)]);o=M();o.add(mat,T_,F,p);o.add(mat,D,F[:,::-1],p)
    i=np.arange(n);j=(i+1)%n;Q=np.concatenate([D[i],D[j],T_[j],T_[i]]);G=np.concatenate([np.stack([i,i+2*n,i+n],1),np.stack([i,i+3*n,i+2*n],1)]);V=Q[G.reshape(-1)];return o.add(mat,V,np.arange(len(V)).reshape(-1,3),V[:,[0,1]],N=flat(V,np.arange(len(V)).reshape(-1,3)))
def ladders():
    m=M()
    for s in(-1,1):B(m,'black',.022,1.85,.03,(s*.33,.91,-.19),rx=.0);T(m,'black',[(s*.33,0,.2),(s*.33,.9,.0),(s*.33,1.83,-.19)],.012)
    for i in range(5):y=.18+.37*i;d=.42-.065*i;B(m,'oak',.66,.022,d,(0,y,-.2+d/2),r=.003,uvrot=True)
    return m
def shoecab():m=M();B(m,'white',.75,1.05,.2,(0,.56,0),r=.004,seg=.15);[(B(m,'white',.73,.31,.018,(0,.215+.335*i,.106),r=.003,seg=.15),B(m,'brass',.12,.01,.016,(0,.345+.335*i,.12))) for i in range(3)];B(m,'black',.7,.04,.17,(0,.02,0));return m
def entryh():   # hall tree
    m=M();B(m,'white',1.0,.04,.42,(0,.45,0),r=.004);[B(m,'white',.03,1.9 if z<0 else .45,.03,(s*.485,.95 if z<0 else .225,z*.19),r=.004) for s in(-1,1) for z in(-1,1)];[B(m,'white',.94,.09,.018,(0,y,-.2),r=.003) for y in(.62,.74,.86,.98,1.1,1.22,1.34,1.46,1.58)];B(m,'white',1.02,.03,.3,(0,1.9,-.06),r=.004);B(m,'white',.94,.02,.38,(0,.14,0),r=.003);[hook1(m,-.36+.18*i,1.58,-.19,'black') for i in range(5)];return m
def umbst():m=M();L(m,'enamel',[(0,0),(.11,0),(.12,.01),(.12,.48),(.113,.48),(.112,.02),(0,.015)],n=40);[(tube(m,'black',curve([(x*.3,.03,z*.3),(x*.6,.5,z*.6),(x,.8,z)],5),.006),L(m,'cotton',[(0,0),(.012,.0),(.034,.42),(.012,.52)],(x*.4,.12,z*.4),c,16,rz=-x*.6,rx=z*.6),T(m,'oak',[(x,.8,z),(x*1.05,.86,z),(x*1.05+.035,.885,z),(x*1.05+.06,.85,z)],.009,k=6)) for x,z,c in((.05,.02,(.25,.3,.42)),(-.05,-.03,(.7,.3,.25)))];return m
# laundry, bath, dressing
def ironb():
    m=M();u,v,F=grid(30,6);x=(u-.5)*1.25;w=.19*np.sqrt(np.clip(1-np.clip((u-.62)/.38,0,1)**2.2,0.02,1))*np.clip(u/.02,.6,1);P=np.stack([x,0*x+.9,(v-.5)*2*w],1);m.add('cotton',np.concatenate([P,P-[0,.025,0]]),np.concatenate([F[:,::-1],F+len(P)]),np.concatenate([P[:,[0,2]]]*2));e=[P[i] for i in range(31)]+[P[6*31+30-i] for i in range(31)]+[P[0]];tube(m,'cotton',np.array(e)-[0,.0125,0],.0125,8);[T(m,'alu',[(s*.42,0,z*.17),(0,.45,z*.1),(-s*.36,.885,z*.06)],.011) for s in(-1,1) for z in(-1,1)];[T(m,'alu',[(s*.42,.0,-.17),(s*.42,.0,0),(s*.42,.0,.17)],.012) for s in(-1,1)];return m
def iron():m=M();u,v,F=grid(26,10);t=u*2*pi;r=np.where(np.cos(t)>0,1.0,.75);X=np.cos(t)*.14*np.where(np.cos(t)>0,1,.75);Z=np.sin(t)*.058*(1-.55*np.clip(np.cos(t),0,1)**1.5);k=1-.45*v**2;m.add('enamel',np.stack([X*k,.012+.065*v,Z*k],1),F[:,::-1],np.stack([u,v],1));m.add('steel',np.stack([X*1.03,v*.014,Z*1.03],1),F[:,::-1],np.stack([u,v],1));B(m,'enamel',.13,.02,.06,(-.01,.07,0),r=.009,rs=3);T(m,'enamel',[(.055,.075,0),(.04,.125,0),(-.05,.13,0),(-.085,.075,0)],.013,12,k=6);return m
def dryr():
    m=M();[T(m,'white',[(x*.55,0,s*.3),(x*.5,.55,0),(x*.55,1.02,-s*.3)],.01) for x in(-1,1) for s in(-1,1)];[tube(m,'white',[(-.55,1.02,z),(0,1.02,z),(.55,1.02,z)],.005,6) for z in np.linspace(-.3,.3,9)];
    for z,c in((-.225,(1,1,1)),(.075,(.75,.85,.92)),(.225,(.95,.85,.8))):u,v,F=grid(10,14);y=(v-.5)*2;P=np.stack([(u-.5)*.62-.1,1.028-np.abs(y)*.42+.0*u,z+np.tanh(y*9)*.012+.006*np.sin(u*14+y*4)*np.abs(y)],1);m.add('terry',np.concatenate([P,P-[0,.004,0]]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([u*.6,y*.4],1)]*2),c)
    return m
def lbask():m=K.cbin(.6,.28,.4,'plas');return m
def deterg():m=M();B(m,'plas',.18,.22,.1,(0,.112,0),r=.026,seg=.04,rs=4);cy(m,'plas',.032,.05,(-.03,.215,0),(1.2,.75,.2));T(m,'plas',[(.03,.21,0),(.075,.235,0),(.09,.17,0),(.08,.12,0)],.013,10,k=6);B(m,'card',.12,.1,.0015,(0,.1,.0505),(1.1,1.1,1.05));return m
def shampoo(C2=((1,1,1),(1,1,1))):m=M();[(B(m,'enamel',.065,h,.038,(x,h/2,0),C,r=.014,seg=.04,rs=4),cy(m,'plas',.018,.022,(x,h-.003,0),(1,1,1)),B(m,'card',.04,h*.35,.0012,(x,h*.5,.0193),(1.1,1.1,1.08))) for x,h,C in((-.042,.19,(1,1,1)),(.042,.17,(.88,.9,.92)))];return m
def soapd():m=M();L(m,'ceramic',[(0,0),(.05,0),(.062,.012),(.058,.013),(0,.006)],n=36);B(m,'plas',.07,.022,.045,(0,.02,0),(.93,.78,.74),r=.01,rs=4);return m
def tbrush():m=K.cup();[(tube(m,'plas',[(x*.4,.01,z*.4),(x*.8,.09,z*.8),(x*1.1,.165,z*1.1)],.0038,8,c),B(m,'cotton',.009,.012,.022,(x*1.1+.004,.165,z*1.1),(1.2,1.2,1.2),r=.002)) for x,z,c in((.028,.01,(.25,.6,.7)),(-.026,-.012,(.9,.4,.45)),(-.004,.03,(.95,.75,.25)))];return m
def scale_():m=M();B(m,'gloss',.3,.022,.3,(0,.018,0),r=.004);B(m,'gloss',.09,.001,.035,(0,.0296,-.1),(.03,.03,.035));[cy(m,'black',.014,.008,(x*.12,0,z*.12)) for x in(-1,1) for z in(-1,1)];return m
def tissue():m=M();B(m,'linen',.13,.13,.13,(0,.065,0),r=.006);u,v,F=grid(12,8);a=u*2*pi;r=.012+.035*v+.012*v*np.sin(a*4);P=np.stack([r*np.cos(a),.125+.07*v+.012*v*np.sin(a*3),r*np.sin(a)*.6],1);m.add('paper',np.concatenate([P,P*.98]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([u,v],1)]*2),(1.15,1.15,1.15));return m
def hairdr():m=M();cy(m,'enamel',.04,.17,(-.06,.045,0),r2=.03,rz=-pi/2);L(m,'black',[(0,0),(.034,0),(.041,.012),(.041,.02),(0,.02)],(-.075,.045,0),rz=-pi/2);T(m,'enamel',[(-.02,.04,.02),(-.015,.03,.09),(-.01,.025,.16)],.017,14,k=5);cy(m,'black',.031,.03,(.105,.045,0),rz=-pi/2);return m
def makeupo():
    m=M();[B(m,'clear',.28,.003,.17,(0,y,0)) for y in(.0015,.055,.11)];[B(m,'clear',.003,.17,.17,(x,.085,0)) for x in(-.14,.14)];[B(m,'clear',.28,.05,.003,(0,.03+.054*i,.085)) for i in range(2)];[S(m,'brass',.006,(0,.03+.054*i,.092),n=10) for i in range(2)];cs=((.75,.15,.2),(.85,.45,.45),(.55,.12,.25),(.9,.6,.55),(.7,.3,.3))
    for i in range(5):cy(m,'black',.0105,.045,(-.11+.03*i,.112,.05));cy(m,'brass',.0095,.012,(-.11+.03*i,.157,.05));cy(m,'plas',.0085,.02,(-.11+.03*i,.167,.05),cs[i])
    [(cy(m,'black',.0042,.13,(.06+.018*i,.112,-.02)),S(m,'teddy',.012,(.06+.018*i,.25,-.02),(.6,.45,.4),1.4,10)) for i in range(4)];cy(m,'gloss',.032,.012,(-.08,.112,-.04),(.05,.05,.055));B(m,'gloss',.1,.01,.06,(0,.035,0),(.06,.06,.065));return m
def polish():m=M();[(cy(m,'gloss',.0135,.032,((i%3-1)*.034,0,(i//3-.5)*.034),c,n=20),cy(m,'black',.008,.034,((i%3-1)*.034,.031,(i//3-.5)*.034),n=14)) for i,c in enumerate(((.8,.1,.2),(.93,.55,.6),(.35,.15,.4),(.2,.45,.6),(.95,.75,.55),(.15,.35,.3)))];return m
def perfume():m=M();B(m,'clear',.07,.085,.032,(0,.043,0),r=.008,rs=3);B(m,'plas',.058,.05,.02,(0,.032,0),(.95,.72,.55),r=.005);cy(m,'brass',.012,.012,(0,.085,0));B(m,'brass',.03,.028,.026,(0,.112,0),r=.003);return m
def jewel():
    m=M();cy(m,'walnut',.07,.015,(0,0,0),n=36);cy(m,'brass',.005,.3,(0,.012,0));[T(m,'brass',[(-w,y,0),(0,y+.012,0),(w,y,0)],.004) for w,y in((.11,.3),(.08,.2))];g=rnd(5)
    for x,l,c in((-.1,.13,'brass'),(-.06,.17,'gloss'),(.05,.19,'brass'),(.1,.15,'gloss')):a=np.linspace(0,2*pi,30);[S(m,c,.0035,(x+.013*np.sin(t),.297-l/2+l/2*np.cos(t),.004),(.8,.78,.74) if c=='gloss' else (1,1,1),n=6) for t in a]
    return m
def ringd():m=M();L(m,'ceramic',[(0,0),(.04,0),(.055,.014),(.052,.015),(0,.005)],n=32);L(m,'ceramic',[(.01,.004),(.008,.03),(.003,.055),(0,.057)],sm=3,n=16);[ring(m,'brass',.0095,.0014,(x,.007,z),n=24) for x,z in((.028,.01),(-.025,.018))];return m
def sneakers():
    m=M()
    for s in(-1,1):
        n=26;u,v,F=grid(n,16);z=(u-.5)*.28;wd=.036+.012*np.sin(np.clip(u*1.1,0,1)*pi)-.012*np.exp(-((u-.42)/.16)**2);wd=wd*np.sqrt(np.clip(1-(np.abs(u-.5)*2)**8,0.0,1));ht=np.interp(u,[0,.08,.3,.5,.72,.92,1],[.07,.098,.095,.078,.052,.04,.02]);a=v*pi;P=np.stack([np.cos(a)*wd*(1.0),.018+np.abs(np.sin(a))**.75*ht,z],1);o=M();o.add('canvas',P,F,np.stack([z,a*.05],1));so=curve([(0,.016,-.142),(.034,.016,-.125),(.036,.016,-.03),(.05,.016,.06),(.036,.016,.12),(0,.016,.143),(-.036,.016,.12),(-.05,.016,.06),(-.036,.016,-.03),(-.034,.016,-.125),(0,.016,-.142)],5);tube(o,'plas',so*[.88,1,.97],.015,10,(1.15,1.15,1.12));B(o,'plas',.075,.026,.24,(0,.013,0),(1.15,1.15,1.12),r=.01)
        o.add('black',*(lambda q:(q[0]*[.02,.004,.036]+[0,.108,-.078],q[1],q[0][:,:2]))(lathe([(0,1),(1,1),(1,0),(0,0)][::-1],24)));[tube(o,'cotton',[(-.022,.092-.011*i,-.028+.021*i),(0,.103-.012*i,-.026+.021*i),(.022,.092-.011*i,-.028+.021*i)],.0032,6,(1.25,1.25,1.22)) for i in range(4)];m.merge(o,(s*.058,0,.01*s),ry=s*.06)
    return m
def backp():
    m=M();B(m,'canvas',.3,.42,.15,(0,.215,0),r=.065,seg=.04,puff=.018,wr=.006,rs=4);B(m,'canvas',.23,.2,.06,(0,.14,.09),r=.027,seg=.04,puff=.012,wr=.004,rs=4);T(m,'black',[(-.11,.2,.106),(-.08,.236,.11),(.08,.236,.11),(.11,.2,.106)],.003,k=6);T(m,'black',curve([(-.148,.2,.02),(-.12,.38,.03),(0,.435,.035),(.12,.38,.03),(.148,.2,.02)],6),.0035);T(m,'canvas',[(-.035,.42,-.03),(-.03,.475,-.04),(.03,.475,-.04),(.035,.42,-.03)],.007,k=6);[T(m,'canvas',[(s*.06,.41,-.07),(s*.08,.36,-.12),(s*.1,.2,-.12),(s*.11,.05,-.075)],.013,k=6) for s in(-1,1)];return m
def handbag():m=M();B(m,'leather',.28,.2,.11,(0,.1,0),r=.025,seg=.05,puff=.008,rs=4);B(m,'leather',.285,.11,.012,(0,.15,.058),r=.006,rs=2);B(m,'brass',.035,.025,.008,(0,.105,.066));[T(m,'leather',[(-.08,.19,z),(-.07,.3,z*.6),(.07,.3,z*.6),(.08,.19,z)],.006,k=8) for z in(-.03,.03)];return m
def cap():m=M();P,F,U=lathe([(.093*np.sin(a)**.8,.1*np.cos(a)) for a in np.linspace(pi/2,0,16)][::1],40);P=P*[1,1.1,1.12];m.add('canvas',P,F,U).add('canvas',P*.97,F[:,::-1],U);u,v,F=grid(22,8);a=(u-.5)*1.9;r=.094+.075*v*np.cos(a*1.25)**.8;P=np.stack([r*np.sin(a)*.94,.006-.02*v**2+.012*np.cos(a*1.3)*1-.01,r*np.cos(a)*1.12-.002],1);m.add('canvas',np.concatenate([P+[0,.002,0],P-[0,.002,0]]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([P[:,[0,2]]]*2));S(m,'canvas',.008,(0,.1,0),sy=.6,n=12);return m
def dress():
    m=M();u,v,F=grid(56,34);a=u*2*pi;w=np.interp(v,[0,.06,.28,.36,1],[.13,.17,.15,.13,.30]);d=np.interp(v,[0,.3,1],[.05,.075,.13]);f=1+np.clip(v-.34,0,1)*.16*np.sin(a*9);m.add('cotton',np.stack([w*np.sin(a)*f,-.05-v*.95,.075+d*np.cos(a)*f],1),F[:,::-1],np.stack([u,v],1));[tube(m,'cotton',curve([(s*.1,-.055,.1),(s*.085,.01,.075),(s*.1,-.055,.05)],6),.006) for s in(-1,1)];T(m,'cotton',[(.132*np.cos(t),-.395,.075+.08*np.sin(t)) for t in np.linspace(0,2*pi,30)],.008,C=(.75,.75,.75));T(m,'oak',[(-.13,-.045,.075),(0,.0,.075),(.13,-.045,.075)],.006,k=6);T(m,'alu',[(0,0,.075),(0,.035,.075),(.012,.055,.06),(0,.07,.03),(0,.06,.01)],.002,k=6);return m
def uboxb():m=M();B(m,'linen',.9,.17,.45,(0,.085,0),r=.012,seg=.1,puff=.004);B(m,'clear',.78,.002,.33,(0,.1715,0));T(m,'black',[(-.42,.172,.2),(0,.172,.205),(.42,.172,.2)],.003);T(m,'linen',[(-.08,.09,.226),(0,.075,.245),(.08,.09,.226)],.008,k=5);return m
def hangorg():
    m=M();[B(m,'linen',.3,.012,.3,(0,-.12-.23*i,0),r=.003) for i in range(6)];[B(m,'linen',.006,1.16,.3,(s*.15,-.695,0),r=.002) for s in(-1,1)];B(m,'linen',.3,1.16,.006,(0,-.695,-.15),r=.002);[T(m,'alu',[(s*.05,-.1,0),(s*.05,-.03,0),(s*.05,.0,-.0)],.004) for s in(-1,1)];return m
def deskorg():
    m=M();B(m,'bamboo',.34,.01,.2,(0,.005,0),uvrot=True);[B(m,'bamboo',.008,.13,.2,(x,.065,0)) for x in(-.166,-.03,.166)];B(m,'bamboo',.34,.13,.008,(0,.065,-.096),uvrot=True);B(m,'bamboo',.19,.008,.19,(.068,.07,0),uvrot=True);B(m,'bamboo',.14,.06,.008,(-.098,.03,.096));B(m,'bamboo',.186,.05,.012,(.068,.037,.096),uvrot=True);S(m,'brass',.007,(.068,.037,.107),n=10);return m
def cork():
    m=M();K.B(m,'cork',.86,.56,.01,(0,0,.006),r=.002,seg=.3);[K.B(m,'oak',.9,.03,.022,(0,s*.285,.011),r=.003,uvrot=True) for s in(-1,1)];[K.B(m,'oak',.03,.6,.022,(s*.435,0,.011),r=.003) for s in(-1,1)];g=rnd(3)
    for x,y,w,h,mt,c in((-.27,.1,.16,.2,'paper',(1.1,1.1,1.08)),(-.07,.12,.12,.12,'card',(1.2,1.05,.4)),(.1,.02,.2,.14,'pic_sea',None),(.29,.1,.13,.18,'pic_tree',None),(-.2,-.14,.12,.12,'card',(.6,.9,1.1)),(.02,-.16,.14,.1,'card',(1.2,.75,.75)),(.27,-.13,.16,.16,'paper',(1.1,1.1,1.08))):quad(m,mt,w,h,(x,y,.0125),c or (1,1,1),uv=1);S(m,'gloss',.006,(x,y+h/2-.012,.016),[(.8,.1,.1),(.1,.3,.7),(.95,.7,.1)][g.randint(3)],n=10)
    return m
def wboard():m=M();B(m,'gloss',1.1,.72,.01,(0,0,.006),(.93,.94,.94));[B(m,'alu',1.14,.02,.02,(0,s*.365,.01)) for s in(-1,1)];[B(m,'alu',.02,.74,.02,(s*.56,0,.01)) for s in(-1,1)];B(m,'alu',.4,.012,.06,(0,-.375,.035));[cy(m,'plas',.008,.12,(x,-.36,.04),c,rz=-pi/2,n=14) for x,c in((-.15,(.8,.1,.1)),(.0,(.1,.2,.7)))];[T(m,'plas',[(-.4+.1*i,.2-.12*j,.0125),(-.36+.1*i,.215-.12*j,.0125),(-.33+.1*i,.2-.12*j,.0125)],.0022,5,[(.1,.2,.7),(.8,.1,.1)][j%2]) for j in range(3) for i in range(6-j*2)];return m
def calend():
    m=M();quad(m,'paper',.34,.5,(0,0,.003),(1.1,1.1,1.08));quad(m,'pic_forest',.32,.21,(0,.125,.0042),uv=1);[quad(m,'card',.03,.022,(-.135+.045*i,-.04-.042*j,.0042),(1.08,1.05,1.0) if (i+j*7)%5 else (1.1,.8,.7)) for i in range(7) for j in range(5)];cy(m,'black',.005,.34,(-.17,.25,.006),rz=-pi/2,n=10);return m
def ptray():m=M();[(B(m,'black',.25,.004,.32,(0,.01+.075*i,0)),B(m,'black',.25,.035,.004,(0,.025+.075*i,-.16)),[B(m,'black',.004,.035,.32,(s*.125,.025+.075*i,0)) for s in(-1,1)],B(m,'paper',.21,.012,.297,(0,.02+.075*i,.01),(1.1,1.1,1.08))) for i in range(3)];[cy(m,'black',.005,.19,(x*.12,0,z*.15),n=10) for x in(-1,1) for z in(-1,1)];return m
def hourg():m=M();[cy(m,'walnut',.045,.012,(0,y,0),n=36) for y in(0,.168)];L(m,'clear',[(.0,.012),(.036,.02),(.034,.06),(.005,.09),(.034,.12),(.036,.16),(0,.168)],sm=5);L(m,'grain',[(0,.014),(.032,.02),(.026,.045),(0,.062)],C=(.85,.68,.45));[cy(m,'walnut',.004,.16,(.038*np.cos(a),.01,.038*np.sin(a)),n=10) for a in(0,2.09,4.19)];return m
def diffus():m=M();L(m,'ceramic',[(0,0),(.05,0),(.058,.03),(.045,.09),(.018,.14),(.012,.16)],sm=5,n=40);return m
def reedd():m=M();vase(m,.035,.1);[tube(m,'oak',[(-x*.3,.01,-z*.3),(x*.3,.13,z*.3),(x,.25,z)],.0014,5) for x,z in((.04,.01),(-.03,.03),(.01,-.045),(-.045,-.015),(.02,.045))];return m
def photof():m=M();o=M();[B(o,'brass',.16,.01,.012,(0,s*.1,0)) for s in(-1,1)];[B(o,'brass',.01,.21,.012,(s*.075,0,0)) for s in(-1,1)];quad(o,'pic_sea',.145,.195,(0,0,.003),uv=1);B(o,'black',.145,.195,.004,(0,0,-.002));m.merge(o,(0,.105,0),rx=-.18);T(m,'black',[(0,.1,-.012),(0,.05,-.04),(0,0,-.075)],.004);return m
def gallery():   # four frames at once
    m=M();[m.merge(K.frame(w,h,p,f,.04),(x,y,0)) for x,y,w,h,p,f in((-.36,.19,.5,.4,'pic_sea','oak'),(.2,.24,.34,.46,'pic_tree','black'),(-.26,-.26,.34,.42,'pic_hills','black'),(.24,-.24,.5,.38,'pic_forest','oak'))];return m
def abstr(k):
    m=M();w,h=(.8,1.0);[B(m,'oak',.025,h,.035,(s*(w/2-.012),0,.0175)) for s in(-1,1)];[B(m,'oak',w,.025,.035,(0,s*(h/2-.012),.0175),uvrot=True) for s in(-1,1)];quad(m,'pic_art%d'%k,w-.05,h-.05,(0,0,.02),uv=1);return m
def tapes():
    m=M();u,v,F=grid(60,50);x=(u-.5)*.8;y=-v*1.0-.25*(1-np.abs(u*2-1))*v;P=np.stack([x,y+.55,.012+.006*np.sin(x*40)],1);w=np.floor(v*9).astype(int);C=np.array([(1,.95,.86),(.78,.45,.32),(1,.95,.86),(.85,.66,.36),(1,.95,.86),(.45,.52,.45)])[w%6];m.add('knit',P,F[:,::-1],np.stack([x,y],1),C);tube(m,'oak',[(-.46,.56,.012),(0,.56,.012),(.46,.56,.012)],.011);[T(m,'knit',[(-.4+.8*i/22,-.45-.25*(1-abs(i/11-1)),.012),(-.4+.8*i/22,-.54-.25*(1-abs(i/11-1)),.013),(-.4+.8*i/22,-.62-.25*(1-abs(i/11-1)),.012)],.007,6,(1,.95,.86)) for i in range(23)];return m
def keyrack():m=K.hookrail(4,.34);B(m,'oak',.36,.015,.08,(0,.05,.04),r=.002,uvrot=True);[(ring(m,'brass',.013,.0015,(x,-.035,.055),rx=pi/2,n=20),B(m,'alu',.012,.045,.003,(x+.004,-.07,.055),r=.001)) for x in(-.1275,.0425)];return m
def wineless():return None
def spray():m=M();B(m,'plas',.09,.17,.055,(0,.085,0),r=.022,rs=4);cy(m,'plas',.014,.04,(0,.165,0),(1.2,1.2,1.2));B(m,'plas',.035,.035,.09,(0,.222,.015),(1.2,1.2,1.2),r=.01,rs=3);return m
def vacuum():m=M();cy(m,'enamel',.05,.22,(0,.86,0),n=30);cy(m,'clear',.055,.16,(0,.72,.03));cy(m,'alu',.017,.7,(0,.08,0));B(m,'black',.25,.06,.1,(0,.03,.03),r=.02,rs=3);T(m,'black',[(0,1.06,0),(0,1.12,-.07),(0,1.0,-.12),(0,.9,-.06)],.016,k=6);return m
def nstool():m=M();cy(m,'oak',.17,.03,(0,.43,0),n=44);[T(m,'oak',[(.17*np.cos(a),0,.17*np.sin(a)),(.14*np.cos(a),.22,.14*np.sin(a)),(.11*np.cos(a),.435,.11*np.sin(a))],.014) for a in np.arange(4)*pi/2+.78];return m
def nest():m=M();[(cy(m,'white',r,.02,(x,h,z),n=52),[T(m,'brass',[(x+r*.8*np.cos(a),0,z+r*.8*np.sin(a)),(x+r*.75*np.cos(a),h/2,z+r*.75*np.sin(a)),(x+r*.7*np.cos(a),h+.004,z+r*.7*np.sin(a))],.008) for a in(.5,2.6,4.7)]) for r,h,x,z in((.34,.42,-.1,0),(.23,.34,.3,.14))];return m
def acryl():m=M();P,F,U=box(1.0,.02,.5,r=.01,seg=.3);m.add('clear',P+[0,.39,0],F,U);[B(m,'clear',.02,.39,.5,(s*.49,.195,0),r=.008) for s in(-1,1)];return m
def exdt():   # long farmhouse table
    m=M();B(m,'oak',2.3,.045,.95,(0,.735,0),r=.005,seg=.2,uvrot=True);[(B(m,'white',.09,.7,.09,(x*1.03,.35,z*.38),r=.008)) for x in(-1,1) for z in(-1,1)];[B(m,'white',2.0,.1,.025,(0,.66,z*.38)) for z in(-1,1)];[B(m,'white',.025,.1,.72,(x*1.03,.66,0)) for x in(-1,1)];return m
def dbench():m=M();B(m,'oak',1.7,.04,.34,(0,.44,0),r=.005,uvrot=True);[B(m,'white',.06,.42,.3,(s*.72,.21,0),r=.006) for s in(-1,1)];B(m,'white',1.4,.06,.025,(0,.2,0));return m
def bistro():m=M();cy(m,'stone',.35,.022,(0,.72,0),n=56);cy(m,'black',.022,.71,(0,.012,0));cy(m,'black',.2,.014,(0,0,0),n=44);return m
def sdesk():m=M();B(m,'oak',1.4,.028,.7,(0,.744,0),r=.005,uvrot=True);[(B(m,'white',.07,.7,.05,(s*.5,.37,0)),B(m,'white',.07,.025,.62,(s*.5,.0125,0))) for s in(-1,1)];B(m,'white',.95,.04,.06,(0,.7,0));B(m,'black',.09,.012,.03,(.55,.724,.33));return m
def makeseat():m=M();cy(m,'velvet',.19,.1,(0,.38,0),n=44);L(m,'velvet',[(0,0),(.17,0),(.195,.03),(.19,.07),(.15,.09),(0,.095)],(0,.39,0),sm=4,n=44);[T(m,'brass',[(.19*np.cos(a),0,.19*np.sin(a)),(.17*np.cos(a),.2,.17*np.sin(a)),(.15*np.cos(a),.39,.15*np.sin(a))],.008) for a in np.arange(4)*pi/2+.78];return m
def toychest():m=M();B(m,'white',.8,.4,.42,(0,.22,0),r=.006,seg=.12);B(m,'oak',.84,.03,.46,(0,.44,0),r=.005,uvrot=True);B(m,'black',.76,.03,.38,(0,.015,0));B(m,'brass',.1,.012,.014,(0,.36,.218));return m
def cubby():
    m=K.shelfunit(1.2,.85,.36,3,2,'white');[B(m,'linen',.35,.34,.3,(-.392+.392*i,.215,.015),c,r=.012,rs=2) for i,c in enumerate(((1,1,1),(1,1,1),(1,1,1)))];[ring(m,'brass',.022,.004,(-.392+.392*i,.25,.17),rx=pi/2,n=24) for i in range(3)];return m
def skateb():
    m=M();u,v,F=grid(40,10);z=(u-.5)*.78;w=.1*np.sqrt(np.clip(1-np.clip((np.abs(u-.5)-.36)/.14,0,1)**2,0.01,1));P=np.stack([(v-.5)*2*w,.095+.045*np.clip((np.abs(u-.5)-.33)/.17,0,1)**1.5+.006*(2*v-1)**2,z],1);m.add('black',P+[0,.004,0],F,P[:,[0,2]]);m.add('enamel',P-[0,.004,0],F[:,::-1],P[:,[0,2]]);e=np.concatenate([P.reshape(11,41,3)[0],P.reshape(11,41,3)[-1][::-1],P[:1]]);tube(m,'oak',e,.0045,6)
    for s in(-1,1):B(m,'alu',.04,.035,.05,(0,.07,s*.24));[(lambda o:m.merge(o,(x*.075,.027,s*.24)))(cyl(M(),'plas',.027,.034,(-.017,0,0),n=22,C=(1.05,1.0,.85),rz=-pi/2)) for x in(-1,1)];tube(m,'alu',[(-.09,.027,s*.24),(0,.027,s*.24),(.09,.027,s*.24)],.004)
    return m
def basketb():
    m=M();P,F,U=lathe([(.12*np.sin(a),-.12*np.cos(a)) for a in np.linspace(0,pi,40)],64);m.add('grain',P+[0,.12,0],F,U,(1.15,.42,.12));[ring(m,'black',.1202,.0018,(0,.12,0),rx=r,n=60,q=5) for r in(0,pi/2)];o=M();ring(o,'black',.1202,.0018,(0,0,0),rx=pi/2,n=60,q=5);m.merge(o,(0,.12,0),ry=pi/2);return m
def yogam():m=M();a=np.linspace(0,7*pi,90);r=.02+.045*a/a.max();p=np.stack([0*a,.066+r*np.sin(a),r*np.cos(a)],1);u,v,F=grid(89,1);i=np.round(u*89).astype(int);P=p[i]+np.stack([(v-.5)*.61,0*v,0*v],1);n=np.stack([0*a,np.sin(a),np.cos(a)],1)[i]*.0025;m.add('plas',np.concatenate([P+n,P-n]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([u,v],1)]*2));return m
def dumbb():m=M();[(lambda x:m.merge(cyl(cyl(cyl(M(),'steel',.014,.13,(-.065,0,0),rz=-pi/2),'plas',.045,.055,(-.12,0,0),n=6,rz=-pi/2),'plas',.045,.055,(.065,0,0),n=6,rz=-pi/2),(0,.041,x)))(z) for z in(-.07,.07)];return m
def paintset():m=M();B(m,'white',.24,.014,.12,(0,.007,0),r=.005);[cy(m,'gloss',.013,.004,(-.09+.036*(i%6),.0125,-.025+.045*(i//6)),c,n=18) for i,c in enumerate(((.85,.1,.1),(.95,.45,.1),(.97,.82,.15),(.3,.65,.25),(.1,.5,.45),(.15,.45,.8),(.15,.2,.55),(.45,.2,.6),(.9,.45,.6),(.4,.22,.12),(.05,.05,.05),(.95,.95,.95)))];tube(m,'oak',[(-.1,.02,.055),(0,.019,.06),(.09,.018,.055)],.003,8);return m
def bookend():m=M();[(B(m,'stone',.05,.16,.1,(s*.16,.08,0)),B(m,'stone',.09,.02,.1,(s*.13,.01,0))) for s in(-1,1)];m.merge(K.booksrow(7,6),(0,.02,0),k=.92);return m
# ---------- rugs: every one comes in several sizes
def rugn(w,d,mat,pic=None,fr=False,round_=False,th=.012,rep=None):
    if not pic and round_:return K.rug(w,d,mat,True)
    if not pic:return K.rug(w,d,mat)
    m=M();n=48;h=th
    if round_:
        P,F,U=lathe([(0,0),(w/2,0),(w/2,.004),(w/2-.004,h-.002),(w/2-.012,h),(w/4,h),(0,h)],96);U=P[:,[0,2]]/w+.5 if rep is None else P[:,[0,2]]/rep;return m.add(pic,P,F,U)
    long=w>=d*1.05
    if rep is None:   # whole picture; a runner repeats the middle
        k=d/1.0;pw=1.5*k;x=np.array([0,.02,.98,1.]);
        if w>1.9*d:
            b=.25*pw;mid=w-2*b;s=max(1,int(round(mid/(.5*pw))));s+=1-s%2;xs=[0,b]+[b+mid*(i+1)/s for i in range(s)]+[w];us=[0,.25]+[.75 if i%2==0 else .25 for i in range(s)]+[1]
        else:xs=[0,w];us=[0,1]
        X=np.interp(np.linspace(0,1,61),np.linspace(0,1,len(xs)),xs);X=np.unique(np.round(np.concatenate([np.linspace(0,w,40),xs]),6));Ux=np.interp(X,xs,us);V=np.linspace(0,1,9);
    else:X=np.linspace(0,w,max(3,int(w/.1)));Ux=X/rep;V=np.linspace(0,1,9)
    A,Bv=np.meshgrid(X,V);Uu,_=np.meshgrid(Ux,V);_,_,F=grid(len(X)-1,8);F=F[:,::-1];vv=Bv.ravel() if rep is None else Bv.ravel()*d/rep;P=np.stack([A.ravel()-w/2,np.full(A.size,h),(Bv.ravel()-.5)*d],1);UV=np.stack([Uu.ravel(),vv],1);m.add(pic,P,F,UV)
    e=lambda a,b,ua,ub:(lambda t:m.add(pic,np.concatenate([a+(b-a)*t,(a+(b-a)*t)*[1,0,1]]),grid(20,1)[2][:,::-1],np.concatenate([ua+(ub-ua)*t]*2)))(np.linspace(0,1,21)[:,None])
    a,b,c,q=[np.array([x*w/2,h,z*d/2]) for x,z in((-1,1),(1,1),(1,-1),(-1,-1))];g=np.array;u1=Ux[-1];v1=vv.max();e(a,b,g([.004,v1*.996]),g([u1*.996,v1*.996]));e(b,c,g([u1*.996,v1]),g([u1*.996,0.]));e(c,q,g([u1,.004]),g([0,.004]));e(q,a,g([.004,0]),g([.004,v1]))
    if fr:
        r=rnd(3)
        for s in(-1,1):
            for z in np.arange(-d/2+.01,d/2,.022):j=.008*r.randn();tube(m,'cotton',[(s*w/2,h*.6,z),(s*(w/2+.03),.005,z+j*.5),(s*(w/2+.065),.004,z+j)],.0032,4,(.93,.87,.75))
    return m
RS=[('Small','1',1.5,1.0),('Medium','2',2.1,1.4),('Large','',3.0,2.0),('Extra large','4',3.9,2.6),('Runner','5',2.4,.76)]
RC=[('Small','1',1.2),('Medium','2',1.6),('Large','',2.0),('Extra large','4',2.7)]
TED=['#eee6d8','#b9a68c','#8a8f86','#c9a7a0','#6c625a','#55657a'];RT=['#4a5a6a','#7d4a45','#5d7468','#3b3a3a','#b08a54','#8a7a94','#6d7f92','#a9a39b']
RUGS=[('rugw','Wool rug','carpet floor','teddy',None,0,0,None,TED),('rugj','Jute rug','carpet floor natural beach','jute',None,0,0,None,None),('rugr','Round rug','carpet floor circle','teddy',None,0,1,None,TED),
('rugpr','Red Persian rug','carpet floor oriental antique','',"pic_rugpr",1,0,None,None),('rugpb','Blue Persian rug','carpet floor oriental antique','','pic_rugpb',1,0,None,None),('rugpc','Cream Persian rug','carpet floor oriental faded','','pic_rugpc',1,0,None,None),
('rugm','Moroccan diamond rug','carpet floor boho trellis','','pic_rugm',1,0,1.0,RT),('rugs','Striped rug','carpet floor stripes beach','','pic_rugs',1,0,.6,RT),('rugc','Checkerboard rug','carpet floor checked','','pic_rugc',0,0,.8,RT),('rugg','Geometric rug','carpet floor lines','','pic_rugg',0,0,1.2,RT),('rugb','Bordered rug','carpet floor sisal edge','','pic_rugb',0,0,None,RT),
('rugrb','Round braided rug','carpet floor circle farmhouse','','pic_rugrb',0,1,None,None),('rugrm','Round medallion rug','carpet floor circle oriental','','pic_rugrm',0,1,None,RT),('rugsun','Round sun rug','carpet floor circle kids','','pic_rugsun',0,1,None,None),('rugar','Overlapping arcs rug','carpet floor art deco 1930s modern','','pic_rugar',0,0,None,None),('rugdr','Round stepped-fan rug','carpet floor circle art deco 1930s','','pic_rugdr',0,1,None,None),('rughk','Hooked rug with a flower basket','carpet floor folk farmhouse 1830s','','pic_rughk',0,0,None,None),('rugwr','Wreath parlor rug','carpet floor federal empire 1830s laurel','','pic_rugwr',0,0,None,None),('rugro','Rose border rug','carpet floor squares glasgow','','pic_rugro',0,0,None,None),('rugsk','Squares and roses rug','carpet floor purple glasgow runner','','pic_rugsk',0,0,None,None),('rugrr','Rag stripe rug','carpet floor woven cottage new orleans','','pic_rugrr',1,0,None,None),('rugmg','Magnolia parlor rug','carpet floor flowers victorian new orleans','','pic_rugmg',1,0,None,None),('rugsq','Prairie squares and lines rug','carpet floor geometric art glass oak','','pic_rugsq',1,0,None,None),('rugtg','Tall grass rug','carpet floor green stems squares','','pic_rugtg',1,0,None,None),('rugcf','Collage of shapes rug','carpet floor postmodern 1980s colorful','','pic_rugcf',0,0,None,None),('rugpz','Round pie and checks rug','carpet floor circle postmodern 1980s colorful','','pic_rugpz',0,1,None,None)]
def rugitems():
    o=[]
    for id,n,wd,mat,pic,fr,rd,rep,t in RUGS:
        for z in(RC if rd else RS):
            s=z[1];w=z[2];d=w if rd else z[3];o.append((id+s,n if not s else '',wd if not s else '','f','Rugs',O(rugn,w=w,d=d,mat=mat,pic=pic,fr=bool(fr),round_=bool(rd),rep=rep),t))
    return o
ZS={r[0]:[[z[0],r[0]+z[1]] for z in(RC if r[6] else RS)] for r in RUGS}
# ---------- the list
FA=['#d9d2c5','#8f9a8b','#6d7f92','#3c4757','#b98b7a','#a9a39b','#57524e','#c9a66b','#7d4a45','#efece6'];VE=['#2f5d56','#7d3f4a','#2f4468','#b38a45','#777b80','#c79a96'];WO=['#ffffff','#2b2c2e','#8d9a8c','#46566b','#d8cfc0'];EN=['#f4f2ec','#c3cbbd','#b9ccd3','#e0a893','#a85a48','#26374a','#35373a','#d9b46c'];CE=['#ffffff','#a9b3a4','#c9a08c','#7d8ea3','#4a4a4c','#d9c39a']
LT,FD,DI,KT,PL,ST,TB,SE,BD,EL,BA,OR,TH,WA,LI,SO,KD=('Lamps','Food','Dishes','Kitchen','Plants','Storage','Tables','Seating','Beds','Electronics','Bathroom','Organizers','Stuff','Wall art','Little things','Soft things','Kids')
c1,c2,c3,c4,c5=MIXC
KIT2=[
('fan3','Modern ceiling fan','fan three blades light','c',LT,O(fanx),['#ffffff','#3b3a3a','#b08a5e','#d8cfc0']),('fan5','Wood ceiling fan','fan five blades light','c',LT,O(fanx,n=5,mat='walnut',hub='brass'),None),('fanbl','Black ceiling fan','fan propeller industrial','c',LT,O(fanx,n=3,mat='black',hub='black',light=False,R=.72,w=.15),None),('fanrat','Palm leaf ceiling fan','fan tropical beach rattan woven','c',LT,O(fanx,n=5,mat='rattan',hub='brass',w=.24,light=False),None),
('flush','Flush ceiling light','light round dome','c',LT,flush,None),('drump','Drum pendant','light ceiling hanging shade','c',LT,drump,EN),('linear','Linear globe light','light ceiling hanging kitchen island dining','c',LT,linear,None),('cluster','Glass globe cluster','light ceiling hanging pendant','c',LT,cluster,None),('sputnik','Starburst chandelier','light ceiling hanging brass gold retro','c',LT,sputnik,None),('track','Track lighting','light ceiling spotlights','c',LT,track,None),('paperl','Paper lantern','light ceiling hanging round','c',LT,paperl,None),('cage','Cage pendant','light ceiling hanging industrial','c',LT,cage,None),('wheel','Wagon wheel chandelier','light ceiling hanging farmhouse candles','c',LT,farmch,None),
('sconf','Shaded wall sconce','light wall lamp brass','w',LT,O(sconce,k=0),EN),('sconb','Globe wall sconce','light wall lamp bathroom brass','w',LT,O(sconce,k=1),None),('sconu','Up and down wall light','light wall lamp black','w',LT,O(sconce,k=2),None),('picl','Picture light','light wall lamp art','w',LT,picl,None),('strings','String lights','light wall fairy hanging bedroom','w',LT,strings,None),('ledst','LED light strip','light wall neon purple','w',LT,ledstrip,None),('neonh','Neon heart','light wall sign pink','w',LT,O(neon,k='heart'),None),('neonm','Neon moon','light wall sign yellow','w',LT,O(neon,k='moon'),None),('neonw','Neon waves','light wall sign blue beach','w',LT,O(neon,k='wave'),None),
('mushl','Mushroom lamp','light table bedside retro','f',LT,mushroom,CE),('tripod','Tripod floor lamp','light standing wood','f',LT,tripod,None),('torch','Uplight floor lamp','light standing torchiere','f',LT,torch,None),('globefl','Globe floor lamp','light standing ball','f',LT,globefl,None),('banker','Banker lamp','light desk green library','f',LT,banker,None),('tiff','Stained glass lamp','light table colorful','f',LT,tiffany,None),('lava','Blob lamp','light table retro','f',LT,lava,None),('moonl','Moon lamp','light table night','f',LT,moonl,None),('lantn','Lantern','light candle table outdoor','f',LT,lantern,None),
('eggs','Carton of eggs','refrigerator breakfast','f',FD,eggs,None),('milkj','Gallon of milk','refrigerator dairy drink','f',FD,jug,None),('oj','Orange juice','refrigerator drink carton','f',FD,O(carton,c=(.95,.52,.1),c2=(.97,.95,.88)),None),('almond','Almond milk','refrigerator drink carton','f',FD,O(carton,c=(.55,.72,.8),c2=(.97,.95,.9),h=.24),None),('butter','Butter dish','refrigerator dairy','f',FD,butter,None),('chees','Cheese wedge','refrigerator dairy','f',FD,cheese,None),('yogs','Yogurt cups','refrigerator dairy snack','f',FD,yog,None),('leftov','Leftovers container','refrigerator pasta','f',FD,leftov,None),('icec','Pint of ice cream','freezer dessert','f',FD,O(icec,c=(.93,.55,.65)),None),('icec2','Chocolate ice cream','freezer dessert','f',FD,O(icec,c=(.36,.2,.13)),None),('peasf','Frozen peas','freezer vegetables bag','f',FD,O(crisp,c=(.15,.45,.2),c2=(.35,.65,.25),w=.17,h=.21,d=.045),None),('fpizza','Frozen pizza','freezer box','f',FD,O(cart,w=.3,h=.3,d=.04,c=(.7,.13,.1),c2=(.95,.88,.7),c3=(.9,.62,.2)),None),
('soda1','Cola can','refrigerator drink soda','f',FD,O(soda,c=(.10,.34,.42)),None),('soda6','Six pack of soda','refrigerator drink cans','f',FD,O(sodas,c=(.1,.45,.35)),None),('spark','Sparkling water cans','refrigerator drink soda','f',FD,O(sodas,c=(.9,.55,.6)),None),('waterb','Bottled water','refrigerator drink','f',FD,lambda:btl([(0,0),(.03,0),(.032,.01),(.031,.13),(.028,.16),(.013,.195),(.012,.205)],'clear',(1,1,1),(.014,.016),(.2,.45,.8),(.0322,.075,.05),(.45,.7,.9)),None),('ketch','Ketchup','refrigerator condiment','f',FD,lambda:btl([(0,0),(.032,0),(.034,.02),(.031,.1),(.022,.155),(.013,.17)],'plas',(.70,.05,.04),(.016,.03),(.95,.95,.93),(.0345,.04,.05),(.95,.93,.88)),None),('must','Mustard','refrigerator condiment','f',FD,lambda:btl([(0,0),(.028,0),(.03,.02),(.03,.1),(.018,.135),(.011,.145)],'plas',(.93,.67,.08),(.012,.035),(.93,.67,.08),(.0305,.035,.045),(.75,.15,.1)),None),('mayo','Mayonnaise','refrigerator condiment jar','f',FD,lambda:btl([(0,0),(.04,0),(.043,.01),(.043,.1),(.034,.118),(.033,.125)],'plas',(.93,.91,.84),(.038,.022),(.12,.3,.6),(.0435,.03,.05),(.15,.35,.68)),None),('sriracha','Hot sauce','refrigerator condiment','f',FD,lambda:btl([(0,0),(.026,0),(.028,.01),(.028,.13),(.016,.165),(.011,.175)],'plas',(.80,.30,.05),(.012,.04),(.10,.09,.08),(.0295,.03,.09),(.96,.90,.74)),None),('syrup','Maple syrup','breakfast pantry condiment','f',FD,lambda:btl([(0,0),(.034,0),(.036,.01),(.034,.1),(.016,.145),(.013,.17)],'gloss',(.22,.08,.02),(.016,.02),(.85,.82,.7),(.0365,.035,.05),(.93,.88,.75)),None),('oliveo','Olive oil','pantry cooking bottle','f',FD,lambda:btl([(0,0),(.034,0),(.035,.01),(.035,.17),(.015,.22),(.013,.265)],'gloss',(.13,.17,.03),(.015,.025),(.1,.1,.08),(.0355,.05,.08),(.95,.92,.8)),None),('honey','Honey jar','pantry breakfast','f',FD,lambda:btl([(0,0),(.034,0),(.038,.015),(.038,.07),(.03,.088),(.029,.094)],'gloss',(.85,.45,.05),(.033,.02),(.9,.75,.35),(.0385,.025,.035),(.97,.93,.8)),None),('jam','Strawberry jam','pantry breakfast jar','f',FD,lambda:btl([(0,0),(.032,0),(.035,.01),(.035,.075),(.029,.09),(.028,.095)],'gloss',(.55,.03,.05),(.032,.016),(.9,.9,.86),(.0355,.025,.035),(.97,.95,.9)),None),('pbut','Peanut butter','pantry jar lunch','f',FD,lambda:btl([(0,0),(.037,0),(.039,.01),(.039,.1),(.035,.112),(.034,.115)],'plas',(.62,.38,.16),(.038,.022),(.8,.15,.1),(.0395,.025,.055),(.95,.75,.2)),None),('pickl','Pickles','refrigerator jar','f',FD,lambda:btl([(0,0),(.04,0),(.044,.015),(.044,.1),(.034,.12),(.033,.125)],'gloss',(.28,.36,.09),(.036,.018),(.85,.8,.3),(.0445,.03,.05),(.95,.95,.85)),None),
('bread','Loaf of bread','pantry bakery breakfast','f',FD,bread,None),('bagel','Bagels','pantry bakery breakfast','f',FD,bagels,None),('donut','Plate of donuts','dessert bakery sweets','f',FD,donuts,None),('cupck','Cupcakes','dessert bakery sweets','f',FD,cupc,None),('bdayc','Birthday cake','dessert party candles sweets','f',FD,bday,None),('cooki','Plate of cookies','dessert bakery sweets chocolate chip','f',FD,cookies,None),('pizza','Pizza','dinner box','f',FD,pizza,None),('salad','Salad bowl','dinner vegetables','f',FD,salad,None),('candyj','Candy jar','sweets dessert colorful','f',FD,candyj,None),
('tomat','Tomatoes','vegetable produce refrigerator','f',FD,tomato,None),('pepr','Red pepper','vegetable produce refrigerator','f',FD,O(pepper,C=(.72,.07,.04)),None),('pepy','Yellow pepper','vegetable produce refrigerator','f',FD,O(pepper,C=(.93,.66,.05)),None),('carro','Bunch of carrots','vegetable produce refrigerator','f',FD,carrots,None),('brocc','Broccoli','vegetable produce refrigerator','f',FD,brocc,None),('lettu','Lettuce','vegetable produce refrigerator','f',FD,lettuce,None),('cucum','Cucumbers','vegetable produce refrigerator','f',FD,cucum,None),('corn','Corn on the cob','vegetable produce refrigerator','f',FD,corn,None),('strawb','Strawberries','fruit produce berries refrigerator','f',FD,O(punnet,C=(.78,.06,.05),r=.014,n=30,seeds=True),None),('bluebe','Blueberries','fruit produce berries refrigerator','f',FD,O(punnet,C=(.09,.13,.32),r=.0085,n=110),None),('grape','Grapes','fruit produce refrigerator','f',FD,grapes,None),('grapg','Green grapes','fruit produce refrigerator','f',FD,O(grapes,C=(.45,.58,.2)),None),('waterm','Watermelon','fruit produce','f',FD,melon,None),('orang','Orange','fruit produce','f',FD,orange,None),('peach','Peach','fruit produce','f',FD,O(orange,C=(.93,.52,.3)),None),('pinea','Pineapple','fruit produce','f',FD,pine,None),
('cansn','Canned soup','pantry cans','f',FD,O(cans,cs=[c1,c1,c3]),None),('cansb','Canned beans','pantry cans','f',FD,O(cans,cs=[c4,c5,c4]),None),('cansv','Stack of cans','pantry canned vegetables','f',FD,O(cans,cs=[c2,c4,c2,c1,c3]),None),('tunac','Can of tuna','pantry canned fish','f',FD,O(can,c=(.15,.4,.7),c2=(.95,.93,.88),r=.042,h=.038),None),('flour','Bag of flour','pantry baking','f',FD,O(bag,c=(.93,.91,.85),c2=(.2,.35,.6)),None),('sugar','Bag of sugar','pantry baking','f',FD,O(bag,c=(.95,.94,.92),c2=(.88,.45,.5),h=.2,w=.13),None),('riceb','Bag of rice','pantry grain','f',FD,O(bag,c=(.75,.62,.4),c2=(.93,.9,.8),w=.17,h=.26),None),('chips','Bag of chips','snack pantry','f',FD,O(crisp,c=(.93,.68,.1),c2=(.75,.1,.08)),None),('chips2','Tortilla chips','snack pantry','f',FD,O(crisp,c=(.12,.4,.55),c2=(.95,.88,.6)),None),('popc','Popcorn box','snack pantry movie','f',FD,O(cart,w=.16,h=.2,d=.06,c=(.85,.12,.12),c2=(.97,.94,.85),c3=(.97,.82,.35)),None),('granb','Granola bars','snack pantry box','f',FD,O(cart,w=.17,h=.13,d=.06,c=(.3,.5,.3),c2=(.96,.9,.75)),None),('mac','Mac and cheese','pantry box dinner','f',FD,O(cart,w=.09,h=.18,d=.04,c=(.62,.30,.14),c2=(.97,.78,.2)),None),('teab','Box of tea','pantry drink','f',FD,O(cart,w=.14,h=.08,d=.07,c=(.2,.38,.33),c2=(.93,.86,.68)),None),('cocoa','Hot chocolate','pantry drink tin','f',FD,O(can,c=(.36,.18,.1),c2=(.95,.85,.7),r=.045,h=.13),None),('pancm','Pancake mix','pantry box breakfast','f',FD,O(cart,w=.15,h=.22,d=.05,c=(.95,.78,.35),c2=(.6,.25,.12)),None),
('placeset','Place setting','plate bowl silverware table','f',DI,setp,CE),('cutl','Silverware tray','forks knives spoons drawer','f',DI,cutlery,None),('teapo','Teapot','tea ceramic','f',DI,teapot,CE),('cutlc','Utensil crock','spatula spoon cooking tools','f',DI,crock,CE),('mixbo','Mixing bowls','baking nested','f',DI,mixb,EN),('caniset','Canister set','jars kitchen counter storage','f',DI,canset,EN),('bento','Bento box','lunch school','f',DI,bento,EN),('lunchb','Lunch bag','school food','f',DI,lunchb,EN),('bakesh','Baking sheet','cookie tray oven','f',DI,bakesh,None),('knifb','Knife block','cooking','f',DI,knifeb,None),
('toast','Toaster','breakfast counter appliance','f',KT,toaster,EN),('coffm','Coffee maker','breakfast counter appliance','f',KT,coffeem,EN),('standm','Stand mixer','baking counter appliance','f',KT,mixer,EN),('blend','Blender','smoothie counter appliance','f',KT,blender,EN),('airf','Air fryer','counter appliance','f',KT,airfry,['#35373a','#f4f2ec','#c3cbbd','#b9ccd3']),('dishr','Dish rack','drying plates sink','f',KT,dishrack,None),('papert','Paper towels','roll counter','f',KT,papert,None),('trashp','Pedal trash can','garbage bin','f',KT,trashp,EN),('lazys','Lazy Susan','turntable organizer pantry spinning','f',OR,lazys,None),('canrk','Can rack','organizer pantry cans','f',OR,canrack,None),('rcart','Rolling cart','organizer storage three tier','f',OR,tiers,EN),
('psnake','Snake plant','plant pot tall green','f',PL,snake,None),('pfiddle','Fiddle leaf fig','plant tree pot tall green','f',PL,O(treeish,n=46,ln=.3,w=.21),None),('polive','Olive tree','plant tree pot tall mediterranean','f',PL,olive,None),('prubber','Rubber plant','plant pot tall dark green','f',PL,O(treeish,h=.95,n=22,ln=.21,w=.11,sh='oval',C=[(.05,.12,.05),(.07,.16,.06),(.13,.07,.06)],seed=6,pr=.15,ph=.24),None),('pmonst','Monstera','plant pot tropical swiss cheese','f',PL,monstera,None),('ppalm','Areca palm','plant pot tropical tall beach','f',PL,palm,None),('pcact','Cactus','plant pot desert','f',PL,cactus,None),('paloe','Aloe','plant pot succulent shelf','f',PL,aloe,None),('porch','Orchid','plant pot flower white shelf','f',PL,orchid,None),('pherb','Herb garden','plant pot kitchen basil shelf windowsill','f',PL,herbs,None),('plav','Lavender','plant pot flower purple shelf','f',PL,lavender,None),('pdais','Potted daisies','plant pot flower shelf','f',PL,O(flower,kind='daisy'),EN),('ppink','Pink flowers','plant pot flower shelf','f',PL,O(flower,kind='pinkd'),EN),('pbons','Bonsai','plant tree small shelf','f',PL,bonsai,None),('pterr','Terrarium','plant glass succulent shelf','f',PL,terrarium,None),
('hpoth','Hanging pothos','plant ceiling macrame trailing vine','c',PL,pothosh,None),('hpear','Hanging string of pearls','plant ceiling trailing succulent','c',PL,pearls,None),('hspid','Hanging spider plant','plant ceiling trailing','c',PL,spiderh,None),('wplant','Wall planter','plant wall trailing vine','w',PL,wallplant,None),('fltul','Tulips in a vase','flowers bouquet','f',PL,tulips,None),('fltuy','Yellow tulips','flowers bouquet vase','f',PL,O(tulips,C=(.95,.72,.15),seed=3),None),('flrose','Pink roses','flowers bouquet vase','f',PL,O(roses,C=(.86,.42,.42)),None),('flrosw','White roses','flowers bouquet vase','f',PL,O(roses,C=(.93,.91,.84),mat='clear'),None),('flsun','Sunflowers','flowers bouquet pitcher','f',PL,sunfl,EN),
('officec','Office chair','seat desk swivel work study','f',SE,officech,FA),('gamec','Gaming chair','seat desk swivel teen','f',SE,gamech,['#a8323a','#2f6fb0','#7a4fa0','#f4f2ec','#e08aa0','#3f8f6f']),('beanb','Bean bag','seat chair teen floor','f',SE,beanbag,FA),('swing','Hanging egg chair','seat chair swing ceiling rattan','c',SE,swing,FA),('ubench','Upholstered bench','seat bedroom foot of bed','f',SE,ubench,VE),('stott','Storage ottoman','seat footstool bench','f',SE,stott,FA),('chaise','Chaise lounge','seat sofa daybed velvet','f',SE,chaise,VE),('wingc','Wingback chair','seat armchair','f',SE,wing,FA),('recln','Leather recliner','seat armchair','f',SE,recl,None),('vstool','Vanity stool','seat velvet','f',SE,makeseat,VE),('wstool','Wood stool','seat','f',SE,nstool,None),('dbench','Dining bench','seat farmhouse','f',SE,dbench,WO),('pbench','Piano bench','seat music','f',SE,pbench,None),
('vanityt','Vanity table','makeup dressing mirror lights bedroom','f',TB,vanityt,WO),('consol','Console table','entry hallway sofa table','f',TB,console,None),('nestt','Nesting tables','coffee side','f',TB,nest,['#ffffff','#2b2c2e','#8d9a8c','#d8cfc0']),('acryl','Clear coffee table','acrylic glass','f',TB,acryl,None),('farmt','Farmhouse table','dining kitchen long','f',TB,exdt,WO),('bistro','Bistro table','cafe small marble round','f',TB,bistro,None),('sdesk','Standing desk','office work study computer','f',TB,sdesk,WO),
('tvst','TV stand','media cabinet console','f',ST,tvst,WO),('barcart','Serving cart','bar cart drinks tea trolley brass','f',ST,barcart,None),('buffet','Buffet','sideboard dining cabinet','f',ST,buffet,FR),('ladsh','Ladder shelf','bookshelf shelves','f',ST,ladders,None),('cornsh','Corner shelf','bookshelf shelves','f',ST,cornersh,None),('shoecb','Shoe cabinet','entry hallway shoes','f',ST,shoecab,WO),('halltr','Hall tree','entry hallway coats bench hooks','f',ST,entryh,WO),('cubby','Cubby shelf with bins','storage kids closet toys','f',ST,cubby,FA),('fscreen','Folding screen','room divider privacy','f',ST,screenf,None),('firepl','Fireplace','mantel hearth living room','f',ST,fireplace,['#ffffff','#d8cfc0','#2b2c2e','#46566b']),('umbst','Umbrella stand','entry hallway','f',ST,umbst,EN),
('bunk','Bunk bed','bedroom kids sleep','f',BD,bunk,FA),('loftb','Loft bed with desk','bedroom kids teen sleep','f',BD,O(bunk,desk_=True),FA),('crib','Crib','nursery baby sleep','f',BD,crib,FA),('canop','Canopy bed','bedroom four poster sleep','f',BD,canopy,FA),('platf','Platform bed','bedroom low wood sleep','f',BD,platform,FA),
('piano','Upright piano','music instrument keys','f',EL,piano,None),('gamep','Game controller','video games','f',EL,padc,['#35373a','#f4f2ec','#a8323a','#2f6fb0','#3f8f6f']),('console','Game console','video games','f',EL,consl,None),('keybd','Keyboard piano','music instrument stand','f',EL,keyb,None),('monit','Computer monitor','desk screen','f',EL,monitor,None),('monitw','Wide monitor','desk screen gaming','f',EL,O(monitor,w=.84,pic='pic_sea'),None),('kbm','Keyboard and mouse','desk computer','f',EL,kbmouse,['#ffffff','#35373a','#e8b9a8','#b9ccd3']),('pctow','Gaming PC','desk computer tower lights','f',EL,pctower,None),('tablet','Tablet','screen','f',EL,tablet,None),('phone','Phone','screen','f',EL,phone,EN),('speak','Speaker','music sound','f',EL,speaker,None),('smart','Smart speaker','music sound','f',EL,smartsp,FA),('turnt','Record player','music turntable vinyl','f',EL,turnt,None),('printr','Printer','office desk','f',EL,printer,['#ffffff','#4a4a4c']),('vacuum','Stick vacuum','cleaning laundry','f',EL,vacuum,EN),
('ironb','Ironing board','laundry','f',BA,ironb,FA),('iron','Iron','laundry','f',BA,iron,EN),('dryrk','Drying rack','laundry towels','f',BA,dryr,None),('lbask','Laundry basket','laundry clothes','f',BA,lbask,EN),('deterg','Laundry detergent','laundry soap','f',BA,deterg,['#3f7fb0','#e0a030','#7a5fa0','#3f8f6f']),('shamp','Shampoo and conditioner','shower hair bottles','f',BA,shampoo,CE),('soapd','Bar of soap','sink dish','f',BA,soapd,CE),('tbrush','Toothbrush cup','sink teeth','f',BA,tbrush,CE),('scale','Bathroom scale','floor','f',BA,scale_,['#ffffff','#35373a']),('tissue','Tissue box','cover','f',BA,tissue,FA),('hairdr','Hair dryer','beauty vanity','f',BA,hairdr,EN),('makeup','Makeup organizer','beauty vanity lipstick brushes','f',BA,makeupo,None),('polish','Nail polish','beauty vanity','f',BA,polish,None),('perfum','Perfume','beauty vanity bottle','f',BA,perfume,None),('jewel','Jewelry stand','beauty vanity necklace','f',BA,jewel,None),('ringd','Ring dish','beauty vanity jewelry','f',BA,ringd,CE),('spray2','Glass cleaner','cleaning spray laundry','f',BA,spray,['#4f8fd0','#e0a030','#3f8f6f','#d98fa0']),
('sneak','Sneakers','shoes clothes','f',TH,sneakers,EN),('backpk','Backpack','school bag','f',TH,backp,FA),('handb','Handbag','purse bag','f',TH,handbag,['#8a5a3c','#2b2c2e','#c79a96','#d8cdbb','#7d3f4a']),('cap','Baseball cap','hat clothes','h',TH,cap,FA),('dress','Dress on a hanger','clothes hang closet','w',TH,dress,['#d9a08c','#6d7f92','#2f5d56','#efece6','#c9a66b','#7d3f4a']),('skate','Skateboard','sport teen','f',TH,skateb,['#a8323a','#2f6fb0','#d9b46c','#3f8f6f']),('bball2','Basketball','sport ball','f',TH,basketb,None),('yogam','Yoga mat','sport exercise','f',TH,yogam,VE),('dumbb','Dumbbells','sport exercise weights','f',TH,dumbb,['#35373a','#c79a96','#6d7f92']),('paints','Paint set','art craft','f',TH,paintset,None),('recds','Vinyl records','music albums','f',TH,records,None),
('ubox','Under-bed bag','organizer storage zip clothes','f',OR,uboxb,FA),('hangor','Hanging closet shelves','organizer storage clothes','c',OR,hangorg,FA),('deskor','Desk organizer','organizer bamboo drawer','f',OR,deskorg,None),('ptray','Paper trays','organizer office desk','f',OR,ptray,None),('cork','Cork board','bulletin pin office photos','w',OR,cork,None),('wboard','Whiteboard','office school','w',OR,wboard,None),('calen','Wall calendar','office','w',OR,calend,None),('keyrk','Key rack','entry hallway hooks shelf','w',OR,keyrack,None),
('hourg','Hourglass','timer decoration','f',LI,hourg,None),('diffu','Diffuser','scent decoration','f',LI,diffus,CE),('reedd','Reed diffuser','scent bathroom decoration','f',LI,reedd,None),('photof','Photo frame','picture standing','f',LI,photof,None),('booken','Books with bookends','reading shelf marble','f',LI,bookend,None),('globew','World globe','map decoration school','f',LI,worldg,None),
('gallw','Gallery wall set','picture frames photos','w',WA,gallery,None),('art0','Abstract shapes','picture art print modern','w',WA,O(abstr,k=0),None),('art1','Abstract waves','picture art print modern beach','w',WA,O(abstr,k=1),None),('art2','Color block print','picture art modern','w',WA,O(abstr,k=2),None),('tapes','Woven wall hanging','picture art boho tapestry','w',WA,tapes,None),
('ktable','Kids table','play table','f',KD,ktable,EN),('kchair','Kids chair','play seat','f',KD,kchair,EN),('bear','Teddy bear','toy stuffed animal','f',KD,bear,['#b98a5a','#eee6d8','#6c4a35','#c9a7a0']),('bunny','Stuffed bunny','toy stuffed animal','f',KD,bunny,['#eee6d8','#c9a7a0','#b9ccd3','#a9a39b']),('blocks','Wooden blocks','toy','f',KD,blocks,None),('easel','Art easel','toy painting','f',KD,easel,WO),('teepe','Play tent','toy teepee','f',KD,teepee,FA),('toych','Toy chest','toy storage box','f',KD,toychest,EN)]
KIT2+=rugitems()+[('bmat','Bath mat','rug floor bathroom','f','Rugs',O(rugn,w=.8,d=.5,mat='terry'),FA),('dmat','Doormat','rug floor entry','f','Rugs',O(rugn,w=.75,d=.45,mat='jute'),None)]
# light: 0 bare 1 solid shade 2 fabric, strength, direction
LAMP={'fan3':(0,1.7),'fan5':(0,1.7),'flush':(0,2.0),'drump':(2,2.2),'linear':(0,2.4),'cluster':(0,2.2),'sputnik':(0,2.6),'track':(1,2.2),'paperl':(2,2.2),'cage':(0,2.0),'wheel':(0,2.6),'sconf':(2,.8),'sconb':(0,.9),'sconu':(0,.9),'picl':(1,.7),'strings':(0,.7),'ledst':(0,.5),'neonh':(0,.5),'neonm':(0,.5),'neonw':(0,.5),'mushl':(2,.7),'tripod':(2,1.5),'torch':(0,1.7),'globefl':(0,1.4),'banker':(1,.8),'tiff':(2,.8),'lava':(0,.3),'moonl':(0,.5),'lantn':(0,.12),'firepl':(0,1.1),'vanityt':(0,.7)}
MIRR={'vanityt':[0,0,1]}
