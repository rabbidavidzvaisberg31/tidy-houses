"""What an apartment building keeps out of sight: steam boilers, the tank that gathers the steam that has turned back into water, hot water storage, house pumps, fire pump, meters, switchboard, oil tank, elevator machine; a trash chute with its compactor, carts and bags; storage cages of wire mesh; a fire hose on every landing. All our own drawing, no makes."""
from math import sin,cos,pi,hypot,atan2,sqrt
K109=len(KIT12)
W1=(1,1,1);WD=(.98,.80,.58);DW=(.42,.27,.17);IR=(.10,.10,.11);RD=(.70,.16,.13);BL=(.17,.34,.55);GN=(.22,.45,.32);YE=(.90,.66,.18);CR=(.94,.91,.83);PK=(.86,.52,.52);TE=(.20,.50,.52);OR=(.88,.44,.16);PU=(.42,.30,.55);GY=(.62,.63,.64);SK=(.60,.77,.86)
_T0=T;_S0=S
def S(m,mat,r,c,C=W1,n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=W1,n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=WD,mat='oak',r=.004):X(m,mat,w,h,d,(x,y+h/2,z),C,r=r)
def ring_(r,y,n=24,a0=0,a1=2*pi,x=0,z=0):return [(x+r*cos(a),y,z+r*sin(a)) for a in np.linspace(a0,a1,n+1)]
def tu(m,mat,r,h,c,C=W1,n=12):L(m,mat,[(0,0),(r,0),(r,h),(0,h)],c,C,n=n)   # a plain round block, few triangles
def rod(m,mat,a,b,r,C=W1,n=8):T(m,mat,[a,tuple((np.array(a)+b)/2),b],r,C,n)
def strip(m,mat,path,w,h,y,C):   # a flat ribbon with thickness laid along a path of (x,z)
    P=np.array(path,float);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];q=np.c_[-d[:,1],d[:,0]]*w/2;a,b=P+q,P-q;V=[];F=[];U=[]
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i in range(len(P)):V+=[(a[i,0],y+h,a[i,1]),(b[i,0],y+h,b[i,1]),(a[i,0],y,a[i,1]),(b[i,0],y,b[i,1])];U+=[(s[i],0),(s[i],w),(s[i],h),(s[i],w+h)]
    for i in range(len(P)-1):
        j=4*i;k=j+4
        for q_ in((j,j+1,k+1,k),(j+2,j,k,k+2),(j+1,j+3,k+3,k+1),(j+3,j+2,k+2,k+3)):F+=[(q_[0],q_[1],q_[2]),(q_[0],q_[2],q_[3])]
    V=np.array(V);F=np.array(F);c=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]]);F=F if c[1]>0 else F[:,::-1]
    V2=V[F.ravel()];n_=np.cross(V2[1::3]-V2[0::3],V2[2::3]-V2[0::3]);n_/=np.linalg.norm(n_,axis=1)[:,None]+1e-12;m.add(mat,V2,np.arange(len(V2)).reshape(-1,3),np.array(U)[F.ravel()],C,np.repeat(n_,3,0))
def sheet8_(m,mat,pts,C=(1,1,1),t=.02,k=1.):   # a flat four-cornered panel with thickness (roof slopes and the like)
    p=np.array(pts,float);n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);n=n if n[1]>=0 else -n;a=p[1]-p[0];a/=np.linalg.norm(a);b=np.cross(n,a);uv=lambda q:np.stack([(q-p[0])@a*k,(q-p[0])@b*k],1)
    for s in(1,-1):
        q=p+n*t/2*s;F=np.array([[0,i,i+1] for i in range(1,len(p)-1)]);f=np.cross(q[1]-q[0],q[2]-q[0])@n*s;m.add(mat,q,F if f>0 else F[:,::-1],uv(q),C,np.tile(n*s,(len(p),1)))
    for i in range(len(p)):
        j=(i+1)%len(p);q=np.array([p[i]-n*t/2,p[j]-n*t/2,p[j]+n*t/2,p[i]+n*t/2]);w=np.cross(q[1]-q[0],q[3]-q[0]);w/=np.linalg.norm(w);F=np.array([[0,1,2],[0,2,3]]);o=(q.mean(0)-p.mean(0))@w
        m.add(mat,q,F if o>0 else F[:,::-1],np.array([(0,0),(.1,0),(.1,.02),(0,.02)]),C,np.tile(w*np.sign(o),(4,1)))
    return m
ST=(.70,.71,.72);GI=(.50,.52,.53);BG=(.36,.47,.52);RE=(.62,.085,.065);DK=(.13,.14,.15);LG=(.93,.91,.86);CP=(.80,.50,.32);YL=(.88,.66,.10);GR=(.23,.40,.33);PD=(.60,.60,.58)
def xc(m,mat,r,l,c,C=W1,n=16):   # a plain round bar lying along x, closed at the ends
    u=M();tu(u,mat,r,l,(0,-l/2,0),C,n);m.merge(u,c,rz=pi/2)
def zc(m,mat,r,l,c,C=W1,n=16):
    u=M();tu(u,mat,r,l,(0,-l/2,0),C,n);m.merge(u,c,rx=pi/2)
def pad(m,w,d,h=.09):ob(m,w,h,d,0,0,0,PD,'stone',.012)
def dial(m,x,y,z,r=.055,n=16):   # a round gauge looking forward
    zc(m,'brass',r,.030,(x,y,z),(.86,.66,.34),n);zc(m,'enamel',r*.86,.004,(x,y,z+.016),(.95,.94,.90),n);X(m,'black',.004,r*.62,.002,(x+r*.12,y+r*.18,z+.019),DK)
def wheel(m,x,y,z,r=.075,C=RE,ax='y'):   # the hand wheel of a valve
    u=M();T(u,'enamel',ring_(r,0,14),.009,C,5);[rod(u,'enamel',(0,0,0),(r*cos(a),0,r*sin(a)),.006,C,5) for a in(0,2.09,4.19)];rod(u,'steel',(0,0,0),(0,-.10,0),.008,ST,6)
    m.merge(u,(x,y,z),rx=pi/2 if ax=='z' else 0,rz=-pi/2 if ax=='x' else 0)
def motor(m,x,y,z,r,l,C,ax='x'):   # an electric motor with cooling ribs, lying along x
    u=M();xc(u,'enamel',r*.94,l,(0,0,0),C,18);[X(u,'enamel',l*.72,.008,.020,(0,r*cos(a),r*sin(a)),C,r=.001) if False else None for a in(0,)]
    for a in np.linspace(0,2*pi,15)[:-1]:
        v=M();X(v,'enamel',l*.70,.022,.007,(0,r*.97,0),C,r=.001);u.merge(v,(0,0,0),rx=a)
    xc(u,'enamel',r*1.02,.035,(l/2-.05,0,0),C,18);xc(u,'enamel',r*1.02,.035,(-l/2+.05,0,0),C,18);xc(u,'enamel',r*.80,.07,(-l/2-.03,0,0),DK,16);X(u,'enamel',.12,.09,.10,(0,r+.03,0),C,r=.008);[X(u,'enamel',.05,.05,r*1.7,(s*l*.3,-r-.005,0),DK,r=.004) for s in(-1,1)]
    m.merge(u,(x,y,z))
def boiler(coal=False):   # a cast iron sectional steam boiler in its jacket, in front the burner or the doors for shoveling coal
    m=M();pad(m,1.14,2.06);w,d,h=.98,1.60,1.36;y=.09;z0=-.18
    X(m,'enamel',w,h,d,(0,y+h/2,z0),BG,r=.03);X(m,'enamel',w+.03,.05,d+.03,(0,y+.045,z0),DK,r=.008);X(m,'enamel',w+.02,.045,d+.02,(0,y+h+.004,z0),(.28,.37,.41),r=.012)
    for k in range(1,8):X(m,'enamel',w+.008,h-.12,.006,(0,y+h/2,z0-d/2+k*d/8),(.29,.38,.42),r=.001)
    f=z0+d/2;X(m,'enamel',w-.10,h-.20,.03,(0,y+h/2,f+.010),(.30,.39,.43),r=.010)
    for s in(-1,1):   # two iron doors for sweeping the passages
        X(m,'black',.34,.30,.035,(s*.215,y+1.02,f+.035),(.15,.15,.16),r=.012);X(m,'black',.29,.25,.010,(s*.215,y+1.02,f+.056),(.20,.20,.21),r=.008);[xc(m,'steel',.012,.045,(s*(.215+.165),y+1.02+t*.09,f+.050),ST,8) for t in(-1,1)];rod(m,'steel',(s*.075,y+1.09,f+.060),(s*.075,y+.95,f+.060),.010,ST,6)
    if coal:   # the fire door with its draft slide, the ash door below, a damper chain and the lever that shakes the grate
        X(m,'black',.62,.44,.045,(0,y+.62,f+.035),(.13,.13,.14),r=.014);X(m,'black',.50,.34,.040,(0,y+.62,f+.062),(.19,.19,.20),r=.016);X(m,'black',.62,.26,.045,(0,y+.20,f+.035),(.13,.13,.14),r=.014);X(m,'black',.50,.17,.035,(0,y+.20,f+.060),(.19,.19,.20),r=.012)
        [xc(m,'steel',.014,.06,(-.275,y+v,f+.066),ST,8) for v in(.52,.72,.16,.25)];rod(m,'steel',(.19,y+.70,f+.095),(.19,y+.54,f+.095),.012,ST,8);rod(m,'steel',(.19,y+.24,f+.090),(.19,y+.15,f+.090),.010,ST,8)
        zc(m,'black',.062,.014,(-.04,y+.62,f+.088),(.15,.15,.16),20);[X(m,'glow',.012,.042,.004,(-.04+.036*q,y+.62,f+.096),(1.,.42,.10),r=.001) for q in(-1,0,1)];[X(m,'glow',.055,.010,.004,(-.13+.075*q,y+.20,f+.080),(.95,.36,.08),r=.001) for q in range(4)]
        rod(m,'steel',(.40,y+.34,f+.02),(.40,y+.34,f+.12),.014,ST,8);rod(m,'steel',(.40,y+.34,f+.11),(.40,y+.60,f+.20),.013,ST,8);S_=(.62,.46,.30);rod(m,'oak',(.40,y+.58,f+.193),(.40,y+.70,f+.236),.019,S_,10)
    else:
     # burner
     zc(m,'black',.150,.05,(0,y+.44,f+.04),DK,22);zc(m,'enamel',.135,.16,(0,y+.44,f+.13),RE,22);X(m,'enamel',.40,.36,.24,(0,y+.44,f+.27),RE,r=.03);xc(m,'enamel',.175,.13,(.21,y+.44,f+.27),RE,22);motor(m,-.30,y+.44,f+.27,.075,.20,DK);X(m,'enamel',.22,.16,.10,(.02,y+.70,f+.24),(.88,.88,.86),r=.008);[zc(m,'glow',.008,.006,(-.04+.05*i,y+.72,f+.292),c,8) for i,c in enumerate(((.15,.6,.2),(.6,.42,.08),(.16,.16,.16)))]
     T(m,'enamel',[(-.12,y+.30,f+.30),(-.30,y+.20,f+.34),(-.44,y+.10,f+.34),(-.44,y+.02,f+.34)],.022,YL,8);wheel(m,-.44,y+.20,f+.34,.045,YL,'x')
    # water glass, gauge, low water cutoff at the right side of the front
    rod(m,'brass',(.45,y+.78,f+.07),(.45,y+1.26,f+.07),.016,(.86,.66,.34),8);[wheel(m,.45,y+v,f+.13,.026,(.86,.66,.34),'z') for v in(.84,1.20)];rod(m,'clear',(.40,y+.86,f+.09),(.40,y+1.18,f+.09),.011,W1,8);rod(m,'enamel',(.40,y+.86,f+.09),(.40,y+1.02,f+.09),.008,(.30,.45,.55),8);[rod(m,'brass',(.45,y+v,f+.07),(.40,y+v,f+.09),.010,(.86,.66,.34),6) for v in(.855,1.185)]
    dial(m,0,y+1.27,f+.05,.075);X(m,'enamel',.14,.14,.10,(-.38,y+1.27,f+.05),(.88,.88,.86),r=.008)
    # two risers into a header, the header up to the ceiling; everything wrapped in white
    t=y+h;[(tu(m,'steel',.095,.03,(.20,t,z),DK,16),tu(m,'matte',.080,.24,(.20,t+.02,z),LG,16)) for z in(z0-.45,z0+.35)];zc(m,'matte',.105,1.30,(.20,t+.33,z0-.02),LG,18);[zc(m,'brass',.108,.018,(.20,t+.33,z0+v),(.86,.70,.42),18) for v in(-.55,-.05,.45)];tu(m,'matte',.080,.24,(.20,t+.36,z0-.05),LG,16);wheel(m,.20,t+.40,z0+.50,.075,RE,'z') if 0 else None
    rod(m,'brass',(-.12,t,z0+.55),(-.12,t+.14,z0+.55),.026,(.86,.66,.34),10);X(m,'brass',.07,.12,.07,(-.12,t+.19,z0+.55),(.86,.66,.34),r=.012);rod(m,'steel',(-.12,t+.17,z0+.55),(-.30,t+.17,z0+.55),.018,ST,8);rod(m,'steel',(-.30,t+.17,z0+.55),(-.545,t+.17,z0+.55),.018,ST,8);rod(m,'steel',(-.545,t+.17,z0+.55),(-.545,.16,z0+.55),.018,ST,8)
    # the smoke pipe
    X(m,'steel',.46,.34,.30,(-.18,t+.14,z0-.60),ST,r=.02);tu(m,'steel',.165,.32,(-.18,t+.28,z0-.60),ST,20);[tu(m,'steel',.172,.02,(-.18,t+v,z0-.60),(.55,.56,.57),20) for v in(.32,.56)]
    return m
def feed():   # the tank where steam comes back as water, with two pumps that return it to the boilers
    m=M();pad(m,1.20,.74,.07);X(m,'enamel',1.10,.52,.60,(0,.92,-.03),GR,r=.02);[X(m,'enamel',.05,.60,.05,(s*.50,.37,-.03+e*.25),DK,r=.004) for s in(-1,1) for e in(-1,1)];X(m,'enamel',1.12,.04,.62,(0,.65,-.03),DK,r=.004)
    for s in(-1,1):
        x=s*.26;tu(m,'enamel',.115,.10,(x,.07,.02),RE,18);tu(m,'enamel',.075,.08,(x,.17,.02),DK,14);tu(m,'enamel',.095,.26,(x,.25,.02),BG,18);tu(m,'enamel',.100,.025,(x,.50,.02),DK,18);[X(m,'enamel',.008,.22,.205,(x,.38,.02),BG,r=.001),X(m,'enamel',.205,.22,.008,(x,.38,.02),BG,r=.001)]
        T(m,'steel',[(x,.12,.12),(x,.12,.24),(x,.20,.30),(x,.60,.30),(x,.78,.30)],.024,ST,8);wheel(m,x,.60,.37,.045,RE,'z')
    xc(m,'steel',.030,.64,(0,.79,.30),ST,12);rod(m,'clear',(.46,.74,.29),(.46,1.10,.29),.012,W1,8);rod(m,'enamel',(.46,.74,.29),(.46,.98,.29),.009,(.30,.45,.55),8);[X(m,'brass',.03,.03,.05,(.46,v,.285),(.86,.66,.34),r=.003) for v in(.73,1.11)]
    X(m,'enamel',.34,.42,.13,(-.28,1.42,-.10),(.80,.81,.80),r=.008);[X(m,'enamel',.03,.30,.03,(-.28+e*.12,1.20,-.10),DK) for e in(-1,1)];[zc(m,'glow',.012,.008,(-.36+.08*i,1.52,-.032),c,10) for i,c in enumerate(((.15,.6,.2),(.6,.10,.06),(.16,.16,.16)))];X(m,'black',.03,.09,.02,(-.28,1.36,-.030),DK,r=.004)
    tu(m,'matte',.050,.42,(.34,1.17,-.10),LG,14);tu(m,'steel',.024,.42,(.10,1.17,-.16),ST,10);return m
def hotw():   # a big lying tank of hot water, lagged, on two steel cradles
    m=M();pad(m,2.30,.96,.08);y=1.02;r=.46
    for s in(-1,1):X(m,'enamel',.09,.52,.62,(s*.66,.34,0),DK,r=.006);X(m,'enamel',.12,.03,.74,(s*.66,.095,0),DK,r=.003)
    xc(m,'enamel',r,1.86,(0,y,0),(.86,.87,.85),30);[xc(m,'steel',r+.005,.035,(x,y,0),ST,30) for x in(-.80,-.40,0,.40,.80)]
    for s in(-1,1):
        u=M();L(u,'enamel',[(0,.12),(r*.45,.105),(r*.80,.060),(r*.97,.015),(r,0)][::-1],(0,0,0),(.80,.81,.79),n=30);m.merge(u,(s*.93,y,0),rz=-s*pi/2)
    zc(m,'enamel',.16,.05,(.40,y,r-.005),DK,22);zc(m,'steel',.135,.02,(.40,y,r+.028),ST,22);[zc(m,'steel',.012,.02,(.40+.115*cos(a),y+.115*sin(a),r+.040),(.5,.5,.5),6) for a in np.linspace(0,2*pi,9)[:-1]]
    dial(m,-.30,y+.12,r-.010+.02,.070);dial(m,-.05,y+.12,r-.010+.02,.070);X(m,'enamel',.16,.22,.10,(-.62,y-.05,r-.005),(.88,.88,.86),r=.008)
    for x,c in((-.60,CP),(.62,CP)):tu(m,'brass',.040,.05,(x,y+r-.01,0),(.86,.66,.34),14);tu(m,'brass',.027,.42,(x,y+r+.02,0),c,12);tu(m,'brass',.042,.03,(x,y+r+.22,0),(.86,.66,.34),14);wheel(m,x,y+r+.24,.12,.05,RE,'z')
    rod(m,'brass',(.10,y+r-.01,0),(.10,y+r+.12,0),.018,(.86,.66,.34),8);X(m,'brass',.05,.09,.05,(.10,y+r+.15,0),(.86,.66,.34),r=.010);rod(m,'brass',(.10,y+r+.14,0),(.10,y+r+.14,-.49),.012,CP,8);rod(m,'brass',(.10,y+r+.14,-.49),(.10,.12,-.49),.012,CP,8) if 0 else None
    return m
def pump1(m,x,z,C,r=.105,k=1.):   # one pump with its motor on a base, the pump at the left
    ob(m,.62*k,.05,.26*k,x,.08,z,DK,'enamel',.004);motor(m,x+.14*k,.08+.05+r*1.12,z,r,.30*k,C);xc(m,'steel',.018,.10*k,(x-.06*k,.13+r*1.12,z),ST,8);X(m,'enamel',.07*k,.10*k,.16*k,(x-.07*k,.13+r*1.55,z),YL,r=.02);xc(m,'enamel',.135*k,.085*k,(x-.18*k,.13+r*1.12,z),C,22);xc(m,'enamel',.085*k,.06*k,(x-.25*k,.13+r*1.12,z),C,18);xc(m,'steel',.055*k,.07*k,(x-.30*k,.13+r*1.12,z),ST,14)
def pumps():   # two house pumps: one works, one rests
    m=M();pad(m,1.46,1.04,.08)
    for i,z in enumerate((.26,-.20)):
        pump1(m,.26,z,BG);y=.13+.118;xc(m,'steel',.045,.40,(-.28,y,z),ST,14);tu(m,'steel',.042,.86,(.08,y+.11,z),ST,14);[tu(m,'steel',.062,.022,(.08,v,z),GI,14) for v in(.40,.74,.98)];X(m,'enamel',.13,.16,.12,(.08,.58,z),RE if 0 else (.16,.30,.46),r=.02);wheel(m,.08+.13,.87,z,.07,RE,'x');wheel(m,-.24,y+.17,z,.065,RE,'y');dial(m,.08,1.10,z+.055,.045) if i==0 else None
    zc(m,'steel',.060,.94,(-.52,.248,.03),ST,16);zc(m,'steel',.055,.72,(.08,1.22,.03),ST,16);tu(m,'steel',.055,.72,(.08,1.22,-.30),ST,16)
    X(m,'enamel',.42,.56,.16,(.46,1.18,-.42),(.80,.81,.80),r=.008);[X(m,'enamel',.03,.95,.03,(.46+e*.15,.55,-.42),DK) for e in(-1,1)];[zc(m,'glow',.012,.008,(.36+.10*i,1.36,-.336),c,10) for i,c in enumerate(((.15,.6,.2),(.15,.6,.2),(.6,.10,.06)))];[X(m,'black',.03,.09,.02,(.38+.16*i,1.20,-.335),DK,r=.004) for i in(0,1)];return m
def firep():   # the fire pump, red all over, with its own controller
    m=M();pad(m,1.90,.84,.08);u=M();pump1(u,0,0,RE,.135,1.22);m.merge(u,(-.28,0,.06));y=.13+.151
    xc(m,'enamel',.075,.34,(-.78,y,.06),RE,16);tu(m,'enamel',.075,1.15,(-.50,y+.13,.06),RE,16);[tu(m,'enamel',.100,.025,(-.50,v,.06),RE,16) for v in(.46,.78,1.06)];X(m,'enamel',.20,.22,.19,(-.50,.62,.06),RE,r=.03);wheel(m,-.50,.92,.24,.105,RE,'z');dial(m,-.36,1.28,.10,.06);rod(m,'brass',(-.50,1.24,.06),(-.36,1.24,.09),.010,(.86,.66,.34),6)
    X(m,'enamel',.58,1.30,.30,(.60,.08+.12+.65,-.16),RE,r=.012);[X(m,'enamel',.05,.12,.26,(.60+e*.24,.14,-.16),DK) for e in(-1,1)];X(m,'enamel',.50,1.20,.012,(.60,.85,-.004),(.70,.11,.085),r=.006);X(m,'black',.05,.20,.05,(.80,1.05,.02),DK,r=.008);[zc(m,'glow',.014,.010,(.46+.09*i,1.34,.006),c,10) for i,c in enumerate(((.15,.6,.2),(.6,.42,.08),(.6,.10,.06)))];X(m,'enamel',.22,.10,.006,(.55,1.18,.004),(.93,.92,.88),r=.002)
    return m
def meters(nx=6,ny=2):   # a wall of electric meters, one for each home
    m=M();w=nx*.25+.16;h=ny*.42+.42;X(m,'enamel',w,h,.10,(0,0,.05),(.66,.68,.69),r=.010);X(m,'enamel',w-.05,.24,.03,(0,h/2-.16,.112),(.60,.62,.63),r=.006)
    for i in range(nx):
        X(m,'enamel',.11,.15,.02,(-w/2+.205+i*.25,h/2-.16,.132),(.52,.54,.55),r=.004);X(m,'black',.022,.07,.022,(-w/2+.205+i*.25,h/2-.16,.148),DK,r=.004)
        for j in range(ny):
            x=-w/2+.205+i*.25;y=h/2-.50-j*.42;X(m,'enamel',.20,.30,.035,(x,y-.02,.115),(.60,.62,.63),r=.010);zc(m,'steel',.085,.03,(x,y+.02,.140),ST,20);zc(m,'enamel',.074,.03,(x,y+.02,.150),(.92,.91,.87),20);u=M();S(u,'clear',.080,(0,0,0),n=9);v=M();v.merge(u,(0,0,0));m.merge(v,(x,y+.02,.158));X(m,'black',.085,.022,.004,(x,y+.045,.167),DK,r=.001);[pbx(m,'enamel',.010,.014,.002,(x-.030+.015*k,y+.045,.170),(.9,.9,.88)) for k in range(5)];xc(m,'steel',.030,.004,(x,y-.005,.166),ST,14) if 0 else X(m,'steel',.070,.006,.020,(x,y-.008,.160),ST,r=.001);X(m,'brass',.075,.020,.003,(x,y-.125,.134),(.86,.70,.42),r=.001)
    return m
def board():   # the main switchboard
    m=M();ob(m,1.66,.08,.56,0,0,0,DK,'enamel',.006)
    for i,(x,w) in enumerate(((-.56,.52),(0,.58),(.56,.52))):
        X(m,'enamel',w,1.92,.52,(x,1.04,-.01),(.55,.58,.59),r=.008);f=.255
        if i==1:
            X(m,'enamel',w-.08,.52,.02,(x,1.66,f),(.48,.51,.52),r=.006);[dial(m,x+e*.13,1.74,f+.012,.062) for e in(-1,1)];[zc(m,'glow',.012,.008,(x-.10+.10*k,1.52,f+.012),c,10) for k,c in enumerate(((.6,.42,.08),(.15,.6,.2),(.6,.10,.06)))];X(m,'enamel',w-.08,.60,.02,(x,1.02,f),(.48,.51,.52),r=.006);X(m,'black',.16,.34,.03,(x,1.02,f+.02),DK,r=.010);X(m,'steel',.035,.20,.05,(x,1.07,f+.045),RE,'enamel') if 0 else X(m,'enamel',.035,.20,.05,(x,1.07,f+.045),RE,r=.008);[X(m,'enamel',w-.12,.012,.012,(x,.24+.05*k,f+.004),(.42,.45,.46)) for k in range(7)]
        else:
            for k in range(7):
                y=1.84-k*.235;X(m,'enamel',w-.07,.205,.016,(x,y,f),(.49,.52,.53),r=.005);X(m,'black',.10,.12,.02,(x-.10,y,f+.012),DK,r=.004);X(m,'black',.05,.03,.03,(x-.10,y+(.02 if (k*3+i)%5 else -.02),f+.030),(.22,.22,.23),r=.004);X(m,'enamel',.14,.05,.004,(x+.11,y+.03,f+.010),(.93,.92,.88),r=.001)
    [tu(m,'alu',.030,.06,(x,1.99,-.10),ST,12) for x in(-.62,-.46,0,.46,.62)];return m
def gasm(nx=5,ny=2):   # gas meters hanging from yellow pipes, one for each kitchen
    m=M();w=nx*.32
    for j in range(ny):
        y=.62-j*.66;xc(m,'enamel',.024,w+.10,(0,y,.09),YL,10)
        for i in range(nx):
            x=-w/2+.16+i*.32;rod(m,'enamel',(x-.06,y,.09),(x-.06,y-.12,.09),.013,YL,6);rod(m,'enamel',(x+.06,y-.12,.09),(x+.06,y-.05,.09),.013,YL,6);X(m,'brass',.028,.040,.028,(x-.06,y-.06,.09),(.86,.66,.34),r=.004);X(m,'enamel',.20,.13,.14,(x,y-.19,.09),(.76,.77,.76),r=.020);X(m,'enamel',.19,.17,.15,(x,y-.33,.09),(.70,.71,.70),r=.030);X(m,'enamel',.11,.07,.012,(x,y-.19,.162),(.93,.92,.88),r=.004);[zc(m,'black',.010,.003,(x-.032+.032*k,y-.185,.170),DK,8) for k in range(3)]
            rod(m,'enamel',(x+.06,y-.05,.09),(x+.06,y-.05,.012),.013,YL,6)
    rod(m,'enamel',(-w/2-.05,.62-(ny-1)*.66,.09),(-w/2-.05,.78,.09),.026,YL,10);X(m,'brass',.05,.07,.05,(-w/2-.05,.30,.09),(.86,.66,.34),r=.006);return m
def main_():   # where the city's water comes in: stop valve, meter, the double valve that keeps it from flowing back
    m=M();y=.62;BLU=(.14,.32,.46);[(X(m,'enamel',.06,.52,.10,(x,.26,0),DK,r=.004),ob(m,.16,.02,.18,x,0,0,DK,'enamel',.003)) for x in(-.80,-.10,.62)]
    xc(m,'enamel',.055,2.00,(0,y,0),BLU,16);[xc(m,'enamel',.088,.024,(x,y,0),BLU,16) for x in(-.86,-.62,-.44,-.02,.10,.36,.48,.80)]
    X(m,'enamel',.13,.18,.15,(-.74,y+.02,0),BLU,r=.03);rod(m,'steel',(-.74,y+.10,0),(-.74,y+.34,0),.012,ST,8);wheel(m,-.74,y+.34,0,.095,RE)
    X(m,'brass',.30,.22,.22,(-.23,y+.01,0),(.80,.58,.30),r=.05);tu(m,'brass',.090,.09,(-.23,y+.11,0),(.80,.58,.30),20);tu(m,'enamel',.078,.004,(-.23,y+.201,0),(.94,.93,.90),20);X(m,'black',.07,.002,.018,(-.23,y+.207,.02),DK)
    for x in(.23,.64):X(m,'enamel',.20,.17,.17,(x,y+.01,0),BLU,r=.03);rod(m,'steel',(x,y+.08,0),(x,y+.26,0),.012,ST,8);wheel(m,x,y+.26,0,.075,RE)
    T(m,'enamel',[(.98,y,0),(1.05,y+.02,0),(1.075,y+.09,0),(1.075,y+.30,0)],.055,BLU,14);tu(m,'enamel',.055,.95,(1.075,y+.28,0),BLU,16);tu(m,'enamel',.075,.024,(1.075,y+.52,0),BLU,16);dial(m,1.075,y+.72,.062,.045);T(m,'enamel',[(-.98,y,0),(-1.05,y-.02,0),(-1.075,y-.09,0),(-1.075,.02,0)],.055,BLU,14);ob(m,.24,.02,.24,-1.075,0,0,PD,'stone',.004);return m
def oil():   # the oil tank
    m=M();C=(.40,.17,.12);w,h,d=1.70,1.10,.68;y0=.30;r=d/2;n=9;P=[(r*sin(a),h-r+r*cos(a)) for a in np.linspace(-pi/2,pi/2,n)]+[(r*cos(a),r-r*sin(a)) for a in np.linspace(0,pi,n)]
    P=np.array(P);k=len(P);Q=np.roll(P,-1,0);V=[];F=[];U=[];N=[]
    cen=P.mean(0)
    for i in range(k):
        a,b=P[i],Q[i];
        if np.hypot(*(b-a))<1e-6:continue
        t=(b-a)/np.hypot(*(b-a));nn=np.array([t[1],-t[0]]);nn=nn if nn@((a+b)/2-cen)>0 else -nn;e=len(V)
        V+=[(-w/2,y0+a[1],a[0]),(w/2,y0+a[1],a[0]),(w/2,y0+b[1],b[0]),(-w/2,y0+b[1],b[0])];N+=[(0,nn[1],nn[0])]*4;U+=[(0,0),(w,0),(w,.1),(0,.1)];f=np.cross(np.array(V[e+1])-V[e],np.array(V[e+2])-V[e])@np.array((0,nn[1],nn[0]));F+=[(e,e+1,e+2),(e,e+2,e+3)] if f>0 else [(e,e+2,e+1),(e,e+3,e+2)]
    m.add('enamel',np.array(V),np.array(F),np.array(U),C,np.array(N))
    for s in(-1,1):
        V=np.array([(s*w/2,y0+p[1],p[0]) for p in P]);F=np.array([(0,i,i+1) for i in range(1,k-1)]);f=np.cross(V[1]-V[0],V[5]-V[0])[0]*s;m.add('enamel',V,F if f>0 else F[:,::-1],V[:,[2,1]],C,np.tile((s,0.,0.),(k,1)));[X(m,'enamel',.05,.34,.05,(s*.66,.17,e*.24),DK,r=.004) for e in(-1,1)]
        X(m,'enamel',.02,h-.5,.03,(s*(w/2+.004),y0+h/2,0),(.33,.14,.10),r=.002)
    t=y0+h;[tu(m,'steel',q,.20,(x,t-.01,0),ST,12) for x,q in((-.60,.030),(-.38,.022))];tu(m,'brass',.030,.02,(.05,t,0),(.86,.66,.34),14);tu(m,'clear',.020,.11,(.05,t+.02,0),W1,12);tu(m,'enamel',.014,.05,(.05,t+.03,0),RE,10)
    T(m,'brass',[(.74,y0+.06,.30),(.74,y0-.10,.40),(.74,.06,.44)],.010,CP,6);X(m,'brass',.05,.05,.05,(.74,y0+.02,.34),(.86,.66,.34),r=.006);return m
def lifter():   # the machine that carries the elevator: motor, brake, worm gear, grooved wheel
    m=M();[X(m,'enamel',1.62,.14,.10,(0,.07,s*.28),DK,r=.006) for s in(-1,1)];[X(m,'enamel',.12,.10,.60,(x,.09,0),DK,r=.004) for x in(-.72,-.05,.72)]
    motor(m,-.48,.40,0,.200,.46,GR);xc(m,'steel',.030,.22,(-.16,.40,0),ST,12);xc(m,'steel',.150,.10,(-.11,.40,0),ST,24);[X(m,'enamel',.09,.26,.05,(-.11,.40,s*.175),RE,r=.012) for s in(-1,1)];X(m,'enamel',.11,.06,.46,(-.11,.62,0),RE,r=.010)
    X(m,'enamel',.40,.36,.42,(.22,.36,0),GR,r=.05);xc(m,'enamel',.24,.20,(.22,.58,0),GR,26) if 0 else zc(m,'enamel',.265,.26,(.24,.52,-.02),GR,28);[zc(m,'steel',.012,.02,(.24+.225*cos(a),.52+.225*sin(a),.118),ST,6) for a in np.linspace(0,2*pi,11)[:-1]]
    zc(m,'steel',.040,.62,(.24,.52,.10),ST,14)
    u=M();R=.44;pr=[(0,0),(R-.05,0),(R,.006)]
    for k in range(5):pr+=[(R,.016+k*.030),(R-.014,.026+k*.030),(R,.036+k*.030)]
    pr+=[(R,.158),(R-.05,.164),(0,.164)];L(u,'steel',pr,(0,0,0),(.58,.60,.62),n=40);m.merge(u,(.24,.52,.20),rx=pi/2);zc(m,'enamel',.33,.012,(.24,.52,.372),RE,30);zc(m,'steel',.32 if 0 else .10,.05,(.24,.52,.39),ST,18);[X(m,'enamel',.07,.34,.012,(0,0,0),RE) if 0 else None for _ in(0,)]
    X(m,'enamel',.12,.34,.10,(.24,.28,.44),DK,r=.008)
    for k in range(4):   # ropes over the wheel and up
        z=.226+k*.030;[rod(m,'steel',(.24+s*.432,.52,z),(.24+s*.432,1.30,z),.0065,(.40,.40,.41),5) for s in(-1,1)]
    X(m,'enamel',.18,.10,.14,(-.48,.66,0),DK,r=.008);return m
def relays():   # the slate panel that remembers who pressed which button
    m=M();[X(m,'enamel',.05,1.95,.05,(s*.48,.975,-.06),DK,r=.004) for s in(-1,1)];[ob(m,.05,.03,.36,s*.48,0,0,DK,'enamel',.003) for s in(-1,1)];X(m,'stone',.98,1.50,.035,(0,1.12,-.06),(.20,.21,.22),r=.004);RS=np.random.RandomState(4)
    for j in range(5):
        y=1.74-j*.27;n=(4,7,7,5,7)[j]
        for i in range(n):
            x=(i-(n-1)/2)*.90/n;b=min(.13,.62/n);pbx(m,'black',b,.13,.045,(x,y,-.020),(.10,.10,.11));X(m,'brass',b*.72,.045,.030,(x,y+.025,.012),CP,r=.010);[pbx(m,'steel',.010,.05,.03,(x+e*b*.28,y-.045,.010),(.86,.70,.42)) for e in(-1,0,1)]
            if j<4:T(m,'cord',[(x,y-.07,-.030),(x+RS.uniform(-.02,.02),y-.12,-.020),(x+RS.uniform(-.03,.03),y-.17,-.035)],.004,(.62,.50,.30),4)
    X(m,'black',.90,.05,.03,(0,.44,-.03),DK,r=.004);[X(m,'brass',.022,.030,.012,(-.42+.07*i,.44,-.010),(.86,.66,.34),r=.002) for i in range(13)];dial(m,-.22,1.93,-.03,.05) if 0 else None;return m
def net(m,o,u,v,w,h,k=.062,b=.0044,C=ST):   # woven wire: flat ribbons on both diagonals, seen from both sides; o a corner, u and v the two directions
    o,u,v=[np.array(q,float) for q in(o,u,v)];nn=np.cross(u,v);V=[];N=[];F=[];n=int((w+h)/k)+1
    for s in(0,1):
        for i in range(1,n):
            c=i*k;a0=max(0,c-h);a1=min(w,c)
            if a1-a0<.01:continue
            p,q=(a0,c-a0),(a1,c-a1)
            if s:p,q=(w-p[0],p[1]),(w-q[0],q[1])
            P0=o+u*p[0]+v*p[1];Q0=o+u*q[0]+v*q[1];d=(Q0-P0)/np.linalg.norm(Q0-P0);t=np.cross(nn,d)*b/2;c_=max(1,int(np.linalg.norm(Q0-P0)/.7+.999))
            for j in range(c_):
                P,Q=P0+(Q0-P0)*j/c_,P0+(Q0-P0)*(j+1)/c_
                for g in(1,-1):e=len(V);V+=[P-t*g,Q-t*g,Q+t*g,P+t*g];N+=[nn*g]*4;F+=[(e,e+1,e+2),(e,e+2,e+3)]
    V=np.array(V);F=np.array(F);N=np.array(N);f=np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),N[F[:,0]]);F[f<0]=F[f<0][:,::-1];m.add('steel',V,F,np.zeros((len(V),2)),C,N)
def cage(op=False,w=1.50,d=1.40,h=2.10,dw=.80):   # a storage cage: angle iron and wire mesh, a door with a padlock
    m=M();a=.032;C=(.62,.64,.65);fr=lambda x0,y0,z0,x1,y1,z1:X(m,'steel',max(a,abs(x1-x0)),max(a,abs(y1-y0)),max(a,abs(z1-z0)),((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),C,r=.002);X0,X1,Z0,Z1=-w/2+a/2,w/2-a/2,-d/2+a/2,d/2-a/2;yb,yt=.09,h-a/2;xd=X1-dw
    [fr(x,.0,z,x,h,z) for x in(X0,X1) for z in(Z0,Z1)];fr(xd,0,Z1,xd,h,Z1)
    for y in(yb,yt):fr(X0,y,Z0,X1,y,Z0);fr(X0,y,Z0,X0,y,Z1);fr(X1,y,Z0,X1,y,Z1);fr(X0,y,Z1,xd if y==yb else X1,y,Z1)
    for y in(1.08,):fr(X0,y,Z0,X1,y,Z0);fr(X0,y,Z0,X0,y,Z1);fr(X1,y,Z0,X1,y,Z1);fr(X0,y,Z1,xd,y,Z1)
    H=yt-yb;net(m,(X0,yb,Z0),(1,0,0),(0,1,0),X1-X0,H);net(m,(X0,yb,Z0),(0,0,1),(0,1,0),Z1-Z0,H);net(m,(X1,yb,Z0),(0,0,1),(0,1,0),Z1-Z0,H);net(m,(X0,yb,Z1),(1,0,0),(0,1,0),xd-X0,H);net(m,(X0,yt,Z0),(1,0,0),(0,0,1),X1-X0,Z1-Z0,.10)
    D=M();g=dw-.05;t=yt-.03;b=.030   # the door: its hinge side at x 0, running toward -x
    for x in(-.016,-g+.016):X(D,'steel',b,t-yb,b,(x,(yb+t)/2,0),(.56,.58,.59),r=.002)
    for y in(yb+.015,1.08,t-.015):X(D,'steel',g,b,b,(-g/2,y,0),(.56,.58,.59),r=.002)
    net(D,(-g+.03,yb,0),(1,0,0),(0,1,0),g-.06,t-yb);X(D,'steel',.10,.14,.05,(-g+.05,1.10,.0),(.50,.52,.53),r=.006);X(D,'brass',.11,.07,.004,(-g/2,1.62,.020),(.86,.70,.42),r=.002);[X(m,'steel',.022,.09,.05,(X1-.010,y,Z1+.004),(.50,.52,.53),r=.004) for y in(.34,1.72)]
    if not op:X(D,'brass',.050,.045,.022,(-g+.03,1.00,.040),(.86,.66,.34),r=.006);T(D,'steel',[(-g+.016,1.02,.040),(-g+.016,1.045,.040),(-g+.03,1.058,.040),(-g+.044,1.045,.040),(-g+.044,1.02,.040)],.004,ST,5)
    m.merge(D,(X1-.02,0,Z1),ry=(1.75 if op else 0.));return m
def chute():   # a boxed-in shaft with a hopper door
    m=M();w=.62;d=.78;X(m,'matte',w,2.30,d,(0,1.15,0),W1,r=.004);X(m,'stone',w+.012,.10,d+.012,(0,.05,0),(.52,.52,.50),r=.004);f=d/2
    X(m,'steel',.50,.52,.012,(0,1.12,f+.005),(.72,.73,.74),r=.004);u=M();X(u,'steel',.42,.42,.024,(0,.21,0),(.80,.81,.82),r=.008);X(u,'steel',.26,.024,.040,(0,.355,.030),(.62,.63,.64),r=.010);m.merge(u,(0,.91,f+.018),rx=.03);[xc(m,'steel',.010,.07,(s*.15,.912,f+.022),(.5,.5,.5),8) for s in(-1,1)]
    X(m,'enamel',.24,.12,.006,(0,1.56,f+.004),(.16,.36,.30),r=.004);[X(m,'enamel',.17-.05*i,.010,.003,(0,1.585-.028*i,f+.008),(.94,.93,.90)) for i in range(3)];return m
def compact():   # under the chute: hopper, ram, and the bag it fills like a sausage
    m=M();G_=(.20,.38,.30);c=-.42;X(m,'enamel',.76,.78,.76,(0,.16+.39,c),G_,r=.015);[X(m,'enamel',.07,.17,.07,(s*.32,.085,c+e*.32),DK,r=.004) for s in(-1,1) for e in(-1,1)]
    q=[(-.36,.94,.33),(.36,.94,.33),(.36,.94,-.33),(-.36,.94,-.33)];t=[(-.25,1.34,.25),(.25,1.34,.25),(.25,1.34,-.25),(-.25,1.34,-.25)]
    for i in range(4):j=(i+1)%4;u=M();sheet8_(u,'steel',[q[i],q[j],t[j],t[i]],ST,t=.012);m.merge(u,(0,0,c))
    X(m,'steel',.74,.02,.72,(0,.95,c),GI,r=.004);tu(m,'steel',.27,.72,(0,1.32,c),(.66,.68,.69),26);[tu(m,'steel',.285,.035,(0,v,c),GI,26) for v in(1.34,1.70,1.98)]
    X(m,'enamel',.64,.60,.10,(0,.55,.0),(.16,.31,.25),r=.010);u=M();tu(u,'steel',.29,.14,(0,0,0),ST,26);m.merge(u,(0,.50,.04),rx=pi/2)
    ob(m,.68,.05,1.06,0,.13,.63,GI,'steel',.006);[X(m,'steel',.03,.10,1.06,(s*.33,.20,.63),GI,r=.003) for s in(-1,1)];[X(m,'enamel',.05,.13,.05,(s*.29,.065,1.09),DK,r=.004) for s in(-1,1)]
    RS=np.random.RandomState(3);pr=[(0,0)]+[(.265+.020*sin(i*1.9)+RS.uniform(-.008,.008),.02+i*.088) for i in range(10)]+[(.20,.90),(.05,.95),(0,.955)];u=M();L(u,'plas',pr,(0,0,0),(.060,.065,.075),n=20);m.merge(u,(0,.46,.15),rx=pi/2)
    X(m,'enamel',.14,.36,.26,(-.45,1.02,c+.10),(.80,.81,.80),r=.008);X(m,'enamel',.05,.05,.05,(-.405,.88,c+.10),DK,r=.004);[xc(m,'enamel',a,.02,(-.53,1.02+y,c+.10+z),C_,14) for a,y,z,C_ in((.030,.08,0,RE),(.018,-.06,-.06,(.15,.5,.2)),(.018,-.06,.06,(.8,.62,.12)))];return m
def bag_(m,x,y,z,s,C,seed,ry=0.,mat='satnn'):   # a full bag tied at the neck
    RS=np.random.RandomState(seed);n=18;pr=[(0,0),(.20,.004),(.265,.05),(.285,.14),(.270,.26),(.215,.36),(.130,.43),(.045,.475),(.030,.500),(.050,.535),(.085,.575),(0,.560)];u=M();L(u,mat,pr,(0,0,0),C,n=n)
    P,F,U,Cc,N=u.p[mat][-1];P=np.array(P,float);a=np.arctan2(P[:,2],P[:,0]);k=1+.055*np.sin(3*a+seed)+.040*np.sin(5*a+seed*2.1+P[:,1]*9)+.030*np.sin(9*a+P[:,1]*14);P=np.c_[P[:,0]*k*1.05,P[:,1]*(1+.03*np.sin(2*a+seed)),P[:,2]*k*.92];u.p[mat][-1]=(P,F,U,Cc,None) if 0 else (P,F,U,Cc,N);m.merge(u,(x,y,z),ry=ry,k=s)
def bag1():m=M();bag_(m,0,0,0,1.05,(.075,.08,.09),1);return m
def cart():   # a rolling cart full of bags
    m=M();C=(.33,.36,.38);q=[(-.36,.20,-.42),(.36,.20,-.42),(.36,.20,.42),(-.36,.20,.42)];t=[(-.46,.86,-.56),(.46,.86,-.56),(.46,.86,.56),(-.46,.86,.56)]
    for i in range(4):j=(i+1)%4;sheet8_(m,'plas',[q[i],q[j],t[j],t[i]],C,t=.020)
    ob(m,.74,.03,.86,0,.185,0,C,'plas',.004);[X(m,'plas',.98,.045,.045,(0,.87,s*.565),(.27,.30,.32),r=.012) for s in(-1,1)];[X(m,'plas',.045,.045,1.13,(s*.465,.87,0),(.27,.30,.32),r=.012) for s in(-1,1)]
    for s in(-1,1):
        for e in(-1,1):X(m,'steel',.06,.05,.07,(s*.28,.155,e*.32),ST,r=.004);xc(m,'black',.065,.035,(s*.28,.065,e*.32),DK,14)
    T(m,'steel',[(-.30,.84,-.58),(-.30,.98,-.66),(0,1.00,-.67),(.30,.98,-.66),(.30,.84,-.58)],.014,ST,8)
    for i,(x,z,s,y) in enumerate(((-.16,-.26,.74,.60),(.17,-.24,.76,.58),(-.15,.24,.76,.60),(.17,.25,.74,.61),(0,.02,.82,.80))):bag_(m,x,y,z,s,((.075,.08,.09),(.075,.08,.09),(.80,.80,.78),(.075,.08,.09),(.07,.075,.085))[i],i+2,i*.9)
    return m
def bale():   # flattened boxes tied with string, standing against a wall
    m=M();RS=np.random.RandomState(6);u=M();z=0.
    for i in range(11):b=RS.uniform(.012,.024);w,h=RS.uniform(.74,.94),RS.uniform(.60,.80);c=RS.uniform(.86,1.05);X(u,'cardbd' if 0 else 'matte',w,h,b-.003,(RS.uniform(-.02,.02),h/2,z+b/2),(.60*c,.43*c,.27*c),r=.001);z+=b
    [X(u,'cord',.006,.83,z+.012,(x,.41,z/2),(.86,.80,.66),r=.001) for x in(-.22,.24)];X(u,'cord',.96,.006,z+.012,(0,.38,z/2),(.86,.80,.66),r=.001);m.merge(u,(0,.012,-z/2),rx=-.10);return m
def bottles():   # a clear bag of bottles and cans
    m=M();bag_(m,0,0,0,1.0,(.55,.68,.80),4,0.,'clear');RS=np.random.RandomState(8)
    for i in range(26):
        a=RS.uniform(0,2*pi);r=.19*sqrt(RS.rand());y=RS.uniform(.05,.29);r=min(r,.19-.3*max(0,y-.2));u=M();k=i%4
        if k<2:c=((.20,.42,.24),(.62,.80,.86),(.42,.24,.10))[RS.randint(3)];L(u,'gloss',[(0,-.10),(.030,-.10),(.032,.02),(.012,.06),(.012,.10),(0,.10)],(0,0,0),c,n=9)
        else:c=((.72,.14,.12),(.70,.72,.74),(.16,.36,.62),(.88,.66,.16))[RS.randint(4)];L(u,'steel' if 0 else 'enamel',[(0,-.058),(.031,-.055),(.031,.055),(0,.058)],(0,0,0),c,n=10)
        m.merge(u,(r*cos(a),y,r*sin(a)*.86),rx=RS.uniform(-1.4,1.4),rz=RS.uniform(-1.4,1.4),ry=RS.uniform(0,6))
    return m
def slim():   # two slim bins: paper, and bottles and cans
    m=M()
    for s,C,k in((-1,(.14,.34,.58),0),(1,(.18,.44,.28),1)):
        x=s*.155;X(m,'plas',.285,.66,.335,(x,.33,0),C,r=.020);X(m,'plas',.297,.07,.345,(x,.690,0),tuple(v*.72 for v in C),r=.018)
        if k:zc(m,'black',.055,.012,(x,.60 if 0 else .52,.166),(.03,.03,.03),18);T(m,'plas',[(x+.060*cos(a),.52+.060*sin(a),.170) for a in np.linspace(0,2*pi,15)],.006,(.92,.92,.90),5)
        else:X(m,'black',.19,.026,.012,(x,.54,.166),(.03,.03,.03),r=.004);X(m,'plas',.21,.008,.012,(x,.564,.168),(.92,.92,.90),r=.002)
        X(m,'plas',.11,.10,.003,(x,.36,.168),(.92,.92,.90),r=.004);[X(m,'plas',.07-.02*i,.008,.002,(x,.385-.022*i,.170),C) for i in range(3)]
    return m
def hose():   # the standpipe: a red pipe through every floor, a valve, and a folded canvas hose
    m=M();x=-.22;tu(m,'enamel',.052,2.10,(x,0,-.06),RE,16);ob(m,.15,.02,.15,x,0,-.06,DK,'enamel',.003);[tu(m,'enamel',.068,.05,(x,v,-.06),RE,16) for v in(.60,1.36)];rod(m,'enamel',(x,1.385,-.06),(x+.20,1.385,-.06),.030,RE,12);X(m,'brass',.09,.10,.09,(x+.22,1.385,-.06),(.86,.66,.34),r=.016);wheel(m,x+.22,1.385,.055,.062,RE,'z');rod(m,'brass',(x+.22,1.34,-.06),(x+.22,1.26,-.05),.026,(.86,.66,.34),10)
    X(m,'enamel',.36,.030,.10,(.17,1.215,-.05),RE,r=.006);X(m,'enamel',.03,.05,.12,(.17,1.24,-.06),RE,r=.004)
    for i in range(9):y=.58 if i%2 else .62;X(m,'canvas' if 0 else 'linen',.014,1.18-y,.060,(.02+i*.036,(1.18+y)/2+.01,-.05),(.86,.80,.66),r=.004);X(m,'linen',.030,.020,.060,(.02+i*.036+.018,y if i%2 else 1.195,-.05),(.86,.80,.66),r=.006) if i<8 else None
    T(m,'linen',[(.31,1.16,-.05),(.33,.90,-.03),(.33,.60,-.02)],.020,(.86,.80,.66),8);L(m,'brass',[(0,-.20),(.012,-.20),(.018,-.10),(.028,-.02),(.030,.02),(0,.02)],(.33,.58,-.02),(.86,.66,.34),n=12);X(m,'enamel',.20,.12,.004,(.17,1.50 if 0 else 1.62,-.108),(.93,.92,.88),r=.002);X(m,'enamel',.10,.05,.003,(.17,1.62,-.105),RE,r=.001);return m
def letters(m,mat,x,y,z,h,C,t=.018,d=.006):   # EXIT, drawn with plain strokes
    w=h*.56;g=h*.26;X_=lambda cx,cy_,ww,hh,rz=0.:(lambda u:(X(u,mat,ww,hh,d,(0,0,0),C,r=.001),m.merge(u,(cx,cy_,z),rz=rz)))(M());x0=x-(3*w+.30*h+3*g)/2
    X_(x0+t/2,y,t,h);[X_(x0+w/2,y+v,w,t) for v in(h/2-t/2,0,-h/2+t/2)];x1=x0+w+g;L_=hypot(w-t,h);[X_(x1+w/2,y,t,L_,s*atan2(w-t,h)) for s in(-1,1)];x2=x1+w+g;X_(x2+.10*h,y,t,h);x3=x2+.30*h+g;X_(x3+w/2,y,t,h);X_(x3+w/2,y+h/2-t/2,w,t)
def exit_():   # a lit sign over the way to the stairs
    m=M();X(m,'enamel',.68,.31,.055,(0,0,.0275),(.16,.17,.18),r=.010);X(m,'enamel',.64,.27,.006,(0,0,.055),(.60,.06,.045),r=.004);letters(m,'glow',0,0,.061,.205,(.60,.58,.52),t=.032);return m   # letters 8 in high, as the city's code asks
def moving():   # moving boxes that were never unpacked
    m=M();RS=np.random.RandomState(5);C=(.62,.45,.29)
    def b_(x,y,z,w,h,d,ry,k):
        u=M();c=tuple(v*k for v in C);X(u,'matte',w,h,d,(0,h/2,0),c,r=.004);X(u,'plas',.055,.003,d+.003,(0,h+.0008,0),(.76,.64,.44),r=.001);[X(u,'plas',.055,.07,.003,(0,h-.035,s*(d/2+.0008)),(.76,.64,.44),r=.001) for s in(-1,1)];X(u,'matte',w*.34,h*.30,.002,(w*.16,h*.42,d/2+.001),(.93,.92,.88),r=.001);[X(u,'matte',w*.26-.02*i,.007,.002,(w*.16,h*.50-.028*i,d/2+.0025),DK) for i in range(3)];m.merge(u,(x,y,z),ry=ry)
    b_(0,0,0,.60,.46,.46,.0,1.);b_(.02,.46,-.01,.50,.36,.40,.12,.93);b_(-.03,.82,.0,.42,.30,.34,-.16,1.05);return m
_n='Modern';_h='boiler room basement cellar mechanical plant apartment building '
add12(_n,'Heating and cooling',[('ap_blr','Steam boiler for a whole building','heat radiators burner gas oil cast iron '+_h,boiler,['#ffffff','#d9c0b4','#c9d3c0','#e6e2d6']),('ap_cnd','Return tank with two pumps','steam condensate water boiler feed '+_h,feed),('ap_hot','Hot water tank for a whole building','lying cylinder storage lagged '+_h,hotw),('ap_pmp','Pair of house pumps','water roof tank lift motor '+_h,pumps),('ap_fir','Fire pump with its controller','red standpipe safety '+_h,firep),('ap_swb','Main switchboard','electric power panel breakers '+_h,board),('ap_wat','Water main with meter and valves','city water pipe blue '+_h,main_),('ap_oil','Heating oil tank','fuel '+_h,oil),('ap_elv','Elevator machine','motor worm gear grooved wheel ropes lift '+_h,lifter),('ap_ctl','Elevator controller','relays switches slate panel lift '+_h,relays)])
add12(_n,'Heating and cooling',[('ap_mtr','Twelve electric meters','electricity power dials homes '+_h,meters),('ap_gas','Ten gas meters','yellow pipes kitchen stove '+_h,gasm)],'w')
add12(_n,'Storage',[('ap_cag','Storage cage','wire mesh locker tenant storage unit padlock '+_h,cage),('ap_cag_o','','',lambda:cage(True)),('ap_box','Moving boxes that were never unpacked','cardboard stack attic storage ',moving)])
_t='trash garbage waste recycling '
add12(_n,'Organizers',[('ap_chu','Trash chute with a hopper door',_t+'shaft landing apartment building ',chute,['#f1ece0','#d9dfd2','#cfd8dc','#ffffff','#b9b2a4']),('ap_cmp','Trash compactor under a chute',_t+'ram bag '+_h,compact),('ap_crt','Rolling cart of trash bags',_t+'wheels bin '+_h,cart),('ap_bag','Full trash bag',_t+'black tied ',bag1),('ap_bal','Flattened boxes tied with string',_t+'cardboard bundle paper ',bale),('ap_btl','Bag of bottles and cans',_t+'glass clear deposit ',bottles),('ap_slm','Two slim recycling bins',_t+'paper bottles cans narrow ',slim)])
add12(_n,'Heating and cooling',[('ap_hos','Fire hose and standpipe','red pipe valve safety stairs landing ',hose)])
add12(_n,'Lamps',[('ap_exi','Exit sign','red lit stairs safety door way out ',exit_)],'w')
LAMP.update(ap_exi=(1,.18))
add12('Public library','Heating and cooling',[('lr_blr','Coal-fired steam boiler','heat radiators coal furnace cast iron fire door ash cellar '+_h,lambda:boiler(True),['#ffffff','#d9c0b4','#c9d3c0','#e6e2d6'])])
KIT2+=KIT12[K109:]
