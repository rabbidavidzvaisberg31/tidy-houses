"""Victorian and Mediterranean furniture, continued from kit12.py"""
def tuftseat(m,w,d,y,h=.13,z=0,mat='velvet'):cush(m,w,h,d,(0,y,z),mat,puff=.035)
# ---------- Victorian: carved rosewood, buttoned velvet, marble tops, fringe and etched glass
def vsett(w=1.75):
    m=M();D=.78;C=ROSE;[cabr(m,'oak',s*(w/2-.10),D/2-.10,.30,C,s,1) for s in(-1,1)];[beam(m,'oak',(s*(w/2-.10),0,-D/2+.02),(s*(w/2-.10),.32,-D/2+.09),.045,.045,C) for s in(-1,1)]
    BW(m,'oak',w-.06,.075,.05,(0,.315,D/2-.07),C,r=.012,uvrot=True);BW(m,'oak',w-.1,.07,.04,(0,.315,-D/2+.09),C);[BW(m,'oak',.045,.07,D-.18,(s*(w/2-.07),.315,0),C) for s in(-1,1)];crest(m,'oak',.42,.05,.285,D/2-.045,C,n=5)
    tuftseat(m,w-.10,D-.16,.41,.15,.015);x=np.linspace(-1,1,29);top=lambda q:.93+.12*np.cos(q*pi)*(np.abs(q)<.5)+.12*0+.035*np.cos(q*2*pi)
    # the back: two rounded ends and a high middle
    for cx,ww,hh in((-w*.315,w*.34,.40),(0,w*.35,.54),(w*.315,w*.34,.40)):tuft(m,ww,hh,.13,(cx,.49+hh/2,-D/2+.13),4,3 if hh<.5 else 4,rx=-.13)
    p=[(-w/2+.02,.55,-D/2+.10),(-w/2+.02,.90,-D/2+.04),(-w*.40,1.01,-D/2+.03),(-w*.24,1.00,-D/2+.03),(-w*.17,1.10,-D/2+.02),(0,1.17,-D/2+.01),(w*.17,1.10,-D/2+.02),(w*.24,1.00,-D/2+.03),(w*.40,1.01,-D/2+.03),(w/2-.02,.90,-D/2+.04),(w/2-.02,.55,-D/2+.10)];T(m,'oak',p,.026,10,C,k=6);crest(m,'oak',.46,.13,1.15,-D/2+.02,C)
    BW(m,'oak',w-.08,.62,.02,(0,.72,-D/2+.055),C,rx=-.13)
    for s in(-1,1):
        T(m,'oak',[(s*(w/2-.03),.74,-D/2+.10),(s*(w/2-.0),.70,-.08),(s*(w/2-.01),.68,.16),(s*(w/2-.05),.60,.24),(s*(w/2-.07),.42,.20),(s*(w/2-.08),.32,D/2-.08)],.024,10,C,k=7);scroll(m,'oak',(s*(w/2-.02),.655,.20),.045,.016,C,ax='zy');BW(m,'velvet',.05,.20,.42,(s*(w/2-.055),.56,-.06),r=.022,seg=.06,puff=.012)
    return m
def balch(arm=False):   # balloon-back chair
    m=M();C=ROSE;[cabr(m,'oak',s*.18,.17,.40,C,s,1,.022) for s in(-1,1)];[beam(m,'oak',(s*.16,0,-.27),(s*.16,.44,-.20),.034,.034,C) for s in(-1,1)];BW(m,'oak',.46,.055,.44,(0,.42,-.01),C,r=.02);cush(m,.43,.10,.41,(0,.475,0),'velvet',puff=.03)
    a=np.linspace(-.72*pi,.72*pi,31);o=M();T(o,'oak',[(.215*np.sin(t)*(1+.10*np.cos(t)),.30+.24*np.cos(t),0) for t in a],.019,10,C);[T(o,'oak',[(s*.16,-.07,.02),(s*.150,.04,0),(s*.156,.16,0)],.018,8,C,k=5) for s in(-1,1)];crest(o,'oak',.24,.055,.53,.01,C,n=5);T(o,'oak',[(-.17,.18,0),(-.08,.23,.012),(0,.20,.016),(.08,.23,.012),(.17,.18,0)],.013,8,C,k=5);[scroll(o,'oak',(s*.055,.215,.012),.036,.008,C,s=s) for s in(-1,1)];m.merge(o,(0,.44,-.20),rx=-.16);return m
def gchr():   # gentleman's armchair, buttoned
    m=M();C=ROSE;[cabr(m,'oak',s*.27,.30,.30,C,s,1) for s in(-1,1)];[beam(m,'oak',(s*.25,0,-.37),(s*.25,.32,-.28),.04,.04,C) for s in(-1,1)];BW(m,'oak',.66,.07,.66,(0,.315,0),C,r=.02);tuftseat(m,.60,.62,.41,.15,.02);tuft(m,.50,.56,.14,(0,.77,-.25),3,4,rx=-.2)
    o=M();T(o,'oak',[(-.29,0,0),(-.31,.32,0),(-.25,.60,0),(-.12,.70,0),(0,.74,0),(.12,.70,0),(.25,.60,0),(.31,.32,0),(.29,0,0)],.024,10,C,k=6);crest(o,'oak',.30,.09,.72,.0,C,n=7);BW(o,'oak',.50,.56,.02,(0,.31,-.02),C,r=.01);m.merge(o,(0,.46,-.27),rx=-.2)
    for s in(-1,1):T(m,'oak',[(s*.29,.72,-.24),(s*.34,.66,-.02),(s*.345,.64,.14),(s*.32,.56,.22),(s*.30,.44,.18),(s*.29,.34,.28)],.023,10,C,k=7);BW(m,'velvet',.055,.05,.24,(s*.335,.685,-.01),r=.022,seg=.05,puff=.01);BW(m,'velvet',.05,.2,.36,(s*.29,.54,-.06),r=.02,seg=.06,puff=.01)
    return m
def faint():   # fainting couch
    m=M();C=ROSE;w,D=1.85,.70;[turn(m,'oak',sx*(w/2-.10),sz*(D/2-.08),0,.24,.045,C) for sx in(-1,1) for sz in(-1,1)];BW(m,'oak',w,.08,D,(0,.27,0),C,r=.02,uvrot=True);tuftseat(m,w-.05,D-.05,.375,.16);o=M();tuft(o,D-.06,.52,.16,(0,.26,0),4,3);m.merge(o,(-w/2+.13,.42,0),ry=pi/2,rx=0)
    T(m,'velvet',[(-w/2+.06,.92,-D/2+.02),(-w/2+.05,.94,0),(-w/2+.06,.92,D/2-.02)],.075,16,k=5);[scroll(m,'oak',(-w/2+.06,.92,s*(D/2+.055)),.062,.014,C) for s in(-1,1)];cu=[(-w/2+.10,.88),(-w*.28,.80),(-w*.08,.62),(w*.10,.50),(w*.20,.46)]
    q=curve([(x,y,-D/2+.04) for x,y in cu],6)
    for i in range(len(q)-1):a,b=q[i],q[i+1];BW(m,'velvet',b[0]-a[0]+.03,(a[1]+b[1])/2-.36,.10,((a[0]+b[0])/2,((a[1]+b[1])/2+.36)/2,-D/2+.05),r=.03,seg=.2)
    T(m,'oak',[(x,y+.02,-D/2+.04) for x,y in cu],.022,10,C,k=6);crest(m,'oak',.36,.05,.235,D/2+.0,C,n=5);return m
def fstool():
    m=M();C=ROSE;[cabr(m,'oak',s*.17,q*.12,.22,C,s,q,.02) for s in(-1,1) for q in(-1,1)];BW(m,'oak',.46,.05,.35,(0,.23,0),C,r=.015);cush(m,.45,.12,.34,(0,.30,0),'velvet',puff=.035);fringe(m,.46,.35,.255,.07);return m
def fringe(m,w,d,y,l=.07,C=(.72,.54,.28),r=None):
    a=np.linspace(0,1,int((r*2*pi if r else 2*(w+d))/.012),endpoint=False)
    for t in a:
        if r:x,z=r*np.cos(t*2*pi),r*np.sin(t*2*pi)
        else:q=t*2*(w+d);x,z=(q-w/2,d/2) if q<w else (w/2,d/2-(q-w)) if q<w+d else (w/2-(q-w-d),-d/2) if q<2*w+d else (-w/2,-d/2+(q-2*w-d))
        B(m,'cotton',.006,l,.006,(x,y-l/2,z),C,r=.002)
def ovaltop(m,rx,rz,y,t=.024,mat='stone',C=(1,1,1)):
    n=56;a=np.linspace(0,2*pi,n,endpoint=False);p=np.stack([rx*np.cos(a),rz*np.sin(a)],1)*(1+.03*np.cos(4*a))[:,None];gon(m,mat,p,y,y+t,C)
def marbt():
    m=M();C=ROSE;ovaltop(m,.56,.40,.715);ovaltop(m,.52,.36,.635,.08,'oak',C);turn(m,'oak',0,0,.12,.65,.09,C,[(.4,0),(.7,.05),(1,.14),(.6,.22),(.4,.34),(.55,.55),(.95,.66),(1,.72),(.5,.8),(.6,.95),(.9,1)],24)
    for k in range(4):o=M();T(o,'oak',[(.05,.40,0),(.14,.36,0),(.24,.22,0),(.30,.10,0),(.40,.035,0)],.030,10,C,k=6);S(o,'oak',.034,(.41,.028,0),C,sy=.8);scroll(o,'oak',(.15,.34,0),.05,.014,C);m.merge(o,ry=k*pi/2+.62)
    return m
def pedt():   # extending dining table on a carved pedestal with paw feet
    m=M();C=ROSE;w,D=1.95,1.12;n=60;a=np.linspace(0,2*pi,n,endpoint=False);p=np.stack([w/2*np.sign(np.cos(a))*np.abs(np.cos(a))**.55,D/2*np.sign(np.sin(a))*np.abs(np.sin(a))**.55],1);gon(m,'oak',p,.725,.755,C);gon(m,'oak',p*.95,.655,.725,tuple(np.array(C)*.9))
    for x in(-.42,.42):
        turn(m,'oak',x,0,.14,.66,.115,C,[(.5,0),(.8,.06),(1,.16),(.62,.26),(.5,.36),(.95,.6),(1,.68),(.55,.78),(.7,.95),(1,1)],26)
        for k in range(4):o=M();T(o,'oak',[(.05,.30,0),(.16,.25,0),(.27,.13,0),(.36,.05,0)],.034,10,C,k=6);S(o,'brass',.036,(.38,.032,0),sy=.85);[S(o,'brass',.014,(.408,.02,z),n=8) for z in(-.02,0,.02)];m.merge(o,(x,0,0),ry=k*pi/2+pi/4)
    BW(m,'oak',.62,.05,.09,(0,.24,0),C);return m
def arch12(m,mat,w,h0,h1,z,t,C,n=24):   # a panel with a curved top
    x=np.linspace(-w/2,w/2,n);y=h0+(h1-h0)*np.cos(x/(w/2)*pi/2)**.7;p=[(-w/2,0)]+[(a,b) for a,b in zip(x,y)]+[(w/2,0)];q=M();gon(q,mat,[(a,-b) for a,b in p],-t/2,t/2,C);return m.merge(q,(0,0,z),rx=pi/2)
def vbed(w=1.62,l=2.05):
    m=M();C=ROSE
    for z,h0,h1,s in((-l/2-.03,1.35,1.95,1),(l/2+.03,.62,.82,1)):
        arch12(m,'oak',w+.10,h0,h1,z,.05,C);k=1 if z<0 else .55
        for a,b,x in((.36*w,h1-.75*k-.05,-.29*w),(.36*w,h1-.75*k-.05,.29*w)):
            o=M();[bar7(o,'oak',p,q,.013,C) for p,q in(((-a/2,-b/2,0),(a/2,-b/2,0)),((a/2,-b/2,0),(a/2,b/2,0)),((a/2,b/2,0),(-a/2,b/2,0)),((-a/2,b/2,0),(-a/2,-b/2,0)))] if b>.1 else 0;m.merge(o,(x,.45+b/2 if z<0 else .30+b/2,z+.03))
        S(m,'oak',.15*k+.03,(0,h1-.32*k,z+.035),tuple(np.array(C)*1.2),sx=1.5,n=22);crest(m,'oak',w*.55,.22*k+.02,h1-.02,z,C,n=9)
        for q in(-1,1):turn(m,'oak',q*(w/2+.07),z,0,h0+.06,.05,C,n=14);L(m,'oak',[(0,0),(.035,0),(.045,.03),(.02,.06),(.035,.10),(.012,.15),(0,.17)],(q*(w/2+.07),h0+.06,z),C,16,sm=3)
    [BW(m,'oak',.035,.18,l,(s*(w/2+.03),.33,0),C,r=.008) for s in(-1,1)];b=K.bed(w-.02,l-.05);q=M()
    for mat,v in b.p.items():
        for P in v:
            if mat not in('oak','walnut') and P[0][:,1].min()>.2 and not(P[0][:,1].max()>.6 and np.ptp(P[0][:,2])<.22 and np.ptp(P[0][:,1])>.3):q.p.setdefault(mat,[]).append(P)
    return m.merge(q,(0,.04,0))
def vnight():
    m=M();C=ROSE;X(m,'oak',.44,.60,.38,(0,.40,0),C);BW(m,'oak',.50,.03,.43,(0,.71,0),C,r=.01);BW(m,'stone',.52,.022,.45,(0,.737,0),r=.006);[S(m,'oak',.035,(s*.19,.05,q*.16),C,sy=1.3,n=12) for s in(-1,1) for q in(-1,1)];BW(m,'oak',.46,.05,.40,(0,.105,0),C,r=.01);BW(m,'oak',.38,.12,.014,(0,.62,.195),C);BW(m,'oak',.38,.38,.014,(0,.34,.195),C)
    o=M();arch12(o,'oak',.26,.22,.29,0,.012,tuple(np.array(C)*1.25));m.merge(o,(0,.19,.205));[turn(m,'oak',s*.21,.185,.13,.69,.018,C,n=10) for s in(-1,1)];S(m,'brass',.014,(0,.62,.212));S(m,'brass',.011,(.15,.36,.21));return m
def vdress():   # marble-top dresser; tall carved back holds candle shelves
    m=M();C=ROSE;w,D=1.22,.52;X(m,'oak',w,.72,D,(0,.46,0),C);BW(m,'oak',w+.05,.08,D+.04,(0,.06,0),C,r=.012);BW(m,'oak',w+.05,.035,D+.04,(0,.835,0),C,r=.012);BW(m,'stone',w+.07,.024,D+.06,(0,.864,0),r=.007);f=D/2
    for y,h in((.23,.24),(.49,.22),(.725,.17)):
        for s in(-1,1):BW(m,'oak',w/2-.09,h-.02,.018,(s*w/4*.94,y,f+.006),C,r=.008);o=M();arch12(o,'oak',w/2-.20,.04,.06,0,.01,tuple(np.array(C)*1.3));m.merge(o,(s*w/4*.94,y-.03,f+.017));[(T(m,'brass',[(s*w/4*.94+q*.10-.03,y,f+.02),(s*w/4*.94+q*.10-.02,y-.03,f+.035),(s*w/4*.94+q*.10+.02,y-.03,f+.035),(s*w/4*.94+q*.10+.03,y,f+.02)],.0035,6,k=3)) for q in(-1,1)]
    [turn(m,'oak',s*(w/2-.02),f-.0,.11,.82,.028,C,n=12) for s in(-1,1)];arch12(m,'oak',w-.10,1.62,1.95,-f+.03,.035,C);q=M();u=M();arch12(u,'mirror',.62,.62,.78,0,.004,(1,1,1));m.merge(u,(0,.97,-f+.052))
    a=[(-.33,.96),(-.33,1.60),(-.22,1.72),(0,1.775),(.22,1.72),(.33,1.60),(.33,.96)];T(m,'oak',[(x,y,-f+.055) for x,y in a],.02,8,tuple(np.array(C)*1.2),k=5);BW(m,'oak',.70,.04,.03,(0,.945,-f+.055),C);crest(m,'oak',.52,.17,1.88,-f+.03,C)
    for s in(-1,1):cy(m,'oak',.085,.018,(s*.46,1.28,-f+.10),C);T(m,'oak',[(s*.46,1.28,-f+.12),(s*.46,1.18,-f+.09),(s*.46,1.12,-f+.05)],.012,8,C,k=4)
    return m
def varm():
    m=M();C=ROSE;w,h,D=1.32,2.15,.58;X(m,'oak',w,h-.32,D,(0,.14+(h-.32)/2,0),C);BW(m,'oak',w+.06,.15,D+.05,(0,.085,0),C,r=.012);[BW(m,'oak',w+q,.04,D+q*.8,(0,h-.17+i*.04,0),C,r=.012,uvrot=True) for i,q in enumerate((.04,.10,.15))];crest(m,'oak',.9,.18,h-.06,D/2-.02,C);[S(m,'oak',.04,(s*(w/2+.02),h-.01,D/2-.02),C,sy=1.4) for s in(-1,1)];f=D/2
    for s in(-1,1):
        BW(m,'oak',w/2-.05,h-.42,.022,(s*(w/4-.012),.16+(h-.42)/2,f+.008),C,r=.006);o=M();arch12(o,'oak',w/2-.20,1.02,1.12,0,.014,tuple(np.array(C)*1.28));m.merge(o,(s*(w/4-.012),.66,f+.020));o=M();BW(o,'oak',w/2-.20,.30,.012,(0,0,0),tuple(np.array(C)*1.28),r=.008);m.merge(o,(s*(w/4-.012),.40,f+.020));S(m,'brass',.017,(s*.035,1.0,f+.032));turn(m,'oak',s*(w/2-.0),f,.18,h-.18,.032,C,n=12)
    return m
def whatnot():
    m=M();C=ROSE;ys=(.16,.52,.86,1.18,1.46);W=(.86,.80,.70,.58,.44)
    for y,w in zip(ys,W):a=np.linspace(-pi/2,pi/2,18);gon(m,'oak',[(-w/2,-.16)]+[(w/2*np.sin(t),-.10+.27*np.cos(t)**.6) for t in a]+[(w/2,-.16)],y,y+.02,C)
    for i in range(4):[turn(m,'oak',s*(W[i+1]/2-.035),-.10,ys[i]+.02,ys[i+1],.018,C,n=10) for s in(-1,1)];turn(m,'oak',0,.05,ys[i]+.02,ys[i+1],.015,C,n=10) if i<0 else 0
    [turn(m,'oak',s*(W[0]/2-.06),q,0,.16,.028,C,n=10) for s in(-1,1) for q in(-.10,.06)];crest(m,'oak',.42,.13,1.49,-.14,C,n=7);[scroll(m,'oak',(s*(W[i+1]/2+.02),ys[i]+.10,-.14),.07,.008,C,s=s) for i in range(4) for s in(-1,1)];return m
def gasol(n=6):   # brass gas-style chandelier, etched globes
    m=M();L(m,'brass',[(0,0),(.075,0),(.07,-.02),(.03,-.05),(.014,-.07),(0,-.07)][::-1]);cy(m,'brass',.009,.52,(0,-.60,0));L(m,'brass',[(0,-.98),(.012,-.97),(.035,-.93),(.02,-.89),(.055,-.85),(.075,-.80),(.05,-.74),(.022,-.70),(.032,-.64),(.012,-.58),(0,-.58)],sm=3,n=28)
    for i in range(n):
        o=M();T(o,'brass',[(.05,-.80,0),(.16,-.90,0),(.28,-.86,0),(.36,-.74,0),(.36,-.68,0)],.009,8,k=6);scroll(o,'brass',(.17,-.77,0),.055,.0055,(1,1,1));L(o,'brass',[(0,-.69),(.03,-.685),(.035,-.67),(.012,-.66),(0,-.66)],(.36,0,0),n=18);L(o,'shade',[(.03,-.665),(.075,-.63),(.092,-.58),(.08,-.52),(.055,-.49),(.075,-.465),(.072,-.465),(.05,-.488)],(.36,0,0),C=(1.05,1.0,.92),n=26,sm=3);bulb(o,(.36,-.60,0),.026);m.merge(o,ry=i*2*pi/n)
    return m
def gaswl():
    m=M();L(m,'brass',[(0,0),(.05,0),(.045,.012),(.02,.025),(0,.03)],n=24,rx=pi/2);T(m,'brass',[(0,0,.02),(0,-.06,.09),(0,-.03,.17),(0,.04,.18)],.008,8,k=6);scroll(m,'brass',(0,-.005,.08),.035,.0045,(1,1,1),ax='zy');L(m,'brass',[(0,.035),(.028,.04),(.032,.055),(.012,.065),(0,.065)],(0,0,.18),n=18);L(m,'shade',[(.028,.06),(.07,.09),(.085,.14),(.07,.20),(.05,.225),(.072,.25),(.068,.25),(.046,.227)],(0,0,.18),C=(1.05,1.0,.92),n=26,sm=3);bulb(m,(0,.13,.18),.026);return m
def frlamp(flr=False):   # silk shade with a long fringe
    m=M();H=1.42 if flr else .40;R=.27 if flr else .19
    if flr:cy(m,'brass',.15,.03,(0,0,0),n=36);turn(m,'brass',0,0,.03,H,.026,(1,1,1),[(1,0),(.5,.02),(.35,.06),(.35,.40),(.9,.43),(1,.46),(.5,.5),(.35,.54),(.35,.9),(.7,.95),(.4,1)],18)
    else:L(m,'brass',[(0,0),(.085,0),(.08,.018),(.03,.035),(.018,.06),(.05,.13),(.055,.18),(.02,.24),(.012,.30),(.012,H),(0,H)],n=28,sm=3)
    n=8;u,v,F=grid(64,14);a=u*2*pi;r=(R*(.30+.70*np.sin(np.clip(v,0,1)*pi/2)**1.1))*(1-.055*np.abs(np.sin(a*n/2))**.5*0-.05*(1-np.abs(np.sin(a*n/2)))*v);y=H+.24*(1-v**1.25)-.02;P=np.stack([r*np.sin(a),y,r*np.cos(a)],1);N=smooth(P,F)
    if (N*[1,0,1]*P).sum()<0:F=F[:,::-1];N=-N
    m.add('shade',P,F,np.stack([u*2,v],1),(1,1,1),N).add('shade',P,F[:,::-1],np.stack([u*2,v],1),(1,1,1),-N);fringe(m,0,0,H-.015,.09,(.80,.62,.36),r=R*.985);S(m,'brass',.02,(0,H+.245,0),sy=1.4);bulb(m,(0,H+.06,0),.035);return m
def gwtw():   # painted-globe parlor lamp
    m=M();L(m,'brass',[(0,0),(.08,0),(.085,.012),(.06,.03),(.05,.045),(0,.045)],n=30);S(m,'shade',.095,(0,.13,0),(1.0,.72,.68),n=30);L(m,'brass',[(.0,.21),(.05,.212),(.055,.225),(.04,.24),(.05,.255),(0,.255)],n=26);S(m,'shade',.115,(0,.36,0),(1.0,.76,.70),n=32);L(m,'clear',[(.034,.455),(.03,.50),(.026,.56),(.028,.57)],n=20);g=rnd(4)
    for y0,R in((.13,.095),(.36,.115)):
        for k in range(5):
            a=k*2*pi/5+.3;c=np.array([np.sin(a)*R,y0,np.cos(a)*R])
            for j in range(6):t=j*pi/3;S(m,'petal',.013,tuple(c+[.016*np.cos(t)*np.cos(a),.016*np.sin(t),-.016*np.cos(t)*np.sin(a)]),(.75,.18,.28),n=7)
            S(m,'petal',.008,tuple(c*[1.05,1,1.05]),(.95,.80,.35),n=7);[S(m,'leafm',.010,tuple(c+[.032*np.cos(t)*np.cos(a),.03*np.sin(t),-.032*np.cos(t)*np.sin(a)]),(.22,.34,.14),sy=.6,n=7) for t in(.5,2.6)]
    bulb(m,(0,.36,0),.03);return m
def ferns():   # Boston fern on a tall turned stand
    m=M();C=ROSE;turn(m,'oak',0,0,.12,.86,.06,C,[(.5,0),(.9,.06),(.5,.14),(.42,.3),(.8,.55),(.95,.62),(.5,.72),(.45,.9),(.9,1)],20);[T(m,'oak',[(.03*np.cos(a),.26,.03*np.sin(a)),(.12*np.cos(a),.20,.12*np.sin(a)),(.17*np.cos(a),.06,.17*np.sin(a)),(.21*np.cos(a),.015,.21*np.sin(a))],.020,8,C,k=5) for a in np.arange(3)*2*pi/3];cy(m,'oak',.17,.022,(0,.86,0),C,n=40)
    L(m,'ceramic',[(0,.882),(.09,.882),(.13,.95),(.15,1.05),(.14,1.05),(.12,.97),(0,.97)],n=36,sm=3);cy(m,'soil',.135,.01,(0,1.02,0));g=rnd(5)
    for i in range(64):leaf(m,(.05*np.cos(i*2.4),1.03,.05*np.sin(i*2.4)),i*2.4+g.randn()*.1,1.25-.9*g.rand(),.42+.22*g.rand(),.075,np.array((.20,.36,.10))*(.75+.5*g.rand()),droop=2.0+.5*g.rand(),sh='lance',nt=8)
    return m
def vclock():
    m=mclock2();return m
def mclock2():
    m=M();C=ROSE;w,D=.44,.27;BW(m,'oak',w+.10,.32,D+.05,(0,.19,0),C,r=.012);BW(m,'oak',w+.14,.05,D+.08,(0,.025,0),C,r=.012);X(m,'oak',w-.04,1.05,D-.03,(0,.88,0),C);BW(m,'oak',w+.09,.05,D+.05,(0,1.42,0),C,r=.012);arch12(m,'oak',w+.06,2.0,2.16,0,D,C) if 0 else 0;X(m,'oak',w+.03,.52,D+.01,(0,1.70,0),C);BW(m,'oak',w+.10,.045,D+.06,(0,1.975,0),C,r=.012);crest(m,'oak',w*.95,.15,1.99,D/2-.03,C,n=7);[L(m,'brass',[(0,0),(.02,0),(.026,.03),(.01,.06),(0,.11)],(s*(w/2),2.0,D/2-.03),n=14,sm=3) for s in(-1,1)];z=D/2+.006
    cy(m,'brass',.17,.008,(0,1.70,z),n=44,rx=pi/2);cy(m,'enamel',.15,.008,(0,1.70,z+.005),(.95,.92,.84),n=44,rx=pi/2)
    for i in range(12):a=i*pi/6;B(m,'black',.007,.03,.002,(.122*np.sin(a),1.70+.122*np.cos(a),z+.015),rz=-a)
    B(m,'black',.008,.08,.002,(.022,1.732,z+.017),rz=-.6);B(m,'black',.005,.115,.002,(-.03,1.748,z+.019),rz=.55);[turn(m,'oak',s*(w/2-.0),D/2+.0,1.46,1.95,.02,C,n=10) for s in(-1,1)];X(m,'black',.24,.80,.006,(0,.88,D/2-.012),(.12,.07,.05));T(m,'oak',[(-.13,.48,D/2-.008),(-.13,1.24,D/2-.008),(0,1.33,D/2-.008),(.13,1.24,D/2-.008),(.13,.48,D/2-.008)],.014,8,tuple(np.array(C)*1.2),k=4);cy(m,'brass',.004,.60,(0,.70,D/2-.002));cy(m,'brass',.075,.01,(0,.70,D/2),n=32,rx=pi/2);return m
RSC=['#ffffff','#e8c9a8','#6b5a54']
add12('Victorian','Seating',[('vsett','Rosewood parlor sofa','settee couch buttoned velvet carved camelback',vsett,VLV),('gchr','Buttoned parlor armchair','chair velvet carved gentleman rosewood',gchr,VLV),('balch','Balloon-back chair','dining chair parlor carved velvet rosewood',balch,VLV),('faint','Fainting couch','chaise lounge sofa buttoned velvet carved',faint,VLV),('fstoo','Fringed footstool','ottoman velvet carved',fstool,VLV)])
add12('Victorian','Tables',[('marbt','Marble-top parlor table','side center table oval carved rosewood',marbt,RSC),('pedta','Claw-foot dining table','dining table pedestal carved rosewood',pedt,RSC),('vnigh','Marble-top night table','nightstand bedside bedroom carved',vnight,RSC)])
add12('Victorian','Storage',[('vdres','Dresser with carved mirror','bedroom drawers marble rosewood vanity',vdress,RSC),('varmo','Carved armoire','wardrobe closet bedroom rosewood',varm,RSC),('whatn','Whatnot shelf','etagere shelves display curio parlor carved living',whatnot,RSC)])
add12('Victorian','Beds',[('vbedd','High-back carved bed','queen bedroom sleep rosewood',vbed,FA)])
add12('Victorian','Lamps',[('gasol','Gaslight chandelier','light ceiling brass etched glass globes dining parlor',gasol)],'c')
add12('Victorian','Lamps',[('gaswl','Gaslight wall sconce','light wall brass etched glass hallway',gaswl)],'w')
add12('Victorian','Lamps',[('frtab','Fringed silk lamp','light table parlor shade tassels',frlamp,['#dcc79a','#b5524e','#6f8f7a','#7a5a8a','#d79a9a']),('frflo','Fringed silk floor lamp','light standing parlor shade tassels',O(frlamp,flr=True),['#dcc79a','#b5524e','#6f8f7a','#7a5a8a','#d79a9a']),('gwtwl','Painted parlor lamp','light table hurricane globes roses',gwtw)])
add12('Victorian','Plants',[('ferns','Fern on a turned stand','boston fern plant parlor',ferns)])
add12('Victorian','Little things',[('vcloc','Carved tall clock','grandfather clock hall parlor living rosewood',mclock2,RSC)])
