"""Furniture and things for a town house in Puebla, Mexico: everyday pieces only, old and new, our own designs."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K139=len(KIT12);_wd=['#ffffff','#b5714a','#7a4530','#4a2a1c','#c9a06a'];_pt=['#ffffff','#8fb7c9','#d98a6a','#e6c05a','#9ab88a','#c98aa0'];_cu=['#b5533a','#2f6f7a','#c98a3a','#5f7a5a','#e9dcc0','#7a3f5c']
WD=(.30,.155,.075);WX=(.20,.10,.05);IR=(.05,.05,.055);LE=(.33,.145,.065);RU=(.62,.46,.22);TB=(.035,.10,.42);TY=(.80,.46,.04);TG=(.06,.26,.10);TO=(.72,.24,.05);TW=(.86,.84,.76);TN=(.62,.63,.62);CU=(.72,.33,.17);CLY=(.45,.18,.085)
def tl(m,x,y,z,s,k=0,ax='z',d=1):   # a painted tile: white, a blue or green star, a yellow heart. ax: the way it faces
    def q(w,t,o,C,r):
        c=(x,y,z+d*o) if ax=='z' else ((x+d*o,y,z) if ax=='x' else (x,y+o,z));b=M();b_(b,'gloss',*((w,w,t) if ax=='z' else ((t,w,w) if ax=='x' else (w,t,w))),0,0,0,C,0)
        m.merge(b,c,pi/4 if r and ax=='y' else 0,1,pi/4 if r and ax=='x' else 0,pi/4 if r and ax=='z' else 0)
    q(s*.965,.006,.003,TW,0);q(s*.60,.006,.0045,(TB,TG,TB,TO)[k%4],1);q(s*.42,.006,.006,TW if k%2 else TY,0);q(s*.22,.006,.0075,TY if k%2 else TB,1)
def turn(m,x,y0,h,z,r=.028,C=WD):   # a turned leg or spindle
    L(m,'oak',[(0,0),(r*.9,0),(r,.02),(r*.62,.05),(r*1.0,h*.25),(r*1.05,h*.45),(r*.6,h*.62),(r*1.05,h*.66),(r*.6,h*.70),(r*.9,h*.9),(r*.9,h),(0,h)],(x,y0,z),C,12)
def cha(arm=0,W=.46):   # a ladder-back chair with a seat of twisted rush, flowers on the slats
    m=M();D=.44;ys=.45;H=1.0
    for s in(-1,1):
        rod(m,'oak',(s*(W/2-.02),0,D/2-.02),(s*(W/2-.02),(.68 if arm else ys+.01),D/2-.02),.020,WD,10);rod(m,'oak',(s*(W/2-.03),0,-D/2+.03),(s*(W/2-.03),H,-D/2-.05),.019,WD,10);S(m,'oak',.026,(s*(W/2-.03),H+.012,-D/2-.052),WD,1,10)
        for y in(.14,.28):rod(m,'oak',(s*(W/2-.02),y,D/2-.02),(s*(W/2-.03),y,-D/2+.02),.011,WD,8)
        if arm:b_(m,'oak',.055,.028,D+.05,s*(W/2-.015),.69,.01,WD,.010)
    for y in(.17,.31):rod(m,'oak',(-W/2+.02,y,D/2-.02),(W/2-.02,y,D/2-.02),.012,WD,8)
    for i,y in enumerate((.60,.75,.91)):
        zz=-D/2+.03-.08*y/H-.002;h=.07+.015*i;b_(m,'paint',W-.07,h,.016,0,y,zz,(.9,.9,.9),.006)
        for x in((-.10,0,.10) if i<2 else (-.12,-.04,.04,.12)):
            for k in range(5):v=k*2*pi/5+.3;cZ(m,'gloss',.009,.003,x+.011*cos(v),y+.011*sin(v),zz+.0095,TO if i%2 else (.62,.05,.10),n=8)
            cZ(m,'gloss',.006,.004,x,y,zz+.0105,TY,n=8)
            for s in(-1,1):b_(m,'gloss',.020,.007,.003,x+s*.026,y-.012,zz+.0095,TG,0)
    n=11   # rush: four triangles of cords
    for i in range(n):
        f=(i+.5)/n;a=(W/2-.01)*f;b=(D/2-.005)*f
        for s in(-1,1):rod(m,'rattan',(-a,ys+.018*(1-f)+.004,s*b),(a,ys+.018*(1-f)+.004,s*b),.0105,RU,6);rod(m,'rattan',(s*a,ys+.018*(1-f)+.004,-b),(s*a,ys+.018*(1-f)+.004,b),.0105,RU,6)
    return m
def fra(W=.64):   # an armchair of plain planks: leather stretched over seat and back with big brass nails
    m=M();D=.56;ys=.46;H=1.10
    for s in(-1,1):
        b_(m,'oak',.055,.70,.055,s*(W/2-.03),.35,D/2-.03,WD,.006);b_(m,'oak',.055,H,.055,s*(W/2-.03),H/2,-D/2+.03,WD,.006);b_(m,'oak',.095,.035,D+.06,s*(W/2-.03),.715,.02,WD,.010)
        b_(m,'oak',.03,.05,D-.10,s*(W/2-.03),.12,0,WD);L(m,'brass',[(0,0),(.022,0),(.030,.025),(.012,.05),(0,.055)],(s*(W/2-.03),H,-D/2+.03),(.80,.55,.18),10)
    b_(m,'oak',W-.09,.13,.028,0,.235,D/2-.03,WD,.004)
    for x in np.linspace(-W/2+.13,W/2-.13,5):cZ(m,'paint',.022,.030,x,.235,D/2-.03,WX,n=10)
    BW(m,'leather',W-.11,.035,D-.02,(0,ys,0),LE,r=.014,seg=1,puff=.012);BW(m,'leather',W-.115,.42,.030,(0,.84,-D/2+.045),LE,r=.012,seg=1,puff=.010)
    for s in(-1,1):
        for i in range(8):S(m,'brass',.009,(s*(W/2-.075),.66+.05*i,-D/2+.062),(.80,.55,.18),1,8)
    for i in range(10):x=-W/2+.085+(W-.17)*i/9;S(m,'brass',.009,(x,ys+.004,D/2-.010),(.80,.55,.18),1,8);S(m,'brass',.009,(x,1.03,-D/2+.062),(.80,.55,.18),1,8)
    return m
def sofb(W,cush=1):   # a long bench with a row of turned spindles for a back that leans
    m=M();D=.66 if cush else .46;ys=.34 if cush else .42
    for s in(-1,0,1) if W>1.5 else(-1,1):
        for q in(-1,1):turn(m,s*(W/2-.05),0,ys-.05,q*(D/2-.05),.034)
    b_(m,'oak',W,.045,D,0,ys-.025,0,WD,.008);b_(m,'oak',W-.14,.07,.022,0,ys-.08,D/2-.045,WD,.004)
    f=lambda y:-D/2+.05-.16*(y-ys)
    for s in(-1,1):rod(m,'oak',(s*(W/2-.04),ys,f(ys)),(s*(W/2-.04),.98,f(.98)),.026,WD,10);b_(m,'oak',.07,.035,D-.02,s*(W/2-.035),ys+.27,.01,WD,.010);turn(m,s*(W/2-.035),ys,.26,D/2-.05,.022)
    for y,h in((.96,.09),(ys+.17 if cush else ys+.12,.05)):b=M();b_(b,'oak',W-.04,h,.030,0,0,0,WD,.006);m.merge(b,(0,y,f(y)),0,1,-.16)
    n=round(W/.105);y0=ys+.19 if cush else ys+.14
    for i in range(1,n):x=-W/2+.04+(W-.08)*i/n;rod(m,'oak',(x,y0,f(y0)),(x,.92,f(.92)),.0105,WD,7)
    if cush:
        k=max(1,round(W/.66));w=(W-.12)/k
        for i in range(k):
            x=-W/2+.06+w*(i+.5);BW(m,'linen',w-.01,.13,D-.09,(x,ys+.065,.03),(.9,.9,.9),r=.04,seg=1.1,puff=.016);o=M();BW(o,'linen',w-.05,.38,.13,(0,0,0),(.9,.9,.9),r=.05,seg=1.1,puff=.022)
            for j in range(5):b_(o,'cotton',w-.055,.010 if j%2 else .022,.150,0,-.13+.065*j,0,(TW,TO,TB,TY,TW)[j],0)
            m.merge(o,(x,ys+.33,-D/2+.15),0,1,-.20)
    return m
def trst(W,D,H,legs=1):   # a plank table on turned legs held by curved iron
    m=M();n=max(3,round(D/.20))
    for i in range(n):b_(m,'oak',W,.045,D/n-.003,0,H-.0225,-D/2+D*(i+.5)/n,WD,.005)
    for s in(-1,1):
        for q in(-1,1):turn(m,s*(W/2-.14),0,H-.10,q*(D/2-.11),.042 if H>.5 else .034)
        b_(m,'oak',.08,.06,D-.10,s*(W/2-.14),H-.075,0,WD,.006);b_(m,'oak',.045,.045,D-.22,s*(W/2-.14),.11,0,WD,.006)
        T(m,'black',[(s*(W/2-.14),.12,0),(s*(W/2-.26),.13,0),(s*(W/4),H*.45,0),(s*.07,H-.08,0),(0,H-.055,0)],.009,7,IR,k=1)
    S(m,'black',.022,(0,H-.07,0),IR,1,10);return m
def sid():
    m=M();W,D,H=.46,.38,.60;b_(m,'oak',W+.04,.03,D+.03,0,H-.015,0,WD,.006);b_(m,'oak',W,.16,D,0,H-.11,0,WD,.004);b_(m,'oak',W-.06,.12,.014,0,H-.11,D/2+.004,WX,.004);S(m,'black',.014,(0,H-.11,D/2+.020),IR,1,10)
    for s in(-1,1):
        for q in(-1,1):turn(m,s*(W/2-.03),0,H-.19,q*(D/2-.03),.024)
    b_(m,'oak',W-.03,.022,D-.03,0,.15,0,WD,.004);return m
def bedp(W):   # a wooden bed with a curved headboard painted with flowers
    m=M();D=2.08;h=.30
    for z,H,t in((-D/2+.03,1.18,1),(D/2-.03,.62,0)):
        for s in(-1,1):rod(m,'oak',(s*(W/2-.03),0,z),(s*(W/2-.03),H-.14,z),.034,WD,12);S(m,'oak',.045,(s*(W/2-.03),H-.11,z),WD,1,12)
        n=15;P=[];w=W-.10;y0=.34
        for i in range(n):
            x0,x1=-w/2+w*i/n,-w/2+w*(i+1)/n;c=(x0+x1)/2;y1=H-.18+(.16 if t else .07)*cos(pi*c/w)**1.0;b_(m,'paint',x1-x0+.001,y1-y0,.030,c,(y0+y1)/2,z,(.9,.9,.9),0)
            a=atan2(-(.16 if t else .07)*pi/w*sin(pi*c/w),1);o=M();b_(o,'oak',(x1-x0)/cos(a)+.006,.045,.050,0,0,0,WD,.006);m.merge(o,(c,y1,z),0,1,0,a)
        if t:
            for cx,sz in((0,1.25),(-W*.24,.9),(W*.24,.9)):
                yy=.78 if cx==0 else .70;zz=z+.017
                for k in range(7):v=k*2*pi/7;cZ(m,'gloss',.034*sz,.003,cx+.045*sz*cos(v),yy+.045*sz*sin(v),zz,(.62,.05,.10) if cx==0 else TO,n=10)
                cZ(m,'gloss',.030*sz,.005,cx,yy,zz+.001,TY,n=12)
                for s in(-1,1):
                    for j in range(3):o=M();b_(o,'gloss',.07*sz,.024*sz,.003,0,0,0,TG,0);m.merge(o,(cx+s*(.10+.055*j)*sz,yy+(.03-.035*j)*sz,zz),0,1,0,s*(.5-.45*j))
    for s in(-1,1):b_(m,'oak',.032,.16,D-.06,s*(W/2-.03),h-.02,0,WD,.004)
    BW(m,'linen',W-.08,.20,D-.10,(0,h+.14,0),(.90,.88,.83),r=.05,seg=.9,puff=.010)
    L_=1.28;BW(m,'wool',W-.02,.05,L_,(0,h+.245,D/2-.06-L_/2),(.9,.9,.9),r=.02,seg=.8,puff=.008);[b_(m,'wool',.026,.19,L_-.02,s*(W/2-.022),h+.17,D/2-.06-L_/2,(.9,.9,.9),.008) for s in(-1,1)]
    for i in range(7):   # woven stripes, straight ones
        z=D/2-.16-.17*i;C=(TW,TY,TG,TW,TO,TB,TW)[i];b_(m,'cotton',W-.03,.006,.030,0,h+.281,z,C,0);b_(m,'cotton',W-.03,.006,.010,0,h+.281,z+.030,C,0);[b_(m,'cotton',.030,.17,.030,s*(W/2-.022),h+.18,z,C,0) for s in(-1,1)]
    for x in((-.37,.37) if W>1.2 else (0,)):o=M();BW(o,'cotton',.62 if W>1.2 else .60,.15,.40,(0,0,0),(.92,.91,.88),r=.06,seg=1,puff=.03);m.merge(o,(x*W/1.56,h+.325,-D/2+.30),0,1,.22)
    return m
def pan_(d,w,h,y,z=.012,C=WD):   # a door's sunk field with a raised lozenge
    b_(d,'oak',w,h,.008,0,y,z-.004,WX,0);b_(d,'oak',w-.03,h-.03,.014,0,y,z,C,.008);o=M();q=min(w,h)*.50;b_(o,'oak',q,q,.016,0,0,0,WX,.006);d.merge(o,(0,y,z+.004),0,1,0,pi/4);o=M();b_(o,'oak',q*.55,q*.55,.018,0,0,0,C,.006);d.merge(o,(0,y,z+.008),0,1,0,pi/4)
def war(o=0):   # a wardrobe: two doors, each with three carved fields
    m=M();W,H,D=1.30,2.02,.58
    for s in(-1,1):b_(m,'oak',.04,H-.14,D,s*(W/2-.02),.07+(H-.14)/2,0,WD,.004);[b_(m,'oak',.10,.07,.10,s*(W/2-.05),.035,q*(D/2-.05),WD,.010) for q in(-1,1)]
    b_(m,'oak',W-.06,H-.14,.016,0,H/2,-D/2+.01,WX,0);b_(m,'oak',W-.06,.03,D-.02,0,.10,0,WD,0);b_(m,'oak',W-.06,.03,D-.02,0,H-.10,0,WD,0);b_(m,'oak',W+.08,.045,D+.07,0,H-.055,.01,WD,.010);b_(m,'oak',W+.13,.030,D+.10,0,H-.018,.01,WD,.010)
    for i in range(13):b_(m,'oak',.045,.045,.030,-W/2+.03+(W-.06)*i/12,H-.10,D/2+.020,WD,.006)
    for s in(-1,1):
        d=M();w=W/2-.045;h=H-.30;b_(d,'oak',w,h,.022,0,h/2,0,WD,.003)
        for k in range(3):pan_(d,w-.13,h/3-.11,h*(k+.5)/3)
        x=-s*(w/2-.035);cZ(d,'black',.016,.010,x,h*.52,.016,IR,n=10);T(d,'black',[(x,h*.52,.02),(x,h*.52-.005,.042),(x,h*.52-.05,.044),(x,h*.52-.06,.028)],.005,6,IR)
        e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.043),.13,D/2+.010),s*(1.75 if o else 0))
    if o:
        b_(m,'oak',W-.09,.022,D-.06,0,1.55,-.01,WD,0);rod(m,'brass',(-W/2+.05,1.47,0),(W/2-.05,1.47,0),.012,(.80,.55,.18),8)
        for i,C in enumerate((TW,TB,(.55,.12,.10),TY,TG,(.30,.30,.34),TW)):
            x=-.46+.15*i;BW(m,'cotton',.055,.80+.10*(i%3),.42,(x,1.40-.40-.05*(i%3),0),C,r=.02,seg=1.2,puff=.01);T(m,'steel',[(x,1.40,0),(x,1.47,0),(x+.01,1.49,0)],.003,5,(.6,.6,.62))
        for i,C in enumerate(((.60,.45,.25),TW,TB)):BW(m,'wool',.34,.15,.34,(-.38+.38*i,1.645,0),C,r=.03)
    return m
def chs(o=0):   # a chest on a low stand, iron straps and a big lock
    m=M();W,D=1.06,.50
    for s in(-1,1):
        for q in(-1,1):turn(m,s*(W/2-.05),0,.26,q*(D/2-.05),.032)
    b_(m,'oak',W,.07,D,0,.275,0,WD,.006);y=.315;h=.34
    for s in(-1,1):b_(m,'oak',W-.02,h,.025,0,y+h/2,s*(D/2-.022),WD,.002);b_(m,'oak',.025,h,D-.06,s*(W/2-.022),y+h/2,0,WD,.002)
    b_(m,'oak',W-.04,.02,D-.04,0,y+.01,0,WX,0);pan_(m,.34,.24,y+h/2,D/2-.005);
    for x in(-.34,.34):
        b_(m,'black',.035,h-.02,.006,x,y+h/2,D/2-.006,IR,0);[S(m,'black',.010,(x,y+.04+.06*i,D/2-.003),IR,1,8) for i in range(5)]
    l=M();b_(l,'oak',W+.02,.035,D+.01,0,.018,D/2,WD,.008)
    for x in(-.34,.34):b_(l,'black',.035,.006,D,x,.038,D/2,IR,0)
    b_(l,'black',.06,.10,.008,0,-.03,D+.002,IR,.002);m.merge(l,(0,y+h+.002,-D/2),0,1,-1.25 if o else 0)
    if o:
        for i,C in enumerate((TO,TW,TB)):BW(m,'wool',.28,.10,.36,(-.32+.32*i,y+h-.10,0),C,r=.03)
    return m
def tra(o=0):   # a dish cupboard: shelves with a wavy edge and plates above, two doors below
    m=M();W,H,D=1.16,2.05,.44;P=(.9,.9,.9);hb=.86
    for s in(-1,1):b_(m,'paint',.035,hb,D,s*(W/2-.018),hb/2,0,P,.003);b_(m,'paint',.035,H-hb,D-.14,s*(W/2-.018),hb+(H-hb)/2,-.07,P,.003)
    b_(m,'paint',W,.035,D+.03,0,hb,.01,P,.006);b_(m,'paint',W-.06,H-.06,.012,0,H/2,-D/2+.008,P,0);b_(m,'paint',W-.06,.03,D-.04,0,.10,0,P,0);b_(m,'paint',W-.06,.09,.02,0,.05,D/2-.04,P,0);b_(m,'paint',W-.06,.02,D-.05,0,.47,0,P,0)
    b_(m,'paint',W+.06,.04,D-.08,0,H-.02,-.06,P,.010);ys=(1.20,1.52,H-.14)
    for i,y in enumerate(ys):
        if i<2:b_(m,'paint',W-.06,.022,D-.16,0,y,-.07,P,0)
        for k in range(8):cZ(m,'paint',.066,.016,-W/2+.09+(W-.18)*k/7,y-(.0 if i<2 else -.05),D/2-.15,P,n=16)
        b_(m,'paint',W-.07,.05,.016,0,y+(.02 if i<2 else .09),D/2-.15,P,0)
    for y,k0 in((hb+.02,0),(1.215,1),(1.535,2)):
        for k in range(4):
            x=-W/2+.17+(W-.34)*k/3;e=M();C=(TB,TO,TG,TB)[(k+k0)%4];L(e,'gloss',[(0,0),(.075,.002),(.118,.014),(.120,.020),(.076,.010),(0,.008)],(0,0,0),TW,28);L(e,'gloss',[(.080,.0125),(.100,.0170),(.101,.0180),(.080,.0135)],(0,0,0),C,28)
            for j in range(6):v=j*pi/3;cy(e,'gloss',.018,.002,(.036*cos(v),.0092,.036*sin(v)),C,n=8)
            cy(e,'gloss',.014,.003,(0,.0095,0),TY,n=10);m.merge(e,(x,y+.112,-D/2+.050),0,1,pi/2-.18)
    for s in(-1,1):
        d=M();w=W/2-.040;h=hb-.15;b_(d,'paint',w,h,.020,0,h/2,0,P,.003);b_(d,'paint',w-.10,h-.12,.010,0,h/2,.010,TW,.004)
        for k in range(6):v=k*pi/3;cZ(d,'gloss',.030,.003,.042*cos(v),h/2+.05+.042*sin(v),.0165,TO,n=10)
        cZ(d,'gloss',.026,.005,0,h/2+.05,.0175,TY,n=12)
        for q in(-1,1):
            for j in range(3):e=M();b_(e,'gloss',.075,.026,.003,0,0,0,TG,0);d.merge(e,(q*(.05+.022*j),h/2-.07-.05*j,.0165),0,1,0,q*(.9-.25*j))
        S(d,'black',.013,(-s*(w/2-.035),h*.55,.022),IR,1,10);e=M();e.merge(d,(-s*w/2,0,0));m.merge(e,(s*(W/2-.038),.12,D/2+.010),s*(1.75 if o else 0))
    if o:
        for x,y,C in((-.34,.115,CLY),(0,.115,TB),(.34,.115,CLY),(-.30,.48,TW),(.06,.48,TO),(.36,.48,TW)):L(m,'gloss',[(0,0),(.07,0),(.115,.07),(.10,.15),(.07,.18),(.085,.20),(.075,.20),(.06,.18),(0,.06)],(x,y,0),C,20)
    return m
def kit(k,o=0):   # the brick kitchen counter covered in painted tiles; k: 0 doors, 1 a stone sink, 2 four burners and an oven
    m=M();W,H,D=(.90,1.10,.90)[k],.90,.62;P=(.90,.84,.70)
    for s in(-1,1):b_(m,'plast',.08,H-.06,D-.03,s*(W/2-.04),(H-.06)/2,0,P,.004)
    b_(m,'plast',W-.14,H-.10,.03,0,(H-.10)/2,-D/2+.03,P,0);b_(m,'plast',W-.14,.09,D-.10,0,.045,-.02,P,0)
    n=round(W/.15);w=W/n;q=4
    if k!=1:
        b_(m,'plast',W,.05,D,0,H-.032,0,TW,.004)
        for i in range(n):
            for j in range(q):tl(m,-W/2+w*(i+.5),H-.007,-D/2+D*(j+.5)/q,min(w,D/q)*.985,(i+j)%4,'y')
    else:   # a deep bowl cut in a block of gray stone
        a,b=.27,.185;C=(.42,.40,.38);zb=.02
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2),(a,W/2,-D/2,D/2),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2)):b_(m,'stone',x1-x0,.08,z1-z0,(x0+x1)/2,H-.04,(z0+z1)/2,C,.004)
        for s in(-1,1):b_(m,'stone',.02,.20,2*b+.04,s*(a+.008),H-.11,zb,C,0);b_(m,'stone',2*a+.04,.20,.02,0,H-.11,zb+s*(b+.008),C,0)
        b_(m,'stone',2*a+.03,.02,2*b+.03,0,H-.205,zb,C,0);cy(m,'brass',.026,.006,(0,H-.192,zb),(.80,.55,.18),n=16)
        rod(m,'brass',(0,H,-D/2+.075),(0,H+.19,-D/2+.075),.014,(.80,.55,.18),10);T(m,'brass',[(0,H+.18,-D/2+.075),(0,H+.235,-D/2+.11),(0,H+.235,-D/2+.18),(0,H+.17,-D/2+.215)],.011,8,(.80,.55,.18),k=1)
        for s in(-1,1):rod(m,'brass',(s*.10,H,-D/2+.075),(s*.10,H+.05,-D/2+.075),.011,(.80,.55,.18),8);rod(m,'brass',(s*.10-.03,H+.055,-D/2+.075),(s*.10+.03,H+.055,-D/2+.075),.007,(.80,.55,.18),6);rod(m,'brass',(s*.10,H+.055,-D/2+.045),(s*.10,H+.055,-D/2+.105),.007,(.80,.55,.18),6)
    for i in range(n):tl(m,-W/2+w*(i+.5),H-.125 if k!=1 else H-.15,D/2-.016,.125,(i*3)%4,'z')
    b_(m,'plast',W-.14,.14,.03,0,H-.125 if k!=1 else H-.15,D/2-.034,P,0)
    for s in(-1,1):
        for j in range(4):tl(m,s*(W/2-.0655),.13+.155*j,D/2-.016,.120,j+1,'z')
    w0=W-.27;h=H-.33
    if k==2:   # oven door and its knobs, four iron burners
        [b_(m,'black',*q,C_,0) for C_ in((.025,.025,.028),) for q in((w0+.10,h+.02,.02,0,.10+h/2,-D/2+.07),(w0+.10,.02,D-.10,0,.10,0),(w0+.10,.06,D-.10,0,.09+h-.02,0),(.02,h,D-.10,-w0/2-.04,.10+h/2,0),(.02,h,D-.10,w0/2+.04,.10+h/2,0))];d=M();b_(d,'black',w0+.06,h-.07,.026,0,(h-.07)/2,0,(.07,.07,.075),.006);b_(d,'gloss',w0-.10,h-.30,.006,0,(h-.07)/2,.014,(.015,.015,.018),.004);rod(d,'brass',(-w0/2+.03,h-.14,.045),(w0/2-.03,h-.14,.045),.010,(.80,.55,.18),8);[rod(d,'brass',(s*(w0/2-.05),h-.14,.012),(s*(w0/2-.05),h-.14,.045),.007,(.80,.55,.18),6) for s in(-1,1)]
        m.merge(d,(0,.115,D/2-.012),0,1,1.45 if o else 0)
        if o:[b_(m,'steel',w0,.008,D-.14,0,y,0,(.5,.5,.52),0) for y in(.30,.46)]
        for i in range(5):cZ(m,'brass',.017,.026,-.24+.12*i,.10+h-.012,D/2-.010,(.80,.55,.18),n=12)
        for x in(-.21,.21):
            for z in(-.14,.14):
                cy(m,'black',.095,.006,(x,H+.004,z),(.06,.06,.065),n=24);cy(m,'black',.038,.016,(x,H+.012,z),IR,n=16);ring(m,'black',.088,.006,(x,H+.034,z),IR,28)
                for v in range(4):t=v*pi/2+pi/4;rod(m,'black',(x+.088*cos(t),H+.034,z+.088*sin(t)),(x+.040*cos(t),H+.034,z+.040*sin(t)),.005,IR,5);rod(m,'black',(x+.088*cos(t),H+.006,z+.088*sin(t)),(x+.088*cos(t),H+.034,z+.088*sin(t)),.005,IR,5)
    else:
        for s in(-1,1):
            d=M();w1=w0/2+.045;b_(d,'oak',w1,h,.024,0,h/2,0,WD,.003);pan_(d,w1-.09,h-.12,h/2);S(d,'black',.013,(-s*(w1/2-.03),h*.72,.024),IR,1,10);e=M();e.merge(d,(-s*w1/2,0,0));m.merge(e,(s*(w1+.001),.10,D/2-.028),s*(1.75 if o else 0))
        if o:
            if k==0:b_(m,'oak',W-.16,.022,D-.12,0,.42,0,WD,0);[L(m,'gloss',[(0,0),(.08,0),(.12,.08),(.10,.16),(.11,.18),(.10,.18),(.085,.16),(0,.05)],(x,y,.02),C,20) for x,y,C in((-.22,.09,CLY),(.12,.09,CU),(-.18,.431,TW),(.16,.431,CLY))]
            else:rod(m,'steel',(0,.58,0),(0,.35,0),.020,(.7,.7,.72),10);T(m,'steel',[(0,.36,0),(0,.28,-.05),(0,.30,-.14),(0,.34,-D/2+.05)],.019,8,(.7,.7,.72),k=1);L(m,'rattan',[(0,0),(.11,0),(.14,.20),(.13,.20),(.10,.01),(0,.01)],(-.27,.09,.04),RU,20)
    return m
def hod():   # a plaster hood from the stove to the ceiling, a row of tiles along its edge. hangs on the wall: y up, z out
    m=M();W,D,H=1.10,.56,1.34;P=(.92,.89,.80);n=40
    b_(m,'plast',W,.16,D,0,.08,D/2,P,.006);b_(m,'black',W-.10,.008,D-.10,0,-.002,D/2,(.10,.10,.11),0)
    for i in range(8):tl(m,-W/2+W*(i+.5)/8,.08,D,.125,i,'z')
    for s in(-1,1):[tl(m,s*W/2,.08,D*(i+.5)/4,.125,i+1,'x',s) for i in range(4)]
    for i in range(n):
        f0,f1=i/n,(i+1)/n;g=lambda f:(1-f)**2.2;w=.36+(W-.36)*(g(f0)+g(f1))/2;d=.30+(D-.30)*(g(f0)+g(f1))/2;y0=.16+(H-.16)*f0;y1=.16+(H-.16)*f1;b_(m,'plast',w-.015,y1-y0+.001,d-.01,0,(y0+y1)/2,(d-.01)/2,P,0)
    return m
def jar(h=.44,r=.15,lid=1,C=TW,lo=0):   # a blue and white jar of tin-glazed clay
    m=M();f=lambda t:r*(.58+.44*sin(pi*min(1,max(0,t))**.8))if 0<t<1 else r*.58
    P=[(0,0)]+[(f(t),h*.80*t+.0) for t in np.linspace(0,1,8 if lo else 13)]+[(r*.52,h*.83),(r*.60,h*.86),(r*.50,h*.86),(r*.44,h*.80),(0,h*.78)];L(m,'gloss',P,(0,0,0),C,18 if lo else 28)
    for t,w in((.06,.012),(.12,.005),(.80,.006),(.88,.016)):ring(m,'gloss',f(t)+.0005,.003+w*.2,(0,h*.80*t,0),TB,24,0,4 if lo else 6)
    for k in range(6):
        v=k*pi/3
        for t,s in((.44,1.),(.62,.55),(.27,.55)):
            R_=f(t);o=M()
            if lo and s<1:continue
            for j in range(6):a=j*pi/3;cZ(o,'gloss',.020*s*r/.15,.004,.028*s*cos(a)*r/.15,.028*s*sin(a)*r/.15,0,TB,n=8)
            cZ(o,'gloss',.014*s*r/.15,.006,0,0,0,TY if s==1 else TB,n=8);vv=v+(0 if s==1 else pi/6);m.merge(o,(R_*sin(vv),h*.80*t,R_*cos(vv)),vv)
    if lid:L(m,'gloss',[(0,0),(r*.62,0),(r*.62,.012),(r*.45,.04),(r*.16,.055),(r*.14,.07),(r*.22,.085),(r*.14,.105),(0,.11)],(0,h*.862,0),C,28);ring(m,'gloss',r*.55,.004,(0,h*.862+.022,0),TB,28)
    return m
def flo(m,x,y,z,r,C,tx=0,tz=0):   # a round dahlia
    o=M()
    for k,(n,rr,yy,e) in enumerate(((12,1.,0,.25),(10,.72,.10,.7),(7,.42,.20,1.1))):
        for i in range(n):v=i*2*pi/n+k*.3;leaf(o,.08*r*cos(v),yy*r,.08*r*sin(v),v,r*rr,r*.34,C,e,'petal')
    S(o,'petal',r*.15,(0,r*.24,0),TY,1,8);m.merge(o,(x,y,z),0,1,tx,tz)
def vas():   # dahlias in a painted vase
    m=jar(.30,.10,0);g=np.random.RandomState(4)
    for i,C in enumerate(((.62,.03,.08),(.80,.25,.03),(.78,.50,.05),(.55,.03,.22),(.80,.25,.03),(.62,.03,.08),(.85,.62,.55))):
        v=i*2*pi/6.;R_=(.0 if i==6 else .13);h=.52 if i==6 else .42+.03*(i%3);x,z=R_*cos(v),R_*sin(v);T(m,'leafm',[(x*.12,.22,z*.12),(x*.5,.34,z*.5),(x,h,z)],.004,5,(.08,.22,.05),k=1);flo(m,x,h,z,.075,C,z*2.6,-x*2.6)
    for i in range(9):v=i*.7+.3;leaf(m,.03*cos(v),.30,.03*sin(v),v,.14,.06,(.07,.22,.05),.5)
    return m
def potp(k):   # a painted flowerpot: 0 a small orange tree, 1 an agave, 2 a red geranium
    m=M();r,h=((.19,.32),(.20,.28),(.14,.22))[k];L(m,'gloss',[(0,0),(r*.68,0),(r*.92,h*.55),(r*.98,h*.84),(r*1.12,h*.87),(r*1.12,h),(r*.96,h),(r*.92,h*.88),(0,h*.88)],(0,0,0),TW,32);L(m,'soil',[(0,h*.90),(r*.95,h*.90)],(0,0,0),(.10,.06,.035),20)
    ring(m,'gloss',r*1.12,.006,(0,h*.90,0),TB,32);ring(m,'gloss',r*.70,.006,(0,.012,0),TB,32)
    for i in range(8):
        v=i*pi/4;o=M();b_(o,'gloss',r*.42,r*.42,.004,0,0,0,TB if i%2 else TY,0);q=M();q.merge(o,(0,0,0),0,1,0,pi/4);b_(q,'gloss',r*.17,r*.17,.007,0,0,0,TW if i%2 else TO,0);m.merge(q,(r*.91*sin(v),h*.50,r*.91*cos(v)),v,1,.32)
    if k==0:
        g=np.random.RandomState(2);rod(m,'bark' if 0 else 'oak',(0,h*.85,0),(.01,.80,.0),.016,(.22,.15,.09),8)
        for a,e,l in((.4,.6,.2),(2.4,.7,.2),(4.5,.6,.22)):rod(m,'oak',(.01,.72,0),(.01+l*cos(a),.72+l*e,l*sin(a)),.008,(.22,.15,.09),6)
        bush(m,0,1.0,0,.30,.56,190,(.05,.19,.035),.095,.045,5)
        for i in range(13):v=i*2.4;y=.84+.030*i;R_=.27*sin(pi*(.18+.62*i/12));S(m,'matte',.032,(R_*cos(v),y,R_*sin(v)),(.85,.30,.01),1,12)
    elif k==1:
        for q,(n,l,e,w) in enumerate(((9,.46,.45,.075),(8,.44,.95,.070),(6,.40,1.6,.060),(4,.34,3.2,.045))):
            for i in range(n):leaf(m,.03*cos(i),h*.9+.01*q,.03*sin(i),i*2*pi/n+q*.4,l,w,(.17,.30,.24),e,'matte')
    else:
        bush(m,0,h+.09,0,.15,.20,70,(.07,.24,.05),.07,.06,3)
        for i in range(9):
            v=i*2.4;R_=.14*sqrt((i+.5)/9);x,z=R_*cos(v),R_*sin(v);y=h+.24-.05*(R_/.14);rod(m,'leafm',(x*.5,h+.05,z*.5),(x,y,z),.003,(.10,.26,.06),5)
            for j in range(7):a=j*2.4;S(m,'petal',.016,(x+.022*cos(a)*(j>0),y+.012*(j%2),z+.022*sin(a)*(j>0)),(.75,.04,.05),.8,8)
    return m
def pla():   # five painted plates on a wall
    m=M()
    for i,(x,y,r) in enumerate(((0,0,.16),(-.27,.13,.12),(.27,.13,.12),(-.25,-.16,.12),(.25,-.16,.12))):
        C=(TB,TO,TG,TB,TO)[i];e=M();L(e,'gloss',[(0,0),(r*.60,.002),(r,.024),(r*1.01,.031),(r*.62,.011),(0,.009)],(0,0,0),TW,32);ring(e,'gloss',r*.97,.004,(0,.029,0),C,32)
        for k in range(12):v=k*pi/6;cy(e,'gloss',r*.055,.003,(r*.80*cos(v),.0215,r*.80*sin(v)),C if k%2 else TY,n=8)
        for k in range(8):v=k*pi/4;cy(e,'gloss',r*.115,.003,(r*.30*cos(v),.0102,r*.30*sin(v)),C,n=10)
        cy(e,'gloss',r*.13,.004,(0,.0105,0),TY,n=14);m.merge(e,(x,y,0),0,1,pi/2)
    return m
def mir():   # a mirror in a frame of cut tin with tiles at the corners
    m=M();W,H=.66,.90;b=.11;b_(m,'mirror',W-2*b+.02,H-2*b+.02,.006,0,0,.012,(.9,.9,.9),0);b_(m,'steel',W-.01,H-.01,.006,0,0,.004,TN,0)
    for s in(-1,1):b_(m,'steel',b,H-2*b,.014,s*(W-b)/2,0,.012,TN,.004);b_(m,'steel',W-2*b,b,.014,0,s*(H-b)/2,.012,TN,.004)
    for sx in(-1,1):
        for sy in(-1,1):tl(m,sx*(W-b)/2,sy*(H-b)/2,.016,b*.98,1 if sx==sy else 0,'z')
    for s in(-1,1):
        for i in range(6):o=M();b_(o,'steel',.035,.035,.010,0,0,0,(.72,.73,.72),.004);m.merge(o,(s*(W-b)/2,-.27+.108*i,.020),0,1,0,pi/4)
        for i in range(4):o=M();b_(o,'steel',.035,.035,.010,0,0,0,(.72,.73,.72),.004);m.merge(o,(-.165+.11*i,s*(H-b)/2,.020),0,1,0,pi/4)
    n=13
    for i in range(n):   # a fan of rays on top
        v=pi*(.06+.88*i/(n-1));l=.15 if i%2 else .20;o=M();b_(o,'steel',.022,l,.006,0,l/2,0,TN if i%2 else (.72,.73,.72),.002);m.merge(o,(.06*cos(v),H/2-.01+.03*sin(v),.008),0,1,0,v-pi/2)
    cZ(m,'steel',.055,.012,0,H/2+.025,.010,(.72,.73,.72),n=20);return m
def star_(m,R,C,mat,y,lit=1):   # a star with twelve points, glass between tin edges
    f=(1+sqrt(5))/2;V=np.array([(0,a,b*f) for a in(-1,1) for b in(-1,1)]+[(a,b*f,0) for a in(-1,1) for b in(-1,1)]+[(b*f,0,a) for a in(-1,1) for b in(-1,1)],float);V/=np.linalg.norm(V[0]);r=.44*R
    for p in V:
        u=np.cross(p,(0,1,0) if abs(p[1])<.9 else (1,0,0));u/=np.linalg.norm(u);w=np.cross(p,u);B_=[p*r*.80+(u*cos(t)+w*sin(t))*r*.52 for t in np.arange(5)*2*pi/5];tip=p*R
        for i in range(5):
            a,b=B_[i],B_[(i+1)%5];N=np.cross(b-a,tip-a);N/=np.linalg.norm(N);Q=np.array([a,b,tip])+(0,y,0);F=np.array([[0,1,2]])
            if N@p<0:N=-N;F=F[:,::-1]
            m.add(mat,Q,F,np.zeros((3,2)),C[i%len(C)],N=np.tile(N,(3,1)));rod(m,'steel',tuple(a+(0,y,0)),tuple(tip+(0,y,0)),.0035,TN,5);rod(m,'steel',tuple(a+(0,y,0)),tuple(b+(0,y,0)),.0035,TN,5)
def lst():
    m=M();star_(m,.27,[(.95,.72,.30),(.95,.55,.18),(.95,.80,.50)],'shade',-.62);T(m,'black',[(0,-.37,0),(0,-.18,0),(0,-.01,0)],.005,6,IR);cy(m,'steel',.05,.02,(0,-.010,0),TN,n=20);return m
def cnd():   # two iron hoops with candle lamps on chains
    m=M();H=-.02
    for R_,y,n in((.40,-.72,8),(.22,-.47,4)):
        ring(m,'black',R_,.013,(0,y,0),IR,40)
        for i in range(n):
            v=i*2*pi/n+(.0 if n==8 else pi/4);x,z=R_*cos(v),R_*sin(v);L(m,'black',[(0,0),(.012,0),(.045,.02),(.045,.026),(0,.026)],(x,y+.005,z),IR,16);cy(m,'paint',.013,.085,(x,y+.073,z),(.88,.84,.72),n=10);S(m,'glow',.014,(x,y+.137,z),(1,.80,.45),1.7,10)
        for i in range(4):v=i*pi/2;rod(m,'black',(R_*cos(v),y,R_*sin(v)),((.22 if R_>.3 else .03)*cos(v),-.47 if R_>.3 else -.14,(.22 if R_>.3 else .03)*sin(v)),.006,IR,6)
    for v in(0,pi/2):rod(m,'black',(-.22*cos(v),-.47,-.22*sin(v)),(.22*cos(v),-.47,.22*sin(v)),.006,IR,6)
    S(m,'black',.035,(0,-.14,0),IR,1,12);rod(m,'black',(0,-.14,0),(0,-.01,0),.008,IR,8);cy(m,'black',.06,.02,(0,-.010,0),IR,n=20);return m
def sco():   # a wall lamp of pricked tin
    m=M();n=11
    for i in range(n):v=pi*(i/(n-1));l=.13 if i%2 else .16;o=M();b_(o,'steel',.030,l,.005,0,l/2,0,TN if i%2 else (.72,.73,.72),.002);m.merge(o,(.035*cos(v),.05+.035*sin(v),.008),0,1,0,v-pi/2)
    b_(m,'steel',.14,.26,.010,0,-.06,.006,TN,.004);tl(m,0,-.02,.011,.09,1,'z');L(m,'steel',[(0,0),(.05,0),(.065,.02),(.065,.028),(0,.028)],(0,-.20,.085),TN,20);b_(m,'steel',.03,.010,.09,0,-.195,.045,TN,0);L(m,'shade',[(0,.0),(.042,0),(.046,.07),(.038,.14),(0,.14)],(0,-.172,.085),(.98,.80,.50),20);return m
def lmp():
    m=jar(.30,.10,0);rod(m,'brass',(0,.24,0),(0,.36,0),.010,(.80,.55,.18),8);L(m,'shade',[(.17,.33),(.10,.56),(.097,.56),(.167,.33)],(0,0,0),(.95,.90,.78),36);ring(m,'paint',.1695,.004,(0,.335,0),TB,36);ring(m,'paint',.0995,.004,(0,.557,0),TB,36);return m
def cop():   # hammered copper: a wide pan, a kettle, a jug, two ladles
    m=M();L(m,'copper' if 0 else 'brass',[(0,.02),(.12,.02),(.19,.07),(.215,.15),(.225,.155),(.215,.16),(.205,.15),(.18,.075),(.11,.032),(0,.032)],(-.12,0,0),CU,36)
    for s in(-1,1):T(m,'brass',[(-.12+s*.21,.13,-.045),(-.12+s*.27,.15,-.03),(-.12+s*.27,.15,.03),(-.12+s*.21,.13,.045)],.008,7,CU,k=1)
    ring(m,'brass',.12,.010,(-.12,.012,0),CU,24)
    L(m,'brass',[(0,0),(.065,0),(.085,.05),(.078,.13),(.045,.18),(.050,.24),(.060,.25),(.048,.25),(.038,.19),(0,.17)],(.22,0,-.03),CU,28);T(m,'brass',[(.265,.225,-.03),(.33,.21,-.03),(.33,.11,-.03),(.298,.07,-.03)],.008,7,CU,k=1)
    ring(m,'brass',.222,.006,(-.12,.157,0),(.80,.42,.24),36)
    return m
def mol():   # a mortar of black lava stone on three feet, with avocado dip, limes and corn chips beside it
    m=M();C=(.10,.10,.105);L(m,'stonef' if 0 else 'matte',[(0,.05),(.08,.055),(.115,.10),(.12,.13),(.108,.132),(.095,.10),(.05,.082),(0,.080)],(0,0,0),C,28)
    for k in range(3):v=pi/2+k*2*pi/3;L(m,'matte',[(0,0),(.018,0),(.030,.07),(0,.07)],(.062*cos(v),0,.062*sin(v)),C,10)
    L(m,'matte',[(0,.118),(.05,.122),(.098,.112),(.10,.105)],(0,0,0),(.33,.46,.10),24);g=np.random.RandomState(1)
    for i in range(16):v=g.rand()*6.3;R_=.08*sqrt(g.rand());b_(m,'matte',.010,.010,.010,R_*cos(v),.126,R_*sin(v),(.68,.07,.03) if i%2 else (.82,.80,.74),.002)
    rod(m,'matte',(.05,.12,.01),(.135,.17,.05),.019,C,12);S(m,'matte',.024,(.137,.172,.051),C,1,12)
    L(m,'matte',[(0,.0),(.10,0),(.13,.03),(.135,.045),(.125,.045),(.10,.012),(0,.012)],(-.27,0,.02),CLY,28)
    for i in range(22):
        v=i*2.4;R_=.085*sqrt((i+.5)/22);o=M();Q=np.array([(.03*cos(t),0,.03*sin(t)) for t in np.arange(3)*2*pi/3]);
        for s in(1,-1):F=np.array([[0,2,1]] if s>0 else [[0,1,2]]);o.add('matte',Q+(0,s*.001,0),F,np.zeros((3,2)),(.80,.52,.16),N=np.tile((0,float(s),0),(3,1)))
        m.merge(o,(-.27+R_*cos(v),.03+.0018*i,.02+R_*sin(v)),v,1,.35*sin(i*1.7),.35*cos(i*2.1))
    for x,z in((.02,.19),(.08,.17)):S(m,'matte',.026,(x,.024,z),(.22,.42,.05),.92,14)
    return m
def cly():   # glazed brown cooking pots: a tall bean pot, a wide dish, a jug for chocolate with its wooden whisk
    m=M();C=(.36,.12,.05)
    L(m,'gloss',[(0,0),(.08,0),(.14,.08),(.145,.14),(.11,.21),(.125,.235),(.112,.235),(.098,.21),(0,.20)],(-.20,0,-.04),C,32);L(m,'gloss',[(0,0),(.116,0),(.10,.02),(.03,.04),(.028,.055),(0,.06)],(-.20,.237,-.04),C,28)
    for s in(-1,1):T(m,'gloss',[(-.20+s*.108,.205,-.04),(-.20+s*.165,.20,-.04),(-.20+s*.145,.14,-.04)],.011,7,C,k=1)
    L(m,'gloss',[(0,0),(.11,0),(.155,.05),(.165,.062),(.152,.062),(.11,.018),(0,.014)],(.10,0,.10),CLY,32);[S(m,'matte',.030,(.10+.055*cos(k*2.09),.040,.10+.055*sin(k*2.09)),((.62,.05,.03),(.70,.10,.02),(.10,.28,.05))[k],.9,12) for k in range(3)]
    L(m,'gloss',[(0,0),(.055,0),(.085,.06),(.075,.12),(.045,.16),(.050,.20),(.058,.21),(.046,.21),(.038,.16),(0,.15)],(.19,0,-.12),C,28);T(m,'gloss',[(.235,.19,-.12),(.30,.17,-.12),(.28,.08,-.12),(.268,.06,-.12)],.010,7,C,k=1)
    rod(m,'oak',(.185,.12,-.12),(.13,.42,-.10),.008,(.55,.36,.18),8)
    return m
def pan():   # a tray of sweet rolls with patterned sugar tops
    m=M();L(m,'rattan',[(0,0),(.20,0),(.245,.05),(.25,.065),(.238,.065),(.195,.014),(0,.014)],(0,0,0),RU,36);ring(m,'rattan',.245,.010,(0,.062,0),RU,40);BW(m,'cotton',.33,.006,.33,(0,.018,0),TW,r=.003)
    for i in range(10):
        v=i*2*pi/7 if i<7 else i*2*pi/3+.4;R_=.145 if i<7 else .055;y=.022 if i<7 else .062;x,z=R_*cos(v),R_*sin(v);C=((.88,.78,.58),(.70,.28,.30),(.34,.17,.09))[i%3];L(m,'matte',[(0,0),(.052,0),(.062,.018),(.050,.042),(0,.055)],(x,y,z),(.58,.31,.10),20)
        for k in range(4):   # sugar stripes in an arc like a shell
            for s in(-1,1):T(m,'matte',[(x+s*.010*k,y+.0555-.001*k*k,z-.045+.006*k),(x+s*(.006+.016*k),y+.057-.0015*k*k,z),(x+s*.010*k,y+.0555-.001*k*k-.004,z+.040-.006*k)],.0052,5,C)
    return m
def wrk():   # where tiles are painted: a table, brushes, pots of color, tiles half done, a banding wheel
    m=trst(1.50,.72,.76);H=.76
    for i in range(3):
        for j in range(2):
            x,z=-.56+.155*i,-.16+.155*j
            if i+2*j>3:b_(m,'matte',.145,.010,.145,x,H+.005,z,(.80,.74,.64),.002)
            else:tl(m,x,H,z,.148,i+j,'y')
    b_(m,'matte',.145,.010,.145,.04,H+.005,.16,(.86,.83,.76),.002);o=M();b_(o,'matte',.085,.001,.085,0,0,0,(.30,.38,.55),0);m.merge(o,(.04,H+.0108,.16),pi/4)
    for i,C in enumerate((TB,TG,TY,TO,(.02,.02,.02))):x=.05+.095*i;L(m,'ceramic',[(0,0),(.034,0),(.040,.045),(.034,.045),(.030,.008),(0,.008)],(x,H,-.20),TW,18);L(m,'gloss',[(0,.034),(.031,.034)],(x,H,-.20),C,16)
    L(m,'matte',[(0,0),(.040,0),(.045,.11),(.040,.11),(.036,.01),(0,.01)],(.60,H,-.16),CLY,18)
    for i in range(7):v=i*.9;rod(m,'oak',(.60+.012*cos(v),H+.02,-.16+.012*sin(v)),(.60+.045*cos(v),H+.25+.01*(i%3),-.16+.045*sin(v)),.0035,(.60,.40,.20),6);S(m,'matte',.0065,(.60+.046*cos(v),H+.262+.01*(i%3),-.16+.046*sin(v)),(.16,.10,.06),2.2,8)
    cy(m,'black',.03,.06,(.48,H+.03,.14),IR,n=14);cy(m,'steel',.13,.014,(.48,H+.067,.14),TN,n=32);b=jar(.20,.075,0,TW,1);m.merge(b,(.48,H+.074,.14));rod(m,'oak',(.02,H+.016,.24),(.17,H+.008,.21),.0035,(.60,.40,.20),6);return m
def rck():   # a rack of fired tiles and unpainted pots
    m=M();W,H,D=1.04,1.70,.40
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.045,H,.045,s*(W/2-.023),H/2,q*(D/2-.023),WD,.004)
    for i,y in enumerate((.18,.58,.98,1.38)):
        b_(m,'oak',W,.028,D,0,y,0,WD,.003)
        if i in(0,2):
            for k in range(4):
                x=-.37+.245*k
                for j in range(5+(k*3+i)%4):b_(m,'matte' if (k+i)%3==0 else 'gloss',.15,.011,.15,x,y+.021+.0125*j,0,(.66,.30,.16) if (k+i)%3==0 else ((.80,.78,.70) if j%2 else TW),.001)
                if (k+i)%3:tl(m,x,y+.0155+.0125*(5+(k*3+i)%4),0,.148,k,'y')
        elif i==1:[m.merge(jar(.26+.03*(k%2),.085,0,TW,1),(-.36+.24*k,y+.014,0)) for k in range(4)]
        else:[L(m,'matte',[(0,0),(.05,0),(.095,.06),(.10,.13),(.065,.19),(.075,.21),(.065,.21),(.055,.19),(0,.18)],(-.36+.24*k,y+.014,0),(.66,.32,.18),20) for k in range(4)]
    return m
def lot():   # a picture bingo: boards, a deck, beans
    m=M();PC=[(.66,.09,.06),(.10,.34,.14),(.05,.16,.48),(.82,.52,.06),(.50,.10,.34),(.10,.42,.46)]
    def pic(x,z,w,h,k,y):
        b_(m,'paper',w,.0015,h,x,y,z,((.85,.78,.62),(.70,.80,.84),(.86,.72,.66),(.76,.82,.66))[k%4],0);C=PC[k%6];q=w*.28;yy=y+.0012
        if k%6==0:cy(m,'paint',q,.001,(x,yy,z),C,n=14);b_(m,'paint',q*.3,.0012,q*1.5,x,yy,z-q*1.1,TG,0)        # a red fruit
        elif k%6==1:b_(m,'paint',q*.7,.001,q*2.6,x,yy,z,C,0);[b_(m,'paint',q*.5,.001,q*1.1,x+s*q*.9,yy,z-s*q*.3,C,0) for s in(-1,1)]   # a cactus
        elif k%6==2:cy(m,'paint',q*.9,.001,(x,yy,z+q*.3),C,n=14);b_(m,'paint',q*.7,.001,q*1.3,x,yy,z-q*.9,C,0)   # a jug
        elif k%6==3:cy(m,'paint',q*.8,.001,(x,yy,z),C,n=14);[b_(m,'paint',q*.25,.001,q*.5,x+q*1.2*cos(v),yy,z+q*1.2*sin(v),C,0) for v in np.arange(6)*pi/3]   # a sun
        elif k%6==4:[cy(m,'paint',q*.5,.001,(x+q*.6*cos(v),yy,z+q*.6*sin(v)),C,n=10) for v in np.arange(5)*2*pi/5];cy(m,'paint',q*.3,.0014,(x,yy,z),TY,n=10)   # a flower
        else:b_(m,'paint',q*2.2,.001,q*.6,x,yy,z+q*.6,C,0);b_(m,'paint',q*.16,.001,q*1.8,x,yy,z-q*.3,C,0);b_(m,'paint',q*.9,.001,q*1.1,x+q*.5,yy,z-q*.4,TW,0)   # a boat
    for b,(bx_,bz) in enumerate(((-.22,.02),(.02,.02))):
        b_(m,'card',.21,.004,.30,bx_,.002,bz,(.90,.87,.78),.001)
        for i in range(4):
            for j in range(4):pic(bx_-.0735+.049*i,bz-.108+.072*j,.045,.068,i*5+j*7+b*3,.0052)
    for j in range(14):b_(m,'card',.065,.0008,.10,.20,.0006+.0011*j,-.06,(.90,.87,.78) if j%2 else (.66,.09,.06),0)
    pic(.20,-.06,.058,.092,3,.0172);b_(m,'card',.065,.0008,.10,.285,.0006,-.05,(.90,.87,.78),0);pic(.285,-.05,.058,.092,1,.0022)
    L(m,'matte',[(0,0),(.035,0),(.055,.03),(.050,.03),(.032,.006),(0,.006)],(.24,0,.10),CLY,20);g=np.random.RandomState(3)
    for i in range(34):
        if i<20:v=g.rand()*6.3;R_=.036*sqrt(g.rand());p=(.24+R_*cos(v),.014+.010*g.rand(),.10+R_*sin(v))
        else:p=(-.22+.24*(i%2)-.0735+.049*(i*7%4),.0105,.02-.108+.072*(i*3%4))
        S(m,'matte',.0062,p,(.45,.16,.08) if i%3 else (.10,.05,.04),.75,8,sx=1.45)
    return m
def top():   # wooden spinning tops with a cord, and a cup-and-ball on a string
    m=M()
    for i,(x,z,a) in enumerate(((-.10,.03,1.15),(-.02,-.07,1.15),(-.17,-.06,1.15))):
        o=M();C=((.66,.09,.06),(.06,.20,.50),(.82,.52,.06))[i];L(o,'gloss',[(0,-.045),(.004,-.045),(.006,-.028),(.016,-.016),(.034,.012),(.036,.028),(.026,.040),(.008,.044),(.008,.055),(0,.056)],(0,0,0),C,20);ring(o,'gloss',.0305,.0035,(0,.006,0),TW,20);ring(o,'gloss',.0215,.003,(0,-.008,0),(.03,.03,.03),20);m.merge(o,(x,.030,z),i*2.1,1,a)
    T(m,'cord' if 0 else 'cotton',[(-.13+.05*cos(t)*(1-t/22),.003+.0008*t,.11+.03*sin(t)*(1-t/22)) for t in np.linspace(0,18,70)],.0022,5,(.85,.80,.66))
    L(m,'gloss',[(0,0),(.030,0),(.040,.02),(.036,.045),(.028,.052),(.026,.040),(.0,.030)],(.10,0,-.02),(.10,.40,.24),20);o=M();L(o,'gloss',[(0,0),(.009,0),(.010,.07),(.007,.10),(.005,.13),(0,.135)],(0,0,0),(.82,.52,.06),12);m.merge(o,(.155,.0105,.06),.5,1,pi/2);T(m,'cotton',[(.10,.05,-.02),(.06,.02,.05),(.11,.003,.10),(.17,.003,.14),(.16,.008,.07)],.0018,5,(.85,.80,.66),k=1);return m
def pap(W=2.4):   # cut paper flags on a string: flowers and lattices. hangs on a wall: x along, y up
    m=M();n=8;cs=[(.72,.06,.30),(.04,.36,.55),(.85,.42,.02),(.22,.45,.10),(.45,.10,.50),(.80,.62,.05)]
    f=lambda x:-.14*(1-(2*x/W)**2);T(m,'cotton',[(x,f(x),.012) for x in np.linspace(-W/2,W/2,25)],.0025,5,(.85,.82,.75))
    for i in range(n):
        x=-W/2+W*(i+.5)/n;w=W/n-.02;h=.21;y=f(x)-.003;C=cs[i%6];P=lambda a,b,ww,hh,r=0:(lambda o:(b_(o,'paper',ww,hh,.0012,0,0,0,C,0),m.merge(o,(x+a,y-b,.012+.004*(i%2)),0,1,0,r)))(M())
        P(0,.018,w,.036)
        for s in(-1,1):P(s*(w/2-.011),h/2,.022,h-.02)
        P(0,h-.045,w,.030)
        for k in range(9):P(-w/2+w*(k+.5)/9,h-.018,w/9*.72,w/9*.72,pi/4)
        for k in range(6):v=k*pi/3;P(.045*cos(v),h*.45+.045*sin(v),.052,.020,-v)
        P(0,h*.45,.030,.030,pi/4)
        for s in(-1,1):
            for q in(-1,1):P(s*w*.31,h*.45+q*.062,w*.30,.010,s*q*.7);P(s*w*.31,h*.45+q*.045,.030,.030,pi/4)
        for s in(-1,1):P(s*(w*.34),h*.45,w*.28,.010)
    return m
def pin():   # a paper donkey full of sweets, on its rope
    m=M();H=-.34;cs=[(.72,.06,.30),(.04,.36,.55),(.85,.50,.02),(.22,.45,.10),(.85,.20,.05)]
    def bl(w,h,d,c,rx=0):   # a block covered in rows of cut paper
        o=M();n=max(2,round(h/.032))
        for i in range(n):C=cs[i%5];b_(o,'paper',w+(.006 if i%2 else 0),h/n*.98,d+(.006 if i%2 else 0),0,-h/2+h*(i+.5)/n,0,C,.002)
        m.merge(o,c,0,1,rx)
    bl(.17,.19,.40,(0,H-.16,0));[bl(.060,.20,.065,(s*.05,H-.345,q*.155)) for s in(-1,1) for q in(-1,1)];bl(.10,.24,.11,(0,H-.02,.21),.45);bl(.105,.11,.22,(0,H+.10,.31),.25)
    for s in(-1,1):o=M();b_(o,'paper',.026,.14,.034,0,.07,0,cs[0],.002);b_(o,'paper',.014,.10,.036,0,.06,.002,cs[2],.002);m.merge(o,(s*.032,H+.14,.235),0,1,-.15,-s*.18);S(m,'paint',.012,(s*.054,H+.135,.33),(.02,.02,.02),1,8)
    for i in range(7):b_(m,'paper',.006,.13,.010,-.018+.006*i,H-.20,-.215,cs[i%5],0)
    for i in range(6):b_(m,'paper',.030,.030,.006,0,H+.13-.045*i,.155-.030*i+.03,cs[(i+1)%5],0)
    T(m,'cotton',[(0,H-.07,0),(0,H+.16,0),(0,-.01,0)],.005,6,(.80,.72,.55));return m
_h='mexico mexican puebla latin america '
S_='Puebla'
add12(S_,'Seating',[('mx_cha','Ladder-back chair with painted flowers','chair dining rush seat wood '+_h,cha,_pt),('mx_arm','Leather armchair with brass nails','armchair leather wood studs '+_h,fra,_wd),('mx_sof','Spindle sofa with striped cushions','sofa couch lounge cushions '+_h,lambda:sofb(1.98),_cu),('mx_so1','Spindle armchair with a striped cushion','armchair lounge '+_h,lambda:sofb(.84),_cu),('mx_ban','Spindle bench','bench hall entry wood '+_h,lambda:sofb(1.36,0),_wd)])
add12(S_,'Tables',[('mx_low','Low plank table with curved iron','coffee table '+_h,lambda:trst(1.16,.66,.42),_wd),('mx_din','Plank table with curved iron','dining table desk '+_h,lambda:trst(2.05,.94,.75),_wd),('mx_dsk','Small plank table with curved iron','desk writing side table '+_h,lambda:trst(1.24,.62,.75),_wd),('mx_sid','Small table with a drawer and turned legs','nightstand bedside '+_h,sid,_wd)])
add12(S_,'Beds',[('mx_bed','Bed with a flower-painted headboard','double bed blanket stripes '+_h,lambda:bedp(1.60),_cu),('mx_be1','Single bed with a flower-painted headboard','single bed child blanket '+_h,lambda:bedp(1.02),_cu)])
add12(S_,'Storage',[('mx_war','Wardrobe with carved lozenges','wardrobe closet clothes armoire '+_h,war,_wd),('mx_chs','Chest on turned legs','chest trunk box blankets '+_h,chs,_wd),('mx_tra','Painted dish cupboard with plates','hutch cupboard trastero dishes kitchen '+_h,tra,_pt)])
add12(S_,'Kitchen',[('mx_kit','Tiled brick counter with doors','kitchen cabinet base talavera tile '+_h,lambda:kit(0),_1),('mx_snk','Tiled counter with a stone sink','kitchen sink tap water '+_h,lambda:kit(1),_1),('mx_stv','Tiled stove with four burners','stove range oven cooker '+_h,lambda:kit(2),_1),('mx_cop','Hammered copper pans and a jug','copper pots pan '+_h,cop,_1)])
add12(S_,'Kitchen',[('mx_hod','Plaster hood with a row of tiles','range hood exhaust chimney '+_h,hod,_1)],'w')
add12(S_,'Dishes',[('mx_cly','Brown clay cooking pots','bean pot casserole jug chocolate '+_h,cly,_1)])
add12(S_,'Food',[('mx_mol','Avocado dip in a stone mortar','guacamole molcajete lime chips '+_h,mol,_1),('mx_pan','Basket of sweet rolls','concha bread pan dulce bakery '+_h,pan,_1)])
add12(S_,'Lamps',[('mx_lmp','Blue and white jar lamp','table lamp talavera '+_h,lmp,_1)])
add12(S_,'Lamps',[('mx_str','Star lantern of tin and glass','hanging star lamp pendant hojalata '+_h,lst,_1),('mx_cnd','Two iron hoops with candle lamps','chandelier wrought iron '+_h,cnd,_1)],'c')
add12(S_,'Lamps',[('mx_sco','Wall lamp of cut tin','sconce tin hojalata '+_h,sco,_1)],'w')
add12(S_,'Wall art',[('mx_mir','Tin mirror with painted tiles','mirror frame hojalata '+_h,mir,_1),('mx_pla','Five painted plates','plates wall talavera '+_h,pla,_1),('mx_pap','String of cut paper flags','papel picado bunting party garland '+_h,pap,_1)],'w')
add12(S_,'Little things',[('mx_jar','Blue and white jar with a lid','vase ginger jar talavera '+_h,jar,_1)])
add12(S_,'Plants',[('mx_vas','Dahlias in a painted vase','flowers bouquet '+_h,vas,_1),('mx_ora','Little orange tree in a painted pot','citrus patio tree '+_h,lambda:potp(0),_1),('mx_aga','Agave in a painted pot','maguey succulent patio '+_h,lambda:potp(1),_1),('mx_ger','Red geranium in a painted pot','pelargonium flower patio '+_h,lambda:potp(2),_1)])
add12(S_,'Workshop',[('mx_wrk','Tile painter’s table','pottery paint brushes studio talavera craft '+_h,wrk,_1),('mx_rck','Rack of tiles and unpainted pots','pottery shelf kiln studio '+_h,rck,_1)])
add12(S_,'Play',[('mx_lot','Picture bingo with beans','loteria board game cards '+_h,lot,_1),('mx_top','Spinning tops and a cup-and-ball','trompo balero toy wooden '+_h,top,_1)])
add12(S_,'Play',[('mx_pin','Paper donkey piñata','piñata party sweets birthday '+_h,pin,_1)],'c')
LAMP.update(mx_lmp=(-.12,1.1),mx_str=(.9,1.6),mx_cnd=(.9,2.0),mx_sco=(.9,.9))
KIT2+=KIT12[K139:]
import opener;opener.OWN['mx_war']=lambda:war(1);opener.OWN['mx_chs']=lambda:chs(1);opener.OWN['mx_tra']=lambda:tra(1);opener.OWN['mx_kit']=lambda:kit(0,1);opener.OWN['mx_snk']=lambda:kit(1,1);opener.OWN['mx_stv']=lambda:kit(2,1)
