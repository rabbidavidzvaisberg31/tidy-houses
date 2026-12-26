"""Made for the factory lofts (runs in kit2's namespace, after kit25): black steel, reclaimed planks, pipe and flanges, cast iron wheels, worn leather, enamel, concrete"""
IRO=(.075,.077,.08);RCL=(.64,.44,.28);BRZ=(.62,.44,.22);CNC=(1.0,.98,.94);LFT=['#7a4a2c','#2f2a27','#5b2f22','#4a4f45','#8a6f4d','#39424e'];EPT=['#2f3437','#4d5a55','#7a2f28','#c08a2e','#33475c','#c9c4b6','#6f7a6a'];RWD=['#ffffff','#c9a27a','#7a5a40','#4a3f38']
def plk(m,w,d,y,t=.04,n=4,C=RCL,x=0,z=0):   # a top of planks laid lengthwise, y is the upper face
    k=d/n;n>1 and BW(m,'oak',w-.016,t*.55,d-.016,(x,y-t*.68,z),tuple(np.array(C)*.45),r=.002,uvrot=True)   # a dark layer below closes the gaps, so nothing small falls through
    for i in range(n):f=(.92,1.06,.98,1.10,.90,1.02,.95)[(i*3+n)%7];BW(m,'oak',w-(.004,0,.007,.002)[i%4],t,k-.005,(x,y-t/2,z+(i-(n-1)/2)*k),tuple(np.array(C)*f),r=.004,uvrot=True)
def stl(m,a,b,w=.032,t=None,mat='black',C=IRO):   # a square steel bar between two points along one axis
    a,b=np.array(a,float),np.array(b,float);d=np.abs(b-a);t=t or w;i=int(np.argmax(d));s=[w,w,w];s[i]=d[i]+w;s[(i+1)%3 if i!=1 else 2]=t;BW(m,mat,*s,tuple((a+b)/2),C,r=.003)
def flg(m,x,y,z,r=.042,ax='y',s=1,C=IRO):   # a pipe flange with four screws
    o=M();cy(o,'black',r,.007,(0,0,0),C,n=24);cy(o,'black',r*.55,.022,(0,.006,0),C,n=18);[S(o,'steel',.0045,(r*.76*np.cos(a),.008,r*.76*np.sin(a)),(.5,.5,.52),n=6) for a in np.arange(4)*pi/2+pi/4];m.merge(o,(x,y,z),rx={'y':0 if s>0 else pi,'z':pi/2*s}[ax] if ax!='x' else 0,rz=-pi/2*s if ax=='x' else 0)
def elb(m,x,y,z,r=.017,C=IRO):S(m,'black',r*1.30,(x,y,z),C,n=12)
def ppe(m,p,r=.0135,C=IRO):   # straight runs of pipe with a fitting at every bend
    for a,b in zip(p[:-1],p[1:]):T(m,'black',[a,tuple((np.array(a)+b)/2),b],r,10,C)
    [elb(m,*q,r,C) for q in p[1:-1]]
def whl(m,x,y,z,R,n=8,t=.030,C=IRO,ax='x'):   # a cast wheel with spokes
    o=M();[ring(o,'black',R-.010,.0105,(0,q,0),C,n=44) for q in(-t/3,0,t/3)];cy(o,'black',R*.20,t*1.5,(0,-t*.75,0),C,n=22);cy(o,'steel',R*.08,t*1.7,(0,-t*.85,0),(.45,.45,.47),n=12)
    for i in range(n):a=i*2*pi/n;beam(o,'black',(R*.15*np.cos(a),0,R*.15*np.sin(a)),((R-.012)*np.cos(a),0,(R-.012)*np.sin(a)),.020,.012,C)
    m.merge(o,(x,y,z),rz=pi/2 if ax=='x' else 0,rx=pi/2 if ax=='z' else 0)
def cst(m,x,z,r=.045,y=0,C=IRO):   # a swivel caster
    cy(m,'black',r*.55,.010,(x,y+2*r+.022,z),C,n=16);[BW(m,'black',.004,r*1.5,r*.8,(x+s*r*.42,y+r*1.45,z),C,r=.001) for s in(-1,1)];o=M();cy(o,'rubber',r,r*.62,(0,-r*.31,0),(.5,.5,.5),n=26);cy(o,'steel',r*.35,r*.70,(0,-r*.35,0),(.6,.6,.62),n=14);m.merge(o,(x,y+r,z),rz=pi/2)
def gea(m,mat,R,t,n,C,hub=.22,sp=5,y=0):   # a toothed wheel lying flat
    a=np.linspace(0,2*pi,n*4+1)[:-1];r=np.array([R,R,R*.90,R*.90]*n);P=np.stack([r*np.cos(a),-r*np.sin(a)],1);k=len(P);i=R*.76;Q=np.stack([i*np.cos(a),-i*np.sin(a)],1);V=[];F=[]
    for Y in(y,y+t):V+=[(p[0],Y,p[1]) for p in P]+[(p[0],Y,p[1]) for p in Q]
    for j in range(k):
        q=(j+1)%k;b,b2,c,c2=j,q,j+k,q+k;e=2*k;F+=[(b+e,b2+e,c2+e),(b+e,c2+e,c+e),(b,c2,b2),(b,c,c2),(b,b2,b2+e),(b,b2+e,b+e),(c,c2+e,c2),(c,c+e,c2+e)]
    V=np.array(V,float);F=np.array(F);v=V[F];nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;W=v.reshape(-1,3);N=np.repeat(nn,3,0);m.add(mat,W,np.arange(len(W)).reshape(-1,3),W[:,[0,2]]*1.0+W[:,[1]]*.7,C,N)
    cy(m,mat,R*hub,t*1.25,(0,y-t*.125,0),C,n=28);[beam(m,mat,(R*hub*.8*np.cos(b),y+t/2,R*hub*.8*np.sin(b)),(R*.80*np.cos(b),y+t/2,R*.80*np.sin(b)),R*.15,t*.7,C) for b in np.arange(sp)*2*pi/sp]
# ---------- seats
def lfsof(w=2.20,n=3):   # deep leather cushions in a frame of square steel, plank arms
    m=M();D=.92
    for s in(-1,1):
        x=s*(w/2-.02);[stl(m,(x,0,z),(x,.585,z),.034) for z in(-D/2+.03,D/2-.03)];stl(m,(x,.585,-D/2+.03),(x,.585,D/2-.03),.034);stl(m,(x,.20,-D/2+.03),(x,.20,D/2-.03),.030);BW(m,'oak',.105,.030,D-.02,(x-s*.012,.618,0),RCL,r=.006);[S(m,'black',.007,(x-s*.012,.633,z),IRO,sy=.5,n=8) for z in(-D/2+.07,D/2-.07)]
    for z in(-D/2+.03,D/2-.03):stl(m,(-w/2+.02,.20,z),(w/2-.02,.20,z),.030)
    stl(m,(-w/2+.02,.70,-D/2+.03),(w/2-.02,.70,-D/2+.03),.030);[stl(m,(x,.20,-D/2+.03),(x,.70,-D/2+.03),.026) for x in np.linspace(-w/2+.02,w/2-.02,n+1)[1:-1]];[stl(m,(s*(w/2-.02),.585,-D/2+.03),(s*(w/2-.02),.70,-D/2+.03),.034) for s in(-1,1)];BW(m,'black',w-.08,.016,D-.08,(0,.222,0),IRO,r=.003);k=(w-.10)/n
    for i in range(n):
        x=(i-(n-1)/2)*k;cush(m,k-.012,.20,D-.20,(x,.335,.060),'leather',puff=.028);o=M();cush(o,k-.012,.46,.19,(0,0,0),'leather',puff=.034);m.merge(o,(x,.630,-D/2+.185),rx=-.15)
    return m
def lfdin():   # steel frame, a plank seat and one plank to lean on
    m=M();h=.455
    for s in(-1,1):
        x=s*.195;beam(m,'black',(x,0,.205),(x,h-.02,.185),.024,.024,IRO);beam(m,'black',(x,0,-.225),(x,h-.02,-.185),.024,.024,IRO);beam(m,'black',(x,h-.02,-.185),(x,.865,-.265),.024,.024,IRO);stl(m,(x,h-.025,-.18),(x,h-.025,.18),.024);stl(m,(x,.17,-.195),(x,.17,.185),.016)
    for z in(-.185,.185):stl(m,(-.195,h-.025,z),(.195,h-.025,z),.024)
    stl(m,(-.195,.17,-.01),(.195,.17,-.01),.016);plk(m,.43,.41,h+.014,.026,3);o=M();BW(o,'oak',.415,.155,.020,(0,0,0),RCL,r=.007,uvrot=True);m.merge(o,(0,.775,-.232),rx=-.20);[S(m,'black',.007,(s*.195,y,-.232-(y-.775)*.205+.014),IRO,n=8) for s in(-1,1) for y in(.735,.815)]
    return m
def lfstl(h=.70):   # bar stool of angle iron with a round plank seat and a foot ring
    m=M();cy(m,'oak',.172,.036,(0,h-.036,0),RCL,n=40);cy(m,'black',.115,.010,(0,h-.047,0),IRO,n=30)
    for i in range(4):a=i*pi/2+pi/4;c,s=np.cos(a),np.sin(a);beam(m,'black',(.105*c,h-.045,.105*s),(.225*c,0,.225*s),.026,.014,IRO);S(m,'black',.006,(.120*c,h-.080,.120*s),IRO,n=8);cy(m,'rubber',.017,.010,(.225*c,0,.225*s),(.4,.4,.4),n=12)
    ring(m,'black',.186,.0085,(0,.225,0),IRO);ring(m,'black',.142,.006,(0,h*.68,0),IRO);return m
def lfbnc(w=1.5):
    m=M();plk(m,w,.34,.455,.045,2)
    for s in(-1,1):x=s*(w/2-.20);[beam(m,'black',(x,.41,z*.09),(x,0,z*.165),.045,.014,IRO) for z in(-1,1)];stl(m,(x,.404,-.14),(x,.404,.14),.045,.010);stl(m,(x,.13,-.13),(x,.13,.13),.014)
    stl(m,(-w/2+.20,.13,0),(w/2-.20,.13,0),.018);return m
# ---------- tables
def lfcof(w=1.25,d=.70):   # the old factory cart
    m=M();plk(m,w,d,.42,.050,5);[stl(m,(-w/2+.02,.352,z),(w/2-.02,.352,z),.036,.036) for z in(-d/2+.10,d/2-.10)];[stl(m,(x,.352,-d/2+.10),(x,.352,d/2-.10),.034) for x in(-w/2+.10,0,w/2-.10)]
    [whl(m,.0,.165,s*(d/2-.075),.165,8,.032,ax='z') for s in(-1,1)];stl(m,(0,.165,-d/2+.08),(0,.165,d/2-.08),.022);[stl(m,(0,.165,s*(d/2-.13)),(0,.34,s*(d/2-.13)),.030,.012) for s in(-1,1)]
    for s in(-1,1):whl(m,s*(w/2-.13),.085,0,.085,6,.030,ax='z');[stl(m,(s*(w/2-.13),.085,q*.028),(s*(w/2-.13),.34,q*.028),.030,.008) for q in(-1,1)]
    for x in(-w/2+.06,w/2-.06):[S(m,'black',.010,(x,.42,z),IRO,sy=.45,n=10) for z in(-d/2+.07,0,d/2-.07)]
    [BW(m,'black',.035,.052,d+.008,(s*(w/2-.016),.396,0),IRO,r=.003) for s in(-1,1)];return m
def lftab(w=2.30,d=.98):   # long table on two cast iron machine legs
    m=M();h=.755;plk(m,w,d,h,.052,6);[BW(m,'oak',.085,.056,d+.002,(s*(w/2-.043),h-.028,0),tuple(np.array(RCL)*.9),r=.005) for s in(-1,1)]
    for s in(-1,1):
        x=s*(w/2-.42)
        for q in(-1,1):T(m,'black',[(x,h-.075,q*.34),(x,.55,q*.27),(x,.32,q*.115),(x,.17,q*.17),(x,.025,q*.375)],.022,11,IRO,k=6);cy(m,'black',.045,.022,(x,0,q*.380),IRO,n=20)
        stl(m,(x,h-.072,-.40),(x,h-.072,.40),.060,.030);o=M();ring(o,'black',.082,.013,(0,0,0),IRO,n=30);m.merge(o,(x,.335,0),rz=pi/2);stl(m,(x,.335,-.11),(x,.335,.11),.022);stl(m,(x,.30,0),(x,.40,0),.022)
    T(m,'black',[(-w/2+.42,.335,0),(0,.335,0),(w/2-.42,.335,0)],.013,10,IRO);cy(m,'black',.022,.09,(-.045,.335,0),IRO,n=8,rz=-pi/2);return m
def lftb4(R=.56):   # round table on a pipe post over a gear
    m=M();h=.755;a=np.arange(56)*2*pi/56;gon(m,'oak',np.stack([R*np.cos(a),-R*np.sin(a)],1),h-.042,h,RCL);ring(m,'black',R+.002,.0075,(0,h-.021,0),IRO,n=64);cy(m,'black',.21,.012,(0,h-.056,0),IRO,n=36);cy(m,'black',.045,h-.10,(0,.05,0),IRO,n=26);cy(m,'black',.075,.05,(0,h-.105,0),IRO,n=26);cy(m,'black',.080,.07,(0,.05,0),IRO,n=26);gea(m,'black',.33,.050,26,IRO,.26,6,.004);[cy(m,'black',.03,.004,(.29*np.cos(b),0,.29*np.sin(b)),IRO,n=12) for b in np.arange(3)*2.0944];return m
def lfsid():   # side table that turns up and down on a screw, with a hand wheel
    m=M();h=.56;R=.225;a=np.arange(44)*2*pi/44;gon(m,'oak',np.stack([R*np.cos(a),-R*np.sin(a)],1),h-.030,h,RCL);cy(m,'black',.10,.008,(0,h-.038,0),IRO,n=30);cy(m,'steel',.015,h-.16,(0,.12,0),(.42,.42,.44),n=18);[ring(m,'steel',.0155,.0022,(0,y,0),(.55,.55,.57),n=18,q=5) for y in np.arange(.34,h-.05,.011)]
    o=M();ring(o,'black',.088,.0095,(0,0,0),IRO,n=36);cy(o,'black',.028,.034,(0,-.017,0),IRO,n=20);[beam(o,'black',(0,0,0),(.084*np.cos(b),0,.084*np.sin(b)),.013,.010,IRO) for b in np.arange(4)*pi/2];m.merge(o,(0,.325,0));L(m,'black',[(0,.10),(.05,.10),(.045,.16),(.032,.28),(.036,.31),(0,.31)],C=IRO,n=26,sm=2)
    for i in range(3):b=i*2.0944+pi/2;c,s=np.cos(b),np.sin(b);T(m,'black',[(.03*c,.17,.03*s),(.12*c,.12,.12*s),(.20*c,.02,.20*s)],.014,9,IRO,k=5);S(m,'black',.021,(.205*c,.013,.205*s),IRO,sy=.6,n=12)
    return m
def lfdsk(w=1.50,d=.68):   # plank desk on pipe legs, steel drawers on one side
    m=M();h=.755;plk(m,w,d,h,.042,4);x0=-w/2+.10
    for z in(-d/2+.10,d/2-.10):T(m,'black',[(x0,.02,z),(x0,.4,z),(x0,h-.05,z)],.0165,12,IRO);flg(m,x0,h-.042,z,.045,s=-1);flg(m,x0,0,z,.045)
    ppe(m,[(x0,.22,-d/2+.10),(x0,.22,d/2-.10)],.0145);[elb(m,x0,.22,z,.018) for z in(-d/2+.10,d/2-.10)];X=w/2-.25;ppe(m,[(x0,.22,-d/2+.10),(X-.2,.22,-d/2+.10)],.0145)
    BW(m,'enamel',.42,h-.115,d-.07,(X,(h-.115)/2+.070,0),r=.004);BW(m,'black',.38,.07,d-.12,(X,.035,0),IRO)
    for i,(y,k) in enumerate(((.635,.13),(.495,.13),(.255,.33))):BW(m,'enamel',.398,k-.010,.018,(X,y,d/2-.030),r=.004);BW(m,'steel',.12,.012,.022,(X,y+k*.22,d/2-.013),(.62,.62,.64),r=.004);BW(m,'brass',.062,.026,.004,(X,y+k*.22-.036 if k<.2 else y+.02,d/2-.0195),BRZ,r=.002)
    return m
def lfcon(w=1.30,d=.34,h=.84):   # console of pipe with two planks
    m=M();plk(m,w,d,h,.040,2);plk(m,w-.06,d-.05,.24,.034,2)
    for x in(-w/2+.09,w/2-.09):
        for z in(-d/2+.07,d/2-.07):T(m,'black',[(x,.02,z),(x,h/2,z),(x,h-.045,z)],.0150,12,IRO);flg(m,x,0,z);flg(m,x,h-.040,z,s=-1);elb(m,x,.200,z,.016)
        ppe(m,[(x,.200,-d/2+.07),(x,.200,d/2-.07)],.0135)
    return m
def lfspo():   # the drum a cable came on, stood up as a table
    m=M();a=np.arange(52)*2*pi/52;f=lambda R:np.stack([R*np.cos(a),-R*np.sin(a)],1);[gon(m,'oak',f(.44),y,y+.040,RCL) for y in(0,.42)]
    for i in range(20):b=i*2*pi/20;BW(m,'oak',.074,.385,.018,(.215*np.sin(b),.23,.215*np.cos(b)),tuple(np.array(RCL)*(.9+.05*(i%4))),ry=b,r=.003)
    cy(m,'black',.055,.004,(0,.4595,0),IRO,n=26);[S(m,'black',.011,(.19*np.cos(b),.460,.19*np.sin(b)),IRO,sy=.45,n=10) for b in np.arange(4)*pi/2+.3];ring(m,'black',.441,.004,(0,.44,0),IRO,n=52);ring(m,'black',.441,.004,(0,.020,0),IRO,n=52);return m
# ---------- storage
def lfshl(w=1.20,d=.33,h=2.10):   # planks on a frame of pipe
    m=M();ys=(.10,.56,1.02,1.48,1.94);[plk(m,w,d,y+.034,.034,2) for y in ys]
    for x in(-w/2+.10,w/2-.10):
        for z in(-d/2+.06,d/2-.06):
            T(m,'black',[(x,.02,z),(x,h/2,z),(x,h,z)],.0140,12,IRO);flg(m,x,0,z,.038);S(m,'black',.021,(x,h,z),IRO,n=14)
            for y in ys:cy(m,'black',.021,.028,(x,y-.029,z),IRO,n=16)
        for y in ys:ppe(m,[(x,y-.014,-d/2+.06),(x,y-.014,d/2-.06)],.0115)
    return m
def lfwsh(w=.95,d=.24):   # two planks on pipe brackets
    m=M()
    for y in(-.02,-.36):plk(m,w,d,y,.032,1,z=d/2+.012);
    for x in(-w/2+.13,w/2-.13):
        for y in(-.052-.014,-.392-.014):flg(m,x,y,0,.036,'z');T(m,'black',[(x,y,.01),(x,y,.12),(x,y,d-.03)],.0125,10,IRO);S(m,'black',.018,(x,y,d-.03),IRO,n=12)
        T(m,'black',[(x,-.066,d-.03),(x,-.22,d-.03),(x,-.406,d-.03)],.0110,10,IRO)
    return m
def lfprt(nx=6,ny=9):   # cabinet of little drawers for screws and spare parts
    m=M();cw,ch=.148,.118;w=nx*cw+.05;H=ny*ch+.05;D=.36;y0=.16;BW(m,'enamel',w,H,D-.012,(0,y0+H/2,-.006),r=.004);BW(m,'oak',w+.03,.034,D+.03,(0,y0+H+.017,0),RCL,r=.006,uvrot=True);[stl(m,(x*(w/2-.03),0,z*(D/2-.04)),(x*(w/2-.03),y0,z*(D/2-.04)),.034) for x in(-1,1) for z in(-1,1)]
    for i in range(nx):
        for j in range(ny):x=(i-(nx-1)/2)*cw;y=y0+.025+ch*(j+.5);BW(m,'enamel',cw-.011,ch-.011,.012,(x,y,D/2-.006),((1,1,1),(.92,.92,.92),(1.07,1.07,1.07))[(i*5+j*7)%3],r=.003);BW(m,'steel',.062,.030,.004,(x,y+.018,D/2+.0015),(.55,.55,.57),r=.0015);quad(m,'paper',.052,.021,(x,y+.018,D/2+.0040),(1.0,.96,.84));BW(m,'steel',.050,.010,.016,(x,y-.020,D/2+.007),(.6,.6,.62),r=.003)
    return m
def lfrck(w=1.25,h=1.72):   # garment rack on casters
    m=M();d=.44;plk(m,w,d,.175,.034,3)
    for s in(-1,1):x=s*(w/2-.08);T(m,'black',[(x,.17,0),(x,h/2,0),(x,h,0)],.0165,12,IRO);flg(m,x,.175,0,.050);elb(m,x,h,0,.020);[cst(m,x,z,.052) for z in(-d/2+.07,d/2-.07)]
    T(m,'black',[(-w/2+.08,h,0),(0,h,0),(w/2-.08,h,0)],.0165,12,IRO);return m
def lfdrs(w=1.40,nx=2):   # steel dresser with a plank top
    m=M();d,h=.50,.86;BW(m,'enamel',w-.03,h-.18,d-.03,(0,h/2+.045,-.010),r=.004);plk(m,w,d,h,.036,3);[stl(m,(x*(w/2-.035),0,z*(d/2-.05)),(x*(w/2-.035),.14,z*(d/2-.05)),.036) for x in(-1,1) for z in(-1,1)];H=(h-.196)/3;W=(w-.05)/nx
    for i in range(nx):
        for j in range(3):x=(i-(nx-1)/2)*W;y=.142+H*(j+.5);BW(m,'enamel',W-.014,H-.012,.018,(x,y,d/2-.022),r=.004);[BW(m,'black',.012,.016,.020,(x+s*.055,y+.03,d/2-.006),IRO,r=.002) for s in(-1,1)];BW(m,'black',.145,.012,.010,(x,y+.03,d/2+.004),IRO,r=.003);[S(m,'steel',.0045,(x+a*(W/2-.022),y+b*(H/2-.020),d/2-.012),(.6,.6,.62),n=6) for a in(-1,1) for b in(-1,1)]
    return m
def lfnig():
    m=M();w,d,h=.46,.40,.58;[stl(m,(x*(w/2-.02),0,z*(d/2-.02)),(x*(w/2-.02),h-.03,z*(d/2-.02)),.028) for x in(-1,1) for z in(-1,1)];plk(m,w+.01,d+.01,h,.032,2);plk(m,w-.05,d-.04,.17,.024,2);BW(m,'enamel',w-.055,.155,d-.05,(0,h-.115,0),r=.004);BW(m,'enamel',w-.065,.140,.016,(0,h-.115,d/2-.020),r=.004);BW(m,'black',.12,.011,.018,(0,h-.105,d/2-.004),IRO,r=.003);[stl(m,(-w/2+.02,.135,z*(d/2-.02)),(w/2-.02,.135,z*(d/2-.02)),.020) for z in(-1,1)];[stl(m,(x*(w/2-.02),.135,-d/2+.02),(x*(w/2-.02),.135,d/2-.02),.020) for x in(-1,1)];return m
def lfmed(w=1.90,h=.62,d=.44,ys=(),leg=.12):   # low cabinet, plank doors sliding on a flat rail
    m=M();b=h-leg-.036;BW(m,'enamel',w-.02,b,d-.05,(0,leg+b/2,-.025),r=.004);plk(m,w,d,h,.036,3 if d>.4 else 2);[stl(m,(x*(w/2-.03),0,z*(d/2-.05)),(x*(w/2-.03),leg,z*(d/2-.05)),.036) for x in(-1,1) for z in(-1,1)];stl(m,(-w/2+.05,h-.075,d/2-.018),(w/2-.05,h-.075,d/2-.018),.030,.008);dw=w*.285;dh=b-.075
    BW(m,'black',w*.36,b-.05,.004,(0,leg+b/2-.01,d/2-.049),(.05,.05,.052));BW(m,'enamel',w*.36,.016,d-.09,(0,leg+b*.46,-.008),(.9,.9,.9))
    for s in(-1,1):
        x=s*(w/2-.06-dw/2);n=4
        for i in range(n):BW(m,'oak',dw/n-.004,dh,.020,(x+(i-(n-1)/2)*dw/n,leg+.02+dh/2,d/2-.030),tuple(np.array(RCL)*(.94,1.06,.98,1.03)[i]),r=.003)
        [BW(m,'black',dw,.030,.005,(x,leg+.02+dh*q,d/2-.0175),IRO,r=.001) for q in(.12,.88)]
        for q in(-1,1):o=M();cy(o,'black',.030,.012,(0,0,0),IRO,n=24);cy(o,'steel',.010,.016,(0,0,0),(.6,.6,.62),n=10);m.merge(o,(x+q*dw*.33,h-.062,d/2-.012),rx=pi/2);BW(m,'black',.022,.085,.005,(x+q*dw*.33,h-.105,d/2-.0120),IRO,r=.001)
        BW(m,'black',.016,.15,.016,(x-s*(dw/2-.04),leg+.02+dh*.5,d/2-.010),IRO,r=.004)
    return m
def lfwar():   # wardrobe with plank doors on a rail
    m=M();w,d,h=1.40,.62,2.05;BW(m,'enamel',w,h-.10,d-.06,(0,h/2+.05,-.03),r=.004);BW(m,'enamel',w+.02,.030,d-.02,(0,h-.015,0),r=.004);[stl(m,(x*(w/2-.03),0,z*(d/2-.07)),(x*(w/2-.03),.10,z*(d/2-.07)),.040) for x in(-1,1) for z in(-1,1)];stl(m,(-w/2,h-.085,d/2-.018),(w/2,h-.085,d/2-.018),.038,.008);dw=w/2-.015;dh=h-.27
    for s in(-1,1):
        x=s*(w/4);n=5
        for i in range(n):BW(m,'oak',dw/n-.004,dh,.022,(x+(i-(n-1)/2)*dw/n,.13+dh/2,d/2-.034),tuple(np.array(RCL)*(.94,1.06,.98,1.03,.91)[i]),r=.003)
        [BW(m,'black',dw,.040,.005,(x,.13+dh*q,d/2-.0205),IRO,r=.001) for q in(.08,.50,.92)]
        for q in(-1,1):o=M();cy(o,'black',.044,.014,(0,0,0),IRO,n=26);cy(o,'steel',.013,.019,(0,0,0),(.6,.6,.62),n=10);m.merge(o,(x+q*dw*.32,h-.066,d/2-.013),rx=pi/2);BW(m,'black',.028,.18,.005,(x+q*dw*.32,h-.155,d/2-.0125),IRO,r=.001)
        ppe(m,[(x-s*(dw/2-.055),.92,d/2-.020),(x-s*(dw/2-.055),.92,d/2+.022),(x-s*(dw/2-.055),1.16,d/2+.022),(x-s*(dw/2-.055),1.16,d/2-.020)],.0085)
    return m
def lfhok(n=5,w=1.05):   # hooks of pipe fittings on a plank
    m=M();BW(m,'oak',w,.135,.026,(0,0,.013),RCL,r=.005,uvrot=True)
    for i in range(n):x=(i-(n-1)/2)*w/n;flg(m,x,.012,.026,.030,'z');T(m,'black',[(x,.012,.03),(x,.012,.075)],.0105,10,IRO);elb(m,x,.012,.078,.0125);T(m,'black',[(x,.012,.078),(x,.050,.078)],.0105,10,IRO);S(m,'black',.0155,(x,.054,.078),IRO,n=12)
    return m
# ---------- beds
def lfbed(w=1.62,l=2.10):   # pipe bed with a plank headboard
    m=M();z0=-l/2+.03;z1=l/2-.03
    for s in(-1,1):x=s*(w/2);[(T(m,'black',[(x,.02,z),(x,H/2,z),(x,H,z)],.021,13,IRO),cy(m,'black',.040,.012,(x,0,z),IRO,n=22),S(m,'black',.029,(x,H,z),IRO,n=16)) for z,H in((z0,1.16),(z1,.42))];T(m,'black',[(x,.27,z0),(x,.27,0),(x,.27,z1)],.020,12,IRO);[elb(m,x,.27,z,.024) for z in(z0,z1)]
    T(m,'black',[(-w/2,1.16,z0),(0,1.16,z0),(w/2,1.16,z0)],.021,13,IRO);T(m,'black',[(-w/2,.27,z1),(0,.27,z1),(w/2,.27,z1)],.020,12,IRO);T(m,'black',[(-w/2,.42,z1),(0,.42,z1),(w/2,.42,z1)],.016,12,IRO)
    for j in range(5):BW(m,'oak',w-.05,.142,.024,(0,.40+j*.147,z0),tuple(np.array(RCL)*(.94,1.05,.98,1.08,.92)[j]),r=.005,uvrot=True)
    BW(m,'black',w-.04,.020,l-.08,(0,.262,0),IRO,r=.002);BW(m,'white',w-.06,.20,l-.10,(0,.372,.012),r=.05,rs=4);cush(m,w+.02,.085,l*.70,(0,.476,l*.135),'cotton',puff=.012);cush(m,w-.02,.05,.24,(0,.520,-l*.19),'linen',puff=.010);[cush(m,.66,.15,.42,(s*.37,.545,-l/2+.32),'white',puff=.045) for i,s in enumerate((-1,1))];return m
# ---------- lights
def lfpul(drop=.95):   # an enamel shade hung over a pulley
    m=M();flg(m,0,-.002,0,.055,s=-1);T(m,'black',[(0,-.02,0),(0,-.10,0),(0,-.17,0)],.010,9,IRO);[BW(m,'black',.060,.115,.005,(0,-.205,s*.020),IRO,r=.002) for s in(-1,1)];o=M();cy(o,'oak',.060,.026,(0,-.013,0),RCL,n=32);cy(o,'steel',.012,.050,(0,-.025,0),(.6,.6,.62),n=12);m.merge(o,(0,-.225,0),rx=pi/2);T(m,'black',[(.060,-.225,0),(.055,-.45,0),(0,-.62,0),(0,-drop+.17,0)],.0038,7,(.14,.13,.12),k=6);T(m,'black',[(-.060,-.225,0),(-.061,-.36,0),(-.060,-.50,0)],.0038,7,(.14,.13,.12));cy(m,'black',.017,.06,(-.060,-.55,0),IRO,n=16)
    y=-drop;Ld(m,'black',[(0,y+.19),(.022,y+.185),(.030,y+.14),(.034,y+.10),(0,y+.10)],C=IRO,n=24);Ld(m,'enamel',[(.032,y+.125),(.060,y+.115),(.130,y+.070),(.185,y+.012),(.192,y),(.188,y-.001),(.180,y+.010),(.125,y+.062),(.058,y+.106),(.0,y+.108)],n=48);S(m,'glow',.036,(0,y+.055,0),(.92,.90,.85),n=18);return m
def lflin(w=1.35,n=5,drop=.80):   # a run of pipe with bare bulbs
    m=M()
    for s in(-1,1):x=s*(w/2-.16);flg(m,x,-.002,0,.048,s=-1);T(m,'black',[(x,-.02,0),(x,-drop/2,0),(x,-drop,0)],.0105,10,IRO);elb(m,x,-drop,0,.0165)
    T(m,'black',[(-w/2,-drop,0),(0,-drop,0),(w/2,-drop,0)],.0135,12,IRO);[S(m,'black',.021,(s*w/2,-drop,0),IRO,n=12) for s in(-1,1)]
    for i in range(n):x=(i-(n-1)/2)*(w-.16)/(n-1);elb(m,x,-drop,0,.0165);cy(m,'black',.017,.055,(x,-drop-.068,0),IRO,n=18);cy(m,'brass',.0145,.018,(x,-drop-.084,0),BRZ,n=16);Ld(m,'glow',[(.012,-drop-.080),(.020,-drop-.095),(.032,-drop-.130),(.033,-drop-.148),(.022,-drop-.170),(0,-drop-.178)],(x,0,0),(.95,.86,.68),n=20,sm=3)
    return m
def lfbig(drop=1.05,R=.23):   # ribbed glass bell from the machine hall
    m=M();flg(m,0,-.002,0,.055,s=-1);T(m,'black',[(0,-.02,0),(0,-drop/2,0),(0,-drop+.34,0)],.0105,10,IRO);y=-drop;Ld(m,'black',[(0,y+.36),(.030,y+.355),(.060,y+.33),(.066,y+.26),(.086,y+.235),(.088,y+.222),(0,y+.222)],C=IRO,n=34,sm=2);Ld(m,'glow',[(.080,y+.232),(.100,y+.215),(.150,y+.160),(.200,y+.080),(R,y+.006),(R-.004,y),(R-.012,y+.006),(.190,y+.078),(.140,y+.152),(.0,y+.205)],C=(.86,.88,.88),n=56,sm=2)
    for k in range(6):t=k/6;r=.112+(R-.112)*t;ring(m,'glow',r+.002,.0032,(0,y+.200-.194*t**.92-.004,0),(.78,.82,.82),n=52,q=6)
    ring(m,'steel',R,.0045,(0,y+.004,0),(.55,.55,.57),n=56);[cy(m,'steel',.0045,.030,(.075*np.cos(a),y+.225,.075*np.sin(a)),(.6,.6,.62),n=8) for a in np.arange(3)*2.0944];return m
def cage(m,R,y0,y1,C=IRO,n=6):   # wire guard, open end down
    for i in range(n):a=i*2*pi/n;c,s=np.cos(a),np.sin(a);T(m,'black',[(R*c,y0,R*s),(R*1.03*c,(y0+y1)/2,R*1.03*s),(R*.72*c,y1+(y0-y1)*.12,R*.72*s),(0,y1,0)],.0032,7,C,k=6)
    [ring(m,'black',R*q,.0034,(0,y0+(y1-y0)*t,0),C,n=36,q=6) for q,t in((1.0,.06),(1.03,.50),(.80,.84))]
def lfcei():   # bulkhead lamp in a cage, close to the ceiling
    m=M();Ld(m,'black',[(0,0),(.105,0),(.108,-.012),(.098,-.030),(.082,-.034),(0,-.034)],C=IRO,n=40);Ld(m,'glow',[(.074,-.032),(.076,-.070),(.066,-.120),(.040,-.146),(0,-.154)],C=(.92,.90,.84),n=36,sm=3);cage(m,.088,-.030,-.172);[S(m,'steel',.005,(.094*np.cos(a),-.034,.094*np.sin(a)),(.6,.6,.62),n=7) for a in np.arange(4)*pi/2+pi/4];return m
def lfscn():   # goose-neck lamp, as over a shop door
    m=M();flg(m,0,0,0,.050,'z');T(m,'black',[(0,0,.01),(0,.05,.09),(0,.15,.20),(0,.14,.31),(0,.055,.345)],.0110,11,IRO,k=9);o=M();Ld(o,'black',[(0,.05),(.022,.045),(.030,.0),(0,0)],C=IRO,n=22);Ld(o,'enamel',[(.026,.010),(.045,.002),(.080,-.030),(.135,-.085),(.150,-.100),(.147,-.103),(.130,-.088),(.074,-.038),(.040,-.008),(0,-.004)],n=44);S(o,'glow',.030,(0,-.052,0),(.92,.90,.85),n=16);m.merge(o,(0,.015,.350),rx=.12);return m
def lfflo():   # a jointed standing lamp like a small crane
    m=M();cy(m,'black',.150,.022,(0,0,0),IRO,n=40);cy(m,'black',.055,.045,(0,.022,0),IRO,n=26);T(m,'black',[(0,.05,0),(0,.70,0),(0,1.36,0)],.0145,12,IRO);cy(m,'oak',.021,.16,(0,.92,0),RCL,n=20);[elb(m,0,y,0,.020) for y in(1.36,)];a,b=np.array([-.20,1.22,0]),np.array([.50,1.72,0]);T(m,'black',[tuple(a),tuple((a+b)/2),tuple(b)],.0110,11,IRO);o=M();cy(o,'black',.045,.07,(0,-.035,0),IRO,n=26);m.merge(o,tuple(a),rz=-.95);c=M();cy(c,'black',.026,.034,(0,-.017,0),IRO,n=20);cy(c,'steel',.011,.046,(0,-.023,0),(.6,.6,.62),n=10);m.merge(c,(0,1.363,0),rx=pi/2);elb(m,*b,.016)
    o=M();Ld(o,'black',[(0,.045),(.020,.04),(.030,.0),(0,0)],C=IRO,n=22);Ld(o,'enamel',[(.028,.008),(.050,-.004),(.100,-.060),(.132,-.120),(.130,-.123),(.095,-.066),(.046,-.012),(0,-.006)],n=44);S(o,'glow',.034,(0,-.062,0),(.92,.90,.85),n=16);m.merge(o,(.505,1.685,0),rz=.18);return m
def lftlp():   # desk lamp made of pipe, the tap turns it on
    m=M();cy(m,'oak',.090,.030,(0,0,0),RCL,n=40);flg(m,0,.030,0,.042);ppe(m,[(0,.04,0),(0,.20,0),(0,.34,0),(0,.34,.12)],.0125);elb(m,0,.20,0,.0165);T(m,'black',[(0,.20,0),(.045,.20,0)],.0095,9,IRO);o=M();ring(o,'enamel',.026,.0050,(0,0,0),n=26);cy(o,'brass',.008,.014,(0,-.007,0),BRZ,n=12);[beam(o,'enamel',(0,0,0),(.025*np.cos(a),0,.025*np.sin(a)),.005,.004) for a in np.arange(5)*2*pi/5];m.merge(o,(.055,.20,0),rz=pi/2)
    cy(m,'black',.018,.045,(0,.290,.12),IRO,n=18);Ld(m,'glow',[(.012,.294),(.022,.280),(.037,.245),(.038,.226),(.026,.203),(0,.194)],(0,0,.12),(.95,.86,.68),n=22,sm=3);return m
# ---------- kitchen and bath
def lfbas(w=.60,k='door'):   # steel cabinet, concrete top, planks for doors
    m=M();h=.90;D=.58;z=D/2-.02;BW(m,'black',w-.02,.10,D-.12,(0,.05,-.03),IRO)
    if k=='sink':BW(m,'enamel',w,h-.36,D-.05,(0,(h-.36)/2+.10,-.025),r=.003);[BW(m,'enamel',.02,.26,D-.05,(s*(w/2-.01),h-.16,-.025),r=.003) for s in(-1,1)];BW(m,'enamel',w,.26,.02,(0,h-.16,-D/2+.01),r=.003)
    else:BW(m,'enamel',w,h-.14,D-.05,(0,h/2+.03,-.025),r=.003);BW(m,'concr',w,.050,D+.02,(0,h-.025,0),CNC,r=.004)
    if k in('door','sink'):
        n=2 if w>.5 else 1;q=w/n;hh=h-.175
        for i in range(n):x=(i-(n-1)/2)*q;BW(m,'enamel',q-.008,hh,.020,(x,h/2+.020,z),r=.004);[BW(m,'enamel',q-.05,.006,.006,(x,h/2+.020+hh*(t-.5),z+.012),r=.002) for t in(.06,.94)];s=(1 if i==0 else -1) if n>1 else 1;BW(m,'black',.014,.20,.014,(x+s*(q/2-.05),h-.27,z+.030),IRO,r=.004);[BW(m,'black',.012,.012,.026,(x+s*(q/2-.05),h-.27+t*.08,z+.016),IRO,r=.002) for t in(-1,1)]
    else:
        H=h-.165
        for f,o in((.42,0),(.32,.42),(.26,.74)):y=.110+H*(o+f/2);BW(m,'enamel',w-.012,H*f-.008,.020,(0,y,z),r=.004);BW(m,'black',.20,.014,.014,(0,y+H*f*.24,z+.030),IRO,r=.004);[BW(m,'black',.012,.012,.026,(t*.08,y+H*f*.24,z+.016),IRO,r=.002) for t in(-1,1)]
    if k=='sink':   # a steel basin let into the top, a tall tap with a spring
        a=w-.20;b=.40;zc=.03;t=.050;Z=D+.02;[BW(m,'concr',(w-a)/2,t,Z,(s*(w+a)/4,h-t/2,0),CNC,r=.003) for s in(-1,1)];BW(m,'concr',a+.004,t,Z/2-b/2+zc,(0,h-t/2,-Z/2+(Z/2-b/2+zc)/2),CNC,r=.003);e=Z/2-b/2-zc;BW(m,'concr',a+.004,t,e,(0,h-t/2,Z/2-e/2),CNC,r=.003);g=(.72,.72,.74)
        BW(m,'steel',a,.010,b,(0,h-.235,zc),g,r=.002);[BW(m,'steel',.010,.215,b,(s*(a/2-.004),h-.130,zc),g,r=.002) for s in(-1,1)];[BW(m,'steel',a,.215,.010,(0,h-.130,zc+s*(b/2-.004)),g,r=.002) for s in(-1,1)];cy(m,'steel',.032,.004,(0,h-.230,zc),(.4,.4,.42),n=20)
        Y=h;zt=-D/2+.055;cy(m,'black',.026,.030,(0,Y,zt),IRO,n=22);T(m,'black',[(0,Y,zt),(0,Y+.17,zt),(0,Y+.33,zt)],.0130,12,IRO);T(m,'black',[(0,Y+.33,zt),(0,Y+.44,zt+.045),(0,Y+.42,zt+.150),(0,Y+.29,zt+.185),(0,Y+.21,zt+.185)],.0100,11,IRO,k=8);[ring(m,'steel',.0145,.0024,(0,Y+.33-j*.012,zt),(.6,.6,.62),n=16,q=5) for j in range(11)];cy(m,'black',.016,.055,(0,Y+.165,zt+.185),IRO,n=16);T(m,'black',[(0,Y+.075,zt),(.075,Y+.095,zt)],.0065,9,IRO)
    return m
def lfisl(w=1.60,d=.78):   # rolling island: butcher block on a steel frame
    m=M();h=.92;BW(m,'butcher',w,.065,d,(0,h-.0325,0),r=.006);[stl(m,(x*(w/2-.05),.125,z*(d/2-.06)),(x*(w/2-.05),h-.07,z*(d/2-.06)),.042) for x in(-1,1) for z in(-1,1)];[cst(m,x*(w/2-.05),z*(d/2-.06),.050) for x in(-1,1) for z in(-1,1)]
    for y in(h-.090,.20):[stl(m,(-w/2+.05,y,z*(d/2-.06)),(w/2-.05,y,z*(d/2-.06)),.034) for z in(-1,1)];[stl(m,(x*(w/2-.05),y,-d/2+.06),(x*(w/2-.05),y,d/2-.06),.034) for x in(-1,1)]
    plk(m,w-.07,d-.09,.250,.030,5);[(BW(m,'enamel',.46,.125,.018,(x,h-.150,d/2-.036),r=.004),BW(m,'enamel',.44,.115,d-.16,(x,h-.152,-.02),r=.003),BW(m,'black',.16,.013,.014,(x,h-.140,d/2-.012),IRO,r=.004)) for x in(-.50,0,.50)];T(m,'black',[(w/2+.045,h-.12,-d/2+.10),(w/2+.045,h-.12,0),(w/2+.045,h-.12,d/2-.10)],.0095,10,IRO);[T(m,'black',[(w/2-.02,h-.12,z),(w/2+.045,h-.12,z)],.0095,9,IRO) for z in(-d/2+.10,d/2-.10)];return m
def lfvan(w=.98):   # concrete basin on a stand of pipe, tap handles like valves
    m=M();D=.50;h=.86;t=.045;b=.17;[BW(m,'concr',t,b,D,(s*(w/2-t/2),h-b/2,0),CNC,r=.006) for s in(-1,1)];[BW(m,'concr',w-2*t+.004,b,q,(0,h-b/2,z),CNC,r=.006) for q,z in((t,D/2-t/2),(.115,-D/2+.0575))];BW(m,'concr',w-2*t+.004,.040,D-.05,(0,h-b+.020,0),CNC,r=.004);cy(m,'steel',.026,.004,(0,h-b+.040,.03),(.5,.5,.52),n=20)
    for x in(-w/2+.09,w/2-.09):
        for z in(-D/2+.08,D/2-.08):T(m,'black',[(x,.02,z),(x,.4,z),(x,h-b-.01,z)],.0160,12,IRO);flg(m,x,0,z);flg(m,x,h-b,z,s=-1);elb(m,x,.24,z,.018)
        ppe(m,[(x,.24,-D/2+.08),(x,.24,D/2-.08)],.0135)
    plk(m,w-.10,D-.10,.284,.028,3);T(m,'steel',[(0,h-b-.01,.03),(0,h-b-.16,.03),(0,h-b-.21,-.03),(0,h-b-.16,-.09),(0,h-b-.15,-D/2+.02)],.0165,11,(.62,.62,.64),k=6);z=-D/2+.050;cy(m,'brass',.022,.020,(0,h,z),BRZ,n=20);T(m,'brass',[(0,h,z),(0,h+.12,z),(0,h+.17,z+.045),(0,h+.155,z+.120),(0,h+.115,z+.135)],.0105,11,BRZ,k=7)
    for s in(-1,1):cy(m,'brass',.014,.050,(s*.12,h,z),BRZ,n=16);o=M();ring(o,'black',.030,.0055,(0,0,0),IRO,n=26);[beam(o,'black',(0,0,0),(.029*np.cos(a),0,.029*np.sin(a)),.006,.005,IRO) for a in np.arange(4)*pi/2];m.merge(o,(s*.12,h+.056,z))
    return m
# ---------- on the walls
def lfmir(R=.40):   # round mirror in a riveted steel hoop
    m=M();o=M();cy(o,'mirror',R-.018,.006,(0,.012,0),n=72);m.merge(o,(0,0,0),rx=pi/2);o=M();[ring(o,'black',R-.010,.011,(0,y,0),IRO,n=72) for y in(.012,.030)];m.merge(o,(0,0,0),rx=pi/2);[S(m,'steel',.0055,((R-.010)*np.cos(a),(R-.010)*np.sin(a),.042),(.5,.5,.52),n=7) for a in np.arange(20)*pi/10];return m
def lfclk(R=.42):   # clock with a gear for a face
    m=M();o=M();gea(o,'black',R,.022,36,IRO,.20,6,.012);m.merge(o,rx=pi/2);o=M();ring(o,'brass',R*.70,.0060,(0,.037,0),BRZ,n=56);m.merge(o,rx=pi/2)
    for i in range(12):t=i*pi/6;o=M();BW(o,'white',.012 if i%3 else .020,.045 if i%3 else .060,.004,(0,R*.83,0),(1.0,.96,.86),r=.001);m.merge(o,(0,0,.037),rz=-t)
    for l,t,w in((.19,-1.05,.020),(.30,.60,.013)):o=M();BW(o,'white',w,l,.003,(0,l/2-.03,0),(1.0,.96,.86),r=.001);m.merge(o,(0,0,.046 if l<.2 else .051),rz=-t)
    cy(m,'brass',.022,.014,(0,0,.046),BRZ,n=20,rx=pi/2);return m
def lfsgn(s='1896',w=.62,h=.30):   # the enamel plate from beside the gate
    m=M();BW(m,'enamel',w,h,.012,(0,0,.008),r=.006,rs=3);[BW(m,'white',w-.05,.006,.002,(0,q*(h/2-.030),.0148),(1,.98,.92),r=.0008) for q in(-1,1)];[BW(m,'white',.006,h-.054,.002,(q*(w/2-.028),0,.0148),(1,.98,.92),r=.0008) for q in(-1,1)]
    k=.105;t=.018;G={'1':'bc','8':'abcdefg','9':'abcdfg','6':'acdefg','7':'abc','3':'abcdg','0':'abcdef','2':'abdeg','4':'bcfg','5':'acdfg'}
    for i,c in enumerate(s):
        x=(i-(len(s)-1)/2)*k*1.12;a,b=.032,.036;P=dict(a=(0,2*b,1),g=(0,0,1),d=(0,-2*b,1),f=(-a,b,0),b=(a,b,0),e=(-a,-b,0),c=(a,-b,0))
        for q in G[c]:u,v,hz=P[q];BW(m,'white',2*a+t if hz else t,t if hz else 2*b+t,.0025,(x+u-(a if c=='1' else 0)*0,v,.0150),(1,.98,.92),r=.001)
    [S(m,'steel',.0075,(a*(w/2-.014),b*(h/2-.014),.014),(.55,.55,.57),n=8) for a in(-1,1) for b in(-1,1)];return m
def lfblu(w=.95,h=.64):   # a machine drawing in white on blue
    m=M();quad(m,'pic_blue',w,h,(0,0,.014),uv=1);[stl(m,(-w/2-.012,s*(h/2+.012),.014),(w/2+.012,s*(h/2+.012),.014),.026,.026) for s in(-1,1)];[stl(m,(s*(w/2+.012),-h/2-.012,.014),(s*(w/2+.012),h/2+.012,.014),.026,.026) for s in(-1,1)];return m
def lftim():   # punch clock with its rack of cards
    m=M();BW(m,'enamel',.30,.42,.16,(-.24,.0,.08),r=.012,rs=3);o=M();cy(o,'white',.105,.006,(0,0,0),(1.0,.97,.90),n=44);ring(o,'brass',.108,.007,(0,.006,0),BRZ,n=44);[BW(o,'black',.006 if i%3 else .009,.003,.018,(.088*np.sin(i*pi/6),.007,-.088*np.cos(i*pi/6)),IRO,ry=-i*pi/6,r=.0005) for i in range(12)];BW(o,'black',.008,.003,.060,(.0,.009,-.024),IRO,r=.0005);BW(o,'black',.070,.003,.006,(.030,.011,0),IRO,r=.0005);m.merge(o,(-.24,.075,.162),rx=pi/2);BW(m,'black',.15,.014,.010,(-.24,-.085,.162),IRO,r=.003);BW(m,'steel',.10,.030,.020,(-.24,-.145,.168),(.62,.62,.64),r=.005)
    x0=.10;BW(m,'enamel',.36,.62,.018,(x0+.05,0,.009),(.9,.9,.9),r=.003)
    for i in range(3):
        for j in range(6):x=x0+.05+(i-1)*.112;y=.235-j*.098;BW(m,'enamel',.106,.052,.026,(x,y-.022,.030),(.86,.86,.86),r=.002);((i*3+j*5)%7) and BW(m,'paper',.086,.078,.003,(x,y+.008,.026),((1.0,.94,.78),(.98,.90,.70),(.94,.95,.92))[(i+j)%3],r=.001)
    return m
# ---------- things
def lfger():m=M();gea(m,'oak',.24,.055,22,(.78,.52,.26),.24,5,0);cy(m,'black',.022,.060,(0,-.002,0),IRO,n=18);return m
def lfgew():m=M();o=lfger();m.merge(o,(0,0,.004),rx=pi/2);return m
def bobb(o,C,h=.17):   # one bobbin with its thread
    cy(o,'oak',.030,.014,(0,0,0),(.86,.62,.38),n=20);cy(o,'oak',.030,.014,(0,h-.014,0),(.86,.62,.38),n=20);L(o,'cotton',[(0,.014),(.020,.016),(.027,.05),(.028,h*.5),(.026,h-.05),(.017,h-.016),(0,h-.014)],C=C,n=20,sm=2);return o
THR=((.62,.13,.10),(.86,.60,.16),(.12,.26,.42),(.90,.86,.76),(.20,.36,.26),(.55,.30,.16),(.36,.16,.30))
def lfbob():   # crate of bobbins from the weaving floor
    m=M();w,d,h=.46,.32,.15;[BW(m,'oak',w,.062,.014,(0,y,s*(d/2-.007)),RCL,r=.003,uvrot=True) for s in(-1,1) for y in(.036,.112)];[BW(m,'oak',.014,.062,d-.03,(s*(w/2-.007),y,0),RCL,r=.003) for s in(-1,1) for y in(.036,.112)];BW(m,'oak',w-.02,.010,d-.02,(0,.007,0),RCL,r=.002,uvrot=True)
    for i in range(6):
        for j in range(4):m.merge(bobb(M(),THR[(i*3+j*5)%7]),(-.182+.073*i,.012,-.108+.072*j),rx=.05*((i+j)%3-1),rz=.05*((i*j)%3-1))
    return m
def lfbo3():
    m=M()
    for x,z,i in((-.05,0,0),(.045,.02,1),(.0,-.06,3)):m.merge(bobb(M(),THR[i],.17+.03*(i%2)),(x,0,z))
    return m
def lfvis():   # bench vise, holding up books or nothing at all
    m=M();E='enamel';cy(m,E,.062,.018,(0,0,0),n=30);L(m,E,[(0,.018),(.045,.018),(.032,.045),(.040,.070),(0,.070)],n=26);BW(m,E,.080,.060,.120,(0,.098,-.045),r=.010,rs=3);[BW(m,E,.120,.055,.026,(0,.142,z),r=.007,rs=3) for z in(-.005,.052)];BW(m,E,.080,.060,.026,(0,.098,.052),r=.008,rs=3);[BW(m,'steel',.116,.026,.006,(0,.158,z),(.6,.6,.62),r=.001) for z in(.011,.036)];BW(m,E,.044,.040,.13,(0,.095,.02),r=.005);cy(m,'steel',.010,.090,(0,.095,.060),(.62,.62,.64),n=14,rx=pi/2);cy(m,'steel',.016,.024,(0,.095,.140),(.62,.62,.64),n=16,rx=pi/2);T(m,'steel',[(-.080,.080,.152),(0,.095,.152),(.080,.110,.152)],.0048,9,(.68,.68,.70));[S(m,'steel',.0085,(s*.080,.095+s*.015,.152),(.68,.68,.70),n=10) for s in(-1,1)];return m
def lfscl():   # platform scale from the shipping room
    m=M();BW(m,'enamel',.46,.075,.62,(0,.100,.07),r=.010,rs=3);BW(m,'black',.40,.006,.50,(0,.140,.09),(.16,.16,.165),r=.002);[whl(m,x*.19,.045,.07+z*.24,.045,4,.022) for x in(-1,1) for z in(-1,1)];[BW(m,'enamel',.050,1.02,.040,(s*.095,.62,-.20),r=.006) for s in(-1,1)];[BW(m,'enamel',.24,.050,.044,(0,y,-.20),r=.006) for y in(.30,1.13)]
    BW(m,'brass',.44,.020,.007,(.04,1.055,-.165),BRZ,r=.002);[BW(m,'black',.002,.013,.002,(-.10+.024*i,1.055,-.160),IRO,r=.0004) for i in range(15)];BW(m,'brass',.026,.044,.018,(.10,1.055,-.165),BRZ,r=.004);cy(m,'brass',.020,.036,(-.175,1.037,-.165),BRZ,n=18);T(m,'black',[(.262,1.05,-.165),(.262,.96,-.165),(.262,.90,-.165)],.0034,7,IRO);[cy(m,'black',.036,.012,(.262,.875+.014*j,-.165),IRO,n=24) for j in range(3)];T(m,'black',[(.10,1.13,-.20),(.18,1.13,-.19),(.225,1.09,-.165)],.007,8,IRO,k=5);return m
def lfcol(h=3.54):   # cast iron column under a beam, a wooden pad on top
    m=M();y=h-.17;L(m,'enamel',[(0,0),(.150,0),(.150,.030),(.120,.045),(.112,.075),(.092,.090),(.090,.115),(.080,.135),(.078,1.0),(.074,y-.30),(.086,y-.285),(.086,y-.255),(.074,y-.240),(.078,y-.12),(.115,y-.035),(.135,y-.022),(.135,y),(0,y)],n=36);BW(m,'enamel',.40,.024,.24,(0,y+.012,0),r=.003);BW(m,'walnut',.24,.146,.72,(0,h-.073,0),(.95,.85,.75),r=.010);[S(m,'steel',.010,(a*.16,y+.024,b*.09),(.4,.4,.42),sy=.6,n=8) for a in(-1,1) for b in(-1,1)];[S(m,'black',.011,(.128*np.cos(a),.032,.128*np.sin(a)),IRO,sy=.6,n=8) for a in np.arange(4)*pi/2+pi/4];return m
def lftrk():   # hand truck
    m=M();h=1.18
    for s in(-1,1):T(m,'enamel',[(s*.17,.06,0),(s*.17,.60,-.02),(s*.17,h-.12,-.05),(s*.155,h,-.12),(s*.150,h+.02,-.17)],.0165,12,k=6);T(m,'rubber',[(s*.151,h+.012,-.13),(s*.150,h+.022,-.175),(s*.150,h+.025,-.22)],.021,11,(.35,.35,.35))
    [BW(m,'enamel',.33,.036,.010,(0,y,-.004-.02*y),r=.003) for y in(.28,.52,.76,.98)];BW(m,'black',.40,.010,.20,(0,.030,.105),IRO,r=.003);BW(m,'enamel',.36,.12,.012,(0,.085,.008),r=.003)
    for s in(-1,1):o=M();cy(o,'rubber',.110,.046,(0,-.023,0),(.42,.42,.42),n=36);cy(o,'steel',.062,.050,(0,-.025,0),(.55,.55,.57),n=26);cy(o,'black',.018,.056,(0,-.028,0),IRO,n=14);m.merge(o,(s*.225,.110,-.075),rz=pi/2);beam(m,'enamel',(s*.17,.20,-.005),(s*.17,.110,-.075),.020,.012)
    T(m,'steel',[(-.25,.110,-.075),(0,.110,-.075),(.25,.110,-.075)],.009,9,(.55,.55,.57));return m
def lfpln(w=1.30,d=.42,h=.46):   # riveted steel trough with tall grass
    m=M();t=.012;[BW(m,'enamel',w,h-.03,t,(0,h/2+.015,s*(d/2-t/2)),r=.003) for s in(-1,1)];[BW(m,'enamel',t,h-.03,d,(s*(w/2-t/2),h/2+.015,0),r=.003) for s in(-1,1)];[stl(m,(-w/2,h,s*d/2),(w/2,h,s*d/2),.024,.014) for s in(-1,1)];[stl(m,(s*w/2,h,-d/2),(s*w/2,h,d/2),.024,.014) for s in(-1,1)];[BW(m,'black',.05,.03,d-.04,(s*(w/2-.14),.015,0),IRO,r=.003) for s in(-1,1)];BW(m,'soil',w-.03,.02,d-.03,(0,h-.055,0),r=.002)
    for x in np.linspace(-w/2+.05,w/2-.05,9):[S(m,'steel',.006,(x,y,d/2+.002),(.45,.45,.47),n=7) for y in(h-.045,.075)]
    g=rnd(5)
    for i in range(7):
        x=-w/2+.13+i*(w-.26)/6
        for j in range(34):a=g.uniform(0,2*pi);leaf(m,(x+g.normal()*.022,h-.05,g.normal()*.035),a,g.uniform(1.15,1.5),g.uniform(.42,.74),.0095,(.36+.10*g.rand(),.46+.08*g.rand(),.17),1.15*g.uniform(.6,1.1),'blade',6,.15,ns=2)
    return m
DS='Industrial';OK26=RWD
add12(DS,'Seating',[('lf_sof','Steel-frame leather sofa','couch three seat plank arms living loft',lfsof,LFT),('lf_sf2','Steel-frame leather loveseat','couch two seat small sofa living loft',O(lfsof,w=1.56,n=2),LFT),('lf_arm','Steel-frame leather armchair','club chair reading living loft',O(lfsof,w=.88,n=1),LFT),('lf_din','Steel and plank dining chair','kitchen dining desk seat loft',lfdin,RWD),('lf_stl','Riveted bar stool','counter stool round plank seat foot ring kitchen loft',lfstl,RWD),('lf_bnc','Plank bench on steel legs','hallway entry dining seat loft',lfbnc,RWD)])
add12(DS,'Tables',[('lf_cof','Factory cart coffee table','wheels iron living rolling loft',lfcof,RWD),('lf_tab','Long table on machine legs','dining cast iron planks eight people kitchen loft',lftab,RWD),('lf_tb4','Round table on a gear','dining small breakfast four people kitchen loft',lftb4,RWD),('lf_sid','Screw-post side table','end table hand wheel living bedroom loft',lfsid,RWD),('lf_dsk','Pipe-leg desk','writing computer study office drawers loft',lfdsk,EPT),('lf_con','Pipe console table','hallway entry shelf behind sofa loft',lfcon,RWD),('lf_spo','Cable drum table','spool coffee table patio round loft',lfspo,RWD)])
add12(DS,'Storage',[('lf_shl','Pipe and plank bookcase','shelves tall open living study loft',lfshl,RWD),('lf_prt','Parts cabinet','many small drawers steel organizer screws craft study loft',lfprt,EPT),('lf_rck','Garment rack on wheels','clothes rail closet bedroom pipe loft',lfrck,RWD),('lf_drs','Steel dresser','six drawers bedroom clothes loft',lfdrs,EPT),('lf_nig','Steel nightstand','bedside table drawer bedroom loft',lfnig,EPT),('lf_med','Sliding-door media cabinet','tv stand low console living rail doors loft',lfmed,EPT),('lf_war','Sliding-door wardrobe','closet armoire clothes bedroom rail doors loft',lfwar,EPT)])
add12(DS,'Storage',[('lf_wsh','Pipe wall shelf','two planks kitchen bathroom bracket loft',lfwsh,RWD),('lf_hok','Pipe-fitting hook rail','coat rack hooks wall entry hallway loft',lfhok,RWD)],'w')
add12(DS,'Beds',[('lf_bed','Pipe bed with plank headboard','queen bedroom sleep steel loft',lfbed,['#6f7a80','#e9e4d8','#8a5a3c','#3f4a45','#a88f6a','#34383c'])])
add12(DS,'Lamps',[('lf_pul','Pulley pendant','light ceiling enamel shade cord kitchen loft',lfpul,EPT),('lf_lin','Pipe light with five bulbs','light ceiling long island dining kitchen loft',lflin),('lf_big','Ribbed glass bell pendant','light ceiling warehouse large living loft',lfbig),('lf_cei','Caged bulkhead light','light ceiling flush hallway bathroom closet loft',lfcei)],'c')
add12(DS,'Lamps',[('lf_scn','Goose-neck wall lamp','sconce light barn enamel outdoor kitchen loft',lfscn,EPT)],'w')
add12(DS,'Lamps',[('lf_flo','Crane floor lamp','standing light reading living study loft',lfflo,EPT),('lf_tlp','Pipe desk lamp with a tap','table light valve study bedroom loft',lftlp,EPT)])
add12(DS,'Kitchen',[('lf_bas','Steel base cabinet','counter concrete top kitchen loft',lfbas,EPT),('lf_drw','Steel drawer cabinet','counter drawers concrete top kitchen loft',O(lfbas,w=.60,k='draw'),EPT),('lf_snk','Steel sink cabinet','basin counter concrete top tall tap kitchen loft',O(lfbas,w=.90,k='sink'),EPT),('lf_isl','Rolling butcher block island','counter wheels prep table kitchen loft',lfisl,EPT)])
add12(DS,'Bathroom',[('lf_van','Concrete basin on pipe legs','sink vanity washstand bathroom loft',lfvan,RWD)])
add12(DS,'Wall art',[('lf_mir','Riveted steel mirror','round glass bathroom hallway bedroom loft',lfmir),('lf_blu','Framed machine drawing','blueprint gears study print living loft',lfblu),('lf_gew','Wooden gear for the wall','foundry pattern cog living study loft',lfgew,RWD)],'w')
add12(DS,'Little things',[('lf_ger','Wooden gear','foundry pattern cog shelf table loft',lfger,RWD),('lf_bob','Crate of thread bobbins','weaving mill spools craft shelf loft',lfbob),('lf_bo3','Three thread bobbins','weaving mill spools shelf desk loft',lfbo3),('lf_vis','Bench vise','workshop tool desk bookend loft',lfvis,EPT),('lf_scl','Platform scale','shipping weigh antique hallway loft',lfscl,EPT),('lf_trk','Hand truck','dolly moving boxes garage storage loft',lftrk,EPT),('lf_col','Iron column, tall','cast iron pillar post support beam loft',lfcol,EPT),('lf_co2','Iron column','cast iron pillar post support beam loft',O(lfcol,h=3.19),EPT)])
add12(DS,'Little things',[('lf_clk','Gear wall clock','big clock living kitchen study loft',lfclk),('lf_sgn','Enamel year sign','1896 number plate factory gate loft',lfsgn,EPT),('lf_tim','Factory time clock','punch cards rack wall hallway entry loft',lftim,EPT)],'w')
add12(DS,'Garden',[('lf_pln','Steel trough with tall grass','planter pot plant patio porch outdoors loft',lfpln,EPT)])
KM26={i:'leather' for i in 'lf_sof lf_sf2 lf_arm'.split()};KM26.update({i:'oak' for i in 'lf_din lf_stl lf_bnc lf_cof lf_tab lf_tb4 lf_sid lf_con lf_spo lf_shl lf_rck lf_wsh lf_hok lf_van lf_ger lf_gew'.split()});KM26.update({i:'enamel' for i in 'lf_dsk lf_prt lf_drs lf_nig lf_med lf_war lf_pul lf_scn lf_flo lf_tlp lf_bas lf_drw lf_snk lf_isl lf_vis lf_scl lf_trk lf_col lf_co2 lf_sgn lf_tim lf_pln'.split()});KM26['lf_bed']='cotton'
LAMP.update(lf_pul=(2,1.7),lf_lin=(0,2.2),lf_big=(2,2.4),lf_cei=(0,1.5),lf_scn=(1,1.0),lf_flo=(1,1.5),lf_tlp=(0,.6))
