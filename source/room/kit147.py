"""Furniture and things for a city hanok in Seoul of the 1930s, lived in today: low pieces for rooms where people sit and sleep on a warm floor, paper on wooden lattice, brown glazed jars, a zither and an hourglass drum, games with sticks and stones. Our own designs; nothing is copied, nothing carries writing."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K147=len(KIT12);_cy0=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=24,rx=0,rz=0):return _cy0(m,mat,r,h,(c[0],c[1]+h/2,c[2]),C,n=n,rx=rx,rz=rz)   # stands on its height
_v=open(__file__.replace('kit2.py','kit144.py')).read();exec(_v[_v.index('def f_('):_v.index('_b0=bowl')]);_b0=bowl
_v=open(__file__.replace('kit2.py','kit118.py')).read();exec(_v[_v.index('def bowl('):_v.index('def cnpan(')]);_sb=bowl;bowl=_b0
WA=(.34,.17,.085);WD=(.20,.10,.055);WL=(.46,.26,.13);WJ=(.40,.215,.105);IN=(.56,.42,.27);CR=(.88,.85,.77);SN=(.045,.05,.05);BZ=(.66,.46,.15);IR=(.06,.065,.065);CA=(.70,.53,.31);PL=(.80,.56,.25)
WA=(.36,.20,.105);WD=(.15,.075,.04);WL=(.50,.32,.18);WJ=(.24,.12,.062);IN=(.60,.46,.30);CR=(.86,.83,.75);PA_=(.90,.86,.76);SN=(.04,.045,.045);BZ=(.58,.40,.15);IR=(.05,.055,.055);ON=(.155,.072,.034);ON2=(.23,.115,.055);CE=(.36,.50,.42);WH=(.86,.85,.81);IG=(.05,.085,.19);RO=(.55,.14,.13);SG=(.27,.38,.26);OC=(.72,.47,.15);GY_=(.42,.41,.38);PK=(.74,.38,.36);SK_=(.38,.50,.58)
def lat(m,w,h,x,y,z,C=WA,kind=0,f=.045,t=.026,pap=1,mat='oak'):   # a leaf of wooden lattice with paper pasted behind it; x,y the lower middle. kind 0: close bars with three groups of ties, 1: open squares, 2: a wooden foot
    for q in(-1,1):b_(m,mat,f,h,t,x+q*(w/2-f/2),y+h/2,z,C,.003);b_(m,mat,w-2*f+.002,f,t,x,y+h/2+q*(h/2-f/2),z,C,.003)
    y0=y+f;H=h-2*f;W=w-2*f
    if kind==2:g=H*.26;f_(m,mat,W,g,.012,x,y0+g/2,z,tuple(np.array(C)*1.12));b_(m,mat,W,.030,t-.004,x,y0+g,z,C,.002);y0+=g+.015;H-=g+.015
    if pap:f_(m,'paper',W+.004,H+.004,.003,x,y0+H/2,z-.007,PA_)
    if kind==1:
        k=max(2,round(W/.15));n=max(2,round(H/.17));[b_(m,mat,.011,H,.012,x-W/2+W*i/k,y0+H/2,z+.003,C,0) for i in range(1,k)];[b_(m,mat,W,.011,.012,x,y0+H*i/n,z+.003,C,0) for i in range(1,n)]
    else:
        k=max(3,round(W/.062));[b_(m,mat,.009,H,.012,x-W/2+W*i/k,y0+H/2,z+.003,C,0) for i in range(1,k)]
        for u,c in((.12,3),(.5,5),(.88,3)):[b_(m,mat,W,.009,.013,x,y0+H*u+(j-(c-1)/2)*min(.040,H*.045),z+.0035,C,0) for j in range(c)]
def plate_(m,x,y,z,r=.032,C=BZ):cX_=None;o=M();cy(o,'brass',r,.004,(0,0,0),C,20);m.merge(o,(x,y,z),0,1,pi/2,0)   # a round metal plate lying on a front
def box_(m,W,H,D,y=0,C=WA,t=.022,mat='oak',bk=IN):   # an open-fronted case
    for s in(-1,1):b_(m,mat,t,H,D,s*(W/2-t/2),y+H/2,0,C,.003)
    for q in(0,1):b_(m,mat,W-2*t+.002,t,D,0,y+(t/2 if q==0 else H-t/2),0,C,.003)
    f_(m,mat,W-2*t,H-2*t,.008,0,y+H/2,-D/2+.008,bk)
def leaf1(m,w,h,x,y,z,s,op,C=WA,D=None,bur=0,lt=None,ang=1.75,mat='oak',t=.020):   # a cabinet leaf with a plain field, or of lattice; s: side of the hinge, x: the hinge
    d=M();c=-s*w/2;D=D or tuple(np.array(C)*1.22)
    if lt is not None:lat(d,w,h,c,0,0,C,lt,.036,t,mat=mat)
    else:
        e=.034
        for q in(-1,1):b_(d,mat,e,h,t,c+q*(w/2-e/2),h/2,0,C,.003);b_(d,mat,w-2*e+.002,e,t,c,h/2+q*(h/2-e/2),0,C,.003)
        f_(d,mat,w-2*e+.004,h-2*e+.004,.010,c,h/2,-.001,D)
    for v in(.18,.82):b_(d,'brass',.030,.036,.004,-s*.017,h*v,t/2+.002,BZ,0)
    plate_(d,-s*(w-.030),h/2,t/2,.022);ring(d,'brass',.014,.0028,(-s*(w-.030),h/2-.014,t/2+.008),BZ,16,0,6) if 0 else S(d,'brass',.008,(-s*(w-.030),h/2,t/2+.008),BZ,1,8)
    m.merge(d,(x,y,z),s*ang if op else 0)
def draw1(m,w,h,x,y,z,out=0,C=WL,D=.30,mat='oak',n=1):
    b_(m,mat,w,h,.018,x,y+h/2,z+out,C,.003)
    for q in((0,) if n==1 else(-1,1)):plate_(m,x+q*w*.25,y+h/2,z+out+.009,min(.020,h*.20));T(m,'brass',[(x+q*w*.25-.016,y+h/2,z+out+.014),(x+q*w*.25-.012,y+h/2-.020,z+out+.020),(x+q*w*.25+.012,y+h/2-.020,z+out+.020),(x+q*w*.25+.016,y+h/2,z+out+.014)],.0026,6,BZ)
    if out:
        for s in(-1,1):f_(m,mat,.010,h-.02,D,x+s*(w/2-.014),y+h/2,z+out-D/2,IN)
        f_(m,mat,w-.03,.008,D,x,y+.014,z+out-D/2,IN)
def legc(m,x,z,h,sx,sz,C=WA,r=.016,mat='oak'):   # a leg that swells and curls in at its foot
    T(m,mat,[(x,h,z),(x+sx*.022,h*.70,z+sz*.022),(x+sx*.012,h*.32,z+sz*.012),(x-sx*.006,.030,z-sz*.006),(x+sx*.010,.014,z+sz*.010)],r,9,C);S(m,mat,r*1.25,(x+sx*.008,r*1.0,z+sz*.008),C,.8,10)
# ---- to sit on
def cus():   # a square floor cushion with a contrasting edge
    m=M();BW(m,'linen',.56,.070,.56,(0,.040,0),(1,1,1),r=.030,seg=2,puff=.020)
    for s in(-1,1):b_(m,'linen',.50,.012,.012,0,.040,s*.279,(.45,.43,.40),.004);b_(m,'linen',.012,.012,.50,s*.279,.040,0,(.45,.43,.40),.004)
    return m
def flc():   # a legless chair: a bent wooden back, a seat on the floor
    m=M();b_(m,'oak',.52,.022,.50,0,.014,.02,WA,.008)
    for s in(-1,1):T(m,'oak',[(s*.235,.030,.02),(s*.240,.050,-.16),(s*.240,.16,-.235),(s*.238,.34,-.285),(s*.230,.50,-.330)],.015,9,WA)
    for i in range(7):x=-.19+.38*i/6;T(m,'oak',[(x,.045,-.215),(x,.20,-.240),(x,.36,-.280),(x,.49,-.322)],.008,7,WL)
    T(m,'oak',[(-.245,.50,-.330),(0,.525,-.345),(.245,.50,-.330)],.021,10,WA);BW(m,'linen',.48,.075,.47,(0,.062,.03),(1,1,1),r=.030,seg=2,puff=.018);return m
def sof(n=3):   # a low settee: a wide wooden frame near the floor, thick seat cushions, a slatted back
    W={1:.78,3:2.05}[n];D=.80;m=M();H=.20
    for s in(-1,1):
        for z in(-D/2+.05,D/2-.05):legc(m,s*(W/2-.05),z,H-.02,s*.6,(1 if z>0 else -1)*.6,WA,.024)
        b_(m,'oak',.060,.060,D-.04,s*(W/2-.035),H,0,WA,.010);b_(m,'oak',.05,.26,.05,s*(W/2-.035),H+.15,D/2-.10,WA,.008);b_(m,'oak',.05,.50,.05,s*(W/2-.035),H+.25,-D/2+.055,WA,.008);b_(m,'oak',.075,.030,D-.10,s*(W/2-.035),H+.285,-.01,WA,.010)
        [b_(m,'oak',.014,.23,.030,s*(W/2-.035),H+.14,z,WL,.002) for z in np.linspace(-D/2+.16,D/2-.20,6)]
    for z in(-D/2+.04,D/2-.04):b_(m,'oak',W-.04,.060,.050,0,H,z,WA,.010)
    f_(m,'oak',W-.10,.014,D-.10,0,H+.010,0,WJ);b_(m,'oak',W-.03,.050,.045,0,H+.50,-D/2+.055,WA,.012);b_(m,'oak',W-.10,.030,.030,0,H+.10,-D/2+.055,WA,.006)
    k=round(W/.085);[b_(m,'oak',.014,.38,.020,-W/2+.08+(W-.16)*i/k,H+.295,-D/2+.055,WL,.002) for i in range(k+1)]
    c=(W-.13)/n
    for i in range(n):
        x=-W/2+.065+c*(i+.5);BW(m,'linen',c-.012,.15,D-.15,(x,H+.095,.03),(1,1,1),r=.045,seg=2,puff=.022);o=M();BW(o,'linen',c-.04,.34,.14,(0,0,0),(1,1,1),r=.055,seg=2,puff=.030);m.merge(o,(x,H+.325,-D/2+.175),0,1,-.16,0)
    return m
def chr_(arm=0):   # a dining chair: square legs, a back of thin bars like a paper door
    m=M();W=.47+.08*arm;D=.46;H=.45
    for s in(-1,1):b_(m,'oak',.034,H+(.20 if arm else 0),.034,s*(W/2-.02),(H+(.20 if arm else 0))/2,D/2-.02,WA,.006);b_(m,'oak',.034,.90,.034,s*(W/2-.02),.45,-D/2+.02,WA,.006);b_(m,'oak',.026,.034,D-.06,s*(W/2-.02),.17,0,WA,.004);b_(m,'oak',.030,.045,D-.06,s*(W/2-.02),H-.035,0,WA,.004)
    for z in(-D/2+.02,D/2-.02):b_(m,'oak',W-.06,.045,.030,0,H-.035,z,WA,.004)
    f_(m,'oak',W-.01,.014,D-.01,0,H-.006,0,WJ);BW(m,'linen',W-.05,.045,D-.05,(0,H+.018,.01),(1,1,1),r=.020,seg=2,puff=.012)
    for y in(.88,.60):b_(m,'oak',W-.06,.040,.028,0,y,-D/2+.02,WA,.005)
    [b_(m,'oak',.011,.26,.014,x,.74,-D/2+.02,WL,0) for x in np.linspace(-W/2+.08,W/2-.08,7)]
    if arm:[b_(m,'oak',.045,.026,D-.01,s*(W/2-.02),H+.205,0,WA,.008) for s in(-1,1)]
    return m
# ---- tables
def din(W=1.90,D=.90):
    m=M();b_(m,'oak',W,.036,D,0,.732,0,WA,.010);b_(m,'oak',W-.12,.070,D-.12,0,.680,0,WJ,.006)
    for s in(-1,1):
        for q in(-1,1):legc(m,s*(W/2-.10),q*(D/2-.10),.66,s*.8,q*.8,WA,.032)
        b_(m,'oak',.030,.040,D-.24,s*(W/2-.10),.20,0,WJ,.006)
    b_(m,'oak',W-.22,.040,.030,0,.20,0,WJ,.006);return m
def sob():   # a small table carried in with the food on it: a twelve-sided tray, four curved legs held by a ring of wood
    m=M();a=np.linspace(0,2*pi,13);r=.215;P=[(r*cos(t),r*sin(t)) for t in a];L(m,'gloss',[(0,.278),(r-.006,.278),(r,.290),(r,.312),(r-.010,.312),(r-.012,.294),(0,.294)],(0,0,0),(.30,.085,.040),12)
    for s in(-1,1):
        for q in(-1,1):legc(m,s*.125,q*.125,.280,s*.9,q*.9,(.27,.075,.036),.0135,'gloss')
    for s in(-1,1):b_(m,'gloss',.24,.040,.012,0,.256,s*.125,(.24,.065,.032),.003);b_(m,'gloss',.012,.040,.24,s*.125,.256,0,(.24,.065,.032),.003);b_(m,'gloss',.24,.014,.014,0,.060,s*.130,(.27,.075,.036),.003);b_(m,'gloss',.014,.014,.24,s*.130,.060,0,(.27,.075,.036),.003)
    return m
def dsk(o=0):   # a low desk for sitting on the floor: a thin top whose ends curl up, two drawers
    m=M();W=.92;D=.36;b_(m,'oak',W,.020,D,0,.335,0,WA,.004)
    for s in(-1,1):o_=M();cy(o_,'oak',.016,D,(0,-D/2,0),WA,14);m.merge(o_,(s*(W/2),.345,0),0,1,pi/2,0);b_(m,'oak',.020,.325,D-.05,s*(W/2-.17),.1625,0,WA,.003);b_(m,'oak',.045,.018,D-.01,s*(W/2-.17),.009,0,WA,.004)
    w=W-.36;b_(m,'oak',w,.012,D-.05,0,.235,0,WA,0);f_(m,'oak',w,.085,.008,0,.283,-D/2+.034,WJ)
    for s in(-1,1):draw1(m,w/2-.012,.076,s*w/4,.245,D/2-.036,.16 if o and s>0 else 0,WL,.26)
    if o:b_(m,'paper',.17,.006,.11,w/4,.262,D/2+.05,CR,0);cy(m,'oak',.004,.0,(0,0,0),WA,6) if 0 else None;rod(m,'oak',(w/4-.07,.272,D/2+.085),(w/4+.07,.272,D/2+.09),.004,WD,6)
    return m
def tea():   # a long low table of one thick board
    m=M();W,D=1.30,.62;b_(m,'oak',W,.050,D,0,.335,0,WA,.014)
    for s in(-1,1):
        b_(m,'oak',.045,.300,D-.16,s*(W/2-.17),.160,0,WJ,.006);b_(m,'oak',.10,.030,D-.10,s*(W/2-.17),.015,0,WJ,.006);b_(m,'oak',.10,.022,D-.12,s*(W/2-.17),.300,0,WJ,.005)
    b_(m,'oak',W-.34,.040,.050,0,.150,0,WJ,.006);return m
def nst(o=0):
    m=M();W,D,H=.44,.38,.44;box_(m,W,H-.05,D,.05,WA);[b_(m,'oak',.035,.055,.035,s*(W/2-.03),.0275,q*(D/2-.03),WJ,.004) for s in(-1,1) for q in(-1,1)];b_(m,'oak',W+.03,.020,D+.02,0,H+.008,0,WA,.006);b_(m,'oak',W-.04,.014,D-.02,0,.270,0,WA,0)
    draw1(m,W-.05,.125,0,.285,D/2-.012,.18 if o else 0,WL,.28)
    b_(m,'paper',.19,.022,.14,-.03,.088,.02,RO,.002);b_(m,'paper',.18,.020,.135,-.03,.110,.02,IG,.002);return m
# ---- to sleep on
def yo(W=1.50,L_=2.05):   # floor bedding: a thick quilted mat, a quilt turned down at the head, pillows
    m=M();BW(m,'linen',W,.085,L_,(0,.045,0),(.92,.90,.85),r=.035,seg=2,puff=.012);o=M();l=L_*.66;BW(o,'linen',W+.10,.060,l,(0,0,0),(1,1,1),r=.028,seg=2,puff=.018);m.merge(o,(0,.112,(L_-l)/2+.02));BW(m,'linen',W+.10,.026,.26,(0,.148,(L_-l)/2+.02-l/2+.13),WH,r=.012,seg=1)
    n=2 if W>1.2 else 1
    for i in range(n):x=(i-(n-1)/2)*W/2;BW(m,'linen',.50,.12,.30,(x,.140,-L_/2+.23),WH,r=.055,seg=2,puff=.030);[cy_(m,x+s*.235,.140,-L_/2+.23) for s in(-1,1)]
    return m
def cy_(m,x,y,z):b_(m,'linen',.030,.075,.20,x,y,z,RO,.012)   # the colored ends of a pillow
def bed(W=1.60,L_=2.06):   # a low platform with a headboard of lattice and paper
    m=M();b_(m,'oak',W+.10,.060,L_+.06,0,.190,0,WA,.012);f_(m,'oak',W+.02,.03,L_-.02,0,.225,0,WJ)
    for s in(-1,1):
        for z in(-L_/2+.06,L_/2-.06):legc(m,s*(W/2-.02),z,.17,s*.6,(1 if z>0 else -1)*.6,WA,.028)
        b_(m,'oak',.055,.85,.055,s*(W/2+.02),.425,-L_/2-.01,WA,.008)
    lat(m,W,.52,0,.34,-L_/2-.01,WA,0);b_(m,'oak',W+.10,.040,.070,0,.865,-L_/2-.01,WA,.012)
    BW(m,'linen',W-.03,.20,L_-.06,(0,.330,.02),(.92,.90,.85),r=.05,seg=2,puff=.014);l=L_*.66;BW(m,'linen',W+.02,.060,l,(0,.455,(L_-l)/2+.01),(1,1,1),r=.028,seg=2,puff=.018);BW(m,'linen',W+.02,.024,.28,(0,.492,(L_-l)/2+.01-l/2+.14),WH,r=.011,seg=1)
    n=2 if W>1.2 else 1
    for i in range(n):x=(i-(n-1)/2)*W/2;BW(m,'linen',.56,.13,.34,(x,.495,-L_/2+.24),WH,r=.06,seg=2,puff=.030)
    return m
# ---- to put things in
def quilt_(m,x,y,z,w,d,C,n=3,h=.055):[BW(m,'linen',w,h,d,(x,y+h*(i+.5),z),C[i%len(C)],r=.022,seg=1,puff=.008) for i in range(n)]
def ban(o=0):   # a blanket chest: the upper half of its front folds down; iron bands and a fish-tail of plates
    m=M();W,D,H=.94,.44,.80;y0=.09;C=(.33,.17,.08)
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.060,y0,.060,s*(W/2-.035),y0/2,q*(D/2-.035),C,.006)
    b_(m,'oak',W-.12,.045,.020,0,y0-.022,D/2-.02,C,.004);h=H-y0
    for s in(-1,1):f_(m,'oak',.024,h,D,s*(W/2-.012),y0+h/2,0,C)
    b_(m,'oak',W+.03,.026,D+.03,0,H,0,C,.006);f_(m,'oak',W-.04,.018,D-.02,0,y0+.010,0,C);f_(m,'oak',W-.04,h,.012,0,y0+h/2,-D/2+.008,C);hf=h*.50;f_(m,'oak',W-.048,hf,.022,0,y0+hf/2,D/2-.011,C);k=h-hf-.018
    d=M();f_(d,'oak',W-.052,k,.022,0,k/2,0,C)
    for x in(-.30,0,.30):b_(d,'steel',.11 if x else .17,.15 if x else .19,.004,x,k-(.075 if x else .095),.013,IR,.0);[b_(d,'steel',.075,.050,.004,x,.025,.013,IR,0)]
    for x in np.linspace(-.40,.40,9):S(d,'steel',.006,(x,.085,.012),IR,.6,8)
    plate_(d,0,k-.10,.015,.030);m.merge(d,(0,y0+hf+.002,D/2-.011+(.012 if o else 0)),0,1,pi*.5*1.02 if o else 0,0)
    for x in(-.30,0,.30):b_(m,'steel',.075,.11,.004,x,y0+hf-.055,D/2+.002,IR,0)
    for s in(-1,1):
        for y in(y0+.04,H-.055):b_(m,'steel',.070,.060,.004,s*(W/2-.036),y,D/2+.002,IR,0);b_(m,'steel',.004,.060,.070,s*(W/2+.002),y,D/2-.036,IR,0)
        T(m,'steel',[(s*(W/2+.004),.56,-.06),(s*(W/2+.030),.52,-.05),(s*(W/2+.030),.52,.05),(s*(W/2+.004),.56,.06)],.006,7,IR)
    if o:quilt_(m,-.20,y0+.02,-.01,.44,.36,[RO,CR,SG,OC,IG],8,.060);quilt_(m,.22,y0+.02,-.01,.38,.36,[IG,PK,CR],5,.064)
    return m
def non(o=0):   # two cupboards, one on the other, each with its own pair of doors, so that they can be carried
    m=M();W,D=.86,.44
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.050,.11,.050,s*(W/2-.03),.055,q*(D/2-.03),WD,.005)
    b_(m,'oak',W-.10,.030,.018,0,.085,D/2-.02,WD,.003);h=.62
    for k in(0,1):
        y=.11+k*(h+.012);box_(m,W,h,D,y,WJ);zf=D/2-.004;e=.13
        for s in(-1,1):f_(m,'oak',e,h-.10,.016,s*(W/2-.022-e/2),y+h/2,zf-.006,(.50,.31,.17))
        f_(m,'oak',W-.05,.085,.016,0,y+h-.065,zf-.006,(.50,.31,.17));f_(m,'oak',W-.05,.030,.016,0,y+.036,zf-.006,(.50,.31,.17));w=(W-.044-2*e)/2
        for s in(-1,1):b_(m,'oak',.014,h-.06,.022,s*(w+.007),y+h/2-.01,zf-.002,WD,.002);leaf1(m,w-.002,h-.165,s*(w-.001),y+.054,zf+.004,s,o,WJ,(.55,.34,.18))
        f_(m,'oak',W-.05,.012,D-.05,0,y+h/2,-.01,IN) if k else None
        if o:
            if k==0:quilt_(m,0,y+.024,-.03,.66,.34,[SG,CR,RO,OC],7,.060)
            else:[fold_(m,-.20+.20*i,y+.024,-.03,[IG,CR,PK][i]) for i in range(3)];[fold_(m,-.20+.20*i,y+h/2+.008,-.03,[OC,SG,WH][i],2) for i in range(3)]
    b_(m,'oak',W+.05,.030,D+.03,0,.11+2*h+.026,0,WD,.007);return m
def fold_(m,x,y,z,C,n=4,w=.17,d=.26):[BW(m,'linen',w,.036,d,(x,y+.018+.037*i,z),tuple(np.array(C)*(1,.86)[i%2]),r=.014,seg=1,puff=.004) for i in range(n)]
def mun(o=0):   # a long low chest for paper and brushes, as high as a windowsill
    m=M();W,D,H=1.50,.32,.44;b_(m,'oak',W,.026,D,0,H-.013,0,WA,.005)
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.040,.10,.040,s*(W/2-.04),.05,q*(D/2-.03),WJ,.004)
    n=4;w=(W-.05)/n;y=.10;h=H-.026-y;f_(m,'oak',W-.03,.016,D-.02,0,y+.008,0,WA);f_(m,'oak',W-.04,h,.010,0,y+h/2,-D/2+.010,WJ)
    for i in range(n+1):b_(m,'oak',.018,h,D-.02,-W/2+.025+w*i,y+h/2,0,WA,.002)
    for i in range(n):
        x=-W/2+.025+w*(i+.5)
        if i in(0,3):f_(m,'oak',w-.02,.012,D-.03,x,y+h-.11,0,WJ);draw1(m,w-.026,.090,x,y+h-.100,D/2-.018,.15 if o and i==0 else 0,WL,.24)
        else:leaf1(m,w-.022,h-.022,x+(w/2-.011)*(-1 if i==1 else 1),y+.019,D/2-.020,-1 if i==1 else 1,o,WA,WL)
    for i,(dx,C) in enumerate(((-.09,RO),(0,IG),(.09,SG))):b_(m,'paper',.075,.11,.17,-W/2+.025+w*.5+dx,y+.071,-.01,C,.002)
    BW(m,'paper',.20,.06,.19,(W/2-.025-w*.5,y+.046,-.01),CR,r=.004,seg=1)
    if o:[rod(m,'paper',(-w*.5-.11+.055*i,y+.016+.022,-.12),(-w*.5-.11+.055*i,y+.016+.022,.10),.022,CR,10) for i in range(5)];[cy(m,'ceramic',.040,.085,(w*.5-.09+.09*i,y+.016,-.03),[CE,WH,CE][i],20) for i in range(3)]
    return m
def shv():   # open display shelves on thin square posts: two places closed by small doors
    m=M();W,D,H=.84,.34,1.46
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.026,H,.026,s*(W/2-.013),H/2,q*(D/2-.013),WJ,.003)
    Y=[.10,.46,.80,1.13,H-.012]
    for y in Y:b_(m,'oak',W-.004,.018,D-.004,0,y,0,WA,.003)
    for a,b in zip(Y,Y[1:]):
        for z in(-D/2+.013,):b_(m,'oak',W-.05,.014,.014,0,b-.018,z,WJ,0)
    y=Y[0]+.009;h=Y[1]-Y[0]-.018;f_(m,'oak',W-.05,h,.008,0,y+h/2,-D/2+.014,WL);[f_(m,'oak',.008,h,D-.05,s*(W/2-.014),y+h/2,0,WL) for s in(-1,1)];[leaf1(m,(W-.056)/2,h-.004,s*((W-.056)/2),y+.002,D/2-.014,s,0,WJ,WL) for s in(-1,1)]
    b_(m,'oak',.018,Y[3]-Y[2]-.018,D-.03,.10,(Y[2]+Y[3])/2,0,WJ,.002);return m
def chs(o=0):   # a chest of many small drawers
    m=M();W,D,H=.98,.34,1.02;b_(m,'oak',W+.03,.022,D+.02,0,H-.011,0,WJ,.005);h0=.10
    for s in(-1,1):b_(m,'oak',.022,H-.02,D,s*(W/2-.011),(H-.02)/2,0,WJ,.003)
    b_(m,'oak',W-.06,.045,.018,0,.060,D/2-.02,WJ,.004);f_(m,'oak',W-.04,H-h0,.010,0,(H+h0)/2-.01,-D/2+.010,WJ);f_(m,'oak',W-.04,.014,D-.02,0,h0,0,WJ);nx,ny=6,6;w=(W-.05)/nx;h=(H-.03-h0)/ny
    b_(m,'oak',W-.045,H-h0-.03,.006,0,(H+h0)/2-.01,D/2-.030,WD,0)
    for i in range(nx):
        for j in range(ny):
            if o and (i,j) in((1,3),(4,2),(2,5)):b_(m,'oak',w-.01,h-.01,.0065,-W/2+.025+w*(i+.5),h0+.008+h*(j+.5),D/2-.0295,SN,0)
            k=.15 if o and (i,j) in((1,3),(4,2),(2,5)) else 0;x=-W/2+.025+w*(i+.5);y=h0+.010+h*j;draw1(m,w-.010,h-.012,x,y,D/2-.012,k,(.44+.03*((i*7+j*3)%3),.27,.145),.24)
            if k:[S(m,'matte',.016,(x-.035+.035*(q%3),y+.034,D/2+.02+.035*(q//3)),[OC,RO,SG][(i+j)%3],1,8) for q in range(6)]
    return m
def war(o=0):   # a wardrobe behind four leaves of lattice and paper
    m=M();W,D,H=1.50,.58,2.05;box_(m,W,H-.10,D,.08,WA);b_(m,'oak',W-.03,.08,D-.05,0,.04,-.01,WJ,0);b_(m,'oak',W+.05,.045,D+.04,0,H-.005,.005,WA,.010);h=H-.10-.05;w=(W-.05)/4
    b_(m,'oak',.018,h,D-.05,0,.08+(H-.10)/2,-.02,WA,0);zf=D/2-.004
    for i in range(4):
        s=-1 if i%2==0 else 1;x=-W/2+.025+w*(i+(0 if s<0 else 1));leaf1(m,w-.005,h,x+s*-.002,.105,zf,s,o and i in(0,1,2,3),WA,lt=0,ang=1.62)
    if o:
        rod(m,'brass',(-W/2+.03,H-.32,-.02),(-.01,H-.32,-.02),.010,BZ,10)
        for i in range(8):x=-W/2+.10+.08*i;C=[IG,CR,RO,SG,OC,GY_,PK,SK_][i];BW(m,'linen',.045,.88,.40,(x,H-.82,-.02),C,r=.018,seg=1,puff=.006);T(m,'steel',[(x,H-.38,-.02),(x,H-.33,-.02),(x,H-.315,-.005)],.0025,5,IR)
        for j,y in enumerate((.12,.55,.95,1.35)):
            if j:f_(m,'oak',W/2-.04,.016,D-.06,W/4-.004,y-.012,-.02,IN)
            quilt_(m,W/4,y,-.03,.58,.44,[[CR,SG],[RO,CR],[IG,PK],[OC,CR]][j],3,.085)
    return m
def bks():   # a bookcase of thin boards with a closed foot
    m=M();W,D,H=1.00,.30,1.92;box_(m,W,H-.06,D,.06,WJ,.022);b_(m,'oak',W-.04,.06,D-.04,0,.03,0,WD,0);b_(m,'oak',W+.03,.024,D+.02,0,H+.005,0,WJ,.005)
    for y in(.44,.82,1.20,1.58):b_(m,'oak',W-.04,.020,D-.02,0,y,0,WA,0)
    h=.35;[leaf1(m,(W-.05)/2,h-.012,s*((W-.05)/2),.086,D/2-.012,s,0,WJ,WL) for s in(-1,1)];return m
# ---- kitchen
def kitu(k,o=0):
    m=M();W,H,D=.90,.90,.60;C=(1,1,1);P='gloss';TP=(.34,.34,.33);zf=D/2-.012;w=W/2
    b_(m,'black',W-.02,.09,D-.08,0,.045,-.03,SN,0);[b_(m,P,.022,H-.13,D-.02,s*(W/2-.011),(H-.13)/2+.09,-.01,C,.002) for s in(-1,1)];b_(m,P,W-.03,.016,D-.03,0,.10,-.01,CR,0);b_(m,P,W-.03,H-.14,.010,0,(H+.05)/2,-D/2+.010,CR,0)
    def fr(s,h):   # a plain leaf with a strip of upright bars near the top
        d=M();c=-s*(w-.010)/2;e=.045
        for q in(-1,1):b_(d,P,e,h,.020,c+q*((w-.010)/2-e/2),h/2,0,C,.003);b_(d,P,w-.010-2*e,e,.020,c,h/2+q*(h/2-e/2),0,C,.003)
        f_(d,P,w-.010-2*e+.004,h-2*e+.004,.010,c,h/2,-.002,(.95,.95,.94));[b_(d,P,.008,h-2*e,.010,c-(w-.10)/2+(w-.10)*i/9,h/2,.005,C,0) for i in range(1,9)];T(d,'steel',[(-s*(w-.032),h*.62,.010),(-s*(w-.032),h*.62,.030),(-s*(w-.032),h*.62+.12,.030),(-s*(w-.032),h*.62+.12,.010)],.005,7,IR);m.merge(d,(s*(W/2-.007),.106,zf),s*1.8 if o else 0)
    if k==0:
        b_(m,'limest',W,.036,D+.03,0,H-.018,.015,TP,.004);b_(m,P,W-.04,.012,D-.06,0,.46,-.03,CR,0)
        for q in(-1,1):
            z=.22 if o and q>0 else 0;b_(m,P,w-.012,.150,.020,q*w/2,.770,zf+z,C,.003);T(m,'steel',[(q*w/2-.06,.80,zf+z+.010),(q*w/2-.06,.80,zf+z+.030),(q*w/2+.06,.80,zf+z+.030),(q*w/2+.06,.80,zf+z+.010)],.005,7,IR)
            if z:[f_(m,P,.012,.11,.34,q*w/2+e*(w/2-.02),.770,zf+z-.18,CR) for e in(-1,1)];f_(m,P,w-.04,.010,.34,q*w/2,.72,zf+z-.18,CR);[rod(m,'steel',(q*w/2-.10+.04*i,.735,zf+.01),(q*w/2-.10+.04*i,.735,zf+.19),.005,(.6,.6,.58),6) for i in range(6)]
            fr(q,.575)
        if o:L(m,'limest',[(0,0),(.09,0),(.12,.05),(.115,.11),(.10,.11),(.10,.05),(.075,.015),(0,.015)],(-.22,.466,-.04),(.05,.05,.05),26);[bowl(m,'ceramic',.07,.06,.10+.0,.466+.030*i,-.04,CE) for i in range(3)];[bowl(m,'brass',.06,.05,.28,.466+.026*i,-.04,BZ) for i in range(3)];cy(m,'steel',.14,.17,(-.20,.110,-.04),(.62,.63,.62),28);ring(m,'steel',.14,.006,(-.20,.28,-.04),(.7,.7,.7),28,0,6);[cy(m,'matte',.055,.15,(.14+.14*i,.110,-.04),[ON2,RO][i],20) for i in range(2)]
    else:
        a,b=.27,.19;zb=.045;_sb(m,'steel',a,b,zb,H,.20,(.62,.63,.63))
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2+.03),(a,W/2,-D/2,D/2+.03),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2+.03)):b_(m,'limest',x1-x0,.036,z1-z0,(x0+x1)/2,H-.018,(z0+z1)/2,TP,0)
        b_(m,P,W-.03,.16,.016,0,H-.125,zf,C,.003);z=-D/2+.07;cy(m,'steel',.022,.03,(0,H,z),(.60,.61,.61),18);T(m,'steel',[(0,H+.02,z),(0,H+.26,z),(0,H+.33,z+.05),(0,H+.33,z+.13),(0,H+.27,z+.17)],.0115,10,(.60,.61,.61));rod(m,'steel',(.022,H+.06,z),(.085,H+.085,z),.006,(.60,.61,.61),8)
        for s in(-1,1):fr(s,H-.325)
        if o:T(m,'plas',[(0,.69,.04),(0,.50,.04),(.03,.42,-.02),(0,.40,-.14),(0,.40,-.27)],.020,8,(.86,.86,.84));cy(m,'plas',.12,.24,(-.26,.112,-.05),SG,26);b_(m,'plas',.16,.20,.15,.25,.212,0,CR,.02)
    return m
def hang(o=0,W=.90,h=.70,D=.30):   # a wall cupboard with lattice doors
    m=M();C=(1,1,1);P='gloss';z0=D/2
    for s in(-1,1):b_(m,P,.020,h,D,s*(W/2-.010),0,z0,C,.002);b_(m,P,W,.020,D,0,s*(h/2-.010),z0,C,.002)
    b_(m,P,W-.02,h-.02,.008,0,0,.006,CR,0);b_(m,P,W-.04,.014,D-.05,0,0,z0-.02,CR,0)
    for s in(-1,1):leaf1(m,W/2-.006,h-.030,s*(W/2-.004),-h/2+.015,D+.001,s,o,C,lt=1,mat=P,ang=1.8)
    for i in range(5):bowl(m,'ceramic',.062,.050,-.33+.165*i,.010,z0-.02,[CE,WH,CE,WH,CE][i]);bowl(m,'ceramic',.062,.050,-.33+.165*i,.036,z0-.02,[CE,WH,CE,WH,CE][i])
    for i in range(6):cy(m,'ceramic',.10,.010,(-.24,-h/2+.022+.011*i,z0-.02),[WH,CE][i%2],28)
    for i in range(4):cy(m,'ceramic',.040,.075,(.02+.10*i,-h/2+.021,z0-.02),[WH,CE,WH,CE][i],18)
    return m
# ---- light
def pen():   # a hanging lamp: paper round a frame of thin wood, wider below
    m=M();cy(m,'oak',.055,.020,(0,-.020,0),WA,20);rod(m,'black',(0,-.02,0),(0,-.42,0),.004,SN,6);n=8;a=np.arange(n)*2*pi/n+pi/8
    R0,R1,y0,y1=.13,.23,-.42,-.68;L(m,'shade',[(R1-.008,y1),(R0-.006,y0)],(0,0,0),(.95,.90,.78),8);S(m,'glow',.045,(0,-.56,0),(1,.86,.62),1,14)
    for t in a:rod(m,'oak',(R0*cos(t),y0,R0*sin(t)),(R1*cos(t),y1,R1*sin(t)),.007,WA,6)
    for r,y in((R0,y0),(.18,-.55),(R1,y1)):[rod(m,'oak',(r*cos(t),y,r*sin(t)),(r*cos(t+2*pi/n),y,r*sin(t+2*pi/n)),.006 if y!=-.55 else .004,WA,6) for t in a]
    [rod(m,'oak',(0,y0,0),(R0*cos(t),y0,R0*sin(t)),.004,WA,5) for t in a[::2]];return m
def cei(W=.46):   # close to the ceiling: a square box of lattice and paper
    m=M();h=.10;b_(m,'oak',W,.016,W,0,-.008,0,WA,0)
    for s in(-1,1):b_(m,'oak',W,h,.018,0,-h/2,s*(W/2-.009),WA,.003);b_(m,'oak',.018,h,W,s*(W/2-.009),-h/2,0,WA,.003)
    f_(m,'glow',W-.04,.004,W-.04,0,-h+.014,0,(1,.90,.72));[b_(m,'oak',.008,.012,W-.03,x,-h+.006,0,WA,0) for x in np.linspace(-W/2,W/2,8)[1:-1]];[b_(m,'oak',W-.03,.012,.008,0,-h+.006,z,WA,0) for z in(-.14,-.02,.02,.14)];return m
def box_l(m,w,h,y0,C=WA):   # a paper lantern in a square frame
    f=.014
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',f,h,f,s*(w/2-f/2),y0+h/2,q*(w/2-f/2),C,.002)
    for y in(y0+f/2,y0+h-f/2):
        for s in(-1,1):b_(m,'oak',w,f,f,0,y,s*(w/2-f/2),C,.002);b_(m,'oak',f,f,w,s*(w/2-f/2),y,0,C,.002)
    for s in(-1,1):
        f_(m,'shade',w-2*f,h-2*f,.003,0,y0+h/2,s*(w/2-.012),(.95,.90,.78));o=M();f_(o,'shade',w-2*f,h-2*f,.003,0,0,0,(.95,.90,.78));m.merge(o,(s*(w/2-.012),y0+h/2,0),pi/2)
        for u in(-1,1):b_(m,'oak',.006,h-2*f,.008,u*w/6,y0+h/2,s*(w/2-.006),C,0);b_(m,'oak',.008,h-2*f,.006,s*(w/2-.006),y0+h/2,u*w/6,C,0)
        for v in(.25,.5,.75):b_(m,'oak',w-2*f,.006,.008,0,y0+h*v,s*(w/2-.006),C,0);b_(m,'oak',.008,.006,w-2*f,s*(w/2-.006),y0+h*v,0,C,0)
    S(m,'glow',.034,(0,y0+h*.45,0),(1,.86,.62),1.3,12)
def flo():
    m=M();[b_(m,'oak',.026,.34,.026,s*.13,.17,q*.13,WJ,.004) for s in(-1,1) for q in(-1,1)];b_(m,'oak',.25,.014,.25,0,.14,0,WJ,.002);b_(m,'oak',.30,.020,.30,0,.335,0,WJ,.004);box_l(m,.27,.66,.345);return m
def lmp():
    m=M();b_(m,'oak',.20,.018,.20,0,.025,0,WJ,.004);[b_(m,'oak',.022,.018,.022,s*.08,.009,q*.08,WJ,.002) for s in(-1,1) for q in(-1,1)];box_l(m,.17,.27,.034);return m
def sco():   # a flat wall lamp of lattice and paper. origin at the wall
    m=M();b_(m,'oak',.20,.34,.012,0,0,.006,WJ,.003)
    for s in(-1,1):b_(m,'oak',.014,.34,.075,s*.093,0,.045,WA,.002);b_(m,'oak',.20,.014,.075,0,s*.163,.045,WA,.002);f_(m,'shade',.004,.31,.06,s*.084,0,.042,(.95,.90,.78)) if 0 else None
    f_(m,'shade',.17,.31,.003,0,0,.074,(.95,.90,.78));S(m,'glow',.026,(0,-.02,.040),(1,.86,.62),1.5,12);[b_(m,'oak',.006,.32,.008,x,0,.080,WA,0) for x in(-.045,0,.045)];[b_(m,'oak',.18,.006,.008,0,y,.080,WA,0) for y in(-.10,-.085,0,.085,.10)];return m
def owl():   # a black iron lantern with milky glass beside a gate. origin at the wall
    m=M();b_(m,'steel',.10,.16,.012,0,.06,.006,IR,.004);T(m,'steel',[(0,.10,.01),(0,.135,.06),(0,.135,.115)],.008,8,IR);rod(m,'steel',(0,.135,.115),(0,.10,.115),.005,IR,6);z=.115
    L(m,'steel',[(0,.115),(.018,.105),(.10,.068),(.100,.060),(0,.062)],(0,0,z),IR,8);f_(m,'glow',.085,.15,.085,0,-.018,z,(1,.88,.66));b_(m,'steel',.115,.012,.115,0,-.100,z,IR,.003)
    for s in(-1,1):
        for q in(-1,1):b_(m,'steel',.010,.165,.010,s*.048,-.018,z+q*.048,IR,0)
        b_(m,'steel',.10,.006,.006,0,.005,z+s*.048,IR,0);b_(m,'steel',.006,.006,.10,s*.048,.005,z,IR,0)
    return m
# ---- music and games
def gay():   # a zither of twelve strings, each over its own small bridge, lying on two low stands
    m=M();W=1.50;n=13;X=np.linspace(-W/2,W/2,n)
    for i in range(n-1):
        x=(X[i]+X[i+1])/2
        for j in range(5):a=-.5+.25*j;b_(m,'oak',W/(n-1)+.001,.012,.052,x,.155+.022*cos(a*2.2)+.0,.105*(a*2)*.92,(.46,.27,.13),0)
    for s in(-1,1):b_(m,'oak',W,.050,.014,0,.138,s*.108,WJ,.004);b_(m,'oak',.030,.055,.225,s*(W/2-.006),.148,0,WD,.006);b_(m,'oak',.05,.11,.25,s*(W/2-.28),.055,0,WJ,.006)
    b_(m,'oak',W-.02,.010,.21,0,.116,0,WJ,0);b_(m,'oak',.014,.016,.20,-W/2+.10,.188,0,WD,.002);b_(m,'oak',.014,.014,.20,W/2-.13,.186,0,WD,.002)
    for i in range(12):
        z=-.085+.170*i/11;x=.46-.75*i/11;y=.168+.018*(1-(z/.1)**2)
        for s in(-1,1):rod(m,'oak',(x,y+.045,z),(x+s*.0,y,z+s*.007),.0032,WD,5)
        for a,b in(((-W/2+.10,.197,z*.96),(x,y+.048,z)),((x,y+.048,z),(W/2-.13,.194,z))):rod(m,'matte',a,b,.0011,(.84,.79,.66),4)
        T(m,'matte',[(W/2-.06,.178,z),(W/2-.03,.190,z),(W/2+.008,.165,z)],.0022,5,IG)
    return m
def jng():   # an hourglass drum: two cups joined at a narrow waist, a skin over each end, laced with cord, on a low stand
    m=M();o=M();L(o,'gloss',[(.0,-.235),(.150,-.235),(.160,-.16),(.115,-.06),(.046,-.016),(.046,.016),(.115,.06),(.160,.16),(.150,.235),(0,.235)],(0,0,0),(.42,.075,.050),36)
    for s in(-1,1):cy(o,'leather',.205,.006,(0,s*.243-.003,0),(.88,.80,.64),40);ring(o,'steel',.205,.0055,(0,s*.243,0),IR,40,0,7)
    k=10
    for i in range(k):
        a=2*pi*i/k;b=2*pi*(i+.5)/k;c=2*pi*(i+1)/k;rod(o,'matte',(.207*cos(a),.243,.207*sin(a)),(.207*cos(b),-.243,.207*sin(b)),.0036,(.80,.73,.58),6);rod(o,'matte',(.207*cos(b),-.243,.207*sin(b)),(.207*cos(c),.243,.207*sin(c)),.0036,(.80,.73,.58),6);b_(o,'leather',.018,.060,.008,.196*cos((a+b)/2),.12,.196*sin((a+b)/2),RO,.002)
    m.merge(o,(0,.30,0),0,1,0,pi/2)
    for s in(-1,1):rod(m,'oak',(s*.10,.012,-.15),(s*.10,.17,.10),.011,WJ,8);rod(m,'oak',(s*.10,.012,.15),(s*.10,.17,-.10),.011,WJ,8)
    for z in(-.14,.14):rod(m,'oak',(-.12,.02,z),(.12,.02,z),.009,WJ,8)
    rod(m,'bamboo',(.30,.008,-.10),(.30,.008,.22),.005,(.62,.48,.26),7);return m
def yut():   # four sticks, flat on one side, and a cloth board with a ring and a cross of stations
    m=M();f_(m,'linen',.50,.004,.50,0,.002,0,CR);P=[(-.19+.076*i,-.19) for i in range(6)];Q=P+[(z,x) for x,z in P]+[(x,.19) for x,_ in P]+[(.19,z) for z,_ in P];Q=sorted({(round(x,3),round(z,3)) for x,z in Q}|{(round(s*.19*k/3,3),round(e*.19*k/3,3)) for k in(0,1,2) for s in(-1,1) for e in(-1,1)})
    for x,z in Q:big=abs(abs(x)-abs(z))<.002 and abs(x) in(0,.19);cy(m,'matte',.021 if big else .013,.0018,(x,.004,z),RO if big else IG,18)
    for i,(x,z,a,up) in enumerate(((.36,-.10,.3,1),(.42,.02,-.5,0),(.34,.10,.9,1),(.45,.14,-.1,1))):
        o=M();n=9;[b_(o,'oak',.17,.006,.0072,0,.003+.0125*sin(pi*(j+.5)/n)*.5,-.0145+.029*(j+.5)/n,WL,0) for j in range(n)] if 0 else None;rod(o,'oak',(-.085,.012,0),(.085,.012,0),.0135,WL,12);f_(o,'oak',.165,.003,.020,0,.0265,0,IN) if up else [b_(o,'black',.022,.0015,.003,-.05+.05*q,.0258,0,SN,0) for q in range(3)];m.merge(o,(x,0,z),a)
    for i in range(4):cy(m,'gloss',.012,.008,(-.03+.03*i,.0,.30),RO,16);cy(m,'gloss',.012,.008,(-.03+.03*i,.0,.335),IG,16)
    return m
def bad():   # a thick board on four feet with a grid of lines, black and white stones, two bowls
    m=M();W=.45;b_(m,'oak',W,.13,W+.02,0,.145,0,(.78,.56,.28),.006);[cy(m,'oak',.030,.085,(s*.16,0,q*.17),(.60,.40,.18),16) for s in(-1,1) for q in(-1,1)];y=.2112
    for i in range(19):u=-.198+.396*i/18;f_(m,'matte',.0016,.0008,.398,u,y,0,SN) if 0 else b_(m,'matte',.0016,.0008,.398,u,y,0,SN,0);b_(m,'matte',.398,.0008,.0016,0,y+.0002,u,SN,0)
    for i in(3,9,15):[cy(m,'matte',.0038,.001,(-.198+.022*i,y,-.198+.022*j),SN,10) for j in(3,9,15)]
    for k,(i,j) in enumerate(((3,3),(15,3),(3,15),(15,15),(9,3),(5,2),(2,5),(13,2),(16,6),(10,9),(8,10),(9,11),(4,9),(6,16),(14,12),(11,8))):S(m,'gloss',.0102,(-.198+.022*i,y+.004,-.198+.022*j),SN if k%2==0 else WH,.45,12)
    for s,C in((-1,SN),(1,WH)):
        x=s*.33;L(m,'oak',[(0,0),(.045,0),(.072,.035),(.066,.075),(.058,.075),(.062,.036),(.040,.010),(0,.010)],(x,0,.10),WJ,24);rs=np.random.RandomState(3+s);[S(m,'gloss',.0102,(x+.045*sqrt(q)*cos(t),.058,.10+.045*sqrt(q)*sin(t)),C,.45,8) for q,t in rs.rand(16,2)*(1,2*pi)]
    return m
def gon():   # five small stones for tossing and catching, and a little drawstring bag
    m=M();rs=np.random.RandomState(5)
    for i,(x,z) in enumerate(((0,0),(.045,.02),(.03,-.04),(-.035,.035),(-.04,-.02))):S(m,'gloss',.0125,(x,.011,z),[RO,OC,SG,IG,PK][i],.85,12)
    BW(m,'linen',.085,.075,.060,(.13,.040,-.01),SG,r=.030,seg=2,puff=.010);BW(m,'linen',.050,.030,.040,(.13,.088,-.01),SG,r=.010,seg=1);rod(m,'matte',(.10,.075,.012),(.16,.075,.012),.003,RO,6);return m
def jeg():   # a weighted tuft of paper strips to keep in the air with the foot
    m=M();cy(m,'steel',.019,.007,(0,0,0),(.62,.52,.30),20);rs=np.random.RandomState(4);P=[];D=[];N=[]
    for C in(RO,CR,IG,OC):
        a=rs.rand(9)*2*pi;leaf_(m,[np.array((0,.008,0.))]*9,[np.array((cos(t)*.45,1,sin(t)*.45)) for t in a],[np.array((-sin(t),0,cos(t))) for t in a],.13,.016,[C]*9)
    return m
def sea():   # the jumping seesaw: a long plank over a roll of straw; one stands on each end
    m=M();o=M();cy(o,'rattan',.16,.62,(0,-.31,0),(.72,.56,.30),28);[ring(o,'jute',.161,.009,(0,y,0),(.50,.36,.18),28,0,6) for y in(-.20,0,.20)];m.merge(o,(0,.16,0),0,1,pi/2,0);o=M();b_(o,'oak',3.0,.045,.36,0,0,0,WL,.010);[b_(o,'oak',.06,.030,.34,s*1.1,-.035,0,WA,.004) for s in(-1,1)];[b_(o,'linen',.34,.008,.33,s*1.28,.026,0,RO,.003) for s in(-1,1)];m.merge(o,(0,.345,0),0,1,0,.205);return m
def kte():   # a shield-shaped paper kite with a round hole in the middle, and its reel. origin: wall, middle
    m=M();W,H=.42,.54;n=20;z=.012;a=np.linspace(0,2*pi,41);r=.072
    def half(s):   # the sheet, with the round opening left free
        P=[];
        for t in np.linspace(-pi/2,pi/2,17):c,si=cos(t)*s,sin(t);k=min(W/2/max(abs(c),1e-6),H/2/max(abs(si),1e-6));P.append(((r*c,r*si),(k*c,k*si)))
        return P
    for s in(-1,1):
        Q=half(s)
        for (p,q),(u,v) in zip(Q,Q[1:]):
            V=np.array([(*p,z),(*q,z),(*v,z),(*u,z)],float);up=(V[:,1].mean()>0.14);C=IG if up and s<0 else RO if up else CR;F=np.array([(0,1,2),(0,2,3)]);nn=np.cross(V[1]-V[0],V[2]-V[0])[2]
            F=F if nn>0 else F[:,::-1];m.add('paper',V,F,np.zeros((4,2)),np.array([C]*4),np.tile((0,0,1.),(4,1)));m.add('paper',V,F[:,::-1],np.zeros((4,2)),np.array([C]*4),np.tile((0,0,-1.),(4,1)))
    for p,q in(((-W/2,H/2),(W/2,-H/2)),((W/2,H/2),(-W/2,-H/2)),((0,H/2),(0,-H/2)),((-W/2,H/2),(W/2,H/2))):rod(m,'bamboo',(*p,z+.005),(*q,z+.005),.0035,(.70,.55,.30),6)
    [rod(m,'paper',(s*W/2,-H/2,z),(s*(W/2+.03),-H/2-.22,z+.01),.005,RO,5) for s in(-1,1)]
    return m
# ---- yard
JAR=[(0,0),(.30,0),(.34,.05),(.46,.30),(.50,.55),(.47,.78),(.38,.93),(.36,.96),(.40,1.0),(.37,1.0),(.34,.95),(0,.93)]
def jar_(m,x,z,h,y=0,C=ON,n=32):
    L(m,'gloss',[(r*h,y+v*h) for r,v in JAR],(x,0,z),C,n);L(m,'gloss',[(.42*h,y+.965*h),(.43*h,y+.99*h),(.40*h,y+1.03*h),(.12*h,y+1.10*h),(.11*h,y+1.15*h),(0,y+1.155*h)],(x,0,z),tuple(np.array(C)*1.25),n);ring(m,'gloss',.497*h,.006,(x,y+.62*h,z),tuple(np.array(C)*1.4),n,0,6)
def jar():m=M();jar_(m,0,0,.60);return m
def jrs():   # a low terrace of stone with nine jars, big ones behind
    m=M();rs=np.random.RandomState(8);W,D=2.0,1.15
    for j in range(3):
        for i in range(6):b_(m,'limest',W/6-.008,.14,D/3-.008,-W/2+W/6*(i+.5),.07,-D/2+D/3*(j+.5),(.42+.06*rs.rand(),.41+.05*rs.rand(),.38+.05*rs.rand()),.010)
    for x,z,h,C in((-.68,-.28,.62,ON),(-.06,-.30,.66,ON2),(.60,-.27,.60,ON),(-.80,.17,.34,ON2),(-.42,.20,.38,ON),(.02,.20,.34,ON),(.40,.19,.36,ON2),(.76,.20,.32,ON),(.24,.44,.20,ON2),(-.18,.44,.20,ON)):jar_(m,x,z,h,.14,C,26)
    return m
def pyg():   # a wide wooden platform to sit, eat and nap on in the open
    m=M();W,D,H=1.80,1.20,.40;n=9
    for i in range(n):b_(m,'oak',W,.030,D/n-.008,0,H-.015,-D/2+D/n*(i+.5),WL if i%2 else (.47,.30,.17),.004)
    for s in(-1,1):b_(m,'oak',W-.06,.080,.050,0,H-.070,s*(D/2-.05),WA,.005);b_(m,'oak',.050,.080,D-.10,s*(W/2-.05),H-.070,0,WA,.005);[b_(m,'oak',.075,H-.03,.075,s*(W/2-.07),(H-.03)/2,q*(D/2-.07),WA,.008) for q in(-1,1)]
    return m
# ---- pictures, cloth and small things
def scr():   # a folding screen of six leaves, each a painted shelf of books, vases and fruit
    m=M();w,h=.44,1.55;rs=np.random.RandomState(21);B=[RO,IG,SG,OC,PK,GY_,SK_,(.30,.17,.34)];x=-3*w*cos(.30);z0=0
    for i in range(6):
        o=M();a=.30*(1 if i%2 else -1);b_(o,'gloss',w-.004,h,.016,0,h/2,0,WD,.003);f_(o,'paper',w-.05,h-.16,.003,0,h/2+.02,.0095,(.80,.73,.57));f_(o,'paper',w-.05,.085,.003,0,.065,.0095,IG)
        Y=[.13,.13+.34+.06*(i%2),.13+.70+.05*((i+1)%2),.13+1.05,h-.07];L_=(w-.05)/2
        for k,y in enumerate(Y):b_(o,'paper',w-.05,.014,.002,0,y,.0118,(.44,.20,.10),0)
        for s in(-1,1):b_(o,'paper',.012,h-.20,.002,s*(L_-.006),h/2+.03,.0118,(.44,.20,.10),0)
        for k in range(4):
            y=Y[k]+.007;H=Y[k+1]-Y[k]-.014;c=(-1)**(i+k)*.055;b_(o,'paper',.008,H,.002,c*1.0,y+H/2,.0118,(.44,.20,.10),0)
            for s in(-1,1):
                xa,xb=(-L_+.018,c-.010) if s<0 else (c+.010,L_-.018);W=xb-xa;xm=(xa+xb)/2;t=(i*3+k*2+(s>0))%5;z=.0125
                if t in(0,3):   # a pile of books lying
                    n=rs.randint(4,8);hh=min(.030,H*.8/n);[b_(o,'paper',W*(.72+.2*rs.rand()),hh-.004,.0022,xm,y+hh*(q+.5),z,B[rs.randint(8)],0) for q in range(n)]
                elif t==1:   # a vase with a branch
                    r=min(W*.28,.045);P=[(0,0),(r*.6,0),(r,r*1.1),(r*.5,r*2.0),(r*.62,r*2.3)];Q=[(xm+p,y+v) for p,v in P]+[(xm-p,y+v) for p,v in P[::-1]];poly(o,Q,z+.0012,CE if rs.rand()<.5 else WH);yy=y+r*2.3
                    for q in range(3):e=(q-1)*.35;l=min(.14,(H-r*2.3)*.8);b=(xm+l*sin(e),yy+l*cos(e));rod(o,'paper',(xm,yy,z),(b[0],b[1],z),.0016,(.24,.13,.06),4);[poly(o,[(b[0]*u+xm*(1-u)+.009*cos(t_),b[1]*u+yy*(1-u)+.009*sin(t_)) for t_ in np.arange(6)*pi/3],z+.0016+.0003*q,[RO,PK][q%2]) for u in(.55,.8,1)]
                elif t==2:   # a bowl of round fruit
                    r=min(W*.38,.062);poly(o,[(xm-r,y+r*.75),(xm-r*.55,y+.004),(xm+r*.55,y+.004),(xm+r,y+r*.75)],z+.0016,SK_);[poly(o,[(xm+u*r+r*.30*cos(t_),y+r*(.95+v)+r*.30*sin(t_)) for t_ in np.arange(10)*pi/5],z+.0008+.0002*q,OC if q%2 else (.74,.27,.07)) for q,(u,v) in enumerate(((-.55,0),(0,0),(.55,0),(-.28,.46),(.28,.46)))]
                else:   # rolls of paper in a pot, brushes
                    r=min(W*.30,.045);[b_(o,'paper',.013,min(.17,H*.72)+.02*q,.0020,xm+(q-1)*.019,y+.04+min(.17,H*.72)/2,z,[CR,(.24,.13,.06),CR][q],0) for q in range(3)];b_(o,'paper',2*r,.085,.0024,xm,y+.0425,z+.001,SG,0)
        m.merge(o,(x+w/2*cos(a),0,z0-(w/2)*sin(a)),a);x+=w*cos(a);z0-=w*sin(a)
    return m
def poly(m,Q,z,C,mat='paper'):   # a flat shape facing forward
    Q=[(float(x),float(y)) for x,y in Q];a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(Q,Q[1:]+Q[:1]));Q=Q if a>0 else Q[::-1];V=np.array([(x,y,z) for x,y in Q]);F=np.array([(0,i,i+1) for i in range(1,len(Q)-1)]);m.add(mat,V,F,np.zeros((len(V),2)),np.array([C]*len(V),float),np.tile((0,0,1.),(len(V),1)))
def pat():   # a hanging sewn from leftover cloth: unequal pieces with fine seams. origin: wall, middle
    m=M();W,H=.95,1.15;rs=np.random.RandomState(12);C=[(.72,.66,.52),(.50,.62,.60),(.78,.50,.42),(.84,.80,.68),(.40,.50,.62),(.74,.62,.34),(.62,.44,.52),(.55,.62,.44)];R_=[]
    def cut(x0,x1,y0,y1,d):
        if d==0 or (x1-x0<.20 and y1-y0<.20):R_.append((x0,x1,y0,y1));return
        t=.34+.32*rs.rand()
        if (x1-x0)>(y1-y0)*(.8+.4*rs.rand()):c=x0+(x1-x0)*t;cut(x0,c,y0,y1,d-1);cut(c,x1,y0,y1,d-1)
        else:c=y0+(y1-y0)*t;cut(x0,x1,y0,c,d-1);cut(x0,x1,c,y1,d-1)
    cut(-W/2,W/2,-H/2,H/2-.05,5);last=None
    for i,(a,b,c,d) in enumerate(R_):k=rs.randint(8);k=(k+1)%8 if k==last else k;last=k;b_(m,'linen',b-a+.001,d-c+.001,.004,(a+b)/2,(c+d)/2,.014,C[k],0);b_(m,'linen',b-a,.004,.0052,(a+b)/2,c,.0145,(.60,.56,.48),0);b_(m,'linen',.004,d-c,.0052,a,(c+d)/2,.0145,(.60,.56,.48),0)
    rod(m,'bamboo',(-W/2-.05,H/2-.02,.022),(W/2+.05,H/2-.02,.022),.012,(.62,.48,.27),10);[b_(m,'linen',.05,.07,.004,x,H/2-.045,.022,C[i%8],0) for i,x in enumerate(np.linspace(-W/2+.06,W/2-.06,6))];return m
def cel():   # a tall vase with full shoulders in blue-green glaze
    m=M();L(m,'gloss',[(0,0),(.055,0),(.058,.03),(.070,.14),(.100,.24),(.112,.30),(.098,.355),(.050,.385),(.030,.395),(.030,.415),(.042,.425),(.036,.428),(.022,.415),(0,.40)],(0,0,0),CE,40)
    for k in range(6):a=2*pi*k/6;[S(m,'gloss',.007,(.106*cos(a+q*.10),.265+.018*(q%2),.106*sin(a+q*.10)),WH,1,7) for q in(-1,0,1)] if 0 else None
    for y,r in((.05,.0605),(.345,.1035)):ring(m,'gloss',r,.0022,(0,y,0),WH,40,0,5)
    return m
def mon():   # a big round white jar, a little uneven, as if two bowls had been joined
    m=M();a=np.linspace(-1.18,1.18,15);P=[(0,0),(.082,0),(.085,.016)]+[(.205*cos(t)+.006*sin(3*t),.205+.195*sin(t)) for t in a]+[(.082,.405),(.086,.425),(.078,.425),(.070,.40),(0,.38)];L(m,'gloss',P,(0,0,0),(.88,.87,.83),44);return m
def teas():
    m=M();b_(m,'oak',.46,.018,.28,0,.012,0,WJ,.005);[b_(m,'oak',.46,.018,.010,0,.026,s*.135,WJ,.002) for s in(-1,1)];x=-.11;y=.021;L(m,'gloss',[(0,y),(.036,y),(.060,y+.030),(.060,y+.055),(.036,y+.082),(0,y+.082)],(x,0,-.02),CE,28);L(m,'gloss',[(.034,y+.080),(.030,y+.092),(.008,y+.098),(.011,y+.108),(0,y+.112)],(x,0,-.02),CE,24);T(m,'gloss',[(x+.050,y+.030,-.02),(x+.082,y+.050,-.02),(x+.098,y+.078,-.02)],.008,8,CE);rod(m,'gloss',(x,y+.05,.030),(x-.02,y+.065,.105),.009,CE,10)
    for i,(a,z) in enumerate(((.03,.05),(.12,.05),(.03,-.05),(.12,-.05))):cy(m,'oak',.036,.005,(a,y,z),WL,20);bowl(m,'gloss',.032,.034,a,y+.005,z,CE,.004,22);cy(m,'gloss',.024,.002,(a,y+.029,z),(.55,.50,.16),18)
    bowl(m,'gloss',.042,.040,-.185,y,.06,CE,.004,22);return m
def dsh():   # a tray of small dishes around a bowl of rice and a bowl of soup
    m=M();b_(m,'gloss',.60,.016,.40,0,.010,0,(.20,.055,.030),.006);[b_(m,'gloss',.60,.022,.010,0,.022,s*.196,(.20,.055,.030),.002) for s in(-1,1)];[b_(m,'gloss',.010,.022,.40,s*.296,.022,0,(.20,.055,.030),.002) for s in(-1,1)];y=.018;rs=np.random.RandomState(2)
    bowl(m,'brass',.060,.060,-.10,y,.105,BZ,.004);S(m,'matte',.050,(-.10,y+.050,.105),(.90,.88,.80),.50,16);bowl(m,'brass',.065,.060,.06,y,.105,BZ,.004);cy(m,'gloss',.056,.003,(.06,y+.046,.105),(.42,.20,.06),22);[b_(m,'matte',.016,.012,.016,.06+.03*cos(q*1.9),y+.052,.105+.03*sin(q*1.9),CR,.002) for q in range(5)]
    F=[('matte',(.66,.10,.035)),('leafm',(.07,.24,.05)),('matte',(.80,.72,.42)),('matte',(.33,.17,.07)),('leafm',(.16,.30,.08)),('matte',(.78,.36,.10)),('matte',(.84,.80,.66))]
    for i,(x,z) in enumerate(((-.22,.02),(-.11,-.02),(0,-.03),(.11,-.02),(.22,.02),(-.09,-.125),(.09,-.125))):
        bowl(m,'ceramic',.048,.024,x,y,z,WH,.004,22);mt,C=F[i];[b_(m,mt,.020+.014*rs.rand(),.008,.010,x+.022*cos(q*2.4)*sqrt(q/9),y+.018+.0035*(q%3),z+.022*sin(q*2.4)*sqrt(q/9),tuple(np.array(C)*(.8+.4*rs.rand())),.002) for q in range(10)]
    rod(m,'steel',(.20,y+.006,.05),(.215,y+.006,.18),.0030,(.66,.66,.64),6);rod(m,'steel',(.212,y+.006,.05),(.222,y+.006,.18),.0030,(.66,.66,.64),6);rod(m,'steel',(.245,y+.006,.09),(.25,y+.006,.18),.0035,(.66,.66,.64),6);S(m,'steel',.016,(.243,y+.006,.072),(.66,.66,.64),.3,12);return m
def pot_():   # a hot stone bowl of rice under colored vegetables and an egg, on a wooden stand
    m=M();cy(m,'oak',.115,.018,(0,0,0),WJ,28);L(m,'matte',[(0,.018),(.075,.018),(.098,.050),(.098,.095),(.088,.095),(.086,.055),(0,.050)],(0,0,0),(.045,.045,.047),34);cy(m,'matte',.088,.030,(0,.050,0),(.88,.86,.78),30);rs=np.random.RandomState(6);C=[(.80,.30,.05),(.06,.22,.05),(.42,.20,.08),(.86,.82,.66),(.14,.30,.08),(.30,.14,.07)]
    for i in range(6):
        for q in range(9):a=(i+.15+.7*rs.rand())*pi/3;r=.034+.042*rs.rand();o=M();b_(o,'matte',.034,.006,.006,0,0,0,tuple(np.array(C[i])*(.8+.4*rs.rand())),.002);m.merge(o,(r*cos(a),.083+.004*(q%3),r*sin(a)),-a+rs.rand()*.5)
    cy(m,'gloss',.030,.006,(0,.088,0),(.92,.91,.86),22);S(m,'gloss',.014,(0,.095,0),(.90,.50,.05),.6,14);return m
# ---- a door: sliding leaves of paper on wooden lattice, with a wooden foot
def _mun(o,s,g,c,H):lat(o,g,H,c,0,0,(1,1,1),2,.052,.034,mat='gloss');lat(o,g,H,c,0,-.0005,(1,1,1),2,.052,.030,pap=0,mat='gloss') if 0 else None;[plate_(o,c+s*(g/2-.026),.95,z*.017 if z>0 else -.021,.016) for z in(1,-1)];f_(o,'paper',g-.10,H*.66,.002,c,H*.62,-.012,PA_)
def dmun(j,op):
    W=(.92,1.62,2.72)[j];H=2.10;m=M();n=(1,2,4)[j];w=W/n
    if n==1:_mun(m,1,W-.004,0+(-W*.86 if op else 0),H);return m
    for i in range(n):
        s=-1 if i<n/2 else 1;x=-W/2+w*(i+.5);z=(.020 if n==4 and i in(1,2) else -.020 if n==4 else 0);o=M();_mun(o,-s,w-.002,0,H)
        if op:x+=s*(w*.86 if n==2 else w*1.72 if i in(1,2) else w*.80)
        m.merge(o,(x,0,z))
    return m
S_='Seoul hanok';_h='korean hanok seoul';_1=['#ffffff'];_w=['#ffffff','#c9a57e','#7a5b45'];_l=['#3f5a78','#b9473c','#6d8a5c','#d9a441','#e9e3d4','#8a5f7d','#4a4f55'];_p=['#f0ece2','#8fa39a','#c9b48e','#5f7184','#3d4a44','#8a6a4c']
add12(S_,'Seating',[('hi_cus','Floor cushion with a dark edge','pillow low '+_h,cus,_l),('hi_flc','Legless floor chair','low reading '+_h,flc,_l),('hi_sof','Low sofa with a back of bars','couch settee living '+_h,sof,_l),('hi_arm','Low armchair with a back of bars','lounge reading '+_h,lambda:sof(1),_l),('hi_din','Dining chair with a barred back','kitchen desk side '+_h,chr_,_l)])
add12(S_,'Tables',[('hi_tab','Dining table with curled feet','kitchen '+_h,din,_w),('hi_sob','Small twelve-sided tray table','soban meal low floor '+_h,sob,_1),('hi_dsk','Low desk with curled ends','writing study floor '+_h,dsk,_w),('hi_tea','Long low tea table','coffee living '+_h,tea,_w),('hi_nst','Nightstand with a drawer','bedside table '+_h,nst,_w)])
add12(S_,'Beds',[('hi_yo','Floor bedding for two','quilt mat double warm floor '+_h,yo,_l),('hi_yos','Floor bedding for one','quilt mat single guest warm floor '+_h,lambda:yo(.95),_l),('hi_bed','Low bed with a lattice headboard','double bedroom '+_h,bed,_l),('hi_sgl','Low single bed with a lattice headboard','twin child guest bedroom '+_h,lambda:bed(.98),_l)])
add12(S_,'Storage',[('hi_ban','Blanket chest with a folding front','bandaji iron clothes '+_h,ban,_1),('hi_non','Two stacked clothes cupboards','nong chest wardrobe '+_h,non,_1),('hi_mun','Long low chest for paper','mungap console study cabinet '+_h,mun,_w),('hi_shv','Open display shelves on thin posts','bookshelf study '+_h,shv,_w),('hi_chs','Chest of thirty-six small drawers','craft sewing tea seeds '+_h,chs,_1),('hi_war','Wardrobe with paper doors','closet clothes armoire '+_h,war,_w),('hi_bks','Bookcase with a closed foot','library books shelves '+_h,bks,_w)])
add12(S_,'Kitchen',[('hi_kit','Kitchen cabinet with barred doors','counter base drawers '+_h,lambda:kitu(0),_p),('hi_snk','Sink cabinet with barred doors','kitchen sink '+_h,lambda:kitu(1),_p)])
add12(S_,'Kitchen',[('hi_hng','Wall cupboard with lattice doors','kitchen hanging cabinet bowls '+_h,hang,_p)],'w')
add12(S_,'Lamps',[('hi_pen','Paper pendant in a wooden frame','hanging dining hall '+_h,pen,_1),('hi_cei','Square lattice ceiling lamp','flush paper '+_h,cei,_w)],'c')
add12(S_,'Lamps',[('hi_flo','Tall paper lantern for the floor','standing reading bedroom '+_h,flo,_w),('hi_lmp','Small paper lantern','table bedside desk '+_h,lmp,_w)])
add12(S_,'Lamps',[('hi_sco','Flat paper wall lamp','sconce hall bathroom '+_h,sco,_w),('hi_owl','Iron gate lantern with milky glass','outdoor porch wall '+_h,owl,_1)],'w')
add12(S_,'Music',[('hi_gay','Twelve-string zither on stands','gayageum strings instrument '+_h,gay,_1),('hi_jng','Hourglass drum on a stand','janggu percussion instrument '+_h,jng,_1)])
add12(S_,'Play',[('hi_yut','Yut: four sticks and a board','game throwing board family '+_h,yut,_1),('hi_bad','Thick board with black and white stones','baduk go game strategy '+_h,bad,_1),('hi_gon','Five tossing stones and a bag','gonggi jacks game '+_h,gon,_1),('hi_jeg','Paper shuttlecock for kicking','jegi foot game '+_h,jeg,_1)])
add12(S_,'Outdoor sports',[('hi_sea','Jumping seesaw over a straw roll','neolttwigi yard standing plank '+_h,sea,_1)])
add12(S_,'Outdoors',[('hi_jar','Big brown glazed jar with a lid','onggi kimchi soy sauce storage '+_h,jar,_1),('hi_jrs','Stone terrace with ten jars','jangdokdae onggi kimchi soy sauce yard '+_h,jrs,_1),('hi_pyg','Wooden platform for sitting outside','pyeongsang deck daybed yard court '+_h,pyg,_w)])
add12(S_,'Wall art',[('hi_scr','Folding screen of painted bookshelves','room divider six panels still life '+_h,scr,_1)])
add12(S_,'Wall art',[('hi_pat','Patchwork cloth hanging','jogakbo sewn textile '+_h,pat,_1),('hi_kte','Paper kite with a round hole','shield kite '+_h,kte,_1)],'w')
add12(S_,'Little things',[('hi_cel','Blue-green glazed vase','celadon ceramic '+_h,cel,_1),('hi_mon','Big round white jar','moon jar porcelain vase '+_h,mon,_1)])
add12(S_,'Dishes',[('hi_tea2','Tea set with a side handle','teapot cups tray '+_h,teas,_1)])
add12(S_,'Food',[('hi_dsh','Tray of rice, soup and seven side dishes','banchan kimchi dinner meal '+_h,dsh,_1),('hi_bib','Hot stone bowl of rice and vegetables','bibimbap egg dinner '+_h,pot_,_1)])
LAMP.update(hi_pen=(-.56,1.5),hi_cei=(-.12,1.3),hi_flo=(.62,1.1),hi_lmp=(.55,.7),hi_sco=(.5,.7),hi_owl=(.42,.9))
KIT2+=KIT12[K147:]
for _j,_x in enumerate(('','w','q')):
    for _o in(0,1):KIT2.append(('drmun'+_x+('_o' if _o else ''),'Sliding paper door on wooden lattice' if not(_j or _o) else '','hanji shoji korean hanok doorway door' if not(_j or _o) else '','d','Doors',lambda _j=_j,_o=_o:dmun(_j,_o),['#94765a','#6a4b38','#3c2c24','#c9ab82','#e9e3d4']))
import opener
for _i,_f in dict(hi_dsk=dsk,hi_nst=nst,hi_ban=ban,hi_non=non,hi_mun=mun,hi_chs=chs,hi_war=war,hi_kit=lambda o:kitu(0,o),hi_snk=lambda o:kitu(1,o),hi_hng=hang).items():opener.OWN[_i]=lambda _f=_f:_f(1)
