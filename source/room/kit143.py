"""Furniture and things for a teak house on posts in the river plain of Thailand: everyday pieces of today, our own designs, nothing from a shrine or a palace."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K143=len(KIT12);_cy0=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=24,rx=0,rz=0):return _cy0(m,mat,r,h,(c[0],c[1]+h/2,c[2]),C,n=n,rx=rx,rz=rz)   # stands on its height
_tk=['#ffffff','#c98a55','#8a5a3a','#5a3524','#e2b582'];_cs=['#ffffff','#5f8fa0','#c96a55','#d9b04a','#7f9f6a','#a87a9a'];_ck=['#ffffff','#e08a7a','#8fc0a0','#e8c46a','#b59ad0']
TK=(.33,.155,.062);TX=(.20,.088,.036);BR=(.80,.55,.18);BB=(.66,.47,.22);BD=(.48,.31,.12);RE=(.62,.48,.24);IR=(.05,.05,.055);WH=(.90,.90,.87);CE=(.46,.62,.50);CD=(.33,.50,.40);CL=(.45,.18,.085);GL=(.16,.075,.03);GR=(.30,.30,.31);SS=(.78,.79,.80);RD=(.55,.07,.05);GN=(.05,.24,.12);YE=(.82,.55,.07);BU=(.06,.16,.42);PK=(.78,.25,.42)
def leg(m,x,z,h,sx,sz,r=.040,C=TK):   # a leg that swells out at the knee and curls in to a small foot
    k=r*.75;T(m,'oak',[(x,h,z),(x+sx*k*.9,h*.74,z+sz*k*.9),(x+sx*k*.5,h*.42,z+sz*k*.5),(x-sx*k*.2,h*.16,z-sz*k*.2),(x+sx*k*.5,r*.62,z+sz*k*.5)],r,9,C);cy(m,'oak',r*.9,r*.5,(x+sx*k*.5,0,z+sz*k*.5),C,n=12)
def apron(m,W,D,y,h=.07,C=TK):   # boards under the edge, cut in a long low wave
    for s in(-1,1):
        b_(m,'oak',W,h*.55,.022,0,y-h*.28,s*D/2,C,.003);b_(m,'oak',.022,h*.55,D,s*W/2,y-h*.28,0,C,.003)
        for al,L_ in((1,W),(0,D)):
            n=max(3,round(L_/.16))
            for i in range(n):
                u=-L_/2+L_*(i+.5)/n;e=abs(2*(i+.5)/n-1);f=h*(.34+.55*e**2);b_(m,'oak',*((L_/n+.001,f,.018) if al else (.018,f,L_/n+.001)),*((u,y-h*.5-f/2,s*D/2) if al else (s*W/2,y-h*.5-f/2,u)),C,0)
def lf(m,p,d,l,w,C):   # one pointed leaf from p toward d
    d=np.array(d,float);d/=np.linalg.norm(d);n=np.cross(np.cross(d,(0,1,.01)),d);leaf_(m,[np.array(p,float)],[d],[n/np.linalg.norm(n)],l,w,[C])
def deck(W=1.90,D=1.20,h=.38,C=TK):   # a low broad platform to sit, eat and nap on
    m=M();n=round(D/.15)
    for i in range(n):b_(m,'oak',W,.032,D/n-.003,0,h-.016,-D/2+D*(i+.5)/n,tuple(c*(1+.05*(i%3-1)) for c in C),.005)
    apron(m,W-.05,D-.05,h-.032,.09,C)
    for a in(-1,1):
        for b in(-1,1):leg(m,a*(W/2-.075),b*(D/2-.075),h-.03,a,b,.052,C)
    return m
def khr():   # a platform of split bamboo on a frame of poles
    m=M();W,D,h=2.0,1.30,.46
    for a in(-1,0,1):
        for b in(-1,1):rod(m,'bamboo',(a*(W/2-.12),0,b*(D/2-.10)),(a*(W/2-.12),h-.05,b*(D/2-.10)),.034,BB,12)
        rod(m,'bamboo',(a*(W/2-.12),h-.085,-D/2-.02),(a*(W/2-.12),h-.085,D/2+.02),.028,BB,10);rod(m,'bamboo',(a*(W/2-.12),.15,-D/2+.10),(a*(W/2-.12),.15,D/2-.10),.020,BD,8)
    for b in(-1,0,1):rod(m,'bamboo',(-W/2,h-.038,b*(D/2-.10)),(W/2,h-.038,b*(D/2-.10)),.024,BB,10)
    n=44
    for i in range(n):b_(m,'bamboo',W/n-.007,.011,D+.02*((i*7)%3-1),-W/2+W*(i+.5)/n,h-.006,0,tuple(c*(.90+.07*((i*5)%4)) for c in BB),0)
    for z in(-D/2+.16,0,D/2-.16):b_(m,'bamboo',W,.007,.020,0,h+.0035,z,BD,0)
    return m
def wedge(m,x,y,z,W,a,h,C,S_,ry=0,rx=0):   # the cushion of three sides, its ends patched in little squares
    o=M();P=[(-a/2,0),(a/2,0),(0,h)]
    for (p0,q0),(p1,q1) in zip(P,P[1:]+P[:1]):
        L_=hypot(p1-p0,q1-q0);b=M();BW(b,'cotton',W-.02,.030,L_-.02,(0,0,0),C,r=.014,seg=1.2,puff=.014);v=atan2(q1-q0,p1-p0);
        if q0!=q1:
            for e in(-.26,0,.26):
                for d_,w_,c_ in((-.016,.006,S_),(0,.016,YE),(.016,.006,S_)):b_(b,'cotton',W-.05,.0325,w_,0,0,(e*L_+d_),c_,0)
        o.merge(b,(0,(q0+q1)/2+(.018 if q0==q1 else -.012*cos(v)),(p0+p1)/2),0,1,-v)
    for s in(-1,1):
        for i in range(5):
            w=a*(1-(i+.5)/5)-.03;k=max(1,round(w/.075))
            for j in range(k):b_(o,'cotton',.012,h/5-.003,w/k-.003,s*(W/2-.012),h*(i+.5)/5,-w/2+w*(j+.5)/k,(S_ if (i+j)%2 else YE),.002)
        for (p0,q0),(p1,q1) in zip(P,P[1:]+P[:1]):rod(o,'cord',(s*(W/2-.010),q0+.010,p0*.97),(s*(W/2-.010),q1+.010 if q1<h else q1-.004,p1*.97),.008,S_,6)
    m.merge(o,(x,y,z),ry,1,rx)
def tri():m=M();wedge(m,0,0,0,.50,.36,.33,(.85,.85,.85),RD);return m
def mat3():   # the same cushion with a mat in three parts that folds out from it
    m=M();L_=.56;w=.58
    for i in range(3):
        z=.10+L_*(i+.5);BW(m,'cotton',w,.070,L_-.012,(0,.035,z-.62),(.85,.85,.85),r=.03,seg=1.2,puff=.010)
        for s in(-1,1):b_(m,'cotton',.045,.073,L_-.05,s*(w/2-.07),.0365,z-.62,YE,0);b_(m,'cotton',.014,.075,L_-.05,s*(w/2-.07),.0375,z-.62,RD,0)
    wedge(m,0,.0,-.70,w,.42,.40,(.85,.85,.85),RD);return m
def reed():   # a mat of dyed reed
    m=M();W,D=1.90,1.25;b_(m,'rattan',W,.008,D,0,.004,0,RE,0);C=(RD,GN,(.10,.05,.06),YE)
    for i,(z,w,c) in enumerate(((.52,.05,0),(.44,.020,3),(.38,.050,1),(.28,.018,0),(.20,.05,2),(.06,.10,0),(.0,.03,3))):
        for s in((-1,1) if z else(1,)):b_(m,'rattan',W-.006,.0095,w,0,.00475,s*z,C[c],0)
    for i in range(11):
        x=-W/2+W*(i+.5)/11
        for s in(-1,1):o=M();b_(o,'rattan',.055,.0105,.055,0,.00525,0,C[1+i%2],0);m.merge(o,(x,0,s*.30),pi/4)
    for s in(-1,1):b_(m,'cotton',.022,.011,D+.01,s*W/2,.0055,0,GN,0)
    return m
def low():   # a low table to sit round on the floor
    m=M();W,D,h=1.10,.70,.34;b_(m,'oak',W,.030,D,0,h-.015,0,TK,.010);b_(m,'oak',W-.14,.004,D-.14,0,h+.001,0,TX,0);b_(m,'oak',W-.16,.004,D-.16,0,h+.0025,0,TK,0);apron(m,W-.05,D-.05,h-.03,.08)
    for a in(-1,1):
        for b in(-1,1):leg(m,a*(W/2-.07),b*(D/2-.07),h-.03,a,b,.042)
    return m
def din():
    m=M();W,D,h=1.70,.88,.75
    for i in range(5):b_(m,'oak',W,.034,D/5-.003,0,h-.017,-D/2+D*(i+.5)/5,tuple(c*(1+.06*(i%3-1)) for c in TK),.005)
    for a in(-1,1):
        for b in(-1,1):b_(m,'oak',.075,h-.03,.075,a*(W/2-.09),(h-.03)/2,b*(D/2-.08),TK,.008)
        b_(m,'oak',.045,.09,D-.20,a*(W/2-.09),h-.085,0,TK,.004);b_(m,'oak',.045,.05,D-.20,a*(W/2-.09),.16,0,TK,.006)
    for b in(-1,1):b_(m,'oak',W-.20,.09,.030,0,h-.085,b*(D/2-.08),TK,.004)
    b_(m,'oak',W-.18,.055,.045,0,.16,0,TK,.006);return m
def slatb(m,w,y0,y1,z0,z1,n,C=TK,r=.011):   # an upright of slats that leans back
    for i in range(n):x=-w/2+w*(i+.5)/n;rod(m,'oak',(x,y0,z0),(x,y1,z1),r,C,8)
def chr_():
    m=M();W,D,ys=.47,.46,.45
    for s in(-1,1):rod(m,'oak',(s*(W/2-.025),0,D/2-.03),(s*(W/2-.025),ys-.01,D/2-.03),.021,TK,10);rod(m,'oak',(s*(W/2-.03),0,-D/2+.02),(s*(W/2-.03),.94,-D/2-.07),.020,TK,10);rod(m,'oak',(s*(W/2-.025),.18,D/2-.03),(s*(W/2-.03),.18,-D/2+.01),.012,TK,8)
    for z in(D/2-.03,-D/2+.01):rod(m,'oak',(-W/2+.03,.24,z),(W/2-.03,.24,z),.012,TK,8)
    b_(m,'oak',W,.032,D,0,ys-.016,0,TK,.012);b=M();b_(b,'oak',W+.02,.085,.026,0,0,0,TK,.010);m.merge(b,(0,.92,-D/2-.066),0,1,-.10);slatb(m,W-.10,ys,.89,-D/2+.02-.02,-D/2-.062,6,r=.008)
    BW(m,'cotton',W-.07,.035,D-.07,(0,ys+.016,0),(.88,.88,.88),r=.016,seg=1.2,puff=.010);return m
def bnc():
    m=M();W,D,h=1.50,.36,.45
    for i in range(2):b_(m,'oak',W,.032,D/2-.004,0,h-.016,(i-.5)*D/2,tuple(c*(1+.05*i) for c in TK),.006)
    for a in(-1,1):
        for b in(-1,1):rod(m,'oak',(a*(W/2-.13),0,b*(D/2-.01)),(a*(W/2-.17),h-.03,b*(D/2-.09)),.024,TK,10)
        rod(m,'oak',(a*(W/2-.145),.14,-D/2+.04),(a*(W/2-.145),.14,D/2-.04),.014,TK,8)
    rod(m,'oak',(-W/2+.145,.14,0),(W/2-.145,.14,0),.014,TK,8);return m
def sofb(W):   # armchair or sofa: a teak frame with slats at back and sides and loose cushions
    m=M();D,ys=.78,.30;f=lambda y:-D/2+.11-.20*(y-ys)
    for s in(-1,1):
        b_(m,'oak',.06,.62,.06,s*(W/2-.03),.31,D/2-.05,TK,.008);rod(m,'oak',(s*(W/2-.03),0,-D/2+.16),(s*(W/2-.03),.84,f(.84)),.028,TK,10);b_(m,'oak',.085,.030,D-.02,s*(W/2-.035),.625,.01,TK,.010);b_(m,'oak',.030,.06,D-.16,s*(W/2-.03),ys-.05,.02,TK,.004)
        for i in range(5):z=-.20+.11*i;rod(m,'oak',(s*(W/2-.03),ys-.03,z),(s*(W/2-.03),.61,z),.010,TK,7)
    b_(m,'oak',W-.06,.07,.030,0,ys-.055,D/2-.05,TK,.004);b_(m,'oak',W-.06,.07,.030,0,ys-.055,-D/2+.16,TK,.004);b_(m,'oak',W-.07,.018,D-.20,0,ys-.012,.03,TX,0);b=M();b_(b,'oak',W,.085,.030,0,0,0,TK,.010);m.merge(b,(0,.84,f(.84)),0,1,-.2);slatb(m,W-.10,ys-.02,.81,f(ys-.02),f(.81),max(6,round(W/.11)),r=.010)
    k=max(1,round((W-.1)/.62));w=(W-.13)/k
    for i in range(k):
        x=-W/2+.065+w*(i+.5);BW(m,'linen',w-.01,.13,D-.20,(x,ys+.063,.04),(.88,.88,.88),r=.04,seg=1.1,puff=.016);o=M();BW(o,'linen',w-.04,.42,.13,(0,0,0),(.88,.88,.88),r=.05,seg=1.1,puff=.022);m.merge(o,(x,ys+.36,f(ys+.36)+.10),0,1,-.2)
    return m
def checks(m,W,L_,y,z,C=(RD,(.86,.84,.78),BU),h=.012,mat='cotton'):   # a checked cotton cloth spread flat
    n=max(3,round(W/.11));k=max(3,round(L_/.11))
    for i in range(n):
        for j in range(k):a,b=i%3,j%3;c=C[1] if a==b else C[0] if (a+b)%3==1 else C[2];b_(m,mat,W/n+.0005,h,L_/k+.0005,-W/2+W*(i+.5)/n,y,z-L_/2+L_*(j+.5)/k,c,0)
def beds(W):   # a low bed: a broad platform, a low head of slats, a white mattress, a checked cloth
    m=M();D=2.02;h=.24;b_(m,'oak',W+.10,.045,D+.08,0,h-.022,0,TK,.012);apron(m,W+.05,D+.03,h-.045,.07)
    for a in(-1,1):
        for b in(-1,1):leg(m,a*(W/2-.02),b*(D/2-.03),h-.04,a,b,.050)
        rod(m,'oak',(a*(W/2+.015),h,-D/2-.005),(a*(W/2+.015),.92,-D/2-.05),.026,TK,10);S(m,'oak',.030,(a*(W/2+.015),.94,-D/2-.052),TK,1,10)
    b_(m,'oak',W+.03,.07,.028,0,.87,-D/2-.046,TK,.010);b_(m,'oak',W,.04,.024,0,.50,-D/2-.024,TK,.006);n=round(W/.105)
    for i in range(n):b_(m,'oak',.036,.36,.012,-W/2+W*(i+.5)/n,.68,-D/2-.036,TK,.003)
    BW(m,'linen',W-.02,.20,D-.06,(0,h+.10,0),WH,r=.05,seg=1.2,puff=.012);BW(m,'cotton',W+.01,.055,D*.66,(0,h+.205,D*.155),(.90,.90,.90),r=.025,seg=1.2,puff=.010);checks(m,W+.02,.62,h+.243,.50,h=.010)
    for s in(-1,1):b_(m,'cotton',.008,.16,.62,s*(W/2+.012),h+.158,.50,RD,0)
    for x in((-W/4,W/4) if W>1.3 else(0,)):o=M();BW(o,'cotton',min(.62,W/2-.06) if W>1.3 else .62,.14,.40,(0,0,0),WH,r=.06,seg=1.2,puff=.03);m.merge(o,(x,h+.275,-D/2+.27),0,1,-.16)
    return m
def net(m,W,H,x,y,z,C=(.72,.74,.73),d=.045):   # wire mesh in a frame
    n=round(W/d);k=round(H/d)
    for i in range(1,n):b_(m,'steel',.003,H,.003,x-W/2+W*i/n,y,z,C,0)
    for j in range(1,k):b_(m,'steel',W,.003,.003,x,y-H/2+H*j/k,z,C,0)
def cup(o=0):   # the food cupboard: wire mesh all round for air, no flies; its feet stand in bowls of water
    m=M();W,D,H=.92,.46,1.42
    for a in(-1,1):
        for b in(-1,1):b_(m,'oak',.045,H-.05,.045,a*(W/2-.023),H/2+.01,b*(D/2-.023),TK,.004);L(m,'gloss',[(0,0),(.055,0),(.082,.045),(.076,.048),(.052,.012),(0,.012)],(a*(W/2-.023),0,b*(D/2-.023)),(.80,.84,.86),20);cy(m,'gloss',.070,.002,(a*(W/2-.023),.034,b*(D/2-.023)),(.50,.66,.70),n=18)
        b_(m,'oak',.022,.04,D-.08,a*(W/2-.022),.88,0,TK,0);b_(m,'oak',.022,.28,D-.08,a*(W/2-.022),.35,0,TK,0);b_(m,'oak',.022,.05,D-.08,a*(W/2-.022),H-.04,0,TK,0);q=M();net(q,D-.09,.84,0,0,0);m.merge(q,(a*(W/2-.020),.95,0),pi/2)
    b_(m,'oak',W+.05,.03,D+.05,0,H+.005,0,TK,.010);b_(m,'oak',W-.08,H-.24,.012,0,H/2+.09,-D/2+.02,TX,0)
    for y in(.21,.53,.88,1.14):b_(m,'oak',W-.05,.020,D-.05,0,y,0,TK,0)
    b_(m,'oak',W-.08,.04,.03,0,.20,D/2-.02,TK,0);b_(m,'oak',W-.08,.04,.03,0,.515,D/2-.02,TK,0)
    for s in(-1,1):
        w=W/2-.048
        for lo,hi,sol in((.225,.49,1),(.54,H-.05,0)):
            d=M();h=hi-lo-.006
            for q in(-1,1):b_(d,'oak',.040,h,.022,q*(w/2-.020),h/2,0,TK,.002);b_(d,'oak',w-.076,.040,.020,0,h/2+q*(h/2-.020),0,TK,0)
            if sol:b_(d,'oak',w-.07,h-.07,.010,0,h/2,0,TK,0);b_(d,'oak',w-.13,h-.13,.014,0,h/2,0,TX,0)
            else:net(d,w-.07,h-.07,0,h/2,0)
            x=-s*(w/2-.020);S(d,'brass',.011,(x,h*.5,.022),BR,1,10);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.047),lo+.003,D/2-.008),s*(1.75 if o else 0))
    for y,L_ in((.54,((-.25,.10,CE),(.0,.085,WH),(.24,.10,CE))),(.89,((-.22,.095,WH),(.06,.075,CE),(.27,.08,WH))),(1.15,((-.2,.08,CE),(.10,.10,WH)))):   # bowls under little covers
        for x,r,C in L_:L(m,'gloss',[(0,0),(r*.5,0),(r*.55,.012),(r*.95,r*.55),(r,r*.62),(r*.92,r*.62),(r*.5,.022),(0,.018)],(x,y+.008,-.02),C,22);L(m,'rattan',[(r*1.04,r*.60),(r*.9,r*.95),(r*.5,r*1.2),(0,r*1.28)],(x,y+.008,-.02),BB,20)
    return m
def war(o=0):   # a teak wardrobe: two doors with upright boards, a drawer across the foot
    m=M();W,D,H=1.20,.58,1.96
    for s in(-1,1):b_(m,'oak',.036,H-.10,D,s*(W/2-.018),.06+(H-.10)/2,0,TK,.004);[b_(m,'oak',.07,.06,.07,s*(W/2-.04),.03,q*(D/2-.04),TK,.008) for q in(-1,1)]
    b_(m,'oak',W-.06,H-.12,.014,0,H/2,-D/2+.01,TX,0);b_(m,'oak',W-.06,.026,D-.02,0,.075,0,TK,0);b_(m,'oak',W-.06,.022,D-.03,0,.335,0,TK,0);b_(m,'oak',W+.07,.045,D+.07,0,H-.022,0,TK,.012);b_(m,'oak',W+.01,.05,D+.01,0,H-.066,0,TX,.004)
    d=M();b_(d,'oak',W-.085,.225,.022,0,0,0,TK,.003);b_(d,'oak',W-.17,.14,.028,0,0,0,TX,.003);b_(d,'oak',W-.185,.125,.031,0,0,0,TK,.003)
    for x in(-.28,.28):b_(d,'brass',.09,.012,.012,x,0,.030,BR,.004)
    if o:b_(d,'oak',W-.11,.012,.42,0,-.09,-.22,TK,0);[b_(d,'oak',.012,.15,.42,s*(W/2-.06),-.025,-.22,TK,0) for s in(-1,1)];[BW(d,'cotton',.30,.10,.32,(-.33+.33*i,-.03,-.2),C,r=.03) for i,C in enumerate((RD,WH,BU))]
    m.merge(d,(0,.205,D/2-.008+(.30 if o else 0)))
    for s in(-1,1):
        d=M();w=W/2-.043;h=H-.46
        for q in(-1,1):b_(d,'oak',.06,h,.024,q*(w/2-.03),h/2,0,TK,.003)
        for y in(.03,h*.42,h-.03):b_(d,'oak',w-.116,.06,.022,0,y,0,TK,0)
        for i in range(4):x=-w/2+.06+(w-.12)*(i+.5)/4;b_(d,'oak',(w-.12)/4-.004,h-.08,.012,x,h/2,0,tuple(c*(.92+.05*(i%2)) for c in TK),.002)
        x=-s*(w/2-.03);b_(d,'brass',.014,.13,.012,x,h*.52,.020,BR,.004);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.041),.355,D/2-.010),s*(1.75 if o else 0))
    if o:
        rod(m,'brass',(-W/2+.04,1.72,0),(W/2-.04,1.72,0),.012,BR,8)
        for i,C in enumerate((WH,CE,BU,YE,RD,(.3,.3,.34))):x=-.42+.165*i;BW(m,'cotton',.055,.84+.09*(i%3),.42,(x,1.65-.42-.045*(i%3),0),C,r=.02,seg=1.2,puff=.01);T(m,'steel',[(x,1.65,0),(x,1.72,0),(x+.01,1.74,0)],.003,5,(.6,.6,.62))
    return m
def chs(o=0):   # a low chest with a lid, for cloth
    m=M();W,D,H=.96,.48,.46
    for s in(-1,1):b_(m,'oak',W,H-.10,.022,0,.06+(H-.10)/2,s*(D/2-.012),TK,.003);b_(m,'oak',.022,H-.10,D-.05,s*(W/2-.012),.06+(H-.10)/2,0,TK,.003);[b_(m,'oak',.055,H-.03,.055,s*(W/2-.018),(H-.03)/2,q*(D/2-.018),TK,.006) for q in(-1,1)]
    b_(m,'oak',W-.03,.016,D-.03,0,.07,0,TX,0);n=7
    for i in range(1,n):b_(m,'oak',.020,H-.20,.010,-W/2+W*i/n,.25,D/2+.002,TK,0)
    for y in(.115,.385):b_(m,'oak',W-.07,.034,.014,0,y,D/2+.003,TK,.002)
    l=M();b_(l,'oak',W+.05,.030,D+.05,0,.015,D/2+.015,TK,.010);b_(l,'brass',.05,.075,.007,0,-.025,D+.040,BR,.002);m.merge(l,(0,H-.035,-D/2-.01),0,1,-1.25 if o else 0)
    if o:[BW(m,'cotton',.27,.09,.34,(-.29+.29*i,H-.12,0),C,r=.03) for i,C in enumerate((PK,YE,GN))]
    return m
def vty():   # a low dressing table: sit on the floor in front of it
    m=M();W,D,h=.80,.38,.36;b_(m,'oak',W,.026,D,0,h-.013,0,TK,.008);b_(m,'oak',W-.05,.13,D-.04,0,h-.09,0,TK,.004);apron(m,W-.05,D-.04,h-.15,.05)
    for a in(-1,1):
        for b in(-1,1):leg(m,a*(W/2-.05),b*(D/2-.05),h-.14,a,b,.032)
        b_(m,'oak',W/2-.06,.095,.012,a*(W/4-.012),h-.09,D/2-.018,TX,.003);S(m,'brass',.010,(a*(W/4-.012),h-.09,D/2-.004),BR,1,10);rod(m,'oak',(a*.245,h,-D/2+.07),(a*.245,h+.54,-D/2+.045),.015,TK,8);S(m,'oak',.020,(a*.245,h+.56,-D/2+.044),TK,1,10)
    o=M();b_(o,'oak',.44,.60,.018,0,0,-.006,TK,.008);b_(o,'mirror',.385,.545,.004,0,0,.006,(.9,.9,.9),0);m.merge(o,(0,h+.345,-D/2+.060),0,1,-.06)
    L(m,'gloss',[(0,0),(.03,0),(.045,.03),(.040,.055),(0,.06)],(-.27,h,.06),CE,20);S(m,'brass',.010,(-.27,h+.065,.06),BR,1,8);b_(m,'oak',.12,.012,.022,.26,h+.006,.07,TX,.004);[b_(m,'oak',.004,.008,.03,.21+.011*i,h+.004,.092,TX,0) for i in range(10)];return m
def sid():   # a small square side table with a shelf for a book
    m=M();W,h=.42,.46;b_(m,'oak',W,.026,W,0,h-.013,0,TK,.008);b_(m,'oak',W-.06,.018,W-.06,0,.15,0,TK,.003);apron(m,W-.06,W-.06,h-.026,.06)
    for a in(-1,1):
        for b in(-1,1):rod(m,'oak',(a*(W/2-.035),0,b*(W/2-.035)),(a*(W/2-.045),h-.02,b*(W/2-.045)),.018,TK,10)
    return m
def dsk():
    m=M();W,D,h=1.20,.58,.75;b_(m,'oak',W,.030,D,0,h-.015,0,TK,.008);b_(m,'oak',W-.06,.11,D-.06,0,h-.085,0,TK,.004)
    for a in(-1,1):
        for b in(-1,1):rod(m,'oak',(a*(W/2-.03),0,b*(D/2-.03)),(a*(W/2-.06),h-.03,b*(D/2-.06)),.024,TK,10)
        b_(m,'oak',W/2-.07,.08,.012,a*(W/4-.015),h-.085,D/2-.028,TX,.003);b_(m,'brass',.08,.010,.012,a*(W/4-.015),h-.085,D/2-.016,BR,.003)
    rod(m,'oak',(-W/2+.04,.20,-D/2+.045),(W/2-.04,.20,-D/2+.045),.013,TK,8);return m
def kit(k,o=0):   # kitchen counters of teak with a top of dark stone; k: 0 doors, 1 a steel sink with two bowls
    m=M();W,H,D=(.90,1.20)[k],.90,.60
    for s in(-1,1):b_(m,'oak',.030,H-.04,D-.02,s*(W/2-.015),(H-.04)/2,-.01,TK,.002)
    b_(m,'oak',W-.05,H-.12,.014,0,(H-.12)/2+.08,-D/2+.012,TX,0);b_(m,'oak',W-.05,.09,.02,0,.045,D/2-.07,TX,0);b_(m,'oak',W-.05,.018,D-.05,0,.10,-.01,TK,0);b_(m,'oak',W-.05,.05,.022,0,H-.065,D/2-.022,TK,0);C=(.10,.10,.11)
    if k==0:b_(m,'granite',W,.035,D+.02,0,H-.0175,.01,C,.004);b_(m,'oak',W-.05,.016,D-.08,0,.48,-.02,TK,0)
    else:
        a,b,zb=.25,.19,.03
        for x0,x1,z0,z1 in((-W/2,-.55,-D/2,D/2+.02),(.55,W/2,-D/2,D/2+.02),(-.55,.55,-D/2,zb-b),(-.55,.55,zb+b,D/2+.02)):b_(m,'granite',x1-x0,.035,z1-z0,(x0+x1)/2,H-.0175,(z0+z1)/2,C,0)
        for x in(-.277,.277):
            bowl_=M()
            for s in(-1,1):b_(bowl_,'steel',.006,.20,2*b,s*(a+.003),-.10,0,SS,0);b_(bowl_,'steel',2*a+.012,.20,.006,0,-.10,s*(b+.000),SS,0)
            b_(bowl_,'steel',2*a+.01,.006,2*b+.01,0,-.20,0,SS,0);cy(bowl_,'steel',.036,.004,(0,-.196,0),(.55,.56,.57),n=18);cy(bowl_,'black',.022,.005,(0,-.196,0),IR,n=14);m.merge(bowl_,(x,H-.002,zb))
        for x in(-.54,0,.54):b_(m,'steel',.050 if x==0 else .030,.005,2*b+.03,x,H+.001,zb,SS,0)
        for s in(-1,1):b_(m,'steel',1.11,.005,.020,0,H+.001,zb+s*(b+.008),SS,0)
        cy(m,'steel',.026,.02,(0,H,-D/2+.07),SS,n=16);T(m,'steel',[(0,H,-D/2+.07),(0,H+.26,-D/2+.07),(.05,H+.31,-D/2+.12),(.15,H+.31,-D/2+.23),(.18,H+.24,-D/2+.26)],.012,8,SS,k=1);rod(m,'steel',(.02,H+.06,-D/2+.07),(.09,H+.085,-D/2+.075),.007,SS,8)
    for s in(-1,1):
        d=M();w=W/2-.034;h=H-.205
        for q in(-1,1):b_(d,'oak',.05,h,.020,q*(w/2-.025),h/2,0,TK,.002);b_(d,'oak',w-.096,.05,.019,0,h/2+q*(h/2-.025),0,TK,0)
        for i in range(9):l=M();b_(l,'oak',w-.10,.062,.007,0,0,0,TK,0);d.merge(l,(0,.085+(h-.17)*i/8,0),0,1,.45)
        x=-s*(w/2-.026);b_(d,'brass',.012,.10,.012,x,h*.72,.018,BR,.003);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.032),.108,D/2-.012),s*(1.75 if o else 0))
    if o:
        if k==0:
            for i,(x,r,C_) in enumerate(((-.26,.11,SS),(.02,.13,IR),(.28,.10,SS))):cy(m,'steel',r,.13,(x,.489,-.05),C_,n=28);cy(m,'steel',r+.006,.008,(x,.619,-.05),C_,n=28);S(m,'black',.016,(x,.640,-.05),IR,1,10)
            for i in range(3):cy(m,'gloss',.085,.10,(-.24+.24*i,.11,-.04),(CE,WH,CE)[i],n=24)
        else:
            T(m,'plas',[(-.277,.69,.03),(-.277,.50,.03),(0,.42,-.02),(.277,.50,.03),(.277,.69,.03)],.020,8,(.86,.86,.84));T(m,'plas',[(0,.42,-.02),(0,.34,-.02),(0,.34,-.28)],.020,8,(.86,.86,.84));cy(m,'plas',.14,.24,(-.38,.11,-.05),(.20,.42,.34),n=24);b_(m,'plas',.20,.20,.16,.36,.21,0,(.20,.42,.70),.02)
    return m
def stv():   # a gas stove with two big burners on a teak cabinet, and a wok on one of them
    m=M();W,D,H=.80,.58,.90
    for s in(-1,1):b_(m,'oak',.030,H-.16,D-.02,s*(W/2-.015),(H-.16)/2,-.01,TK,.002)
    b_(m,'oak',W-.05,H-.20,.014,0,H/2-.04,-D/2+.012,TX,0);b_(m,'oak',W-.05,.018,D-.05,0,.10,-.01,TK,0);b_(m,'oak',W-.05,.09,.02,0,.045,D/2-.07,TX,0);b_(m,'granite',W,.030,D+.02,0,H-.155,.01,(.10,.10,.11),.004)
    cy(m,'paint',.15,.42,(-.19,.112,-.04),(.16,.34,.55),n=28);L(m,'paint',[(0,0),(.15,0),(.13,.05),(.05,.075),(0,.08)],(-.19,.53,-.04),(.16,.34,.55),28);cy(m,'brass',.022,.05,(-.19,.61,-.04),BR,n=12);T(m,'plas',[(-.19,.64,-.02),(-.10,.68,.10),(.05,.66,.0),(.05,.745,-.20)],.008,7,(.70,.25,.10))
    b_(m,'steel',.76,.085,.42,0,H-.095,.02,SS,.010);b_(m,'steel',.72,.006,.38,0,H-.050,.02,(.66,.67,.68),0)
    for x in(-.19,.19):
        cy(m,'black',.062,.014,(x,H-.048,.02),IR,n=24);ring(m,'brass',.046,.0035,(x,H-.030,.02),BR,24,0,6)
        for i in range(4):a=i*pi/2+pi/4;b=M();b_(b,'black',.090,.010,.010,.090,.030,0,IR,0);b_(b,'black',.010,.030,.010,.130,.012,0,IR,0);m.merge(b,(x,H-.046,.02),a)
        cZ(m,'black',.022,.022,x,H-.095,.24,IR,n=18)
    f=lambda r:.16*(r/.18)**2*.62
    L(m,'black',[(0,0)]+[(r,f(r)) for r in(.06,.10,.14,.17,.19)]+[(.184,f(.19))]+[(r,f(r)+.006) for r in(.16,.12,.07)]+[(0,.006)],(.19,H-.012,.02),(.07,.07,.075),36);rod(m,'oak',(.19,H+.10,.20),(.19,H+.15,.38),.013,TX,8);rod(m,'black',(.19,H+.085,.17),(.19,H+.108,.23),.008,IR,8)
    for i in range(26):v=2.4*i;r=.115*sqrt((i+.5)/26);b=M();b_(b,'petal' if i%3 else 'leafm',.030,.010,.016,0,0,0,((.16,.34,.05),(.62,.10,.04),(.75,.52,.16))[i%3],0);m.merge(b,(.19+r*cos(v),H+.012+f(r),.02+r*sin(v)),v,1,.2)
    return m
def mor():   # a mortar and pestle of gray stone, with chilies, garlic and limes beside it
    m=M();L(m,'granite',[(0,0),(.065,0),(.070,.012),(.060,.035),(.085,.075),(.098,.130),(.078,.130),(.060,.080),(.035,.050),(0,.045)],(0,0,0),GR,32);p=M();L(p,'granite',[(0,0),(.018,.004),(.026,.02),(.024,.06),(.015,.10),(.017,.15),(.012,.168),(0,.17)],(0,0,0),GR,18);m.merge(p,(-.01,.055,0),0,1,.0,-.42)
    for i in range(7):a=-.35+.13*i;b=M();T(b,'petal',[(0,.010,0),(.03,.012,0),(.065,.009,.006)],.0065,7,(RD,(.20,.42,.06))[i%3==2]);rod(b,'leafm',(0,.010,0),(-.014,.014,0),.0018,(.10,.25,.05),5);m.merge(b,(.15+.012*(i%3),.0,-.05+.019*i),a+1.2)
    for x,z in((-.15,.03),(-.185,-.02)):S(m,'petal',.026,(x,.025,z),(.28,.48,.08),.95,16)
    for i in range(5):S(m,'matte',.011,(-.13+.02*i,.010,.11+.008*(i%2)),(.86,.82,.72),1.1,10)
    return m
def ste():   # a tall pot with a cone of woven bamboo in it, for sticky rice
    m=M();L(m,'steel',[(0,0),(.085,0),(.105,.03),(.108,.075),(.070,.125),(.060,.145),(.095,.175),(.088,.176),(.050,.145),(0,.140)],(0,0,0),(.80,.81,.82),32);P=[(.022,.125),(.060,.19),(.105,.27),(.150,.35)];L(m,'rattan',P+[(.143,.35),(.098,.27),(.052,.19),(0,.135)],(0,0,0),BB,30)
    for y,r in((.19,.061),(.23,.084),(.27,.106),(.31,.129),(.349,.149)):ring(m,'rattan',r,.0032,(0,y,0),BD,30,0,5)
    for k in range(20):a=2*pi*k/20;rod(m,'rattan',(.030*cos(a),.135,.030*sin(a)),(.151*cos(a+.35),.35,.151*sin(a+.35)),.0022,BD,4)
    for i in range(150):v=2.4*i;r=.128*sqrt((i+.5)/150);S(m,'matte',.0095,(r*cos(v),.318+.022*(1-(r/.125)**2),r*sin(v)),(.93,.92,.88),.6,6)
    return m
def rab():   # a coconut grater to sit on: a little wooden animal with long ears and a toothed blade for a tongue
    m=M();C=(.36,.18,.08)
    o=M();BW(o,'oak',.19,.085,.46,(0,0,0),C,r=.04,seg=1.6,puff=.012);m.merge(o,(0,.185,-.04),0,1,-.05)
    for a in(-1,1):rod(m,'oak',(a*.065,.16,.13),(a*.085,0,.19),.022,C,10);rod(m,'oak',(a*.070,.16,-.20),(a*.095,0,-.27),.026,C,10)
    S(m,'oak',.062,(0,.265,.215),C,.95,18);S(m,'oak',.040,(0,.245,.262),C,.8,14);rod(m,'oak',(0,.20,.16),(0,.25,.21),.046,C,12)
    for a in(-1,1):T(m,'oak',[(a*.025,.30,.20),(a*.035,.37,.16),(a*.040,.43,.10)],.016,8,C);S(m,'black',.008,(a*.042,.283,.252),IR,1,8)
    S(m,'oak',.030,(0,.215,-.285),C,1,12);b_(m,'steel',.016,.010,.10,0,.245,.325,(.62,.62,.64),0);cy(m,'steel',.030,.004,(0,.248,.385),(.70,.70,.72),n=18)
    for k in range(11):a=pi*k/10;b_(m,'steel',.004,.005,.010,.031*cos(a),.250,.385+.031*sin(a),(.75,.75,.77),0)
    L(m,'bark',[(0,0),(.035,.004),(.058,.025),(.062,.05),(.056,.05),(.045,.02),(0,.014)],(.22,0,.30),(.22,.12,.06),22);L(m,'matte',[(.050,.046),(.040,.022),(0,.012)][::-1],(.22,0,.30),(.95,.94,.90),22);return m
def pin(C=(.90,.90,.90)):   # four tins stacked in one frame, to carry a whole meal
    m=M();h=.062;r=.072
    for i in range(4):y=.008+i*(h+.006);cy(m,'enamel',r,h,(0,y,0),C,n=32);ring(m,'enamel',r+.001,.0035,(0,y+h+.001,0),BU,32,0,6)
    L(m,'enamel',[(0,0),(r+.004,0),(r+.002,.010),(r*.6,.024),(0,.028)],(0,.281,0),C,32)
    for s in(-1,1):b_(m,'steel',.005,.315,.016,s*(r+.008),.160,0,SS,.001)
    b_(m,'steel',2*r+.02,.005,.016,0,.0045,0,SS,0);b_(m,'steel',2*r+.016,.005,.016,0,.317,0,SS,0);T(m,'steel',[(-r-.008,.315,0),(-r*.9,.365,0),(-r*.4,.39,0),(r*.4,.39,0),(r*.9,.365,0),(r+.008,.315,0)],.0045,7,SS);rod(m,'oak',(-.032,.390,0),(.032,.390,0),.009,TK,10)
    for k in range(6):   # a small painted flower here and there
        a=2*pi*k/6+.5;f=M()
        for j in range(5):v=2*pi*j/5;cZ(f,'enamel',.0055,.002,.008*cos(v),.008*sin(v),0,PK,n=10)
        cZ(f,'enamel',.004,.003,0,0,0,YE,n=10);m.merge(f,((r+.0006)*sin(a),.040+.068*(k%4),(r+.0006)*cos(a)),a)
    return m
def cel():   # a pale green tea set on a wooden tray
    m=M();b_(m,'oak',.42,.012,.28,0,.006,0,TK,.006);[b_(m,'oak',.42,.022,.010,0,.017,s*.136,TK,.003) for s in(-1,1)];[b_(m,'oak',.010,.022,.27,s*.206,.017,0,TK,.003) for s in(-1,1)]
    L(m,'gloss',[(0,0),(.040,0),(.062,.025),(.070,.055),(.055,.088),(.032,.098),(0,.100)],(-.08,.012,-.02),CE,32);L(m,'gloss',[(0,0),(.030,0),(.022,.010),(.008,.014),(.011,.024),(0,.030)],(-.08,.111,-.02),CD,24);T(m,'gloss',[(-.02,.055,-.02),(.015,.070,-.02),(.035,.105,-.02)],.009,8,CE);T(m,'rattan',[(-.135,.10,-.02),(-.13,.17,-.02),(-.08,.20,-.02),(-.03,.17,-.02),(-.025,.10,-.02)],.006,7,BB)
    for x,z in((.09,.07),(.155,.0),(.09,-.07),(.0,.085)):L(m,'gloss',[(0,0),(.016,0),(.030,.022),(.033,.042),(.029,.042),(.024,.018),(0,.010)],(x,.012,z),CE,22);cy(m,'gloss',.027,.002,(x,.040,z),(.55,.38,.10),n=18)
    return m
def fru():   # mangosteens, rambutans and a cut mango on a dish
    m=M();L(m,'gloss',[(0,0),(.09,0),(.15,.025),(.185,.045),(.180,.050),(.145,.032),(.085,.010),(0,.010)],(0,0,0),CE,36)
    for x,z,y in((-.07,-.04,.050),(-.02,-.085,.050),(-.075,.035,.048),(-.03,-.02,.098)):
        S(m,'petal',.036,(x,y,z),(.16,.035,.07),.92,16);cy(m,'leafm',.007,.006,(x,y+.032,z),(.20,.26,.08),n=8)
        for k in range(4):a=k*pi/2+.4;S(m,'leafm',.012,(x+.014*cos(a),y+.030,z+.014*sin(a)),(.24,.34,.10),.35,8)
    for i,(x,z,y) in enumerate(((.05,-.07,.042),(.095,-.03,.042),(.02,.0,.046),(.06,-.03,.085))):
        S(m,'petal',.024,(x,y,z),(.62,.07,.05),1.12,12)
        for k in range(26):v=2.4*k;c=1-2*(k+.5)/26;s=sqrt(1-c*c);rod(m,'petal',(x+.022*s*cos(v),y+.025*c,z+.022*s*sin(v)),(x+.036*s*cos(v+.2),y+.036*c-.003,z+.036*s*sin(v+.2)),.0014,(.72,.30,.06),4)
    for s in(0,1):o=M();S(o,'petal',.034,(0,.010,0),(.90,.52,.06),.55,16);b_(o,'petal',.060,.002,.030,0,.026,0,(.96,.62,.10),0);m.merge(o,(.035+.068*s,.040,.085-.03*s),.5+s*.5,1.15)
    return m
def cur():   # a shared meal: rice, a green curry, an omelet, a salad, each in its bowl, spoons and forks
    m=M();B=lambda x,z,r,C,F,n,c2:(L(m,'gloss',[(0,0),(r*.5,0),(r*.9,r*.42),(r,r*.52),(r*.94,r*.52),(r*.5,.012),(0,.010)],(x,0,z),C,28),cy(m,'matte',r*.90,.003,(x,r*.42,z),F,n=26),[S(m,'petal',.012,(x+r*.66*sqrt((i+.5)/n)*cos(2.4*i),r*.43,z+r*.66*sqrt((i+.5)/n)*sin(2.4*i)),c2[i%len(c2)],.6,8) for i in range(n)])
    B(-.17,-.06,.105,CE,(.50,.60,.30),14,((.20,.36,.08),(.82,.78,.62),(.62,.10,.05)));B(.08,-.14,.095,WH,(.62,.30,.10),12,((.78,.40,.10),(.20,.36,.08)));B(.20,.06,.10,CE,(.55,.62,.30),16,((.70,.12,.06),(.60,.68,.34),(.85,.70,.30)))
    for x,z in((-.10,.14),(.06,.17)):
        L(m,'gloss',[(0,0),(.07,0),(.105,.012),(.104,.016),(.068,.005),(0,.005)],(x,0,z),WH,28);S(m,'matte',.045,(x-.01,.010,z),(.95,.94,.90),.55,16)
        for d,w in((.075,.016),(.092,.012)):b_(m,'steel',.006,.002,.10,x+d,.017,z+.02,SS,0);S(m,'steel',w*.6,(x+d,.018,z-.035),SS,.25,10)
    return m
def jar(m,x,z,k=1.,lid=1,C=GL,dip=0):
    L(m,'gloss',[(0,0),(.17*k,0),(.235*k,.10*k),(.300*k,.28*k),(.305*k,.42*k),(.250*k,.58*k),(.185*k,.66*k),(.205*k,.70*k),(.215*k,.715*k),(.195*k,.715*k),(.165*k,.66*k),(.16*k,.60*k),(0,.58*k)],(x,0,z),C,40)
    for y,r in((.50,.283),(.60,.238)):ring(m,'gloss',(r-.002)*k,.006*k,(x,y*k,z),(.42,.25,.07),40,0,6)
    for i in range(18):a=2*pi*i/18;S(m,'gloss',.011*k,(x+.266*k*cos(a),.55*k,z+.266*k*sin(a)),(.46,.28,.08),1,7)
    if lid:cy(m,'oak',.235*k,.022,(x,.717*k,z),TK,n=36);b_(m,'oak',.30*k,.025,.05,x,.717*k+.034,z,TK,.006)
    if dip:cy(m,'steel',.062,.05,(x+.07,.717*k+.022,z+.10),SS,n=22);rod(m,'oak',(x+.07,.717*k+.06,z+.15),(x+.03,.717*k+.075,z+.34),.009,TK,8)
def ja1():m=M();jar(m,0,0,1.,1,dip=1);return m
def ja3():m=M();jar(m,-.66,0,1.);jar(m,0,.03,1.05,1,dip=1);jar(m,.64,-.02,.92,1,(.10,.13,.06));return m
def mak():   # a board game like chess: the pawns are flat shells and start one row further in
    m=M();s=.045;b_(m,'oak',8*s+.05,.030,8*s+.05,0,.015,0,TX,.005);b_(m,'oak',8*s+.006,.003,8*s+.006,0,.0305,0,(.50,.28,.12),0)
    for i in range(9):b_(m,'oak',.0018,.001,8*s,-4*s+s*i,.0325,0,TX,0);b_(m,'oak',8*s,.001,.0018,0,.0325,-4*s+s*i,TX,0)
    at=lambda i,j:(-4*s+s*(i+.5),.032,-4*s+s*(j+.5));dome=lambda C,x,y,z,r,h:L(m,'oak',[(0,0),(r,0),(r*.96,h*.25),(r*.55,h*.55),(r*.30,h*.72),(r*.36,h*.80),(r*.16,h*.95),(0,h)],(x,y,z),C,16)
    for q,C in((0,(.72,.52,.28)),(1,(.11,.05,.03))):
        row=0 if q else 7;d=1 if q else -1
        for i in range(8):
            x,y,z=at(i,row+2*d);S(m,'gloss',.014,(x,y+.004,z),(.88,.82,.68) if not q else (.40,.25,.16),.45,12);x,y,z=at(i,row)
            if i in(0,7):cy(m,'oak',.017,.014,(x,y,z),C,n=18);cy(m,'oak',.013,.006,(x,y+.014,z),C,n=18)
            elif i in(1,6):rod(m,'oak',(x,y,z),(x,y+.030,z),.014,C,12,);S(m,'oak',.012,(x,y+.036,z-d*-.006),C,1,10);b=M();BW(b,'oak',.013,.014,.030,(0,0,0),C,r=.005);m.merge(b,(x,y+.041,z+d*.012),0,1,.35*d);[rod(m,'oak',(x+e*.004,y+.046,z-d*.002),(x+e*.005,y+.056,z-d*.004),.0025,C,5) for e in(-1,1)]
            else:k={2:.032,5:.032,3:.046,4:.026}[i] if q==0 else {2:.032,5:.032,4:.046,3:.026}[i];dome(C,x,y,z,.016,k)
    return m
def khi():   # a hammered dulcimer: strings over a flat wooden box, two thin bamboo hammers, a cloth
    m=M();W0,W1_,D=.88,.66,.36;h=.075
    for i in range(8):f=(i+.5)/8;w=W0+(W1_-W0)*f;b_(m,'oak',w,h,D/8+.0006,0,.02+h/2,D/2-D*f,TK if i in(0,7) else (.50,.28,.12),0)
    for s in(-1,1):o=M();b_(o,'oak',.030,h+.014,hypot(D,(W0-W1_)/2)+.012,0,0,0,TX,.004);m.merge(o,(s*(W0+W1_)/4,.02+h/2+.003,0),s*atan2((W0-W1_)/2,D)*1.)
    for s in(-1,1):b_(m,'oak',(W0 if s>0 else W1_)+.02,h+.014,.018,0,.02+h/2+.003,s*(D/2+.004),TX,.004)
    for x,z in((-.3,-.1),(.3,-.1),(-.36,.12),(.36,.12)):cy(m,'black',.014,.02,(x,0,z),IR,n=12)
    y=.02+h
    for x in(-.14,.14):
        for i in range(7):z=-.14+.045*i;L(m,'oak',[(0,0),(.011,0),(.006,.012),(.007,.020),(.004,.026),(0,.026)],(x,y,z),(.80,.72,.52),10)
        b_(m,'oak',.012,.006,.32,x,y+.024,-.005,TX,0)
    for i in range(7):
        z=-.14+.045*i;w=(W0+(W1_-W0)*(D/2-z)/D)/2-.035
        for e in(-.004,0,.004):rod(m,'steel',(-w,y+.010,z+e),(-.14,y+.029,z+e),.0007,(.86,.74,.42),3);rod(m,'steel',(-.14,y+.029,z+e),(w,y+.012,z+e),.0007,(.86,.74,.42),3);rod(m,'steel',(-w,y+.010,z+.022+e),(.14,y+.029,z+.022+e),.0007,(.86,.86,.84),3);rod(m,'steel',(.14,y+.029,z+.022+e),(w,y+.012,z+.022+e),.0007,(.86,.86,.84),3)
        for s in(-1,1):[cy(m,'steel',.0035,.016,(s*(w+.006+.010*(k%2)),y,z-.006+.010*k),SS,n=7) for k in range(3)]
    for x in(-.14,.14):
        for s in(-1,1):b_(m,'gloss',.05,.002,.05,x+s*.0-.0,y+.001,.0,(.85,.75,.45),0) if 0 else None
        L(m,'brass',[(0,0),(.024,0),(.022,.003),(0,.003)],(x*.0+(-.25 if x<0 else .25),y,.06),BR,24)
    for s in(-1,1):T(m,'bamboo',[(s*.10-.02,y+.034,.20),(s*.07-.02,y+.040,.08),(s*.05-.02,y+.046,-.03)],.0028,6,BB);S(m,'bamboo',.007,(s*.05-.02,y+.046,-.035),BB,1,8)
    return m
def khis():   # the same on a low stand
    m=M();b=khi();m.merge(b,(0,.30,0));b_(m,'oak',.78,.020,.34,0,.288,0,TK,.004);apron(m,.72,.30,.28,.05)
    for a in(-1,1):
        for c in(-1,1):leg(m,a*.33,c*.12,.28,a,c,.026)
    return m
def sheet(m,mat,P,C,z=0,t=.0022):   # thin paper cut to an outline, both sides
    P=np.array(P,float);c=P.mean(0);n=len(P)
    for s in(1,-1):
        V=np.c_[np.vstack([c,P]),np.full(n+1,z+s*t/2)];F=np.array([(0,1+i,1+(i+1)%n) for i in range(n)]);a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,2]*s;F[a<0]=F[a<0][:,::-1];m.add(mat,V,F,V[:,:2],C,np.tile((0,0,s*1.),(n+1,1)))
def kt1():   # the big star-shaped kite, five points on a bamboo frame. y up, flat against a wall
    m=M();P=[];z=.022
    O=[(0,.62),(.52,.20),(.34,-.46),(-.34,-.46),(-.52,.20)];R=[]
    def X_(a,b,c,d):
        a,b,c,d=(np.array(q,float) for q in(a,b,c,d));e,f=b-a,d-c;t=((c-a)[0]*f[1]-(c-a)[1]*f[0])/(e[0]*f[1]-e[1]*f[0]);return tuple(a+e*t)
    for i in range(5):R+=[O[i],X_(O[i],O[(i+2)%5],O[(i+1)%5],O[(i+4)%5])]
    for i,p in enumerate(R):
        q=R[(i+1)%10];P.append(p)
        for k in(1,2,3):f=k/4;P.append((p[0]+(q[0]-p[0])*f*(1)+(.0),p[1]+(q[1]-p[1])*f))
    sheet(m,'paper',P,WH,z);B=lambda a,b,r=.0045:rod(m,'bamboo',(*a,z+.005),(*b,z+.005),r,BB,7)
    B((0,.62),R[5],.006);B((.52,.20),(-.34,-.46));B((-.52,.20),(.34,-.46));B((-.52,.20),(.52,.20),.0055);B((0,.62),(.34,-.46));B((0,.62),(-.34,-.46))
    for k in range(-3,4):B((-.10+abs(k)*.004,.10+k*.035),(.10-abs(k)*.004,.10+k*.035),.0016)
    for a in range(10):v=2*pi*a/10;q=M();S(q,'paper',.030,(0,0,0),(RD,(.10,.28,.44))[a%2],.10,10);m.merge(q,(.062*cos(v),.10+.062*sin(v),z+.006),0,1,pi/2)
    for p in(R[0],R[2],R[4],R[6],R[8]):
        for k in(.72,.84):cZ(m,'paper',.018*(1.6-k),.003,p[0]*k,p[1]*k+(.0),z+.004,RD,n=14)
    return m
def kt2():   # the small diamond-shaped kite with a long tail
    m=M();z=.016;sheet(m,'paper',[(0,.34),(.30,.10),(0,-.30),(-.30,.10)],(.90,.90,.90),z);rod(m,'bamboo',(0,.345,z+.004),(0,-.305,z+.004),.004,BB,6);T(m,'bamboo',[(-.30,.10,z+.004),(-.15,.185,z+.004),(0,.21,z+.004),(.15,.185,z+.004),(.30,.10,z+.004)],.0035,6,BB,k=1)
    for s in(-1,1):cZ(m,'paper',.045,.003,s*.11,.07,z+.002,RD,n=24);cZ(m,'paper',.022,.004,s*.11,.07,z+.003,YE,n=18)
    P=[(0,-.30,z)]+[(.05*sin(i*1.15),-.30-.075*i,z) for i in range(1,10)];T(m,'cotton',P,.007,6,WH);return m
def kmk():   # kite making: paper, split bamboo, a pot of paste, scissors, string and a half-finished kite
    m=M();o=M();sheet(o,'paper',[(0,.22),(.19,.06),(0,-.20),(-.19,.06)],YE,.003);rod(o,'bamboo',(0,.225,.006),(0,-.205,.006),.003,BB,6);rod(o,'bamboo',(-.19,.06,.006),(.19,.06,.006),.003,BB,6);m.merge(o,(-.10,.002,0),.3,1,-pi/2)
    for i,C in enumerate((RD,CE,PK,BU)):b_(m,'paper',.20,.0015,.28,.24+.006*i,.001+.0016*i,-.03+.006*i,C,0)
    for i in range(7):rod(m,'bamboo',(-.38,.004+.006*(i%2),.17+.008*i),(.20,.004+.006*(i%2),.19+.008*i-.01*(i%3)),.0035,BB,6)
    L(m,'gloss',[(0,0),(.04,0),(.048,.035),(.044,.035),(.036,.010),(0,.008)],(.22,0,.17),WH,22);cy(m,'matte',.040,.002,(.22,.026,.17),(.94,.93,.88),n=18);rod(m,'bamboo',(.22,.03,.17),(.28,.075,.20),.003,BB,6)
    cX(m,'cord',.030,.09,-.34,.030,-.14,(.86,.80,.62)) if 0 else cy(m,'cord',.032,.075,(-.34,0,-.14),(.86,.80,.62),n=20);cy(m,'oak',.040,.006,(-.34,.075,-.14),TK,n=20)
    for s in(-1,1):ring(m,'plas',.016,.0035,(.06+s*.018,.005,.10),(.60,.08,.06),16,0,6);b=M();b_(b,'steel',.007,.002,.09,0,0,-.045,SS,0);m.merge(b,(.06+s*.008,.006,.088),s*.12)
    return m
def trap(m,R=.17,h=.52,C=BB,n=26):   # a long basket of thin split bamboo, narrow at the neck
    f=lambda t:R*(.50+.55*sin(pi*min(1,.18+.82*t))**1.1)
    for k in range(n):a=2*pi*k/n;T(m,'bamboo',[(f(t)*cos(a),-h*t,f(t)*sin(a)) for t in np.linspace(0,1,7)],.0030,5,C)
    for t in np.linspace(0,1,8):ring(m,'bamboo',f(t),.0035,(0,-h*t,0),BD,n,0,5)
def lmp():   # a hanging lamp woven like a fish trap. origin at the ceiling
    m=M();cy(m,'oak',.055,.022,(0,-.022,0),TK,n=24);rod(m,'cord',(0,-.022,0),(0,-.44,0),.0035,(.16,.12,.08),6);o=M();trap(o);m.merge(o,(0,-.44,0));cy(m,'black',.022,.05,(0,-.51,0),IR,n=14);S(m,'glow',.042,(0,-.58,0),(1,.86,.62),1.1,16);return m
def sml():   # a small one for porches
    m=M();cy(m,'oak',.045,.018,(0,-.018,0),TK,n=20);rod(m,'cord',(0,-.018,0),(0,-.20,0),.003,(.16,.12,.08),6);o=M();trap(o,.115,.26,n=20);m.merge(o,(0,-.20,0));S(m,'glow',.034,(0,-.31,0),(1,.86,.62),1.1,14);return m
def tab():   # a lamp on a pale green jar
    m=M();L(m,'gloss',[(0,0),(.055,0),(.075,.03),(.095,.10),(.085,.17),(.040,.215),(.030,.235),(0,.235)],(0,.012,0),CE,36);cy(m,'oak',.070,.014,(0,0,0),TK,n=28);rod(m,'brass',(0,.245,0),(0,.33,0),.006,BR,8);S(m,'glow',.030,(0,.345,0),(1,.86,.62),1.15,14);L(m,'shade',[(.165,.27),(.105,.46),(.103,.46),(.163,.27)],(0,0,0),(.93,.89,.80),40);ring(m,'oak',.165,.004,(0,.27,0),TK,40,0,6);ring(m,'oak',.105,.004,(0,.46,0),TK,36,0,6);return m
def flo():   # a tall lamp of three bamboo poles with a basket for a shade
    m=M()
    for k in range(3):a=2*pi*k/3+.5;rod(m,'bamboo',(.22*cos(a),0,.22*sin(a)),(.035*cos(a+.5),1.20,.035*sin(a+.5)),.013,BB,9)
    ring(m,'bamboo',.120,.007,(0,.55,0),BD,28,0,6);cy(m,'oak',.055,.02,(0,1.19,0),TK,n=20);S(m,'glow',.042,(0,1.30,0),(1,.86,.62),1.1,16);o=M();trap(o,.165,.40,n=24);m.merge(o,(0,1.20,0),0,1,pi);return m
def wal():   # a wall lantern: a little teak roof over four panes
    m=M();b_(m,'oak',.10,.26,.016,0,0,.008,TK,.004);b_(m,'oak',.030,.030,.10,0,.09,.060,TK,.004);z=.125;b_(m,'oak',.15,.012,.15,0,-.115,z,TK,.003);b_(m,'oak',.13,.012,.13,0,.072,z,TK,.002)
    for a in(-1,1):
        for b in(-1,1):b_(m,'oak',.012,.18,.012,a*.060,-.02,z+b*.060,TK,0)
        b_(m,'shade',.110,.17,.003,0,-.02,z+a*.058,(.95,.90,.78),0);b_(m,'shade',.003,.17,.110,a*.058,-.02,z,(.95,.90,.78),0);o=M();b_(o,'oak',.20,.010,.125,0,0,0,TK,.002);m.merge(o,(0,.108,z+a*.048),0,1,a*.72)
    S(m,'glow',.030,(0,-.02,z),(1,.86,.62),1.1,12);return m
def boa():   # a long narrow teak boat, resting on two trestles until the water comes. bow towards +x
    m=M();Lh=1.95;n=26;w=lambda t:.34*max(0,1-abs(t)**2.6)**.62+.02;k=lambda t:.10+.30*abs(t)**3.2;g=lambda t:.36+.20*abs(t)**2.6;y0=.50
    X=np.linspace(-1,1,n+1);S_=[]
    for t in X:
        W,K_,G_=w(t),k(t),g(t);S_.append([(t*Lh,K_+(G_-K_)*(u**1.7),W*min(1,u*1.25)**.6) for u in np.linspace(0,1,6)])
    S_=np.array(S_)
    for side_ in(-1,1):
        for o_,sg in((0,1),(.018,-1)):   # outside and inside
            V=S_.copy();V[:,:,2]=np.maximum(V[:,:,2]-o_*(1 if 1 else 0),0);V[:,:,1]+=o_*.7*(np.linspace(1,0,6));V[:,:,2]*=side_;N_=V.shape[1];P=V.reshape(-1,3);F=[]
            for i in range(n):
                for j in range(N_-1):a=i*N_+j;F+=[(a,a+1,a+N_),(a+1,a+N_+1,a+N_)]
            F=np.array(F);c=P[F].mean(1);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);ref=np.c_[np.zeros(len(c)),c[:,1]-.60,c[:,2]];bad=(nn*ref).sum(1)*sg<0;F[bad]=F[bad][:,::-1];NN=np.zeros_like(P);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
            for q in range(3):np.add.at(NN,F[:,q],nn)
            NN/=np.maximum(np.linalg.norm(NN,axis=1)[:,None],1e-9);m.add('oak',P+(0,y0,0),F,P[:,:2]*.8,tuple(c_*(1 if sg>0 else 1.15) for c_ in TK),NN)
        T(m,'oak',[(t*Lh,y0+g(t)+.006,side_*w(t)) for t in X[::2]],.014,7,TX)
    for t in(-.42,.0,.44):b_(m,'oak',.17,.020,2*w(t)-.03,t*Lh,y0+g(t)-.09,0,TK,.004)
    for x in(-.95,.95):
        for s in(-1,1):b_(m,'oak',.06,y0+.10,.06,x,(y0+.10)/2,s*.26,TX,.006)
        b_(m,'oak',.07,.06,.62,x,y0+.085,0,TX,.006);b_(m,'oak',.05,.05,.52,x,.18,0,TX,.004)
    rod(m,'oak',(-1.15,y0+.34,.06),(.75,y0+.36,.10),.014,TK,8);o=M();b_(o,'oak',.42,.014,.13,0,0,0,TK,.005);m.merge(o,(.92,y0+.365,.105));return m
def trp():   # fishing baskets of split bamboo
    m=M();a=M();trap(a,.17,.62,n=24);m.merge(a,(-.10,.17,-.33),.25,1,-pi/2);b=M();trap(b,.13,.34,BD,20);m.merge(b,(.26,.34,.05));
    for i in range(3):T(m,'cord',[(.26+.12*cos(a_:=2*i+.3),.34,.05+.12*sin(a_)),(.26,.50,.05)],.003,5,BD)
    return m
def hat():   # a wide hat of palm leaf on a bamboo frame, seen from above, hung flat on the wall: z out
    m=M();R=.215;o=M();L(o,'rattan',[(R,0),(R*.96,.018),(R*.62,.050),(R*.44,.085),(R*.36,.118),(0,.130)],(0,0,0),(.78,.64,.36),44)
    for k in range(28):a=2*pi*k/28;rod(o,'rattan',(R*.97*cos(a),.016,R*.97*sin(a)),(R*.44*cos(a),.086,R*.44*sin(a)),.0016,(.56,.42,.20),4)
    for r,y in((R,.004),(R*.62,.050),(R*.44,.086)):ring(o,'rattan',r,.0035,(0,y,0),(.52,.38,.17),40,0,5)
    m.merge(o,(0,0,.004),0,1,pi/2);return m
def sil():   # three lengths of handwoven cloth on a teak rod. y up, z out
    m=M();rod(m,'oak',(-.66,0,.035),(.66,0,.035),.014,TK,10);[S(m,'oak',.020,(s*.67,0,.035),TK,1,10) for s in(-1,1)];[b_(m,'oak',.03,.06,.035,s*.55,0,.0175,TK,.004) for s in(-1,1)]
    for q,(x,w,h,C,D_) in enumerate(((-.42,.34,1.05,(.36,.04,.10),(YE,PK)),(0,.36,1.16,(.05,.20,.24),(CE,YE)),(.42,.34,1.02,(.20,.07,.26),(PK,YE)))):
        b_(m,'velvet',w,h,.006,x,-h/2,.035+.016,C,0);b_(m,'velvet',w,.16,.006,x,-.08,.035-.018,C,0);b_(m,'velvet',w,.006,.040,x,.015,.035,C,0)
        for y0_,k in((.12,1),(.30,2),(h-.24,3)):
            for e in(0,.072):b_(m,'velvet',w-.002,.008,.0072,x,-y0_-e,.051,D_[0],0)
            for i in range(7):o=M();b_(o,'velvet',.026,.026,.0074,0,0,0,D_[(i+k)%2],0);b_(o,'velvet',.011,.011,.0080,0,0,0,C,0);m.merge(o,(x-w/2+w*(i+.5)/7,-y0_-.036,.051),0,1,0,pi/4)
        for i in range(17):b_(m,'cord',.003,.05,.003,x-w/2+w*(i+.5)/17,-h-.022,.051,D_[0],0)
    return m
def bsk():   # covered baskets
    m=M()
    for x,z,r,h in((-.17,0,.15,.24),(.16,-.03,.115,.18),(.10,.17,.075,.11)):
        L(m,'rattan',[(0,0),(r*.80,0),(r*.96,h*.35),(r,h*.72),(r*.86,h),(0,h)],(x,0,z),RE,28);L(m,'rattan',[(r*.92,0),(r*.90,h*.10),(r*.62,h*.24),(r*.15,h*.30),(0,h*.30)],(x,h*.98,z),(.55,.40,.19),28);S(m,'rattan',r*.13,(x,h*1.30,z),BD,1,10)
        for t in(.12,.40,.68):ring(m,'rattan',r*(.84+.16*sin(t*2.2)),.004,(x,h*t,z),RD if t==.4 else BD,28,0,5)
        for i in range(4):ring(m,'rattan',.007,.002,(x,h*1.30,z),BD,8,0,4) if 0 else None
    return m
def orc():   # orchids hanging in open baskets of teak slats. origin at the ceiling
    m=M()
    for q,(x,y,C) in enumerate(((-.22,-.62,(.62,.20,.55)),(.04,-.44,(.86,.84,.88)),(.27,-.66,(.84,.46,.10)))):
        cy(m,'brass',.008,.01,(x,-.01,0),BR,n=8);[rod(m,'steel',(x,-.01,0),(x+a*.065,y+.05,b*.065),.0011,(.5,.5,.5),4) for a in(-1,1) for b in(-1,1)]
        for k in range(4):
            for s in(-1,1):b_(m,'oak',.17,.014,.014,x,y+.030*k-.02,s*.065,TK,0);b_(m,'oak',.014,.014,.17,x+s*.065,y+.030*k-.005,0,TK,0)
        for i in range(5):b_(m,'oak',.014,.010,.15,x-.055+.0275*i,y-.03,0,TK,0)
        for i in range(12):a=2.4*i;T(m,'bark',[(x+.05*cos(a),y+.02,.05*sin(a)),(x+.10*cos(a),y-.08,.10*sin(a)),(x+.07*cos(a+.3),y-.20-.05*(i%3),.07*sin(a+.3))],.0035,5,(.55,.58,.48))
        for i in range(7):a=2.4*i+q;lf(m,[x,y+.05,0],[cos(a),.55+.1*(i%3),sin(a)],.20,.026,(.13,.30,.06))
        for s in(0,1):
            a=1.1+2.6*s+q;P=[(x,y+.06,0),(x+.10*cos(a),y+.22,.10*sin(a)),(x+.22*cos(a),y+.25,.22*sin(a)),(x+.32*cos(a),y+.15,.32*sin(a))];T(m,'leafm',P,.0028,5,(.20,.32,.08))
            for i in range(7):
                f=.38+.62*i/6;j=min(2,int(f*3));u=f*3-j;p=np.array(P[j])*(1-u)+np.array(P[min(3,j+1)])*u
                for k in range(5):v=2*pi*k/5+.3*i;S(m,'petal',.013,(p[0]+.013*cos(v),p[1]-.008+.013*sin(v),p[2]+.004*(k%2)),C,.55,7)
                S(m,'petal',.006,(p[0],p[1]-.010,p[2]+.010),(.55,.10,.25) if q!=2 else RD,1,6)
    return m
def her():   # a bench of kitchen herbs in pots: basil, lemongrass, chilies, a small lime tree
    m=M();W,D=1.30,.42
    for i in range(3):b_(m,'oak',W,.028,D/3-.008,0,.42,-D/3+D/3*i,TK,.003)
    for s in(-1,1):b_(m,'oak',.05,.41,D-.04,s*(W/2-.12),.205,0,TK,.004)
    def pot(x,z,r,y=.434,C=CL):L(m,'terra',[(0,0),(r*.66,0),(r*.95,r*1.5),(r*1.06,r*1.5),(r*1.06,r*1.72),(r*.92,r*1.72),(r*.88,r*1.45),(0,r*1.45)],(x,y,z),C,24);return y+r*1.45
    y=pot(-.50,0,.085);r_=np.random.RandomState(3)
    for i in range(70):a=2.4*i;e=r_.rand();lf(m,[-.50+.07*e*cos(a),y+.05+.20*r_.rand(),.07*e*sin(a)],[cos(a),.5,sin(a)],.050,.016,(.16,.36+.06*(i%3),.08))
    y=pot(-.20,.01,.095)
    for i in range(34):a=2.4*i;h=.40+.22*r_.rand();T(m,'leafm',[(-.20+.03*cos(a),y,.01+.03*sin(a)),(-.20+.07*cos(a),y+h*.7,.01+.07*sin(a)),(-.20+(.14+.10*(i%3)/2)*cos(a),y+h,.01+(.14+.10*(i%3)/2)*sin(a))],.0045,4,(.34,.48,.18))
    y=pot(.14,0,.085)
    for i in range(44):a=2.4*i;e=sqrt((i+.5)/44);lf(m,[.14+.12*e*cos(a),y+.22-.10*e*e,.12*e*sin(a)],[cos(a),.1,sin(a)],.055,.013,(.13,.32,.07))
    rod(m,'leafm',(.14,y,0),(.14,y+.20,0),.006,(.25,.32,.12),6)
    for i in range(16):a=2.4*i+.5;e=.11*sqrt((i+.5)/16);rod(m,'petal',(.14+e*cos(a),y+.20-.05*(i%2),e*sin(a)),(.14+e*cos(a)*1.1,y+.155-.05*(i%2),e*sin(a)*1.1),.0055,(RD,(.24,.44,.08),(.85,.38,.05))[i%3],6)
    y=pot(.48,0,.11,0.434,(.10,.20,.24));rod(m,'bark',(.48,y,0),(.48,y+.26,0),.010,(.30,.24,.16),7)
    for i in range(110):c=1-2*(i+.5)/110;s=sqrt(1-c*c);a=2.4*i;lf(m,[.48+.15*s*cos(a),y+.38+.13*c,.15*s*sin(a)],[s*cos(a),c+.3,s*sin(a)],.055,.017,(.10,.28,.06))
    for i in range(7):c=.6-1.1*i/7;s=sqrt(1-c*c);a=2.4*i;S(m,'petal',.022,(.48+.175*s*cos(a),y+.37+.13*c,.175*s*sin(a)),(.30,.50,.08),.95,12)
    return m
S_='Thai teak';_h='thai thailand siam teak'
add12(S_,'Beds',[('ta_bed','Low teak bed with a checked cloth','double platform bedroom '+_h,lambda:beds(1.58),_tk),('ta_be1','Single low teak bed','platform bedroom child guest '+_h,lambda:beds(1.0),_tk)])
add12(S_,'Seating',[('ta_day','Broad low teak platform','daybed bench seat sit eat nap '+_h,deck,_tk),('ta_khr','Bamboo platform for the shade','bench seat sit nap outdoor garden under house '+_h,khr,_1),('ta_tri','Triangle cushion','axe pillow floor backrest sit '+_h,tri,_cs),('ta_mat','Triangle cushion with a fold-out mat','floor mattress lounge backrest sit '+_h,mat3,_cs),('ta_sof','Teak sofa with loose cushions','couch seat slats '+_h,lambda:sofb(1.90),_cs),('ta_arm','Teak armchair with loose cushions','seat slats '+_h,lambda:sofb(.74),_cs),('ta_chr','Teak chair with a slatted back','dining desk seat '+_h,chr_,_cs),('ta_bnc','Plain teak bench','seat dining backless '+_h,bnc,_tk)])
add12(S_,'Tables',[('ta_sid','Small teak side table','bedside nightstand shelf '+_h,sid,_tk),('ta_low','Low teak table with curled legs','coffee floor sit tea '+_h,low,_tk),('ta_din','Teak dining table','kitchen plank '+_h,din,_tk),('ta_dsk','Teak desk with two drawers','writing study table '+_h,dsk,_tk),('ta_vty','Low dressing table with a mirror','vanity floor sit makeup '+_h,vty,_1)])
add12(S_,'Storage',[('ta_cup','Food cupboard with wire mesh','pantry larder screen flies ants kitchen '+_h,cup,_1),('ta_war','Teak wardrobe','closet clothes armoire drawer '+_h,war,_1),('ta_chs','Low teak chest for cloth','trunk blanket box lid '+_h,chs,_1),('ta_bsk','Three covered baskets','wicker woven lid storage '+_h,bsk,_1)])
add12(S_,'Kitchen',[('ta_kit','Teak kitchen cabinet with slatted doors','counter base louver stone top '+_h,lambda:kit(0),_1),('ta_snk','Teak sink cabinet with two bowls','kitchen sink double steel tap '+_h,lambda:kit(1),_1),('ta_stv','Two-burner gas stove with a wok','cooker hob range cooking '+_h,stv,_1)])
add12(S_,'Kitchen',[('ta_mor','Stone mortar with chilies and limes','pestle curry paste grind '+_h,mor,_1),('ta_ste','Sticky rice steamer','bamboo basket pot cook '+_h,ste,_1),('ta_rab','Coconut grater shaped like a rabbit','stool scraper animal kitchen tool '+_h,rab,_1)])
add12(S_,'Dishes',[('ta_pin','Stack of lunch tins','tiffin carrier pinto lunch box enamel picnic '+_h,pin,['#ffffff','#f0c8c8','#c8e0d0','#f0e0a8','#c8d8f0']),('ta_cel','Pale green tea set on a tray','celadon teapot cups '+_h,cel,_1)])
add12(S_,'Food',[('ta_fru','Mangosteens, rambutans and mango','tropical fruit bowl '+_h,fru,_1),('ta_cur','Shared meal with rice and curry','dinner lunch food bowls '+_h,cur,_1)])
add12(S_,'Outdoors',[('ta_jar','Big glazed water jar with a dipper','rain barrel pot clay '+_h,ja1,_1),('ta_ja3','Row of three glazed water jars','rain barrel pot clay '+_h,ja3,_1),('ta_boa','Long teak boat on trestles','river canoe paddle flood '+_h,boa,_1),('ta_trp','Bamboo fishing baskets','fish trap creel river '+_h,trp,_1)])
add12(S_,'Little things',[('ta_ree','Striped reed mat','floor mat rug woven sit sleep '+_h,reed,_1)])
add12(S_,'Play',[('ta_mak','Makruk, a board game like chess','thai chess strategy pieces shells learning '+_h,mak,_1),('ta_kmk','Kite making things','craft paper bamboo paste learning make '+_h,kmk,_1)])
add12(S_,'Music',[('ta_khi','Khim on a low stand','hammered dulcimer strings instrument '+_h,khis,_1)])
add12(S_,'Wall art',[('ta_kt1','Big star-shaped kite','chula paper bamboo fly toy '+_h,kt1,_ck),('ta_kt2','Small diamond kite with a tail','pakpao paper bamboo fly toy '+_h,kt2,_ck),('ta_sil','Three handwoven cloths on a rod','textile silk cotton weaving hanging '+_h,sil,_1),('ta_hat','Wide palm-leaf hat','sun farmer field bamboo '+_h,hat,_1)],'w')
add12(S_,'Plants',[('ta_her','Bench of kitchen herbs','basil lemongrass chili lime pots garden grow '+_h,her,_1)])
add12(S_,'Plants',[('ta_orc','Three hanging orchid baskets','flowers air plant porch '+_h,orc,_1)],'c')
add12(S_,'Lamps',[('ta_lmp','Hanging lamp woven like a fish trap','pendant bamboo basket '+_h,lmp,_1),('ta_sml','Small woven porch lamp','pendant bamboo basket lantern '+_h,sml,_1)],'c')
add12(S_,'Lamps',[('ta_tab','Lamp on a pale green jar','table bedside celadon '+_h,tab,_1),('ta_flo','Bamboo floor lamp','standing tripod basket '+_h,flo,_1)])
add12(S_,'Lamps',[('ta_wal','Teak wall lantern','outdoor porch sconce '+_h,wal,_1)],'w')
LAMP.update(ta_lmp=(-.58,1.9),ta_sml=(-.31,1.1),ta_tab=(.73,.8),ta_flo=(.81,1.2),ta_wal=(.45,.8))
KIT2+=KIT12[K143:]
import opener
for _i,_f in dict(ta_cup=cup,ta_war=war,ta_chs=chs,ta_kit=lambda o:kit(0,o),ta_snk=lambda o:kit(1,o)).items():opener.OWN[_i]=lambda _f=_f:_f(1)
