"""Made for the lighthouse keeper's house of 1874 (runs in kit2's namespace, after kit44): painted pine, brass and rope, ticking stripes, ship's lamps, a great glass lens, and things a keeper, a sailor or a model maker would own. All our own drawing."""
NV5,RD5,WH5,BR5,PN5,IR5,RP5,OK5,CP5=(.13,.20,.33),(.66,.15,.13),(.95,.94,.90),(.84,.64,.28),(.74,.54,.33),(.085,.085,.095),(.76,.63,.42),(.46,.29,.16),(.80,.45,.28)
PT5=['#e9ebe6','#5f7f96','#2f4566','#a5392f','#7f9c8c','#d9b45a'];WD5=['#ffffff','#c9b08c','#8a6a52','#dfe3e2'];FB5=['#f1eee4','#4a6584','#a5433a','#c8a552','#6f8f86','#2f4460']
_ch=lambda m,mat,x,y,z,C,r=.010,**k:S(m,mat,r,(x,y,z),C,n=9,**k)
def rop5(m,P,r=.012,C=RP5,k=6,tw=26):   # a laid rope: three strands that wind round one another
    P=np.array(curve(P,k) if k else P,float);l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]);n=max(4,min(160,int(l[-1]/(r*2.6))));q=np.stack([np.interp(np.linspace(0,l[-1],n),l,P[:,i]) for i in range(3)],1);d=np.gradient(q,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;u=np.cross(d,[.13,.97,.2]);u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;v=np.cross(d,u);t=np.linspace(0,l[-1],n)/(r*7)*2*pi
    for j in range(3):a=(t+j*2*pi/3)[:,None];T(m,'cord',[tuple(p) for p in q+(u*np.cos(a)+v*np.sin(a))*r*.52],r*.60,5,tuple(c*(1-.07*j) for c in C))
def coil5(m,x,y,z,R,r=.012,n=3,C=RP5):[ring(m,'cord',R-.4*r*(i%2),r,(x,y+r+i*r*1.8,z),tuple(c*(1-.05*(i%3)) for c in C),n=36,q=6) for i in range(n)]
def star5(m,x,y,z,r,C=BR5,mat='brass',t=.006,n=8):upr(m,mat,[((r if i%2==0 else r*.36)*np.sin(i*pi/n)*(1 if (i//2)%2==0 or i%2 else .66)+0,(r if i%2==0 else r*.36)*np.cos(i*pi/n)*(1 if (i//2)%2==0 or i%2 else .66)) for i in range(2*n)],z,t,C,.0015,c=(x,y,0))
def corn5(m,w,h,d,y=0,C=BR5):   # brass corners of a sea-going chest
    for sx in(-1,1):
        for yy in(y,y+h-.045):bv2(m,'brass',.055,.045,.004,sx*(w/2-.0275),yy,d/2+.001,C,r=.001,uvrot=False);bv2(m,'brass',.004,.045,.055,sx*(w/2+.001),yy,d/2-.0275,C,r=.001,uvrot=False)
def bnd5(m,mat,w,h,d,x,y,z,C,n):   # a face of matched boards: grooves only
    for i in range(1,n):bv2(m,mat,.005,h,.003,x-w/2+w*i/n,y,z,tuple(c*.62 for c in C),r=.0005)
def leg5(m,x,z,h,x2=None,z2=None,r=.020,C=PN5,mat='oak'):   # a turned leg that may splay
    x2=x if x2 is None else x2;z2=z if z2 is None else z2;P=[(0,.62),(.10,.80),(.28,1.12),(.40,.80),(.44,1.02),(.48,.80),(.75,1.0),(1,.70)];limb(m,mat,[(x2+(x-x2)*t,h*t,z2+(z-z2)*t) for t,_ in P],[2*r*q for _,q in P],None,C,k=0,n=10)
def tick5(m,mat,w,h,d,c,C,at,ax=0,r5=.0055,K5=(.30,.38,.52),rx=0,**k):   # a rounded box of striped cloth: the stripes are woven in, so they follow every bulge
    k.setdefault('seg',.09);P,F,U=box(w,h,d,**k);N=smooth(P,F);C=np.asarray(C,float);A=np.c_[P,N,U];E=sorted(e for q in at for e in(q-r5,q+r5));T_=[A[f] for f in F];O=[]
    for t in T_:
        lo,hi=t[:,ax].min(),t[:,ax].max();L_=[e for e in E if lo+1e-6<e<hi-1e-6];q=t
        for e in L_+[None]:
            if e is None:a=q;q=None
            else:
                a=[];b=[]
                for u,v in zip(q,np.roll(q,-1,0)):
                    su,sv=u[ax]-e,v[ax]-e
                    if su<=1e-9:a.append(u)
                    if su>=-1e-9:b.append(u)
                    if su*sv<-1e-18:x_=u+(v-u)*su/(su-sv);a.append(x_);b.append(x_)
                a,q=np.array(a),np.array(b)
            if len(a)>2:mid=a[:,ax].mean();O.append((a,sum(mid>z for z in E)%2))
            if q is None or len(q)<3:break
    V=np.concatenate([a for a,_ in O]);c_=np.concatenate([np.tile(K5 if o else C,(len(a),1)) for a,o in O]);F=[];n=0
    for a,_ in O:F+=[(n,n+i,n+i+1) for i in range(1,len(a)-1)];n+=len(a)
    q,i=np.unique(np.round(np.c_[V,c_],5),axis=0,return_inverse=True);i=i.ravel();F=i[np.array(F)];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])];N=q[:,3:6]/(np.linalg.norm(q[:,3:6],axis=1,keepdims=True)+1e-9);m.merge(M().add(mat,q[:,:3],F,q[:,6:8],q[:,8:11],N),c,rx=rx)
def cush5(m,w,d,x,y,z,h=.09,mat='linen',st=True,C=(1,1,1),n=9):   # a cushion with ticking stripes
    tick5(m,mat,w,h,d,(x,y+h/2,z),C,[-w/2+w*(i+.5)/n for i in range(n)] if st else [],r=.035,seg=.06,puff=.016)
# ---------- seats
def lhwin():   # a bow-back armchair with a saddle seat
    m=M();h=.44;sq=lambda a,p:np.sign(np.cos(a))*abs(np.cos(a))**p;Q=[(.27*np.sign(np.cos(a))*abs(np.cos(a))**.7,.22*np.sign(np.sin(a))*abs(np.sin(a))**.8) for a in np.linspace(0,2*pi,41)[:-1]];slab(m,'gloss',Q,h-.02,.040,r=.014);[leg5(m,x*.17,z*.13,h-.01,x*.25,z*.22,.018,(1,1,1),'gloss') for x in(-1,1) for z in(-1,1)];[T(m,'gloss',[(x*.215,.17,-.18),(x*.215,.17,.18)],.010,7) for x in(-1,1)];T(m,'gloss',[(-.215,.17,0),(.215,.17,0)],.010,7)
    A=np.linspace(pi*.96,2*pi+pi*.04,19);T(m,'gloss',[(.285*np.cos(a),h+.235,.235*np.sin(a)+.0) for a in A],.016,8);[limb(m,'gloss',[(s*.285,h+.235,.02),(s*.30,h+.24,.12),(s*.31,h+.235,.19)],[.03,.045,.05],.022,k=4,up=(0,1,0)) for s in(-1,1)]
    B_=np.linspace(0,pi,25);hoop=[(.225*np.cos(a),h+.02+.56*np.sin(a)**.8,-.19-.10*np.sin(a)) for a in B_];T(m,'gloss',hoop,.013,8)
    for i in range(7):x=(i-3)*.055;top=h+.02+.56*(1-(x/.225)**2)**.40;T(m,'gloss',[(x*.80,h+.01,-.165),(x*.93,h+.23,-.225),(x,top,-.19-.10*(1-(x/.225)**2)**.5)],.0065,6,k=3)
    for s in(-1,1):[T(m,'gloss',[(s*x*.92,h+.01,z*.86),(s*x,h+.232,z)],.0075,6) for x,z in((.272,.06),(.290,.13))]
    return m
def lhcap():   # a captain's chair: a low round back on turned spindles
    m=M();h=.44;Q=[(.26*np.cos(a),.24*np.sin(a)) for a in np.linspace(0,2*pi,41)[:-1]];slab(m,'oak',Q,h-.025,.045,OK5,.015);[leg5(m,x*.17,z*.15,h-.02,x*.23,z*.23,.021,OK5) for x in(-1,1) for z in(-1,1)];ring(m,'oak',.225,.011,(0,.16,0),OK5,n=36);A=np.linspace(pi*.90,2*pi+pi*.10,21);limb(m,'oak',[(.275*np.cos(a),h+.265,.255*np.sin(a)) for a in A],.055,.030,OK5,up=(0,1,0),k=0);limb(m,'oak',[(.268*np.cos(a),h+.325,.248*np.sin(a)-.012) for a in np.linspace(pi*1.18,pi*1.82,15)],.028,[.03,.07,.10,.11,.12,.12,.12,.12,.12,.12,.12,.11,.10,.07,.03],OK5,up=(0,1,0),k=0)
    for a in np.linspace(pi*.98,2*pi+pi*.02,11):c,s=np.cos(a),np.sin(a);limb(m,'oak',[(.235*c,h+.01,.215*s),(.255*c,h+.10,.235*s),(.270*c,h+.25,.25*s)],[.016,.028,.016],None,OK5,k=3)
    BW(m,'leather',.40,.045,.36,(0,h+.035,.02),(.26,.32,.40),r=.020,seg=.05,puff=.02);return m
def lhrok():   # a ladder-back rocking chair with a woven seat
    m=M();h=.42
    for s in(-1,1):
        x=s*.25;limb(m,'oak',[(x,.025,.40),(x,.0,.10),(x,.012,-.18),(x,.085,-.46)],.024,.045,PN5,up=(0,1,0),k=8);limb(m,'oak',[(x,.02,.20),(x,h*.6,.21),(x,h+.22,.215)],[.036,.030,.026],None,PN5,k=3);limb(m,'oak',[(x,.02,-.20),(x,h,-.215),(x*.97,h+.40,-.29),(x*.95,h+.76,-.38)],[.036,.034,.032,.026],None,PN5,k=6);S(m,'oak',.022,(x*.95,h+.785,-.385),PN5,n=12);limb(m,'oak',[(x,h+.225,-.25),(x*1.04,h+.235,.0),(x*1.08,h+.225,.27)],[.035,.045,.065],.022,PN5,up=(0,1,0),k=5);[T(m,'oak',[(x,y,-.20),(x,y,.20)],.010,7,PN5) for y in(.18,.30)]
    [T(m,'oak',[(-.25,y,z),(.25,y,z)],.010,7,PN5) for y,z in((.20,.20),(.31,.21),(.24,-.205))]
    for i in range(4):y=h+.20+.155*i;z=-.255-.040*i-.012*i;limb(m,'oak',[(-.235,y,z),(-.12,y+.016,z-.022),(0,y+.022,z-.028),(.12,y+.016,z-.022),(.235,y,z)],.012,.075+.008*i,PN5,up=(0,1,0),k=5)
    for i in range(20):
        t=(i+.5)/20-.5;C=tuple(c*(1-.10*(i%2)) for c in(.82,.70,.46));T(m,'cord',[(t*.48,h+.008,-abs(t)*.40),(t*.48,h+.012,.20)],.011,5,C);T(m,'cord',[(t*.48,h+.008,-.20),(t*.48,h+.012,-abs(t)*.40)],.011,5,C)
        j=abs(t)*.40*0
    [T(m,'cord',[(-.25,h+.004,z),(.25,h+.004,z)],.014,6,(.80,.68,.44)) for z in(-.205,.205)];cush5(m,.44,.40,0,h+.022,0,.06,n=8);return m
def lhset(w=1.42):   # a high-backed settle with a lid seat and a striped cushion
    m=M();h,d,H=.42,.48,1.22;K='gloss';bv2(m,K,w-.06,h-.06,d-.06,0,.05,.0,uvrot=False);bv2(m,K,w,.055,d-.02,0,0,.0,uvrot=False);bv2(m,K,w-.02,.035,d,0,h-.02,.01,r=.008);n=3;e=(w-.06)/n;[(bv2(m,K,e-.10,h-.17,.012,(i-1)*e,.10,d/2-.030,(.90,.90,.90),r=.003)) for i in range(n)]
    for s in(-1,1):upr5=[(-d/2,0),(d/2-.02,0),(d/2-.02,h+.02),(d/2-.05,h+.20),(d/2-.10,h+.25),(-.02,h+.28),(-.10,h+.42),(-.13,H),(-d/2,H)];o=M();upr(o,K,upr5,-.014,.028,r=.005);m.merge(o,(s*(w/2-.012),0,0),ry=-pi/2)
    bv2(m,K,w-.03,H-h,.022,0,h,-d/2+.02);nb=round(w/.14);bnd5(m,K,w-.05,H-h-.06,0,0,h+.03,-d/2+.032,(1,1,1),nb);bv2(m,K,w+.05,.03,.17,0,H-.01,-d/2+.075,r=.010);[bv2(m,K,.018,.018,.10,0,0,0) for _ in ()];cush5(m,w-.08,d-.10,0,h+.015,.02,.075,n=17);[BW(m,'linen',.36,.32,.12,(s*.44,h+.24,-d/2+.12),(.92,.92,.90) if s<0 else (.62,.70,.82),r=.05,seg=.05,puff=.03,rx=-.20) for s in(-1,1)];[cyl2(m,'brass',.012,.02,s*e/2,h-.07,d/2-.028,BR5,n=10,rx=pi/2) for s in(-1,1)];return m
def lhsof(w=1.86,n=3):   # a roll-arm sofa in ticking stripes on turned feet with brass wheels
    m=M();d,h=.86,.44;K='linen'
    for x in(-w/2+.10,w/2-.10):
        for z in(-d/2+.10,d/2-.10):L(m,'oak',[(0,.045),(.016,.045),(.030,.09),(.024,.13),(.032,.16),(0,.16)],(x,0,z),OK5,n=14);cyl2(m,'brass',.022,.018,x-.009,.022,z,BR5,n=14,rz=-pi/2)
    BW(m,K,w-.10,.17,d-.08,(0,.235,0),(.86,.87,.88),r=.03,seg=.08);e=(w-.36)/n
    for i in range(n):x=(i-(n-1)/2)*e;cush5(m,e-.012,d-.24,x,h-.115,.08,.15,K,n=7);tick5(m,K,e-.02,.46,.17,(x,h+.265,-d/2+.23),(1,1,1),[-e/2+e*(j+.5)/7 for j in range(7)],rx=-.16,r=.06,seg=.05,puff=.03)
    BW(m,K,w-.20,.56,.16,(0,h+.12,-d/2+.10),r=.06,seg=.07,rx=-.10);limb(m,K,[(-w/2+.14,h+.40,-d/2+.045),(0,h+.42,-d/2+.045),(w/2-.14,h+.40,-d/2+.045)],.13,.12,(1,1,1),k=4)
    for s in(-1,1):BW(m,K,.15,.32,d-.10,(s*(w/2-.10),h-.06,.02),r=.035,seg=.07);limb(m,K,[(s*(w/2-.085),h+.15,-d/2+.10),(s*(w/2-.085),h+.14,0),(s*(w/2-.085),h+.13,d/2-.05)],.19,.17,(1,1,1),k=3);ring(m,'cord',.082,.007,(s*(w/2-.085),h+.13,d/2-.042),(.30,.38,.52),n=26,rx=pi/2,q=5)
    BW(m,'wool',.40,.34,.13,(-w/2+.36,h+.22,.0),(.30,.40,.56),r=.05,seg=.05,puff=.03,rx=-.30);return m
def lharm():m=lhsof(.98,1);return m
def lhstl(h=.46):m=M();cyl2(m,'gloss',.17,.035,0,h-.035,0,n=34);[leg5(m,.10*np.cos(a),.10*np.sin(a),h-.03,.17*np.cos(a),.17*np.sin(a),.018,(1,1,1),'gloss') for a in np.arange(3)*2.094+pi/6];return m
def lhhis():return lhstl(.66)
def lhott(R=.27,h=.38):   # a stool wound with rope from floor to seat
    m=M();cyl2(m,'oak',R-.03,h-.04,0,.02,0,OK5,n=28)
    for i in range(13):f=(i+.5)/13;ring(m,'cord',R-.012+.022*np.sin(f*pi),.016,(0,.022+(h-.06)*f,0),tuple(c*(1-.06*(i%2)) for c in RP5),n=44,q=7)
    BW(m,'linen',2*R-.04,.09,2*R-.04,(0,h+.0,0),(1,1,1),r=.045,seg=.05,puff=.02) if 0 else L(m,'linen',[(0,0),(R-.02,0),(R-.005,.025),(R-.03,.065),(R*.5,.085),(0,.088)],(0,h-.045,0),n=40,sm=2);return m
def lhdin():   # a plank-seat kitchen chair with an arrow back
    m=M();h=.45;K='gloss';slab(m,K,[(-.20,-.18),(.20,-.18),(.225,.0),(.22,.18),(.15,.215),(-.15,.215),(-.22,.18),(-.225,.0)],h-.03,.034,r=.010);[leg5(m,x*.15,z*.14,h-.02,x*.20,z*.20,.017,(1,1,1),K) for x in(-1,1) for z in(-1,1)];[T(m,K,[(-.185,y,z),(.185,y,z)],.009,7) for y,z in((.19,.185),(.24,-.18))];[T(m,K,[(x*.185,.21,-.18),(x*.185,.21,.18)],.009,7) for x in(-1,1)]
    for x in(-1,1):limb(m,K,[(x*.165,h,-.155),(x*.185,h+.22,-.20),(x*.200,h+.44,-.265)],[.030,.028,.024],None,k=4)
    limb(m,K,[(-.225,h+.40,-.262),(-.11,h+.425,-.272),(0,h+.430,-.276),(.11,h+.425,-.272),(.225,h+.40,-.262)],.018,.095,up=(0,1,0),k=5);[limb(m,K,[(x*.75,h,-.158),(x*.9,h+.14,-.182),(x,h+.23,-.202),(x,h+.38,-.250)],[.012,.016,.036,.012],.010,k=4) for x in(-.10,-.034,.034,.10)];return m
# ---------- tables
def lhtab(w=1.80,d=.86,h=.75):   # a long scrubbed table on turned legs, a painted base
    m=M();n=6;[bv2(m,'oak',w,.034,d/n-.003,0,h-.034,-d/2+d*(i+.5)/n,tuple(c*(1-.05*(i%3)) for c in PN5),r=.004) for i in range(n)];[bv2(m,'oak',.06,.036,d+.01,s*(w/2-.03),h-.035,0,(.66,.47,.28),r=.004) for s in(-1,1)];bv2(m,'gloss',w-.16,.11,d-.16,0,h-.145,0,uvrot=False);[(bv2(m,'gloss',.09,.14,.09,x*(w/2-.10),h-.175,z*(d/2-.10)),leg5(m,x*(w/2-.10),z*(d/2-.10),h-.17,None,None,.036,(1,1,1),'gloss')) for x in(-1,1) for z in(-1,1)];bv2(m,'gloss',.44,.085,.012,0,h-.135,d/2-.078,(.93,.93,.93));S(m,'brass',.013,(0,h-.092,d/2-.060),BR5,n=10);return m
def lhrnd(R=.54,h=.75):m=M();cyl2(m,'oak',R,.030,0,h-.030,0,PN5,n=48);[bv2(m,'oak',.0035,.0012,2*np.sqrt(max(.001,R*R-x*x))-.03,x,h-.0008,0,(.40,.28,.17),r=.0003) for x in(-.36,-.18,0,.18,.36)];L(m,'gloss',[(0,.10),(.06,.10),(.075,.14),(.045,.20),(.040,.34),(.062,.44),(.040,.52),(.045,h-.10),(.12,h-.045),(0,h-.03)],n=22,sm=2);[limb(m,'gloss',[(.04*np.cos(a),.15,.04*np.sin(a)),(.20*np.cos(a),.13,.20*np.sin(a)),(.36*np.cos(a),.03,.36*np.sin(a))],[.09,.075,.055],.045,up=(0,1,0),k=5) for a in np.arange(4)*pi/2+pi/4];return m
def lhcof(w=1.12,d=.66,h=.42):   # a ship's hatch cover made into a low table
    m=M();n=5;f=.075;[bv2(m,'oak',w-2*f+.01,.034,(d-2*f)/n-.006,0,h-.040,-d/2+f+(d-2*f)*(i+.5)/n,tuple(c*(1-.07*(i%2)) for c in OK5),r=.004) for i in range(n)];[bv2(m,'oak',w,.055,f,0,h-.055,s*(d/2-f/2),OK5,r=.006) for s in(-1,1)];[bv2(m,'oak',f,.055,d-2*f+.01,s*(w/2-f/2),h-.055,0,OK5,r=.006) for s in(-1,1)];corn5(m,w,.055,d,h-.055)
    for sx in(-1,1):
        bv2(m,'brass',.13,.004,.055,sx*(w/2-.19),h-.0045,0,BR5,r=.001);ring(m,'brass',.030,.005,(sx*(w/2-.19),h+.004,0),BR5,n=22,q=6);[limb(m,'black',[(sx*(w/2-.10),h-.05,sz*(d/2-.09)),(sx*(w/2-.15),0,sz*(d/2-.04))],.032,.032,IR5,k=0) for sz in(-1,1)];bv2(m,'black',.022,.022,d-.16,sx*(w/2-.125),.14,0,IR5)
    bv2(m,'black',w-.25,.022,.022,0,.14,0,IR5,uvrot=False);return m
def lhsid(R=.23,h=.56):   # a small barrel with a round top
    m=M();n=16
    for i in range(n):a=(i+.5)*2*pi/n;C=tuple(c*(1-.09*(i%3)) for c in(.58,.40,.24));P=[(np.cos(a)*r,y,np.sin(a)*r) for y,r in((0,R*.80),(h*.25,R*.94),(h*.5,R),(h*.75,R*.94),(h-.03,R*.80))];limb(m,'oak',P,2*R*np.sin(pi/n)*1.02,.024,C,up=(np.cos(a),0,np.sin(a)),k=5)
    [ring(m,'black',R*q+.012,.010,(0,y,0),IR5,n=40,q=5) for q,y in((.85,.045),(.955,.17),(.955,h-.20),(.85,h-.075))];cyl2(m,'oak',R*1.02,.028,0,h-.028,0,PN5,n=40);return m
def lhcht(w=1.30,d=.82,h=.90):   # a chart table: a slanted top with a rolled chart, shallow drawers
    m=M();K='gloss';y0=.34;bv2(m,K,w-.04,h-y0-.10,d-.08,0,y0,0,uvrot=False);r=4;H_=(h-y0-.13)/r;[(bv2(m,K,w-.07,H_-.010,.016,0,y0+.012+H_*i,d/2-.040,(.94,.94,.94),r=.003),[(bv2(m,'brass',.10,.030,.006,s*w*.27,y0+.012+H_*(i+.32),d/2-.031,BR5,r=.002),T(m,'brass',[(s*w*.27-.03,y0+.02+H_*(i+.36),d/2-.028),(s*w*.27,y0+.005+H_*(i+.36),d/2-.012),(s*w*.27+.03,y0+.02+H_*(i+.36),d/2-.028)],.004,5,BR5)) for s in(-1,1)]) for i in range(r)];[leg5(m,x*(w/2-.07),z*(d/2-.09),y0+.01,None,None,.030,(1,1,1),K) for x in(-1,1) for z in(-1,1)]
    o=M();bv2(o,'oak',w+.04,.030,d+.04,0,0,0,PN5,r=.006);bv2(o,'oak',w+.04,.022,.025,0,.028,d/2+.006,PN5);q=M();quad(q,'pic_lhcht',1.02,.66,(0,0,0),uv=1);o.merge(q,(-.04,.0325,-.03),rx=-pi/2);[o.merge(z_) for z_ in ()];L(o,'paper',[(0,0),(.022,0),(.022,.62),(0,.62)],(-.31+0,.056,-d/2+.075),(.93,.89,.78),n=16,rz=-pi/2);bv2(o,'brass',.30,.010,.030,.38,.034,.10,BR5,r=.002);o.merge(M()) if 0 else None
    for s in(-1,1):limb(o,'brass',[(.20+s*.030,.036,.24),(.20+s*.006,.040,.14),(.20,.042,.10)],.006,.005,BR5,k=0)
    m.merge(o,(0,h-.075,0),rx=.09);return m
def lhdsk(w=1.12,d=.60,h=.76):   # the keeper's desk: a slanted lid, pigeonholes and a brass rail
    m=M();C=OK5;[leg5(m,x*(w/2-.05),z*(d/2-.05),h-.15,None,None,.028,C) for x in(-1,1) for z in(-1,1)];bv2(m,'oak',w,.17,d,0,h-.17,0,C,uvrot=False,r=.006);[(bv2(m,'oak',w/2-.04,.12,.014,s*w/4,h-.145,d/2-.002,tuple(c*1.12 for c in C),r=.003),S(m,'brass',.013,(s*w/4,h-.085,d/2+.016),BR5,n=10)) for s in(-1,1)];z0=-d/2+.12;bv2(m,'oak',w,.42,.016,0,h,-d/2+.010,C,uvrot=False);[bv2(m,'oak',.018,.42,.22,s*(w/2-.009),h,z0,C) for s in(-1,1)];[bv2(m,'oak',w-.03,.014,.21,0,h+y,z0,C,uvrot=False) for y in(.0,.20,.406)];[bv2(m,'oak',.010,.20,.20,(i-3)*(w-.03)/7+(w-.03)/14,h+.205,z0,C) for i in range(0,6)]
    g=rnd(4);[BW(m,'paper',.10+.02*g.rand(),.006+.01*g.rand(),.17,((i-3)*(w-.03)/7,h+.225+.016*j,z0+.005),(.94,.91,.82),r=.001) for i in range(7) for j in range(g.randint(1,5))];x=-w/2+.05
    for i in range(12):
        t=.024+.020*g.rand();H_=.13+.05*g.rand();bv2(m,'leather',t-.002,H_,.13,x+t/2,h+.014,z0-.01,[(.36,.12,.10),(.13,.19,.31),(.45,.30,.15),(.15,.27,.22)][g.randint(4)],r=.004);x+=t
        if x>w/2-.42:break
    o=M();bv2(o,'oak',w-.02,.020,.36,0,0,0,C,r=.004,uvrot=False);bv2(o,'leather',w-.14,.003,.28,0,.020,0,(.16,.27,.25));bv2(o,'oak',w-.04,.018,.018,0,.018,.165,C);bv2(o,'paper',.40,.022,.25,-.06,.023,.0,(.95,.92,.83),r=.004);[BW(o,'card',.15,.001,.003,(-.06+s*.10,.0465,-.09+.022*i),(.35,.33,.40),r=.0003) for s in(-1,1) for i in range(8)];bv2(o,'leather',.42,.006,.27,-.06,.0205,0,(.22,.12,.09),r=.002);m.merge(o,(0,h+.035,.10),rx=.20)
    [L(m,'brass',[(0,0),(.007,0),(.004,.02),(.007,.045),(0,.05)],(x,h+.42,z0+.09),BR5,n=9) for x in np.linspace(-w/2+.03,w/2-.03,9)];T(m,'brass',[(-w/2+.03,h+.468,z0+.09),(w/2-.03,h+.468,z0+.09)],.006,7,BR5);return m
def lhwrk(w=1.50,d=.66,h=.86):   # a model maker's bench with a hull on the stocks
    m=M();bv2(m,'oak',w,.055,d,0,h-.055,0,PN5,r=.006);[bv2(m,'oak',.09,h-.05,.09,x*(w/2-.09),0,z*(d/2-.08),PN5) for x in(-1,1) for z in(-1,1)];bv2(m,'oak',w-.10,.030,d-.10,0,.20,0,(.66,.47,.28),uvrot=False);bv2(m,'oak',w-.14,.10,.03,0,h-.15,d/2-.09,PN5,uvrot=False);bv2(m,'oak',w,.36,.022,0,h,-d/2+.012,PN5,uvrot=False)
    for i,(l,C) in enumerate(((.20,OK5),(.23,RD5),(.18,OK5),(.25,NV5),(.21,OK5),(.17,RD5),(.22,OK5))):x=-w/2+.14+i*.115;L(m,'oak',[(0,0),(.010,0),(.013,.03),(.009,.09),(0,.095)],(x,h+.21,-d/2+.045),C,n=10);bv2(m,'alu',.012,l-.09,.004,x,h+.215-(l-.09),-d/2+.045,(.72,.73,.75))
    bv2(m,'oak',.90,.014,.03,-w/2+.50,h+.198,-d/2+.045,OK5);hull5(m,.05,h+.055,.05,.62,1.);[bv2(m,'oak',.03,.06,.13,x,h,.05,PN5) for x in(-.13,.23)];[bv2(m,'pine' if 0 else 'oak',.32,.008,.022,.42+.015*i,h+.009*i,.17-.03*i,PN5,uvrot=False) for i in range(5)];L(m,'alu',[(0,0),(.035,0),(.035,.075),(.030,.075),(0,.07)],(-.52,h,.10),(.70,.72,.74),n=18);[T(m,'oak',[(-.52,h+.03,.10),(-.52+.03*np.cos(a),h+.17,.10+.03*np.sin(a))],.004,5,c) for a,c in((0,RD5),(2,NV5),(4.2,PN5))]
    bv2(m,'black',.10,.09,.16,w/2-.06,h-.05,d/2-.10,IR5,r=.008);T(m,'alu',[(w/2-.02,h-.02,d/2-.02),(w/2-.02,h-.02,d/2+.08)],.010,7,(.7,.7,.72));T(m,'alu',[(w/2-.10,h-.02,d/2+.075),(w/2+.06,h-.02,d/2+.075)],.006,6,(.7,.7,.72));[BW(m,'oak',.30,.035,.12,(-.35+.36*i,.262,.05),PN5,r=.004) for i in range(3)];return m
def hull5(m,x,y,z,l,s=1.,C1=RD5,C2=NV5,deck=PN5,mat='gloss'):   # a model hull: lower half painted, a planked deck; the keel stands on y
    n,k=25,9;U=np.linspace(-1,1,n);hw=lambda u:l*.115*np.clip(1-abs(u)**(2.6 if u<0 else 2.2),0,1)**.72;dp=l*.17;sh=lambda u:l*.05*u*u
    for q,(a,b,C) in enumerate(((0,.52,C1),(.52,1.,C2))):
        for s_ in(-1,1):
            V=[]
            for u in U:
                for t in np.linspace(a,b,k):V.append((x+u*l/2*(.90+.10*t),y+t*(dp+sh(u)),z+s_*hw(u)*np.sin(min(1,t*1.12)*pi/2)**.75))
            V=np.array(V);i=np.arange(n*k).reshape(n,k);p,r_,t_,w_=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel();F=np.concatenate([np.c_[p,r_,t_],np.c_[p,t_,w_]]);F=F if s_>0 else F[:,::-1];m.add(mat,V,F,V[:,[0,1]],C,smooth(V,F))
    V=[];[V.extend([(x+u*l/2*.995,y+.93*(dp+sh(u)),z-hw(u)*.97),(x+u*l/2*.995,y+.93*(dp+sh(u)),z+hw(u)*.97)]) for u in U];V=np.array(V);F=np.concatenate([[[2*i,2*i+1,2*i+3],[2*i,2*i+3,2*i+2]] for i in range(n-1)]);m.add('oak',V,F,V[:,[0,2]],deck,np.tile((0,1.,0),(len(V),1)));[T(m,'oak',[(x+u*l/2,y+dp+sh(u),z+s_*hw(u)) for u in U],l*.006,5,OK5) for s_ in(-1,1)];bv2(m,'oak',l*.92,.010*l/.6,.010*l/.6,x,y-.006,z,OK5,uvrot=False)
# ---------- storage
def lhche(w=.96,d=.48,h=.46):   # a sea chest with rope handles and a painted star
    m=M();K='gloss';bv2(m,K,w,h-.08,d,0,.02,0,uvrot=False,r=.005);bv2(m,K,w+.03,.035,d+.03,0,0,0,uvrot=False);bv2(m,K,w+.03,.055,d+.03,0,h-.055,0,r=.010,uvrot=False);star5(m,0,.20,d/2+.001,.11,BR5,'brass',.004);corn5(m,w,h-.10,d,.03);bv2(m,'brass',.07,.09,.006,0,h-.13,d/2+.002,BR5,r=.002) if 0 else None;[bv2(m,'black',.045,h-.06,.006,s*w*.32,.02,d/2+.002,IR5,r=.001) for s in(-1,1)]
    for s in(-1,1):bv2(m,'oak',.03,.05,.22,s*(w/2+.012),.27,0,OK5);rop5(m,[(s*(w/2+.02),.275,-.085),(s*(w/2+.055),.20,-.06),(s*(w/2+.062),.17,0),(s*(w/2+.055),.20,.06),(s*(w/2+.02),.275,.085)],.011)
    return m
def camp5(m,w,h,d,rows,C=OK5,feet=True):   # a chest that comes apart for travel: flush brass pulls and corners
    y=.10 if feet else 0;feet and [L(m,'oak',[(0,0),(.018,0),(.030,.04),(.022,.075),(.034,.10),(0,.10)],(x*(w/2-.07),0,z*(d/2-.07)),C,n=14) for x in(-1,1) for z in(-1,1)];bv2(m,'oak',w,h-y,d,0,y,0,C,uvrot=False,r=.005);H_=(h-y-.02)/rows
    for i in range(rows):
        top=i==rows-1
        for x,W in(((-w/4,w/2-.02),(w/4,w/2-.02)) if top else ((0,w-.03),)):
            bv2(m,'oak',W,H_-.012,.010,x,y+.012+H_*i,d/2-.002,tuple(c*1.12 for c in C),r=.002,uvrot=False)
            for q in((0,) if top else (-1,1)):p=x+q*w*.27;yy=y+H_*(i+.5);bv2(m,'brass',.095,.050,.005,p,yy-.020,d/2+.007,BR5,r=.002);T(m,'brass',[(p-.028,yy+.012,d/2+.013),(p-.026,yy-.010,d/2+.018),(p+.026,yy-.010,d/2+.018),(p+.028,yy+.012,d/2+.013)],.0035,5,BR5)
    corn5(m,w,h-y,d,y);bv2(m,'brass',w+.004,.012,.004,0,y+(h-y)*.5-.006,d/2+.0085,BR5,r=.001) if rows%2==0 else None
def lhdrw():m=M();camp5(m,1.02,.92,.48,4);return m
def lhnst():m=M();camp5(m,.46,.60,.38,2);return m
def lhwar(w=1.10,h=1.98,d=.58):   # a painted wardrobe: board doors, a round window in each
    m=M();K='gloss';bv2(m,K,w,.09,d,0,0,0,uvrot=False);bv2(m,K,w-.02,h-.16,d-.03,0,.08,-.01);bv2(m,K,w+.07,.07,d+.05,0,h-.08,0,r=.016);bv2(m,K,w+.02,.05,d+.01,0,h-.12,0,r=.010)
    for s in(-1,1):
        x=s*(w/4-.004);W=w/2-.030;bv2(m,K,W,h-.26,.022,x,.11,d/2-.014,(.96,.96,.96),r=.004);bnd5(m,K,W,h-.30,0,x,.13,d/2-.0025,(1,1,1),4);[bv2(m,K,W-.03,.085,.012,x,y,d/2-.004,r=.003,uvrot=False) for y in(.18,h-.36)];ring(m,'brass',.105,.016,(x,1.42,d/2+.002),BR5,n=36,rx=pi/2,q=8);cyl2(m,'mirror',.096,.004,x,1.42,d/2-.001,(.75,.84,.88),n=32,rx=pi/2);[_ch(m,'brass',x+.105*np.cos(a),1.42+.105*np.sin(a),d/2+.016,(.70,.52,.22),.007) for a in np.arange(8)*pi/4+.39];S(m,'brass',.015,(s*.045,.98,d/2+.018),BR5,n=11)
    [L(m,'gloss',[(0,-.02),(.02,0),(.035,.03),(0,.03)],(x*(w/2-.05),0,z*(d/2-.05))) for x in() for z in()];return m
def lhbks(w=.82,h=2.04,d=.40):   # a rowboat stood on end, with shelves
    m=M();n=26;ys=np.linspace(0,h,n);f=lambda t:w/2*np.clip(1-(max(t,0)**2.7),0,1)**.62;dep=lambda t:d*(.92-.22*t**3);K='gloss';P=[]
    k=11;V=[]
    for y in ys:
        t=y/h;a=max(.004,f(t));e=dep(t)
        for j in range(k):q=pi*j/(k-1);V.append((-a*np.cos(q),y,-d/2+(d-e)*.0+e*(1-np.sin(q)**.62)*1. if 0 else d/2-e*np.sin(q)**.62))
    V=np.array(V);i=np.arange(n*k).reshape(n,k);p,r_,t_,w_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[p,r_,t_],np.c_[p,t_,w_]]);N_=smooth(V,F);out=N_[len(V)//2][2]<0;F=F if out else F[:,::-1];N_=N_ if out else -N_;m.add(K,V,F,V[:,[0,1]],(1,1,1),N_);V2=V.copy();V2[:,0]*=.965;V2[:,2]=d/2-(d/2-V[:,2])*.95;m.add('oak',V2,F[:,::-1],V2[:,[0,1]],PN5,-N_)
    for s in(-1,1):limb(m,'oak',[(s*max(.012,f(y/h)),y,d/2) for y in ys],.045,.030,OK5,k=0,n=8)
    for y in(.025,.42,.80,1.16,1.48,1.76):
        a=f(y/h)*.95;e=dep(y/h)*.94;Q=[(-a*np.cos(q),d/2-.012-(e-.012)*np.sin(q)**.62) for q in np.linspace(0,pi,17)];slab(m,'oak',Q,y,.022,PN5,.004)
    g=rnd(8);B_=[(.44,.11,.10),(.12,.20,.33),(.14,.28,.23),(.50,.34,.16),(.70,.62,.44),(.22,.26,.32)]
    for y,x0,x1 in((.045,-.32,.10),(.44,-.12,.32),(.82,-.31,.14),(1.18,-.05,.25)):
        x=x0
        while x<x1:t=.024+.022*g.rand();H_=.20+.09*g.rand();bv2(m,'card',t-.002,H_,.17,x+t/2,y+.0025,.02,B_[g.randint(6)],r=.004);x+=t
    hull5(m,.18,.845-.0,.05,.22);T(m,'oak',[(.18,.88,.05),(.18,1.10,.05)],.003,5,OK5);upr(m,'canvas',[(.10,.90),(.175,.90),(.175,1.08)],.048,.002,(.95,.93,.86));upr(m,'canvas',[(.185,.90),(.27,.90),(.185,1.07)],.048,.002,(.95,.93,.86));L(m,'ceramic',[(0,0),(.05,0),(.065,.05),(.04,.12),(.045,.14),(0,.14)],(-.12,1.185,.04),NV5,n=20,sm=2);[S(m,'ceramic',.030,(-.02+.075*i,1.525,.04),c,sy=.7,n=14) for i,c in enumerate(((.93,.86,.76),(.86,.66,.56),(.90,.88,.84)))];return m
def lhdre(w=1.30,h=2.0,d=.46):   # a tall kitchen dresser with striped china
    m=M();K='gloss';y0=.88;bv2(m,K,w,.08,d-.04,0,0,-.01,(.80,.80,.80),uvrot=False);bv2(m,K,w,y0-.11,d,0,.08,0,uvrot=False);bv2(m,'oak',w+.05,.035,d+.04,0,y0-.035,.01,PN5,r=.008);e=w/3
    for i in range(3):x=(i-1)*e;bv2(m,K,e-.02,.13,.016,x,y0-.19,d/2-.002,(.95,.95,.95),r=.003,uvrot=False);bv2(m,K,e-.02,y0-.33,.016,x,.11,d/2-.002,(.95,.95,.95),r=.003);bnd5(m,K,e-.02,y0-.35,0,x,.12,d/2+.0065,(1,1,1),4);S(m,'brass',.013,(x,y0-.125,d/2+.020),BR5,n=10);S(m,'brass',.013,(x+(e/2-.045)*(-1 if i==2 else 1),.55,d/2+.020),BR5,n=10)
    [bv2(m,K,.022,h-y0,.24,s*(w/2-.011),y0,-d/2+.12) for s in(-1,1)];bv2(m,K,w-.03,h-y0-.02,.012,0,y0,-d/2+.010);bnd5(m,K,w-.03,h-y0-.06,0,0,y0+.02,-d/2+.0175,(1,1,1),11);[bv2(m,K,w-.03,.020,.22,0,y,-d/2+.12,uvrot=False) for y in(1.24,1.58)];bv2(m,K,w+.08,.05,.32,0,h-.05,-d/2+.15,r=.014,uvrot=False)
    BL_=(.22,.36,.58)
    for y,z in((1.262,-.13),(1.602,-.13)):
        for i in range(5):x=(i-2)*.235;o=M();L(o,'ceramic',[(0,0),(.055,0),(.095,.014),(.100,.018),(.092,.018),(.05,.008),(0,.008)],n=30);[ring(o,'ceramic',r,.0022,(0,yy,0),BL_,n=30,q=5) for r,yy in((.088,.0165),(.060,.0105))];m.merge(o,(x,y+.098,-d/2+.045),rx=pi/2-.16)
    for i in range(4):x=(i-1.5)*.13;L(m,'ceramic',[(0,0),(.034,0),(.040,.07),(.036,.07),(.032,.008),(0,.008)],(x,y0+.0,-.09),WH5,n=20);[ring(m,'ceramic',.0385,.0025,(x,y0+yy,-.09),BL_,n=22,q=5) for yy in(.022,.050)];ring(m,'ceramic',.018,.005,(x+.052,y0+.038,-.09),WH5,n=14,rx=pi/2,q=6)
    L(m,'ceramic',[(0,0),(.06,0),(.075,.06),(.055,.13),(.045,.17),(.055,.19),(.050,.19),(0,.17)],(.45,y0,-.07),WH5,n=26,sm=2);[ring(m,'ceramic',r,.0035,(.45,y0+yy,-.07),BL_,n=26,q=5) for r,yy in((.074,.05),(.069,.085),(.057,.12))];L(m,'ceramic',[(0,0),(.09,0),(.12,.05),(.125,.075),(.118,.075),(0,.02)],(-.45,y0,-.06),WH5,n=30);ring(m,'ceramic',.122,.0035,(-.45,y0+.055,-.06),BL_,n=30,q=5);return m
def lhpeg(w=1.0):   # a peg rail with a yellow oilskin, a rain hat and a coil of rope
    m=M();bv2(m,'gloss',w,.11,.020,0,-.02,.010,r=.005,uvrot=False)
    for i in range(6):x=-w/2+w*(i+.5)/6;L(m,'gloss',[(0,0),(.010,0),(.008,.05),(.015,.065),(.012,.078),(0,.08)],(x,.030,.018),n=10,rx=pi/2-.18)
    YL=(.92,.68,.16);P=lambda i:-w/2+w*(i+.5)/6;x=P(1);limb(m,'smooth' if 0 else 'canvas',[(x,.0,.085),(x,-.12,.085),(x,-.40,.095),(x,-.78,.10)],[.14,.36,.40,.46],[.07,.11,.12,.13],YL,up=(0,0,1),k=4,n=18);[limb(m,'canvas',[(x+s*.15,-.10,.09),(x+s*.225,-.32,.10),(x+s*.215,-.56,.11)],[.11,.105,.10],.075,YL,k=4) for s in(-1,1)];[_ch(m,'brass',x+.012,-.20-.12*i,.158,BR5,.010) for i in range(4)];BW(m,'canvas',.012,.60,.006,(x,-.46,.158),(.76,.54,.10),r=.002);L(m,'canvas',[(.085,0),(.10,.03),(.055,.075),(0,.10)],(x,-.02,.10),YL,n=18) if 0 else None
    x=P(3);o=M();L(o,'canvas',[(.175,-.012),(.180,-.006),(.095,.022),(.085,.075),(.055,.105),(0,.115)],n=28,C=YL);m.merge(o,(x,-.10,.055),rx=pi/2-.25);x=P(4)+.03;[ring(m,'cord',.115-.006*(i%2),.011,(x,-.115-.004*i,.045+.017*i),tuple(c*(1-.06*(i%2)) for c in RP5),n=34,rx=pi/2,q=6) for i in range(4)];return m
def lhoar(w=1.70):   # two crossed oars that hold coats
    m=M()
    for s in(-1,1):
        o=M();T(o,'oak',[(-w/2,0,0),(w/2-.46,0,0)],.019,9,PN5);L(o,'gloss',[(0,0),(.020,0),(.022,.012),(.016,.10),(0,.105)],(-w/2-.02,0,0),n=12,rz=-pi/2) if 0 else None;limb(o,'gloss',[(w/2-.48,0,0),(w/2-.36,0,0),(w/2-.10,0,0),(w/2,0,0)],.018,[.036,.115,.135,.11],up=(0,1,0),k=4);T(o,'leather',[(-w/2+.20,0,0),(-w/2+.36,0,0)],.024,9,(.36,.22,.14));m.merge(o,(0,0,.030+.022*(s>0)),rz=s*.16 if s>0 else pi-.16)
    [T(m,'brass',[(x,-.02-.0*abs(x),.03),(x,-.05,.075),(x,-.03,.105),(x,.005,.11)],.006,6,BR5,k=4) for x in(-.55,-.28,.28,.55)];rop5(m,[(.055*np.cos(a),.055*np.sin(a),.055) for a in np.linspace(0,2*pi,17)],.010,k=0);return m
# ---------- beds
def bed5(m,w,l,h,x=0,z=0,C=(1,1,1),mat='linen',st=True):   # mattress, a cover turned down at the top, pillows
    BW(m,'cotton',w,.17,l,(x,h+.085,z),WH5,r=.045,seg=.10);tick5(m,mat,w+.03,.10,l*.70,(x,h+.140,z+l*.15),C,[-l*.29+.05*i for i in(0,1,3)] if st else [],ax=2,r5=.008,r=.045,seg=.07,puff=.014);BW(m,'cotton',w+.02,.05,.20,(x,h+.170,z-l*.22),WH5,r=.02,seg=.07);n=2 if w>1.1 else 1;[BW(m,'cotton',(w-.12)/n-.03,.13,.36,(x+(i-(n-1)/2)*(w-.08)/n,h+.215,z-l/2+.23),(.97,.96,.93),r=.055,seg=.05,puff=.03,rx=.10) for i in range(n)]
def lhbed(w=1.56,l=2.02):   # a four-post bed: low turned posts, a rope laced along the rails
    m=M();h=.40;K='gloss'
    for s in(-1,1):
        for z,H_ in((-l/2-.03,1.32),(l/2+.03,.86)):x=s*(w/2+.02);L(m,K,[(0,0),(.030,0),(.040,.05),(.030,.10),(.048,.16),(.048,h+.10),(.030,h+.14),(.044,h+.20),(.030,H_-.16),(.042,H_-.11),(.026,H_-.09),(.046,H_-.045),(.030,H_-.005),(0,H_)],(x,0,z),n=18,sm=2)
        bv2(m,K,.035,.13,l+.02,s*(w/2+.02),h-.12,0,uvrot=False);[rop5(m,[(s*(w/2+.038),h-.03,-l/2+.12+z_),(s*(w/2+.050),h-.055,-l/2+.17+z_),(s*(w/2+.038),h-.08,-l/2+.22+z_)],.007,k=3) for z_ in np.arange(0,l-.3,.21)]
    for z,H_,n in((-l/2-.03,1.08,9),(l/2+.03,.64,9)):[limb(m,K,[(-w/2,y,z),(0,y+(.07 if y>h+.1 else 0),z),(w/2,y,z)],.030,.075,up=(0,1,0),k=5) for y in(h-.02,H_)];[limb(m,K,[(x,h,z),(x,(h+H_)/2,z),(x,H_+.05*(1-(2*x/w)**2),z)],[.016,.030,.016],None,k=0,n=8) for x in np.linspace(-w/2+.14,w/2-.14,n)]
    bed5(m,w-.02,l-.03,h-.05);BW(m,'wool',w*.9,.05,.50,(0,h+.150,l/2-.34),(.24,.33,.48),r=.022,seg=.07,puff=.01);return m
def lhsng():   # a narrow iron-free bed with a boat's curved ends
    m=M();w,l,h=.94,1.94,.36;K='gloss'
    for z,H_ in((-l/2-.02,.94),(l/2+.02,.66)):o=M();Q=[(-w/2-.01,0),(w/2+.01,0),(w/2+.03,H_*.6),(w/2-.04,H_*.88),(w*.25,H_*.98),(0,H_),(-w*.25,H_*.98),(-w/2+.04,H_*.88),(-w/2-.03,H_*.6)];upr(m,K,Q,z-.018,.036,r=.008);ring(m,'brass',.075,.011,(0,H_-.22,z+(.018 if z<0 else .018)),BR5,n=30,rx=pi/2,q=7);star5(m,0,H_-.22,z+.019,.06);bnd5(m,K,w-.10,H_-.40,0,0,.12,z+.0195,(1,1,1),7)
    [bv2(m,K,.032,.17,l,s*(w/2),h-.14,0,uvrot=False) for s in(-1,1)];bed5(m,w-.05,l-.03,h-.06);return m
def lhbnk(w=1.0,l=2.02,H=2.02):   # ship's bunks: board sides, a curtain on a brass rod, a ladder, drawers below
    m=M();K='gloss';[bv2(m,K,.032,H,w,s*(l/2+.016),0,0) for s in(-1,1)];bv2(m,K,l,H-.02,.016,0,0,-w/2+.010);[bnd5(m,K,l,.72,0,0,y,-w/2+.0195,(1,1,1),15) for y in(.62,1.34)];bv2(m,K,l+.12,.055,w+.06,0,H-.03,0,r=.012);bv2(m,K,l,.38,w-.04,0,.02,-.01,(.97,.97,.97),uvrot=False);[(bv2(m,K,l/2-.04,.28,.016,s*l/4,.07,w/2-.028,(.94,.94,.94),r=.003,uvrot=False),bv2(m,'brass',.10,.035,.006,s*l/4,.20,w/2-.019,BR5,r=.002)) for s in(-1,1)]
    for y in(.40,1.14):bv2(m,K,l,.05,w-.03,0,y-.05,0,uvrot=False);bv2(m,K,l,.15,.028,0,y-.03,w/2-.016,r=.006,uvrot=False);o=M();bed5(o,w-.07,l-.05,0);m.merge(o,(0,y-.03,-.012),ry=pi/2)
    bv2(m,K,l,.030,.028,0,1.44,w/2-.016,uvrot=False);[bv2(m,K,.028,.20,.026,x,1.25,w/2-.016) for x in(-.90,-.50)] if 0 else None;x=l/2-.24;[limb(m,'oak',[(x+s*.17,0,w/2+.10),(x+s*.17,1.48,w/2+.016)],.042,.026,PN5,k=0) for s in(-1,1)];[T(m,'oak',[(x-.17,.24+.25*i,w/2+.10-.014*(i+1)),(x+.17,.24+.25*i,w/2+.10-.014*(i+1))],.014,8,PN5) for i in range(5)]
    for y in(1.04,1.94):T(m,'gloss',[(-l/2,y,w/2-.05),(l/2,y,w/2-.05)],.008,7,(.80,.60,.27))
    for y0,y1 in((.46,1.035),(1.20,1.935)):
        nx=16;V=[];ny=6
        for j in range(ny+1):
            for i in range(nx*2+1):t=i/(nx*2);V.append((-l/2+.03+.34*t,y0+(y1-y0)*j/ny,w/2-.05+.024*np.cos(i*pi/1.0*1.0+0)*(1-.35*j/ny)))
        V=np.array(V);i=np.arange(len(V)).reshape(ny+1,-1);p,r_,t_,w_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[p,r_,t_],np.c_[p,t_,w_]]);N_=smooth(V,F);[m.add('linen',V+np.array((0,0,.003*s)),F if s>0 else F[:,::-1],V[:,[0,1]],(1,1,1),N_*s) for s in(1,-1)]
    ring(m,'brass',.075,.012,(-l/2+.60,1.72,-w/2+.026),BR5,n=28,rx=pi/2,q=7);return m
# ---------- light
def lens5(m,R,y0,H,n=8,C=(.90,.97,.95)):   # rings of ground glass held in brass; every face bends the light level
    f=pi/n
    for k in range(n):
        a=k*2*pi/n;o=M();W=2*R*np.tan(f)*.96;hh=H*.44;L(o,'clear',[(0,0),(.09*R/.42,0),(.075*R/.42,.026),(.04*R/.42,.040),(0,.046)],(0,0,0),C,n=22,rx=pi/2)
        for j in range(5):r=(.115+.050*j)*R/.42;r<W/2+.02 and ring(o,'clear',r,.017*R/.42,(0,0,.010),C,n=26,rx=pi/2,q=6)
        [bv2(o,'brass',.014,hh*1.08,.022,s*W/2,-hh*.54,-.004,BR5,r=.003) for s in(-1,1)];[bv2(o,'brass',W+.01,.014,.022,0,y,-.004,BR5,r=.003,uvrot=False) for y in(-hh*.54,hh*.54-.014)];m.merge(o,(R*np.sin(a),y0+H/2,R*np.cos(a)),ry=a)
        for q in(-1,1):   # prisms above and below, stepping in
            for j in range(5):t=(j+.6)/5;r=R*(1-.62*t**1.5);w_=2*r*np.tan(f)*.95;y=y0+H/2+q*(hh*.56+(H*.5-hh*.56)*t);p=M();pbx(p,'clear',w_,.030*H/.95,.040,(0,0,0),C);m.merge(p,(r*np.sin(a),y,r*np.cos(a)),ry=a)
        for q in(-1,1):T(m,'brass',[((R*(1-.62*t**1.5)/np.cos(f))*np.sin(a+f),y0+H/2+q*(hh*.54+(H*.5-hh*.54)*t),(R*(1-.62*t**1.5)/np.cos(f))*np.cos(a+f)) for t in np.linspace(0,1,7)],.009,6,BR5)
    [ring(m,'brass',R*.40,.014,(0,y,0),BR5,n=30,q=7) for y in(y0,y0+H)]
def lhlen():   # the great lens on its iron stand
    m=M();L(m,'gloss',[(0,0),(.40,0),(.40,.05),(.30,.08),(.20,.14),(.17,.50),(.20,.56),(.36,.62),(.38,.66),(.38,.70),(0,.70)],n=32,sm=1,C=(1,1,1));[bv2(m,'gloss',.03,.36,.05,.20*np.sin(a),.12,.20*np.cos(a)) for a in np.arange(8)*pi/4 for _ in(0,)] if 0 else None;[limb(m,'gloss',[(.17*np.sin(a),.46,.17*np.cos(a)),(.24*np.sin(a),.56,.24*np.cos(a)),(.35*np.sin(a),.62,.35*np.cos(a))],.03,.03,(1,1,1),k=4) for a in np.arange(8)*pi/4];[ring(m,'brass',r,.010,(0,y,0),BR5,n=40,q=6) for r,y in((.385,.68),(.205,.55),(.30,.082))];lens5(m,.40,.74,1.06);L(m,'brass',[(0,.70),(.09,.70),(.07,.78),(.05,.98),(.075,1.06),(.075,1.10),(0,1.10)],C=BR5,n=22,sm=1);L(m,'glow',[(0,1.10),(.045,1.11),(.055,1.18),(.040,1.32),(.012,1.42),(0,1.43)],C=(1.,.88,.62),n=18,sm=2);L(m,'brass',[(0,1.80),(.17,1.80),(.12,1.86),(.05,1.92),(.03,1.98),(0,2.0)],C=BR5,n=26,sm=1);return m
def lan5(m,y,s=1.,C=BR5,glass=(.96,.98,1.)):   # a ship's lantern: a fat glass in a cage, a vented cap; y is the under side
    L(m,'brass',[(0,0),(.075*s,0),(.080*s,.02*s),(.060*s,.045*s),(0,.05*s)],(0,y,0),C,n=26);L(m,'clear',[(.058*s,.045*s),(.082*s,.09*s),(.088*s,.13*s),(.075*s,.185*s),(.055*s,.21*s)],(0,y,0),glass,n=26,sm=2);L(m,'glow',[(0,.055*s),(.016*s,.06*s),(.022*s,.10*s),(.010*s,.16*s),(0,.175*s)],(0,y,0),(1.,.84,.55),n=12,sm=2);L(m,'brass',[(0,.205*s),(.062*s,.205*s),(.070*s,.225*s),(.050*s,.255*s),(.055*s,.275*s),(.030*s,.305*s),(0,.31*s)],(0,y,0),C,n=26)
    for a in np.arange(4)*pi/2+pi/4:c,q=np.cos(a),np.sin(a);T(m,'brass',[(.078*s*c,y+.02*s,.078*s*q),(.098*s*c,y+.12*s,.098*s*q),(.066*s*c,y+.215*s,.066*s*q)],.0035*s,5,C,k=4)
    ring(m,'brass',.0975*s,.0035*s,(0,y+.12*s,0),C,n=30,q=5)
def lhlan(drop=.66):m=M();cyl2(m,'brass',.05,.02,0,-.02,0,BR5,n=20);T(m,'brass',[(0,-.02,0),(0,-drop+.50,0)],.004,6,BR5);T(m,'brass',[(-.085,-drop+.24,0),(-.09,-drop+.38,0),(0,-drop+.50,0),(.09,-drop+.38,0),(.085,-drop+.24,0)],.005,6,BR5,k=5);lan5(m,-drop,1.15);return m
def lhcei():   # a round cabin light in a brass cage
    m=M();cyl2(m,'brass',.145,.030,0,-.030,0,BR5,n=36);L(m,'glow',[(0,-.115),(.05,-.108),(.095,-.075),(.108,-.030),(0,-.030)],C=(1.,.90,.72),n=30,sm=2);[T(m,'brass',[(.128*np.cos(a),-.028,.128*np.sin(a)),(.112*np.cos(a),-.085,.112*np.sin(a)),(.05*np.cos(a),-.122,.05*np.sin(a)),(0,-.128,0)],.0045,5,BR5,k=4) for a in np.arange(6)*pi/3];ring(m,'brass',.118,.0045,(0,-.070,0),BR5,n=32,q=5);S(m,'brass',.010,(0,-.130,0),BR5,n=9);return m
def lhsco():   # a lantern on a swinging bracket
    m=M();cyl2(m,'brass',.055,.014,0,.06,0,BR5,n=24,rx=pi/2);T(m,'brass',[(0,.06,.01),(0,.13,.06),(0,.155,.11),(0,.15,.145)],.007,7,BR5,k=4);T(m,'brass',[(0,-.02,.014),(0,.06,.10)],.005,6,BR5) if 0 else None;o=M();lan5(o,0,.85);m.merge(o,(0,-.15,.145));T(m,'brass',[(0,.112,.145),(0,.150,.145)],.004,5,BR5);return m
def lhchd(R=.46,drop=.80):   # a ship's wheel hung flat, with six small lanterns
    m=M();y=-drop+.26;cyl2(m,'brass',.055,.02,0,-.02,0,BR5,n=20);ring(m,'oak',R*.74,.024,(0,y,0),OK5,n=48,q=8);ring(m,'oak',R*.22,.030,(0,y,0),OK5,n=26,q=8);L(m,'brass',[(0,-.045),(.05,-.045),(.06,0),(.05,.045),(0,.045)],(0,y,0),BR5,n=22);ring(m,'brass',R*.74,.007,(0,y+.026,0),BR5,n=48,q=5)
    for a in np.arange(8)*pi/4:c,s=np.cos(a),np.sin(a);limb(m,'oak',[(R*q*c,y,R*q*s) for q in(.18,.40,.56,.72,.80,.92,1.0)],[.022,.030,.020,.024,.016,.030,.018],None,OK5,k=0,n=9)
    for a in np.arange(4)*pi/2+pi/4:c,s=np.cos(a),np.sin(a);rop5(m,[(R*.74*c,y+.02,R*.74*s),(R*.35*c,y+.28,R*.35*s),(0,-.03,0)],.007,k=0)
    for a in np.arange(6)*pi/3:o=M();lan5(o,0,.62);m.merge(o,(R*.74*np.cos(a+.26),y-.235,R*.74*np.sin(a+.26)));T(m,'brass',[(R*.74*np.cos(a+.26),y-.05,R*.74*np.sin(a+.26)),(R*.74*np.cos(a+.26),y,R*.74*np.sin(a+.26))],.004,5,BR5)
    return m
def lhtbl():   # a brass oil lamp with a tall chimney
    m=M();L(m,'brass',[(0,0),(.075,0),(.078,.012),(.035,.03),(.018,.05),(.022,.09),(.060,.115),(.074,.145),(.066,.175),(.026,.195),(.030,.215),(0,.215)],C=BR5,n=32,sm=2);L(m,'clear',[(.030,.215),(.046,.255),(.040,.31),(.024,.36),(.022,.44)],C=(.97,.98,1.),n=22,sm=2);L(m,'glow',[(0,.225),(.012,.235),(.015,.26),(.006,.30),(0,.31)],C=(1.,.82,.50),n=12,sm=2);cyl2(m,'brass',.010,.006,.040,.200,0,BR5,n=12,rz=-pi/2);ring(m,'brass',.030,.004,(-.082,.145,0),BR5,n=20,rx=pi/2,q=6);return m
def lhflr(h=1.50):   # a signal lamp on a wooden tripod
    m=M();[(limb(m,'oak',[(.05*np.cos(a),h-.22,.05*np.sin(a)),(.36*np.cos(a),.02,.36*np.sin(a))],.036,.026,PN5,k=0),L(m,'brass',[(0,0),(.012,0),(.022,.05),(0,.05)],(.365*np.cos(a),0,.365*np.sin(a)),BR5,n=10)) for a in np.arange(3)*2.094+pi/2];cyl2(m,'brass',.062,.05,0,h-.25,0,BR5,n=24);[T(m,'brass',[(.20*np.cos(a),.62,.20*np.sin(a)),(0,.66,0)],.005,6,BR5) for a in np.arange(3)*2.094+pi/2];T(m,'brass',[(-.155,h+.02,0),(-.155,h-.10,0),(0,h-.20,0),(.155,h-.10,0),(.155,h+.02,0)],.009,7,BR5,k=5);o=M();L(o,'brass',[(0,-.13),(.05,-.125),(.105,-.08),(.130,-.01),(.135,.085),(.142,.09),(.142,.105),(.130,.105),(.125,.09),(.10,-.06),(0,-.09)],C=BR5,n=36,sm=1);cyl2(o,'glow',.124,.006,0,.080,0,(1.,.90,.70),n=34);[bv2(o,'brass',.252,.010,.008,0,.088,z,BR5,r=.002,uvrot=False) for z in(-.06,0,.06)];m.merge(o,(0,h+.02,0),rx=pi/2-.12);return m
def lhstv():   # a small round cast-iron stove, its pipe to the ceiling
    m=M();H=2.74;L(m,'black',[(0,.14),(.21,.14),(.235,.17),(.21,.21),(.20,.24),(.245,.36),(.255,.46),(.24,.56),(.195,.66),(.205,.69),(.24,.71),(.24,.735),(0,.745)],C=IR5,n=36,sm=2);[limb(m,'black',[(.17*np.cos(a),.18,.17*np.sin(a)),(.25*np.cos(a),.12,.25*np.sin(a)),(.23*np.cos(a),.04,.23*np.sin(a)),(.27*np.cos(a),0,.27*np.sin(a))],.04,.03,IR5,k=5) for a in np.arange(4)*pi/2+pi/4];[ring(m,'brass',r,.007,(0,y,0),BR5,n=40,q=6) for r,y in((.247,.725),(.236,.17))];o=M();bv2(o,'black',.20,.17,.022,0,0,0,(.12,.12,.13),r=.010);[bv2(o,'glow',.135,.014,.004,0,.035+.032*i,.012,(1.,.46,.16),r=.001,uvrot=False) for i in range(4)];S(o,'brass',.013,(.085,.085,.022),BR5,n=9);star5(o,0,.0,.0,.001) if 0 else None;m.merge(o,(0,.38,.250));[ring(m,'black',.255+.0*i,.006,(0,.46+.03*(i-1),0),IR5,n=36,q=5) for i in(0,2)];L(m,'black',[(0,.74),(.07,.74),(.075,.78),(.062,.80),(.062,H),(0,H)],(0,0,-.09),IR5,n=20);[ring(m,'black',.066,.006,(0,y,-.09),IR5,n=22,q=5) for y in(1.3,1.95)]
    bv2(m,'stone',.86,.030,.80,0,0,.02,(.50,.50,.50),r=.006) if 0 else None;o=M();S(o,'enamel',.085,(0,.075,0),(.24,.36,.55),sy=.78,n=20);T(o,'enamel',[(.07,.08,0),(.115,.11,0),(.135,.14,0)],.012,7,(.24,.36,.55),k=4);T(o,'black',[(-.06,.12,0),(-.05,.20,0),(.05,.20,0),(.06,.12,0)],.006,6,IR5,k=5);cyl2(o,'enamel',.035,.012,0,.135,0,(.24,.36,.55),n=16);S(o,'black',.010,(0,.155,0),IR5,n=8);m.merge(o,(.09,.742,.10));return m
# ---------- on the wall
def frm5(p,w,h,f=.05,C=OK5,mt=.0):   # a plain wooden frame with a thin gilded inner line
    m=M();W,H_=w+2*mt,h+2*mt;[bv2(m,'oak',W+2*f,f,.026,0,y,.013,C,r=.006,uvrot=False) for y in(-H_/2-f,H_/2)];[bv2(m,'oak',f,H_+.01,.026,s*(W/2+f/2),-H_/2-.005,.013,C,r=.006) for s in(-1,1)];bv2(m,'card',W+.01,H_+.01,.010,0,-H_/2-.005,.007,(.93,.91,.84) if mt else (.6,.5,.4));quad(m,'pic_'+p,w,h,(0,0,.0135),uv=1);[bv2(m,'brass',w+.012,.006,.020,0,y,.0125,BR5,r=.001) for y in(-h/2-.006,h/2)];[bv2(m,'brass',.006,h,.020,s*(w/2+.003),-h/2,.0125,BR5,r=.001) for s in(-1,1)];return m
def rng5(m,R,r,z,C1=RD5,C2=WH5):   # a life ring in two colors with a rope round it
    n=8
    for i in range(n):a0,a1=i*2*pi/n,(i+1)*2*pi/n;T(m,'canvas',[(R*np.cos(a),R*np.sin(a),z) for a in np.linspace(a0,a1,8)],r,12,C2 if i%2 else C1)
    P=[]
    for i in range(4):a=i*pi/2+pi/n*1.0;a+=0;P+= [((R+r*1.02)*np.cos(a),(R+r*1.02)*np.sin(a),z),((R+r*1.30)*np.cos(a+pi/4),(R+r*1.30)*np.sin(a+pi/4)-.012,z)]
    rop5(m,[*P,P[0]],.007,WH5 if 0 else RP5,k=4)
def lhrng():m=M();rng5(m,.265,.058,.062);return m
def lhwhl(R=.40):   # an old ship's wheel
    m=M();z=.045;ring(m,'oak',R*.70,.026,(0,0,z),OK5,n=48,rx=pi/2,q=9);ring(m,'brass',R*.70,.008,(0,0,z+.026),BR5,n=48,rx=pi/2,q=5);cyl2(m,'oak',.085,.060,0,0,.010,OK5,n=28,rx=pi/2);cyl2(m,'brass',.055,.012,0,0,.068,BR5,n=24,rx=pi/2);star5(m,0,0,.080,.04,(.62,.45,.18))
    for a in np.arange(8)*pi/4:c,s=np.cos(a),np.sin(a);limb(m,'oak',[(R*q*c,R*q*s,z) for q in(.16,.36,.50,.68,.76,.90,1.0)],[.020,.032,.020,.026,.016,.034,.018],None,OK5,k=0,n=9)
    return m
def lhclk(R=.13,baro=False):   # a ship's clock (or a barometer) in a brass case
    m=M();cyl2(m,'oak',R+.045,.022,0,0,0,OK5,n=40,rx=pi/2);L(m,'brass',[(0,0),(R+.012,0),(R+.016,.03),(R+.006,.052),(R-.012,.056),(R-.014,.040),(0,.040)],(0,0,.018),BR5,n=44,rx=pi/2);cyl2(m,'matte',R-.012,.002,0,0,.0575,(.96,.95,.90),n=40,rx=pi/2)
    if not baro:[BW(m,'black',.005 if i%3 else .011,.020,.002,((R-.032)*np.sin(a),(R-.032)*np.cos(a),.061),IR5,r=.0005,rz=-a) for i,a in enumerate(np.arange(12)*pi/6)];H_=((.055,-.95,.008),(.085,.62,.006))
    else:[BW(m,'black',.003 if i%4 else .006,.012 if i%4 else .020,.002,((R-.030)*np.sin(a),(R-.030)*np.cos(a),.061),IR5,r=.0005,rz=-a) for i,a in enumerate(np.linspace(-2.3,2.3,25))];[BW(m,'enamel',.012,.012,.002,(.060*np.sin(a),.060*np.cos(a),.061),c,r=.0005) for a,c in((-1.5,(.24,.36,.58)),(0,(.62,.66,.70)),(1.5,(.90,.66,.20)))];H_=((.082,.9,.006),(.060,.4,.004))
    [BW(m,'black' if j or not baro else 'brass',q,l,.002,(l/2*np.sin(a),l/2*np.cos(a),.0635+.0015*j),IR5 if j or not baro else BR5,r=.0005,rz=-a) for j,(l,a,q) in enumerate(H_)];S(m,'brass',.008,(0,0,.066),BR5,n=9);cyl2(m,'clear',R-.010,.002,0,0,.069,n=36,rx=pi/2);return m
def lhpor(R=.24):   # a round mirror in a porthole with a hinged brass ring
    m=M();L(m,'brass',[(R-.012,0),(R+.055,0),(R+.055,.014),(R+.030,.020),(R+.020,.045),(R-.004,.045),(R-.012,.020)],(0,0,0),BR5,n=52,rx=pi/2);cyl2(m,'mirror',R-.004,.004,0,0,.012,n=48,rx=pi/2);[_ch(m,'brass',(R+.043)*np.cos(a),(R+.043)*np.sin(a),.016,(.66,.48,.20),.010,sy=1) for a in np.arange(10)*pi/5+.31];bv2(m,'brass',.05,.10,.035,-R-.055,-.05,.022,BR5,r=.006);[T(m,'brass',[((R+.03)*np.cos(a),(R+.03)*np.sin(a),.03),((R+.085)*np.cos(a),(R+.085)*np.sin(a),.04)],.010,8,BR5) for a in(.6,-.6)];return m
def lhbuo():   # five painted net floats on ropes
    m=M();w=.92;limb(m,'oak',[(-w/2,.30,.03),(-.1,.315,.032),(w/2,.295,.03)],.04,.035,(.60,.52,.42),k=4);CC=((RD5,WH5),(NV5,(.90,.72,.24)),((.30,.52,.46),WH5),((.92,.62,.22),NV5),(WH5,RD5))
    for i,(a,b) in enumerate(CC):x=(i-2)*.185;y=-.02-.12*((i*2)%3);l=.20;T(m,'cord',[(x,.30,.06),(x,y+l/2,.065)],.005,5,RP5);[L(m,'gloss' if 0 else 'matte',[(0,0),(r0,0),(r1,h_),(0,h_)],(x,y-l/2+y_,.070),c,n=20) for r0,r1,h_,y_,c in((.030,.056,.05,0,a),(.056,.058,.06,.05,b),(.058,.050,.05,.11,a),(.050,.018,.045,.16,b))];T(m,'oak',[(x,y-l/2-.10,.070),(x,y+l/2+.03,.070)],.010,7,PN5)
    return m
def lhknt(w=.62,h=.46):   # a board of sailor's knots
    m=frm5('lhknt',w,h,.04,OK5)if 0 else M();[bv2(m,'oak',w+.08,.04,.026,0,y,.013,OK5,r=.006,uvrot=False) for y in(-h/2-.04,h/2)];[bv2(m,'oak',.04,h+.01,.026,s*(w/2+.02),-h/2-.005,.013,OK5,r=.006) for s in(-1,1)];bv2(m,'velvet',w+.01,h+.01,.010,0,-h/2-.005,.007,NV5);z=.022;r=.0075
    def at(P,x,y,s=1.):rop5(m,[(x+a*s,y+b*s,z+c) for a,b,c in P],r,WH5 if 0 else (.90,.84,.70),k=6)
    at([(-.08,.03,0),(-.02,.03,0),(.035,.015,.012),(.035,-.015,0),(-.02,-.03,.012),(-.08,-.03,0)],-.20,.12);at([(.08,.03,.012),(.02,.03,.012),(-.035,.015,0),(-.035,-.015,.012),(.02,-.03,0),(.08,-.03,.0)],-.20,.12)
    at([(.0,-.09,0),(0,-.02,.0),(.03,.03,.012),(0,.075,0),(-.03,.03,0),(.01,-.015,.014),(.03,-.05,0)],0,.12);at([(-.08,0,0),(-.03,.03,.012),(.03,-.03,0),(.05,0,.012),(.03,.03,0),(-.03,-.03,.012),(-.05,0,0),(-.03,.03,0)],.20,.12)
    at([(-.09,.0,0),(-.04,.0,0),(-.01,.05,.012),(.02,0,0),(-.01,-.05,.012),(-.03,.0,.014),(.04,.0,.012),(.09,0,0)],-.20,-.11);at([(.05*np.cos(t),.05*np.sin(t)*np.cos(t)*1.6,.008*(np.sin(t*2)+1)) for t in np.linspace(0,2*pi,13)],0,-.11,1.4);[at([(-.03,y,0),(.03,y+.012,.010)],.20,-.11,1.2) for y in(-.05,-.03,-.01,.01,.03)];at([(0,-.075,.0),(0,.075,.0)],.20,-.11);[_ch(m,'brass',x,-.0+y,.014,BR5,.006) for x in(-.20,0,.20) for y in(.02,-.205)];return m
def lhwha():   # a whale cut from a plank, on two pegs
    m=M();Q=[(-.44,.02),(-.40,.09),(-.26,.135),(-.08,.14),(.10,.10),(.24,.045),(.33,.055),(.37,.12),(.44,.165),(.425,.10),(.40,.055),(.45,.0),(.455,-.045),(.38,-.01),(.32,.0),(.20,-.055),(.02,-.105),(-.18,-.125),(-.34,-.105),(-.43,-.05)];upr(m,'matte',Q,.012,.032,(.30,.42,.56),.008);S(m,'black',.011,(-.31,.015,.046),IR5,n=9);T(m,'matte',[(-.43,-.035,.044),(-.34,-.028,.0455),(-.27,-.012,.0445)],.0035,5,(.92,.90,.84),k=3);limb(m,'oak',[(-.16,-.06,.04),(-.12,-.13,.055),(-.05,-.17,.06)],[.05,.07,.02],.012,(.24,.35,.48),k=4);[T(m,'matte',[(-.36+.02*i,-.055-.012*i,.0445),(-.22,-.085-.010*i,.0445),(-.08,-.092-.004*i,.0445)],.002,4,(.86,.86,.82),k=3) for i in range(3)];return m
def lhbel():   # a brass bell on an iron arm with a rope pull
    m=M();bv2(m,'black',.05,.20,.012,0,-.02,.006,IR5,r=.003);T(m,'black',[(0,.13,.01),(0,.15,.08),(0,.15,.16),(0,.135,.19)],.010,8,IR5,k=4);T(m,'black',[(0,.0,.01),(0,.08,.07),(0,.145,.12)],.007,6,IR5,k=4);L(m,'brass',[(0,.075),(.036,.05),(.044,.0),(.056,-.045),(.074,-.067),(.080,-.065),(.066,-.045),(.054,.0),(.046,.055),(.030,.085),(.018,.10),(0,.10)],(0,.015,.17),BR5,n=34,sm=1);S(m,'brass',.015,(0,-.050,.17),(.60,.44,.18),n=11);rop5(m,[(0,-.055,.17),(0,-.13,.17),(.004,-.24,.17)],.008,k=0);S(m,'cord',.020,(.004,-.25,.17),RP5,n=10);return m
# ---------- kitchen
def lhbas(k='d',w=.60):
    m=M();h,d=.91,.62;K='gloss';bv2(m,K,w-.02,.09,d-.08,0,0,-.02,(.34,.34,.36));bv2(m,K,w,h-.13,d-.02,0,.09,-.01,uvrot=False);bv2(m,'oak',w,.045,d+.02,0,h-.045,.005,PN5,r=.006);z=d/2-.010
    def fr(W,H_,x,y,n=0):bv2(m,K,W,H_,.018,x,y,z,(.97,.97,.97),r=.003,uvrot=False);n and bnd5(m,K,W,H_-.02,0,x,y+.01,z+.0095,(1,1,1),n)
    cup=lambda x,y:(L(m,'brass',[(0,0),(.034,0),(.030,.018),(.0,.022)],(x,y,z+.010),BR5,n=20,sm=1,rx=pi/2) if 0 else limb(m,'brass',[(x-.038,y-.010,z+.012),(x-.030,y+.012,z+.026),(x,y+.018,z+.032),(x+.030,y+.012,z+.026),(x+.038,y-.010,z+.012)],.020,.010,BR5,k=4))
    if k=='d':fr(w-.01,.15,0,h-.21);cup(0,h-.135);[fr(w/2-.008,h-.33,s*w/4,.10,3) for s in(-1,1)];[S(m,'brass',.012,(s*.035,.62,z+.022),BR5,n=9) for s in(-1,1)]
    else:H_=(h-.16)/3;[(fr(w-.01,H_-.008,0,.10+H_*i),cup(0,.10+H_*(i+.5))) for i in range(3)]
    return m
def lhsnk(w=.92):   # a deep white sink, a brass hand pump beside the taps
    m=M();h,d=.91,.62;K='gloss';bv2(m,K,w-.02,.09,d-.08,0,0,-.02,(.34,.34,.36));bv2(m,K,w,.54,d-.02,0,.09,-.01,uvrot=False);[(bv2(m,K,w/2-.008,.51,.018,s*w/4,.10,d/2-.010,(.97,.97,.97),r=.003),bnd5(m,K,w/2-.01,.49,0,s*w/4,.11,d/2-.0005,(1,1,1),4),S(m,'brass',.012,(s*.035,.42,d/2+.012),BR5,n=9)) for s in(-1,1)];y0=.63;C=(.95,.95,.93);bv2(m,'ceramic',w,.045,d+.03,0,y0,.010,C,r=.010,uvrot=False);[bv2(m,'ceramic',.045,h-y0-.04,d+.03,s*(w/2-.0225),y0+.04,.010,C,r=.014) for s in(-1,1)];bv2(m,'ceramic',w-.07,h-y0-.04,.045,0,y0+.04,d/2+.002,C,r=.014,uvrot=False);bv2(m,'ceramic',w-.07,h-y0-.04,.12,0,y0+.04,-d/2+.055,C,r=.012,uvrot=False);cyl2(m,'brass',.026,.004,0,y0+.046,.02,BR5,n=18)
    [(L(m,'brass',[(0,0),(.022,0),(.014,.02),(.012,.10),(0,.11)],(s*.12,h,-d/2+.055),BR5,n=14),T(m,'brass',[(s*.12-.035,h+.115,-d/2+.055),(s*.12+.035,h+.115,-d/2+.055)],.006,6,BR5),T(m,'brass',[(s*.12,h+.115,-d/2+.02),(s*.12,h+.115,-d/2+.09)],.006,6,BR5)) for s in(-1,1)];T(m,'brass',[(-.12,h+.045,-d/2+.055),(.12,h+.045,-d/2+.055)],.011,8,BR5);T(m,'brass',[(0,h+.04,-d/2+.055),(0,h+.24,-d/2+.06),(0,h+.29,-d/2+.13),(0,h+.24,-d/2+.21),(0,h+.17,-d/2+.215)],.012,8,BR5,k=5)
    x=w/2-.09;L(m,'black',[(0,0),(.045,0),(.030,.03),(.032,.20),(.042,.22),(.036,.26),(0,.27)],(x,h,-d/2+.055),RD5,n=18);T(m,'black',[(x,h+.16,-d/2+.08),(x,h+.17,-d/2+.16),(x,h+.13,-d/2+.19)],.016,8,RD5,k=4);T(m,'black',[(x,h+.27,-d/2+.055),(x+.01,h+.31,-d/2+.03),(x+.02,h+.26,-d/2+.0+.02),(x+.03,h+.10,-d/2+.02)],.008,7,RD5,k=5);return m
def lhrge(w=1.02):   # a blue enamel range with nickel trim and a warming shelf
    m=M();h,d=.88,.68;K='enamel';C=(1,1,1);bv2(m,'black',w-.06,.10,d-.08,0,0,-.02,IR5);bv2(m,K,w,h-.13,d-.05,0,.10,-.02,C,r=.012,uvrot=False);bv2(m,'black',w+.02,.035,d+.02,0,h-.035,0,(.12,.12,.125),r=.008);[(cyl2(m,'black',.092,.008,x,h-.004,z,(.19,.19,.19),n=26),ring(m,'black',.058,.004,(x,h+.005,z),IR5,n=22,q=5)) for x in(-.30,.0,.30) for z in(-.12,.15)]
    for x,e,y,H_ in((-.20,.52,.18,.42),(.30,.32,.40,.20),(.30,.32,.18,.19)):bv2(m,K,e,H_,.020,x,y,d/2-.040,(.94,.94,.94),r=.010);[bv2(m,'alu',e,.012,.022,x,yy,d/2-.039,(.84,.85,.87),r=.003,uvrot=False) for yy in(y,y+H_-.012)];T(m,'alu',[(x-e/2+.05,y+H_-.045,d/2-.028),(x-e/2+.05,y+H_-.045,d/2+.008),(x+e/2-.05,y+H_-.045,d/2+.008),(x+e/2-.05,y+H_-.045,d/2-.028)],.007,7,(.84,.85,.87))
    cyl2(m,'enamel',.045,.004,-.20,.36,d/2-.029,WH5,n=24,rx=pi/2) if 0 else None;T(m,'brass',[(-w/2+.02,h-.075,d/2+.045),(w/2-.02,h-.075,d/2+.045)],.011,8,BR5);[T(m,'brass',[(x,h-.075,d/2-.05),(x,h-.075,d/2+.045)],.008,6,BR5) for x in(-w/2+.05,w/2-.05)];[cyl2(m,'brass',.018,.026,(i-2)*.17,.71,d/2-.036,BR5,n=14,rx=pi/2) for i in range(5)];bv2(m,K,w,.44,.020,0,h,-d/2+.022,C,r=.004,uvrot=False);bv2(m,K,w+.02,.025,.24,0,h+.43,-d/2+.12,C,r=.008,uvrot=False);bv2(m,'alu',w+.03,.012,.008,0,h+.436,-d/2+.243,(.84,.85,.87));[limb(m,'alu',[(s*(w/2-.05),h+.24,-d/2+.035),(s*(w/2-.05),h+.33,-d/2+.10),(s*(w/2-.05),h+.43,-d/2+.21)],.016,.016,(.84,.85,.87),k=4) for s in(-1,1)];return m
def lhfrg(w=.84,h=1.84):   # a refrigerator behind board doors and long strap hinges
    m=M();d=.68;K='gloss';bv2(m,K,w-.04,.08,d-.05,0,0,-.01,(.34,.34,.36));bv2(m,K,w,h-.12,d-.02,0,.08,-.01,uvrot=False);bv2(m,'oak',w+.05,.04,d+.04,0,h-.04,0,PN5,r=.010)
    for y,H_ in((.10,.50),(.62,h-.68)):bv2(m,K,w-.02,H_-.01,.022,0,y,d/2-.008,(.97,.97,.97),r=.004);bnd5(m,K,w-.03,H_-.03,0,0,y+.01,d/2+.0035,(1,1,1),6);[limb(m,'brass',[(-w/2+.02,yy,d/2+.007),(0,yy,d/2+.007),(w/2-.16,yy,d/2+.007)],.008,[.045,.034,.012],BR5,up=(0,1,0),k=0) for yy in(y+.08,y+H_-.09)];yh=y+H_*.5;T(m,'brass',[(w/2-.07,yh-.09,d/2+.0),(w/2-.07,yh-.08,d/2+.045),(w/2-.07,yh+.08,d/2+.045),(w/2-.07,yh+.09,d/2+.0)],.009,8,BR5)
    return m
def lhupr(w=.80,h=.62):   # an open wall shelf with a rail that holds the cups in rough weather
    m=M();d=.26;K='gloss';[bv2(m,K,.022,h,d,s*(w/2-.011),-h/2,d/2) for s in(-1,1)];[bv2(m,K,w-.04,.020,d-.01,0,y-h/2,d/2,uvrot=False) for y in(0,h*.50)];bv2(m,K,w+.04,.024,d+.03,0,h/2-.012,d/2+.005,r=.006);bv2(m,K,w-.03,h-.01,.010,0,-h/2+.005,.006,(.93,.93,.93));bnd5(m,K,w-.04,h-.04,0,0,-h/2+.02,.0125,(1,1,1),7);[T(m,'brass',[(-w/2+.02,-h/2+y,d-.02),(w/2-.02,-h/2+y,d-.02)],.006,6,BR5) for y in(.075,h*.50+.075)];BL_=(.22,.36,.58)
    for j,y in enumerate((-h/2+.020,.020)):
        for i in range(4 if j else 3):x=(i-(1.5 if j else 1))*(.17 if j else .21)-(0 if j else .08);C=WH5 if (i+j)%3 else BL_;L(m,'ceramic',[(0,0),(.034,0),(.042,.08),(.038,.08),(.032,.008),(0,.008)] if j else [(0,0),(.045,0),(.078,.055),(.074,.055),(0,.010)],(x,y,.12),C,n=22);ring(m,'ceramic',.0405 if j else .072,.0028,(x,y+(.055 if j else .044),.12),BL_ if C is WH5 else WH5,n=24,q=5)
    [L(m,'ceramic',[(0,0),(.052,0),(.064,.004),(.070,.012),(0,.010)],(.27,-h/2+.020+.010*k,.12),WH5 if k%2 else (.78,.84,.90),n=24) for k in range(7)];return m
# ---------- bath
def lhtub(w=1.62,d=.76,h=.58):   # a plain white tub cased in painted boards with a wooden rim
    m=M();K='gloss';f=.055;[bv2(m,K,w-.02,h-.04,.022,0,0,s*(d/2-.021),uvrot=False) for s in(-1,1)];[bv2(m,K,.022,h-.04,d-.04,s*(w/2-.021),0,0) for s in(-1,1)];bnd5(m,K,w-.06,h-.14,0,0,.09,d/2-.0085,(1,1,1),13);bv2(m,K,w,.09,.012,0,0,d/2-.006,uvrot=False);n=44;t=np.linspace(0,2*pi,n+1);sg=lambda v,p:np.sign(v)*np.abs(v)**p;a,b=w/2-f-.02,d/2-f-.015;V=[]
    lv=[(1.03,h-.030),(1.0,h-.045),(.96,h-.12),(.90,.24),(.78,.145),(.50,.125),(0,.12)]
    for k_,y in lv:V+=[(a*k_*sg(np.cos(q),.62),y,b*k_*sg(np.sin(q),.62)) for q in t]
    V=np.array(V);i=np.arange(len(V)).reshape(len(lv),-1);p,r_,t_,w_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[p,r_,t_],np.c_[p,t_,w_]]);N_=smooth(V,F);up=N_[i[-2,5]][1]>0;F=F if up else F[:,::-1];m.add('enamel',V,F,V[:,[0,2]],(.96,.96,.94),N_ if up else -N_)
    A_,B_=w/2-f+.03,d/2-f+.03;I_=V[:n+1];O_=np.array([(x*k_,h-.031,z*k_) for x,_,z in I_ for k_ in[min(A_/max(abs(x),1e-6),B_/max(abs(z),1e-6))]]);P_=np.concatenate([I_,O_]);j=np.arange(n);G_=np.concatenate([np.c_[j,j+1,n+2+j],np.c_[j,n+2+j,n+1+j]]);q_=P_[G_[5]];G_=G_ if np.cross(q_[1]-q_[0],q_[2]-q_[0])[1]*(1 if up else -1)*(1 if np.cross(V[F[5,1]]-V[F[5,0]],V[F[5,2]]-V[F[5,0]])@(N_[F[5,0]]*(1 if up else -1))>0 else -1)*(1 if up else -1)>0 else G_[:,::-1];m.add('enamel',P_,G_,P_[:,[0,2]],(.96,.96,.94),np.tile([0,1.,0],(len(P_),1)))   # its flat flange, right up to the wooden rim
    [bv2(m,'oak',w+.03,.032,f+.040,0,h-.032,s*(d/2-f/2-.005),OK5,r=.008) for s in(-1,1)];[bv2(m,'oak',f+.040,.032,d-2*f+.0,s*(w/2-f/2-.005),h-.032,0,OK5,r=.008) for s in(-1,1)];x=-w/2+.03;[T(m,'brass',[(x,h,s*.07),(x,h+.10,s*.07)],.012,8,BR5) for s in(-1,1)];T(m,'brass',[(x,h+.10,-.10),(x,h+.10,.10)],.012,8,BR5);T(m,'brass',[(x,h+.10,0),(x+.05,h+.17,0),(x+.12,h+.16,0),(x+.15,h+.11,0)],.012,8,BR5,k=5);[S(m,'ceramic',.019,(x,h+.10,s*.115),WH5,n=11) for s in(-1,1)];return m
def lhvan(w=.84):   # a washstand like a ship's locker, a blue-striped bowl
    m=M();h,d=.84,.48;K='gloss';bv2(m,K,w-.04,h-.13,d-.03,0,.10,-.01,uvrot=False);[bv2(m,K,.05,.11,.05,x*(w/2-.05),0,z*(d/2-.05)) for x in(-1,1) for z in(-1,1)];bv2(m,'oak',w+.03,.035,d+.03,0,h-.035,0,OK5,r=.008);bv2(m,'oak',w+.03,.09,.020,0,h,-d/2,OK5,r=.006,uvrot=False);[(bv2(m,K,w/2-.03,h-.24,.018,s*(w/4-.008),.13,d/2-.024,(.97,.97,.97),r=.003),bnd5(m,K,w/2-.04,h-.26,0,s*(w/4-.008),.14,d/2-.0145,(1,1,1),4),S(m,'brass',.012,(s*.035,.56,d/2-.004),BR5,n=9)) for s in(-1,1)];BL_=(.22,.36,.58);L(m,'ceramic',[(0,0),(.07,0),(.075,.012),(.155,.060),(.188,.115),(.193,.125),(.183,.126),(.145,.070),(0,.035)],(0,h,.02),WH5,n=40);[ring(m,'ceramic',r,.0045,(0,h+y,.02),BL_,n=36,q=5) for r,y in((.186,.105),(.172,.084),(.150,.060))];T(m,'brass',[(0,h,-.17),(0,h+.18,-.17),(0,h+.25,-.13),(0,h+.22,-.06),(0,h+.18,-.045)],.012,9,BR5,k=5);[(cyl2(m,'brass',.013,.05,s*.12,h,-.17,BR5,n=12),T(m,'brass',[(s*.12-.03,h+.058,-.17),(s*.12+.03,h+.058,-.17)],.006,6,BR5)) for s in(-1,1)];T(m,'brass',[(w/2-.02,h-.16,-.14),(w/2+.05,h-.16,-.14),(w/2+.05,h-.16,.14),(w/2-.02,h-.16,.14)],.008,7,BR5);BW(m,'cotton',.016,.40,.22,(w/2+.052,h-.34,0),(.93,.94,.95),r=.007,seg=.06);[BW(m,'cotton',.018,.014,.224,(w/2+.052,h-.49+.022*k,0),BL_,r=.003) for k in(0,1)];return m
def lhtoi():   # a plain white toilet with a low boarded tank
    m=M();W4=(.96,.96,.94);L(m,'ceramic',[(0,0),(.125,0),(.130,.02),(.100,.09),(.108,.20),(.175,.33),(.188,.375),(0,.375)],(0,0,.06),W4,n=36,sm=3);bv2(m,'ceramic',.19,.36,.24,0,0,-.13,W4,r=.03);wv=[(.188*np.cos(t),.228*np.sin(t)*(1.0 if np.sin(t)>0 else .8)) for t in np.linspace(0,2*pi,31)[:-1]];slab(m,'oak',[(a,b+.06) for a,b in wv],.372,.022,OK5,.008);slab(m,'oak',[(a*1.01,b*1.01+.06) for a,b in wv],.396,.020,OK5,.008);K='gloss';bv2(m,K,.48,.44,.19,0,.40,-.235,r=.006,uvrot=False);bnd5(m,K,.48,.40,0,0,.42,-.1395,(1,1,1),6);bv2(m,'oak',.53,.030,.23,0,.84,-.225,OK5,r=.008);T(m,'brass',[(.17,.74,-.14),(.17,.74,-.105),(.10,.73,-.10)],.007,7,BR5,k=3);S(m,'brass',.011,(.10,.73,-.10),BR5,n=9);[bv2(m,K,.05,.41,.10,s*.19,0,-.26) for s in(-1,1)];return m
# ---------- instruments and small things
def scope5(m,l=.80,s=1.):   # a brass telescope lying along x
    for x0,x1,r,mt,C in((0,.46,.036,'leather',(.30,.17,.10)),(.44,.70,.030,'brass',BR5),(.68,.90,.025,'brass',BR5),(.88,1.0,.020,'brass',BR5)):cyl2(m,mt,r*s,(x1-x0)*l,x0*l-l/2,0,0,C,n=22,rz=-pi/2)
    for x,r in((0,.041),(.445,.040),(.69,.034),(.89,.029),(.985,.026)):cyl2(m,'brass',r*s,.022*l/.8,x*l-l/2-.006,0,0,BR5,n=22,rz=-pi/2)
    cyl2(m,'mirror',.034*s,.002,-l/2-.009,0,0,(.55,.68,.80),n=20,rz=-pi/2)
def lhtel(h=1.34):   # on a tripod
    m=M();[(limb(m,'oak',[(.035*np.cos(a),h-.12,.035*np.sin(a)),(.40*np.cos(a),.02,.40*np.sin(a))],.034,.024,OK5,k=0),L(m,'brass',[(0,0),(.010,0),(.020,.05),(0,.05)],(.405*np.cos(a),0,.405*np.sin(a)),BR5,n=10)) for a in np.arange(3)*2.094+pi/2];L(m,'brass',[(0,h-.16),(.05,h-.16),(.05,h-.11),(.022,h-.08),(.020,h-.02),(0,h-.02)],C=BR5,n=20);[bv2(m,'brass',.010,.09,.035,0,h-.05,s*.046,BR5,r=.003) for s in(-1,1)];o=M();scope5(o,1.02,1.15);m.merge(o,(0,h+.02,0),rz=-.16);[T(m,'brass',[(.20*np.cos(a),.62,.20*np.sin(a)),(0,.60,0)],.005,6,BR5) for a in np.arange(3)*2.094+pi/2];return m
def lhspy():m=M();o=M();scope5(o,.46,.75);m.merge(o,(0,.031,0));return m
def rig5(m,l,x=0,y=0,z=0,masts=((-.24,.60),(.02,.72),(.26,.56)),C=(.95,.92,.84)):   # masts, yards and full sails on a hull
    D=l*.17*.93
    for i,(u,H_) in enumerate(masts):
        X=x+u*l;top=y+D+H_*l;T(m,'oak',[(X,y+D-.01,z),(X-.012*l,top,z)],l*.008,6,OK5)
        for j in range(3):
            y0=y+D+H_*l*(.16+.27*j);y1=y0+H_*l*.24;w0=l*(.155-.030*j);w1=w0*.86;T(m,'oak',[(X-.004*l,y1,z-w1*1.1),(X-.004*l,y1,z+w1*1.1)],l*.005,5,OK5);V=[];k=7
            for a in range(4):
                for b in range(k):t=a/3;s=b/(k-1)*2-1;W_=w0+(w1-w0)*t;V.append((X+l*.010+l*.050*(1-s*s*.8)*np.sin((.18+.72*(1-t))*pi*.62),y0+(y1-y0)*t,z+s*W_))
            V=np.array(V);q=np.arange(len(V)).reshape(4,k);p,r_,t_,w_=q[:-1,:-1].ravel(),q[:-1,1:].ravel(),q[1:,1:].ravel(),q[1:,:-1].ravel();F=np.concatenate([np.c_[p,r_,t_],np.c_[p,t_,w_]]);N_=smooth(V,F);[m.add('canvas',V+N_*.0008*s,F if s>0 else F[:,::-1],V[:,[2,1]],C,N_*s) for s in(1,-1)]
        for s in(-1,1):[T(m,'cord',[(X+dx*l,y+D,z+s*l*.095),(X-.008*l,y+D+H_*l*.66,z)],l*.0022,4,(.30,.24,.18)) for dx in(-.04,0,.04)]
    a=masts[-1][0]*l+x;T(m,'oak',[(x+l*.44,y+D+.02*l,z),(x+l*.62,y+D+.09*l,z)],l*.007,6,OK5);hm=masts[-1][1]
    for f0,f1 in((.90,.60),(.62,.52)):P=[(a+.0,y+D+hm*l*f0,z),(x+l*f1,y+D+.075*l,z),(a+.05*l,y+D+.05*l,z)];V=np.array(P);[m.add('canvas',V+np.array((0,0,.0008*s)),np.array([[0,1,2]] if s<0 else [[0,2,1]]),V[:,[0,1]],C,np.tile((0,0,float(s)),(3,1))) for s in(1,-1)]
    T(m,'cord',[(a,y+D+hm*l*.98,z),(x+l*.62,y+D+.09*l,z)],l*.002,4,(.30,.24,.18));T(m,'cord',[(x+masts[0][0]*l,y+D+masts[0][1]*l*.98,z),(x-l*.47,y+D+.05*l,z)],l*.002,4,(.30,.24,.18))
def lhshi(l=.62):   # a model of a three-masted ship on a stand
    m=M();bv2(m,'oak',l*.72,.022,.12,0,0,0,OK5,r=.006);[bv2(m,'oak',.018,.055,.09,x*l,.020,0,OK5,r=.003) for x in(-.2,.2)];hull5(m,0,.045,0,l);rig5(m,l,0,.045,0);return m
def lhbot():   # a ship in a bottle
    m=M();o=M();L(o,'clear',[(0,0),(.060,0),(.066,.012),(.066,.175),(.050,.215),(.022,.245),(.020,.300),(.025,.305),(.025,.318),(.018,.318),(0,.318)],C=(.86,.96,.93),n=30,sm=1);L(o,'cork',[(0,.300),(.017,.300),(.019,.340),(0,.340)],C=(.80,.62,.40),n=14);m.merge(o,(-.15,.095,0),rz=-pi/2);hull5(m,-.055,.052,0,.125);rig5(m,.125,-.055,.052,0,((-.22,.44),(.02,.52),(.24,.40)));S(m,'matte',.050,(-.055,.043,0),(.20,.40,.52),sx=1.65,sy=.24,n=20);[bv2(m,'oak',.018,.045,.12,x,.012,0,OK5,r=.003) for x in(-.10,.02)];bv2(m,'oak',.24,.014,.10,-.04,0,0,OK5,r=.004);return m
def lhlog():   # the keeper's log, open, with a pen and an ink bottle
    m=M();bv2(m,'leather',.44,.008,.30,0,0,0,(.20,.27,.36),r=.003)
    for s in(-1,1):limb(m,'paper',[(s*.004,.012,0),(s*.05,.026,0),(s*.12,.024,0),(s*.21,.013,0)],.010,.28,(.95,.92,.83),up=(0,0,1),k=5,n=8);[BW(m,'card',.13 if (i*7+(s>0))%5 else .08,.0006,.0025,(s*.115-(0 if (i*7+(s>0))%5 else .025),.0305-.0*i,-.105+.0175*i),(.26,.26,.36),r=.0002) for i in range(12)]
    L(m,'clear',[(0,0),(.022,0),(.024,.03),(.012,.038),(.013,.05),(0,.05)],(.27,0,-.08),(.35,.42,.55),n=16);T(m,'oak',[(.10,.040,.10),(.24,.036,.0)],.0035,6,RD5);[BW(m,'velvet',.010,.002,.10,(.02,.030,.18),RD5,r=.0006)];return m
def lhsex():   # a sextant in its open box
    m=M();bv2(m,'oak',.26,.030,.24,0,0,0,OK5,r=.005);bv2(m,'velvet',.235,.004,.215,0,.029,0,NV5);o=M();T(o,'brass',[(.10*np.cos(a),.10*np.sin(a)*1.,0) for a in np.linspace(-2.25,-.89,13)],.008,7,BR5);[limb(o,'brass',[(0,.02,0),(.10*np.cos(a),.10*np.sin(a),0)],.008,.006,BR5,k=0) for a in(-2.2,-1.57,-.94)];T(o,'brass',[(-.02,.010,.014),(.075,.030,.014)],.010,9,BR5);[bv2(o,'clear',.022,.022,.003,x,y,.010,c,r=.001) for x,y,c in((-.03,.02,(.80,.30,.26)),(-.055,.0,(.40,.62,.44)))];m.merge(o,(0,.044,-.02),rx=-pi/2);L(m,'brass',[(0,0),(.010,0),(.010,.02),(0,.02)],(0,.03,.085),BR5,n=12);o=M();bv2(o,'oak',.26,.24,.022,0,0,0,OK5,r=.005);bv2(o,'velvet',.22,.20,.003,0,.02,.0115,NV5);star5(o,0,.12,.013,.05);m.merge(o,(0,.030,-.128),rx=-.22);return m
def lhrop():m=M();coil5(m,0,0,0,.17,.017,5);coil5(m,0,.0,0,.135,.017,4);coil5(m,0,0,0,.10,.017,2);rop5(m,[(.17,.15,0),(.20,.11,.08),(.24,.018,.12),(.27,.017,.02)],.016,k=5);return m
def lhgul():   # a carved gull on a post
    m=M();cyl2(m,'oak',.035,.12,0,0,0,(.52,.46,.38),n=14);G_=(.60,.65,.70);S(m,'matte',.058,(0,.185,0),WH5,sx=1.75,sy=.86,n=22);limb(m,'matte',[(.07,.205,0),(.105,.245,0),(.125,.275,0)],[.075,.058,.05],None,WH5,k=3);S(m,'matte',.031,(.130,.284,0),WH5,sx=1.1,n=14);limb(m,'matte',[(.155,.280,0),(.185,.274,0),(.200,.262,0)],[.020,.014,.006],None,(.92,.68,.20),k=3);[S(m,'black',.0045,(.146,.292,s*.024),IR5,n=7) for s in(-1,1)];[limb(m,'matte',[(.055,.215,s*.040),(-.03,.205,s*.056),(-.12,.185,s*.036),(-.175,.175,s*.012)],[.05,.062,.040,.010],.014,G_,up=(0,1,0),k=5) for s in(-1,1)];[T(m,'matte',[(.0,.115,s*.016),(.0,.145,s*.016)],.005,6,(.92,.60,.30)) for s in(-1,1)];limb(m,'matte',[(-.09,.180,0),(-.16,.172,0)],[.05,.035],.012,(.18,.19,.21),up=(0,0,1),k=0);return m
def lhoil():   # a brass can for lamp oil, a long spout
    m=M();L(m,'brass',[(0,0),(.095,0),(.10,.015),(.095,.17),(.055,.225),(.030,.235),(.034,.265),(0,.27)],C=CP5,n=32,sm=1);T(m,'brass',[(.085,.06,0),(.16,.13,0),(.20,.235,0),(.245,.285,0)],.012,8,CP5,k=5);T(m,'brass',[(-.09,.05,0),(-.16,.10,0),(-.15,.20,0),(-.06,.225,0)],.009,7,BR5,k=5);T(m,'brass',[(-.05,.23,0),(0,.32,0),(.05,.23,0)],.007,7,BR5,k=5);[ring(m,'brass',r,.004,(0,y,0),BR5,n=30,q=5) for r,y in((.100,.03),(.097,.155))];return m
def lhshl():   # a bowl of shells and sea glass
    m=M();L(m,'ceramic',[(0,0),(.06,0),(.115,.035),(.145,.075),(.138,.077),(.10,.040),(0,.016)],C=WH5,n=34,sm=2);ring(m,'ceramic',.142,.004,(0,.072,0),(.22,.36,.58),n=34,q=5);g=rnd(5)
    for i in range(20):
        a=i*2.4;q=.095*np.sqrt((i+.5)/20);p=(q*np.cos(a),.045+.030*(1-q/.1)+.008*g.rand(),q*np.sin(a));k=i%4
        if k==0:o=M();[limb(o,'ceramic',[(0,0,0),(.012*s*1.6,.004,.028-.003*abs(s))],[.003,.010],.006,((.94,.78,.66),(.90,.62,.52))[i%2],k=0,n=6) for s in(-1.5,-.75,0,.75,1.5)];m.merge(o,(p[0],p[1]+.012,p[2]),ry=a)
        elif k==1:[S(m,'ceramic',.012-.0025*j,(p[0]+.009*j*np.cos(a),p[1]+.012+.002*j,p[2]+.009*j*np.sin(a)),(.92,.84,.72),n=9) for j in range(4)]
        else:S(m,'glass' if 0 else 'clear',.013,(p[0],p[1]+.010,p[2]),((.35,.75,.60),(.30,.55,.80),(.80,.90,.86))[i%3],sy=.55,n=8)
    return m
def lhchw():   # a pot of fish soup with a ladle, a plate of crackers
    m=M();C=(.20,.33,.54);L(m,'enamel',[(0,0),(.115,0),(.130,.02),(.132,.13),(.138,.138),(.126,.138),(.120,.10),(0,.10)],C=C,n=36);cyl2(m,'matte',.121,.004,0,.108,0,(.93,.88,.74),n=30);g=rnd(3);[S(m,'matte',.013,(.09*np.sqrt(g.rand())*np.cos(a),.113,.09*np.sqrt(g.rand())*np.sin(a)),((.95,.92,.84),(.92,.58,.24),(.86,.74,.44),(.36,.52,.22))[i%4],sy=.5,n=7) for i,a in enumerate(g.rand(22)*6.28)];[T(m,'enamel',[(s*.13,.11,-.035),(s*.165,.115,-.02),(s*.165,.115,.02),(s*.13,.11,.035)],.007,7,C,k=3) for s in(-1,1)];T(m,'alu',[(.05,.115,.02),(.09,.20,.05),(.135,.27,.08)],.005,6,(.75,.76,.78),k=3);L(m,'ceramic',[(0,0),(.06,0),(.10,.014),(.096,.016),(0,.007)],(.29,0,.02),WH5,n=30);[slab(m,'bake',[(.29+a_+.022*np.cos(t),.02+b_+.022*np.sin(t)) for t in np.arange(6)*pi/3],.010+.007*j,.006,(.86,.68,.42),.002) for j,(a_,b_) in enumerate(((-.03,-.02),(.03,-.015),(0,.035),(-.01,0),(.02,.01)))];return m
def lhpie():   # a blueberry pie with a lattice, one slice gone
    m=M();L(m,'alu',[(0,0),(.095,0),(.130,.030),(.136,.030),(.098,-.0),(0,-.0)],C=(.72,.73,.75),n=36) if 0 else L(m,'ceramic',[(0,0),(.095,0),(.132,.032),(.128,.034),(.092,.006),(0,.006)],C=WH5,n=36);L(m,'matte',[(0,.006),(.110,.008),(.124,.034),(0,.036)],C=(.16,.10,.28),n=36);g=rnd(6);[S(m,'gloss' if 0 else 'matte',.009,(.105*np.sqrt(u)*np.cos(a),.038,.105*np.sqrt(u)*np.sin(a)),(.17,.14,.38),n=7) for u,a in zip(g.rand(46),g.rand(46)*6.28)];K_=(.86,.62,.34)
    for i in range(5):x=(i-2)*.045;l=2*np.sqrt(.122**2-x*x);bv2(m,'bake',.016,.006,l,x,.042,0,K_,r=.002);bv2(m,'bake',l,.006,.016,0,.047,x,K_,r=.002)
    for i in range(30):a=i*2*pi/30;S(m,'bake',.013,(.126*np.cos(a),.039,.126*np.sin(a)),K_ if i%2 else (.80,.55,.28),sy=.7,n=8)
    return m
# ---------- plants and the yard
def lhgrs(seed=2,crock=True):   # beach grass in a salt-glazed crock
    m=M();L(m,'ceramic',[(0,0),(.10,0),(.125,.04),(.130,.16),(.115,.22),(.122,.235),(.110,.235),(0,.20)],C=(.70,.68,.62),n=32,sm=1);[ring(m,'ceramic',r,.004,(0,y,0),(.24,.34,.52),n=32,q=5) for r,y in((.130,.10),(.131,.125))];cyl2(m,'soil',.108,.004,0,.20,0,n=24);g=rnd(seed)
    for i in range(46):a=i*2.4+.3*g.rand();q=.075*np.sqrt((i+.5)/46);leaf(m,(q*np.cos(a),.20,q*np.sin(a)),a,1.30-.25*g.rand(),.46+.28*g.rand(),.012,((.55,.62,.36),(.70,.70,.44),(.46,.56,.32))[i%3],.55+.4*g.rand(),'blade',5,ns=2)
    for i in range(6):a=i*1.1;p=(.10*np.cos(a),.76+.05*(i%3),.10*np.sin(a));T(m,'leafm',[(.02*np.cos(a),.20,.02*np.sin(a)),(.06*np.cos(a),.5,.06*np.sin(a)),p],.0025,4,(.70,.66,.42),k=3);limb(m,'leafm',[p,(p[0]*1.25,p[1]+.07,p[2]*1.25),(p[0]*1.6,p[1]+.12,p[2]*1.6)],[.008,.016,.005],None,(.84,.74,.50),k=3)
    return m
def hyd5(m,x,y,z,r,C,seed=1):   # a round head of small flowers
    S(m,'petal',r*.80,(x,y,z),tuple(c*.72 for c in C),n=10);n=int(60*(r/.07)**1.4)
    for i in range(n):
        t=1-1.72*(i+.5)/n;a=i*2.4;s=np.sqrt(max(0,1-t*t));v=np.array((s*np.cos(a),t,s*np.sin(a)));c=tuple(min(1,q*(.90+.18*((i*7)%5)/4)) for q in C);S(m,'petal',r*.24,tuple(np.array((x,y,z))+v*r*.88),c,sy=.7,n=5)
def lhhyd():   # blue hydrangeas in a tub
    m=M();n=14
    for i in range(n):a=(i+.5)*2*pi/n;limb(m,'oak',[(.165*np.cos(a),0,.165*np.sin(a)),(.20*np.cos(a),.28,.20*np.sin(a))],.092,.018,tuple(c*(1-.08*(i%3)) for c in(.56,.42,.28)),up=(np.cos(a),0,np.sin(a)),k=0)
    [ring(m,'black',r,.009,(0,y,0),IR5,n=36,q=5) for r,y in((.182,.06),(.202,.22))];cyl2(m,'soil',.185,.01,0,.24,0,n=24);BL_=((.40,.52,.84),(.52,.58,.88),(.60,.50,.80),(.48,.64,.90))
    for i,(a,q,y) in enumerate([(k*1.05,.20,.56) for k in range(6)]+[(k*2.1+.5,.10,.70) for k in range(3)]):x,z=q*np.cos(a),q*np.sin(a);T(m,'leafm',[(x*.3,.24,z*.3),(x*.8,.42,z*.8),(x,y,z)],.006,5,(.36,.46,.22),k=3);hyd5(m,x,y+.02,z,.092,BL_[i%4]);[leaf(m,(x*.9,y-.10,z*.9),a+b,.25,.17,.11,(.24,.42,.19) if j%2 else (.30,.50,.24),.7,'oval',5,ns=3) for j,b in enumerate((-.9,.1,1.0))]
    return m
def lhdor(l=2.9):   # a wooden rowboat with two oars, drawn up on the grass
    m=M();n,k=27,8;w,h=1.12,.46;U=np.linspace(-1,1,n);hb=lambda u:w/2*np.clip(1-abs(u)**2.6*(1 if u>0 else .72),0,1)**.80;sh=lambda u:.17*max(u,0)**2+.08*min(u,0)**2;S_=[(0,0),(.52,.010),(.66,.10),(.78,.20),(.88,.30),(.95,.38),(1.0,.46)]
    for s in(-1,1):
        V=np.array([(u*l/2*(.86+.14*(y/.46)),y+sh(u)*(.35+.65*y/.46)+.02,s*hb(u)*q) for u in U for q,y in S_]);kk=len(S_);i=np.arange(len(V)).reshape(n,kk);p,r_,t_,w_=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel();F=np.concatenate([np.c_[p,r_,t_],np.c_[p,t_,w_]]);F=F if s>0 else F[:,::-1];N_=smooth(V,F);m.add('gloss',V,F,V[:,[0,1]],(1,1,1),N_);V2=V-N_*.022;m.add('oak',V2,F[:,::-1],V2[:,[0,1]],PN5,-N_)
        for q,y in S_[2:]:T(m,'gloss',[(u*l/2*(.86+.14*(y/.46)),y+sh(u)*(.35+.65*y/.46)+.02,s*(hb(u)*q+.004)) for u in U],.009 if y<.45 else .024,6,(.90,.90,.90) if y<.45 else (.52,.36,.22))
    u=-1;e=hb(-1)
    if e>.02:upr5=[(-e*.52,.02),(e*.52,.02),(e*1.0,.56),(-e*1.0,.56)];o=M();upr(o,'gloss',upr5,0,.03);m.merge(o,(-l/2+.02,.06,0),ry=pi/2)
    for x in(-.75,.05,.80):q=hb(x/(l/2))*.90;bv2(m,'oak',.24,.028,2*q,x,.34,0,PN5,r=.006)
    [limb(m,'oak',[(x,.045,-hb(x/(l/2))*.55),(x,.045,hb(x/(l/2))*.55)],.03,.03,OK5,k=0) for x in np.arange(-1.1,1.2,.28)]
    for s in(-1,1):T(m,'oak',[(-.95,.40,s*.18),(.98,.44,s*.20)],.022,8,PN5);limb(m,'gloss',[(.92,.44,s*.20),(1.05,.445,s*.205),(1.30,.45,s*.21),(1.40,.45,s*.215)],[.04,.12,.14,.11],.016,(.96,.94,.88),up=(0,1,0),k=3);T(m,'black',[(.30,.50,s*.50),(.30,.56,s*.50)],.012,7,IR5)
    coil5(m,1.10,.23,0,.10,.013,3);return m
def lhanc(h=1.10):   # an old iron anchor leaning on a stone
    m=M();o=M();K=(.13,.13,.14);T(o,'black',[(0,0,0),(0,h,0)],.030,9,K);limb(o,'black',[(-.42,.26,0),(-.30,.10,0),(0,-.01,0),(.30,.10,0),(.42,.26,0)],[.035,.062,.085,.062,.035],.050,K,k=7);[upr(o,'black',[(s*.42+s*.05,.34),(s*.42-s*.12,.27),(s*.42-s*.02,.15)][::s],-.05,.10,K,.01) for s in(-1,1)];T(o,'oak',[(0,h-.16,-.36),(0,h-.16,.36)],.034,9,(.40,.28,.18));ring(o,'black',.075,.014,(0,h+.07,0),K,n=26,rx=pi/2,q=8);m.merge(o,(0,.13,.14),rx=-.34);rop5(m,[(0,h+.10,-.26),(.10,h-.20,-.22),(.18,.40,-.10),(.32,.02,.08),(.52,.02,.0)],.016,k=6);S(m,'stone',.24,(.02,.10,-.22),(.52,.51,.48),sy=.72,n=14);S(m,'stone',.15,(-.26,.07,-.10),(.60,.58,.54),sy=.7,n=12);return m
def lhbuy(h=1.75):   # a bell buoy brought ashore
    m=M();K='gloss';L(m,K,[(0,0),(.20,0),(.46,.16),(.50,.24),(.50,.50),(.44,.58),(0,.60)],n=36,sm=0);[ring(m,K,r,.016,(0,y,0),(.86,.86,.86),n=40,q=6) for r,y in((.505,.26),(.505,.48))];[limb(m,K,[(.36*np.cos(a),.58,.36*np.sin(a)),(.14*np.cos(a),1.46,.14*np.sin(a))],.040,.040,k=0) for a in np.arange(4)*pi/2+pi/4];[ring(m,K,r,.016,(0,y,0),n=30,q=6) for r,y in((.255,1.0),(.145,1.46))];L(m,'brass',[(0,.19),(.07,.12),(.11,.04),(.14,-.002),(.15,0),(.13,.03),(.09,.12),(.07,.20),(.03,.24),(0,.24)],(0,1.05,0),BR5,n=32);S(m,'black',.030,(0,1.06,0),IR5,n=12);L(m,'clear',[(.055,1.50),(.075,1.56),(.075,1.64),(.050,1.69)],C=(.95,.40,.34),n=22);L(m,'glow',[(0,1.50),(.03,1.51),(.035,1.60),(0,1.66)],C=(1.,.36,.26),n=14);cyl2(m,K,.085,.03,0,1.47,0,n=24);L(m,K,[(0,1.685),(.075,1.685),(.02,1.75),(0,1.77)],n=22);return m
def lhycr():   # a slatted yard chair with a fan back and wide arms
    m=M();K='gloss';[limb(m,K,[(s*.27,.0,.34),(s*.27,.38,.32)],.030,.09,up=(0,0,1),k=0) for s in(-1,1)];[limb(m,K,[(s*.235,.37,.38),(s*.235,.19,-.12),(s*.235,.02,-.46)],.028,.10,up=(0,1,0),k=0) for s in(-1,1)];[o_ for o_ in ()]
    for i in range(6):t=i/5;z=.36-.46*t;y=.395-.165*t;BW(m,K,.52,.020,.080,(0,y,z),r=.005,rx=-.34)
    for i in range(5):x=(i-2)*.105;a=(i-2)*.055;H_=.88-.05*abs(i-2)**1.4;limb(m,K,[(x,.22,-.14),(x+a*.6,.22+H_*.55,-.14-.17),(x+a*1.1,.22+H_,-.14-.30)],[.085,.095,.10],.018,up=(0,0,1),k=0)
    [BW(m,K,.56,.07,.022,(0,y,z),r=.005,rx=-.32) for y,z in((.36,-.205),(.80,-.345))];[(BW(m,K,.14,.022,.74,(s*.32,.545,.02),r=.006),limb(m,K,[(s*.285,.36,.32),(s*.285,.53,.32)],.028,.06,k=0),limb(m,K,[(s*.29,.36,-.20),(s*.29,.535,-.30)],.028,.06,k=0)) for s in(-1,1)];return m
def lhfen(w=1.8,h=1.0):   # driftwood posts and two lines of rope
    m=M()
    for x in(-w/2+.05,0,w/2-.05):cyl2(m,'oak',.055,h,x,0,0,(1.5,1.45,1.35),r2=.048,n=12);cyl2(m,'gloss',.056,.10,x,h-.09,0,n=16)
    for y in(h-.22,h-.52):[rop5(m,[(a,y,0),((a+b)/2,y-.085,0),(b,y,0)],.017,k=5) for a,b in((-w/2+.05,0),(0,w/2-.05))]
    for x in(-w/2+.05,0,w/2-.05):[ring(m,'cord',.060,.015,(x,y+q*.02,0),RP5,n=18,q=6) for y in(h-.22,h-.52) for q in(-.5,.5)]
    return m
def lhcrt():   # two fish crates, a net and three floats
    m=M()
    for j,(x,y,ry) in enumerate(((0,0,.0),(.03,.27,.16))):
        o=M();w,d,h=.62,.42,.26;[bv2(o,'oak',w,.068,.014,0,.010+.082*i,s*(d/2),tuple(c*(1-.08*((i+j)%3)) for c in(.66,.55,.42)),uvrot=False) for i in range(3) for s in(-1,1)];[bv2(o,'oak',.014,.068,d,s*(w/2),.010+.082*i,0,(.60,.50,.38),uvrot=False) for i in range(3) for s in(-1,1)];[bv2(o,'oak',.03,h,.03,a*(w/2-.02),0,b*(d/2-.02),(.56,.46,.34)) for a in(-1,1) for b in(-1,1)];[bv2(o,'oak',w-.02,.012,.075,0,.008,-.16+.08*i,(.60,.50,.38)) for i in range(5)];m.merge(o,(x,y,0),ry=ry)
    g=rnd(9)
    for i in range(16):a=g.rand()*6.28;q=.16*g.rand();b=a+1.6+g.rand();T(m,'cord',[(.03+.26*np.cos(a),.50+.03*g.rand(),.16*np.sin(a)),(.03+q*np.cos(a+1),.55+.05*g.rand(),q*np.sin(a+1)),(.03+.26*np.cos(b),.50+.03*g.rand(),.16*np.sin(b))],.0045,4,(.36,.50,.46),k=5)
    [S(m,'matte',.048,p,c,sx=1.0,n=14) for p,c in(((-.12,.56,.05),RD5),((.14,.565,-.04),(.92,.66,.22)),((.04,.575,.10),WH5))];return m
# ---------- doors
def lhdor_(o,s,g,c,H):   # wide boards, two cross rails, long black hinges, a brass latch
    bv2(o,'gloss',g,H,.040,c,0,0,(1,1,1),r=.004);n=max(3,round(g/.16))
    for z in(1,-1):
        q=M();bnd5(q,'gloss',g,H-.03,0,0,.015,.0205,(1,1,1),n);[bv2(q,'gloss',g-.03,.13,.012,0,y,.025,(.97,.97,.97),r=.003,uvrot=False) for y in(.16,H-.32)];hx=-s*z*(g/2-.01);[limb(q,'black',[(hx,y,.033),(hx+s*z*g*.35,y,.033),(hx+s*z*g*.70,y,.033)],.008,[.05,.036,.010],IR5,up=(0,1,0),k=0) for y in(.225,H-.255)];X=s*z*(g/2-.065);bv2(q,'brass',.030,.16,.006,X,.94,.022,BR5,r=.002);T(q,'brass',[(X,.97,.026),(X,.98,.060),(X,1.05,.060),(X,1.06,.026)],.006,6,BR5,k=3);o.merge(q,(c,0,0),ry=0 if z>0 else pi)
def lhdgl_(o,s,g,c,H):   # nine panes over a crossed board panel
    f=.10;[bv2(o,'gloss',f,H,.040,c+q*(g/2-f/2),0,0,(1,1,1)) for q in(-1,1)];[bv2(o,'gloss',g-2*f+.004,h_,.040,c,y,0,(1,1,1),uvrot=False) for y,h_ in((0,.18),(H-.11,.11),(.86,.10))];w=g-2*f;bv2(o,'gloss',w,.70,.022,c,.17,0,(.94,.94,.94));y0,y1=.96,H-.11;pbx(o,'clear',w,y1-y0,.005,(c,(y0+y1)/2,0),(1,1,1));[bv2(o,'gloss',.018,y1-y0,.026,c-w/2+w*i/3,y0,0,(1,1,1)) for i in(1,2)];[bv2(o,'gloss',w,.018,.026,c,y0+(y1-y0)*i/3-.009,0,(1,1,1),uvrot=False) for i in(1,2)]
    for z in(1,-1):
        q=M();l=np.hypot(w,.68);a=np.arctan2(.68,w);[BW(q,'gloss',l-.03,.055,.012,(0,.52,.017),(1,1,1),r=.003,rz=t*a) for t in(-1,1)];X=s*z*(g/2-.052);L(q,'brass',[(0,0),(.024,0),(.018,.01),(.008,.02),(.008,.045),(0,.045)],(X,1.02,.020),BR5,n=14,rx=pi/2);S(q,'brass',.026,(X,1.02,.078),BR5,n=13,sy=.85);o.merge(q,(c,0,0),ry=0 if z>0 else pi)
KM45={};DN='Lighthouse';_k='lighthouse coastal nautical seaside 1870s'
add12(DN,'Seating',[('lh_win','Bow-back armchair with thin spindles','painted wooden '+_k,lhwin,PT5),('lh_cap',"Captain's chair with a low round back",'desk oak leather pad '+_k,lhcap),('lh_rok','Ladder-back rocking chair','rocker woven seat porch '+_k,lhrok),('lh_set','High-backed settle with a lid seat','bench storage hall striped cushion '+_k,lhset,PT5),('lh_sof','Roll-arm sofa in ticking stripes','couch linen brass wheels '+_k,lhsof,FB5),('lh_arm','Roll-arm chair in ticking stripes','armchair reading linen '+_k,lharm,FB5),('lh_stl','Three-legged stool','milking low painted '+_k,lhstl,PT5),('lh_his','Tall three-legged stool','counter work bench high '+_k,lhhis,PT5),('lh_ott','Footstool wound with rope','ottoman pouf '+_k,lhott,FB5),('lh_din','Plank-seat kitchen chair','dining side arrow back painted '+_k,lhdin,PT5)])
add12(DN,'Tables',[('lh_tab','Long scrubbed kitchen table','dining pine drawer painted legs '+_k,lhtab,PT5),('lh_rnd','Round pine table on one leg','dining breakfast small '+_k,lhrnd,PT5),('lh_cof',"Low table made from a ship's hatch cover",'coffee brass corners '+_k,lhcof),('lh_sid','Small barrel table','side end iron hoops '+_k,lhsid),('lh_cht','Chart table with shallow drawers','map desk compass '+_k,lhcht,PT5),('lh_dsk',"Keeper's desk with pigeonholes",'writing slanted lid logbook '+_k,lhdsk),('lh_wrk',"Model maker's bench with a hull on it",'work craft tools ship vise '+_k,lhwrk)])
add12(DN,'Storage',[('lh_che','Sea chest with rope handles','trunk blanket box star '+_k,lhche,PT5),('lh_drw','Sea-going chest of drawers','dresser brass corners campaign '+_k,lhdrw,WD5),('lh_nst','Sea-going nightstand','bedside table brass corners '+_k,lhnst,WD5),('lh_war','Wardrobe with two portholes','closet armoire painted '+_k,lhwar,PT5),('lh_bks','Rowboat bookcase','shelves boat books '+_k,lhbks,PT5),('lh_dre','Kitchen dresser with striped china','hutch cupboard plates cups '+_k,lhdre,PT5)])
add12(DN,'Storage',[('lh_peg','Peg rail with a yellow raincoat','coat hooks oilskin hat rope '+_k,lhpeg,PT5),('lh_oar','Coat hooks on crossed oars','rack hall '+_k,lhoar,PT5)],'w')
add12(DN,'Beds',[('lh_bed','Low four-post bed laced with rope','queen double spindles '+_k,lhbed,PT5),('lh_sng','Boat-end bed with a brass star','single twin kids '+_k,lhsng,PT5),('lh_bnk',"Ship's bunks with curtains and a ladder",'bunk bed double decker drawers kids '+_k,lhbnk,PT5)])
add12(DN,'Lamps',[('lh_lan',"Hanging ship's lantern",'pendant ceiling brass glass '+_k,lhlan),('lh_cei','Round cabin light in a cage','flush ceiling brass '+_k,lhcei),('lh_chd',"Ship's wheel chandelier",'ceiling six lanterns '+_k,lhchd)],'c')
add12(DN,'Lamps',[('lh_sco','Lantern on a brass arm','sconce wall light '+_k,lhsco)],'w')
add12(DN,'Lamps',[('lh_len','Great lighthouse lens','beacon glass prisms lamp big '+_k,lhlen,['#5b6b73','#2f4566','#7a2a24','#38544a']),('lh_tbl','Brass oil lamp with a tall chimney','table bedside '+_k,lhtbl),('lh_flr','Signal lamp on a tripod','floor lamp spotlight '+_k,lhflr)])
add12(DN,'Heating and cooling',[('lh_stv','Round iron stove with a blue kettle','wood coal fire pipe '+_k,lhstv)])
add12(DN,'Wall art',[('lh_sea','Painting of a lighthouse in a storm','picture waves sea '+_k,lambda:frm5('lhsea',1.10,.77)),('lh_shp','Painting of a three-masted ship','picture sails sea '+_k,lambda:frm5('lhshp',.92,.69)),('lh_map','Framed chart of a rocky coast','map picture sea compass '+_k,lambda:frm5('lhcht',.96,.62,.035,OK5,.05)),('lh_wpr','Print of a blue whale','picture '+_k,lambda:frm5('lhwhl',.72,.50,.03,OK5,.06)),('lh_rng','Life ring','round red white rope '+_k,lhrng),('lh_whl',"Old ship's wheel",'helm wood brass '+_k,lhwhl),('lh_clk',"Ship's clock in a brass case",'round time '+_k,lhclk),('lh_bar','Brass barometer','round weather glass '+_k,lambda:lhclk(.105,True)),('lh_por','Porthole mirror','round brass looking glass '+_k,lhpor),('lh_buo','Five painted net floats','buoys rope '+_k,lhbuo),('lh_knt',"Board of sailor's knots",'rope frame '+_k,lhknt),('lh_wha','Carved wooden whale','animal plank blue '+_k,lhwha),('lh_bel','Brass bell with a rope pull','ring door dinner '+_k,lhbel)],'w')
add12(DN,'Kitchen',[('lh_bas','Board-front base cabinet','cupboard counter painted '+_k,lhbas,PT5),('lh_bs2','Three drawers with brass cups','base cabinet counter painted '+_k,lambda:lhbas('d3'),PT5),('lh_snk','Deep white sink with a hand pump','faucet counter basin '+_k,lhsnk,PT5),('lh_rge','Enamel range with a warming shelf','stove oven cooker '+_k,lhrge,['#3f5f86','#e9ebe6','#a5392f','#6f8f7f','#3a3d42']),('lh_frg','Refrigerator behind board doors','fridge brass hinges painted '+_k,lhfrg,PT5)])
add12(DN,'Kitchen',[('lh_upr','Cup shelf with brass rails','wall open upper dishes '+_k,lhupr,PT5)],'w')
add12(DN,'Bathroom',[('lh_tub','Boarded bathtub with a wooden rim','bath soak '+_k,lhtub,PT5),('lh_van','Washstand with a blue-striped bowl','vanity sink towel '+_k,lhvan,PT5),('lh_toi','Toilet with a boarded tank','water closet '+_k,lhtoi,PT5)])
add12(DN,'Little things',[('lh_tel','Brass telescope on a tripod','spyglass stars floor '+_k,lhtel),('lh_spy','Spyglass','hand telescope brass leather '+_k,lhspy),('lh_shi','Model of a three-masted ship','boat sails shelf '+_k,lhshi),('lh_bot','Ship in a bottle','model shelf '+_k,lhbot),('lh_log',"Keeper's logbook, open",'journal diary pen ink '+_k,lhlog),('lh_sex','Sextant in its box','instrument navigation brass stars '+_k,lhsex),('lh_rop','Coil of rope','line deck '+_k,lhrop),('lh_gul','Carved gull on a post','bird shelf '+_k,lhgul),('lh_oil','Copper can for lamp oil','spout '+_k,lhoil),('lh_shl','Bowl of shells and sea glass','beach finds '+_k,lhshl)])
add12(DN,'Food',[('lh_chw','Pot of fish soup with crackers','chowder stew '+_k,lhchw),('lh_pie','Blueberry pie','dessert lattice '+_k,lhpie)])
add12(DN,'Plants',[('lh_grs','Beach grass in a crock','dune tall '+_k,lhgrs),('lh_hyd','Blue hydrangeas in a tub','flowers bush porch yard '+_k,lhhyd)])
add12(DN,'Garden',[('lh_dor','Wooden rowboat with oars','dinghy dory yard '+_k,lhdor,PT5),('lh_anc','Iron anchor on the rocks','yard '+_k,lhanc),('lh_buy','Bell buoy','yard light float '+_k,lhbuy,['#a5392f','#3a7a5c','#e0a63a','#2f4566']),('lh_ych','Fan-back yard chair','slatted porch deck patio '+_k,lhycr,PT5),('lh_crt','Fish crates, a net and floats','boxes dock '+_k,lhcrt)])
add12(DN,'Fences',[('lh_fen','Driftwood posts with rope','fence yard deck railing '+_k,lhfen,PT5)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drlhp'+x_+('_o' if o_ else ''),'Board door with long black hinges' if not(j_ or o_) else '',_k+' doorway door' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),lhdor_),PT5));KIT2.append(('drlhg'+x_+('_o' if o_ else ''),'Nine-pane door with a crossed panel' if not(j_ or o_) else '',_k+' doorway door glazed' if not(j_ or o_) else '','d','Doors',OO(lvdoor,j_,bool(o_),lhdgl_),PT5))
_h=[('gloss','win set stl his din tab rnd cht che war bks dre peg oar bed sng bnk len bas bs2 snk frg upr tub van toi dor buy ych fen'),('linen','sof arm ott'),('oak','drw nst'),('enamel','rge')]
for _m,_l in _h:KM45.update({'lh_'+i:_m for i in _l.split()})
KM45.update({d_+x_+o_:'gloss' for d_ in('drlhp','drlhg') for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(lh_lan=(0,1.3),lh_cei=(0,1.3),lh_chd=(0,1.6),lh_sco=(0,.8),lh_len=(0,2.0),lh_tbl=(0,.8),lh_flr=(0,1.2),lh_stv=(0,.8),lh_buy=(0,.6))
