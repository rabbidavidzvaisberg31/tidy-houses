"""Furniture and things for an old courtyard house in Beijing, lived in today: dark polished wood with round legs, a couch to sit on by day and sleep on by night, a warm platform of bricks, lanterns, a seven-string zither, a swallow kite, goldfish in a big glazed bowl. Our own designs; nothing is copied, nothing carries writing."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K148=len(KIT12);_cy0=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=24,rx=0,rz=0):return _cy0(m,mat,r,h,(c[0],c[1]+h/2,c[2]),C,n=n,rx=rx,rz=rz)   # stands on its height
_v=open(__file__.replace('kit2.py','kit144.py')).read();exec(_v[_v.index('def f_('):_v.index('_b0=bowl')]);_b0=bowl
_v=open(__file__.replace('kit2.py','kit118.py')).read();exec(_v[_v.index('def bowl('):_v.index('def cnpan(')]);_sb=bowl;bowl=_b0
_v=open(__file__.replace('kit2.py','kit147.py')).read();exec(_v[_v.index('WA=(.34'):_v.index('# ---- to sit on')]);exec(_v[_v.index('def quilt_('):_v.index('def ban(')]);exec(_v[_v.index('def fold_('):_v.index('def mun(')]);exec(_v[_v.index('def kitu('):_v.index('def hang(')]);exec(_v[_v.index('def box_l('):_v.index('def flo(')]);exec(_v[_v.index('def poly('):_v.index('def pat(')])
# darker, redder wood than in Seoul; brass; blue on white
WA=(.27,.105,.055);WD=(.15,.055,.032);WL=(.36,.155,.080);WJ=(.21,.080,.042);IN=(.50,.34,.20);BL=(.035,.085,.33);WH=(.87,.88,.87);RO=(.58,.10,.07);GR=(.09,.22,.15);SA=(.80,.70,.50);GT=(.30,.30,.29);JD=(.33,.48,.38);SI=(.90,.84,.68)
g_=lambda m,a,b,r=.014,C=WA,n=9:rod(m,'oak',a,b,r,C,n)
def soft(m,w,h,d,x,y,z,C=(1,1,1),r=.03,p=.014):BW(m,'linen',w,h,d,(x,y,z),C,r=r,seg=2,puff=p)
def step_(m,w,h,x,y,z,C=WA,t=.014,mat='oak',k=(.24,.20)):   # lattice that steps inwards round an open middle; x,y the lower middle
    a,b=w*k[0],h*k[1];q=lambda ww,hh,xx,yy:b_(m,mat,ww,hh,t,x+xx,y+yy,z,C,.001)
    for s in(-1,1):
        q(.012,h-2*b+.012,s*(w/2-a),h/2);q(w-2*a,.012,0,b if s<0 else h-b)
        for e in(-1,1):q(.012,b,s*w/6,b/2 if e<0 else h-b/2)
        for v in(.33,.67):q(a,.012,s*(w/2-a/2),h*v)
# ---- to sit on
def hat():   # the back rail runs on past its posts and lifts at the ends; so do the arms
    m=M();W,D,H=.58,.46,.49;f=D/2-.02;b=-D/2+.02
    for s in(-1,1):
        x=s*(W/2-.02);T(m,'oak',[(x,0,b),(x*.98,H,b),(x*.96,.86,b-.030),(x*.95,1.06,b-.060)],.017,10,WA);T(m,'oak',[(x,0,f),(x*.98,H,f),(x*.96,.72,f-.03)],.017,10,WA)
        T(m,'oak',[(x*.955,.755,b-.022),(x*1.02,.765,-.02),(x*1.00,.735,f-.03),(x*1.05,.735,f+.045)],.0145,10,WA);S(m,'oak',.0150,(x*1.05,.735,f+.045),WA,1,8);g_(m,(x*1.01,H,0),(x*1.03,.755,-.01),.0095)
        g_(m,(x,.15,b),(x,.15,f),.012);g_(m,(x,H-.07,b),(x,H-.07,f),.011)
    for z,y in((f,.075),(b,.20)):b_(m,'oak',W-.05,.030,.026,0,y,z,WA,.008)
    for z in(f,b):g_(m,(-W/2+.02,H-.07,z),(W/2-.02,H-.07,z),.011)
    for s in(-1,1):b_(m,'oak',.045,.05,.014,s*(W/2-.055),H-.045,f,WA,.004)
    b_(m,'oak',W+.02,.034,D+.02,0,H-.005,0,WA,.012);f_(m,'rattan',W-.09,.006,D-.09,0,H+.011,0,(.62,.46,.25));T(m,'oak',[(-.37,1.095,b-.050),(-.27,1.060,b-.070),(-.12,1.085,b-.080),(0,1.10,b-.084),(.12,1.085,b-.080),(.27,1.060,b-.070),(.37,1.095,b-.050)],.018,10,WA);[S(m,'oak',.0185,(s*.37,1.095,b-.050),WA,1,8) for s in(-1,1)]
    for i in range(8):v0,v1=i/8,(i+1)/8;y0,y1=H+.01+v0*.58,H+.01+v1*.58;zz=lambda v:b-.006-.030*sin(pi*v*.9)-.060*v**2;g=M();l=hypot(y1-y0,zz(v1)-zz(v0));b_(g,'oak',.155,l+.002,.012,0,l/2,0,WL,0);m.merge(g,(0,y0,zz(v0)),0,1,atan2(zz(v1)-zz(v0),y1-y0),0)
    g=M();cy(g,'oak',.045,.006,(0,0,0),WA,20);ring(g,'oak',.045,.004,(0,.006,0),WD,20,0,6);m.merge(g,(0,H+.42,b-.033),0,1,pi/2-.05,0);return m
def rnd():   # one long rail sweeps down from the back into both arms
    m=M();W,D,H=.60,.47,.48;f=D/2-.02;b=-D/2+.02;P=[]
    for t in np.linspace(-1,1,17):
        a=t*2.20;r=.335;k=abs(t);P.append((r*sin(a)*(1+.02*k),.965-.235*k**1.5,-.005-r*.86*cos(a)+.02))
    P=[(-.335,.735,f+.055)]+P+[(.335,.735,f+.055)];T(m,'oak',P,.0175,10,WA);[S(m,'oak',.019,(s*.335,.735,f+.055),WA,1,8) for s in(-1,1)]
    for s in(-1,1):
        x=s*(W/2-.02);T(m,'oak',[(x,0,b),(x*.98,H,b),(x*.88,.905,b-.025)],.0165,10,WA);T(m,'oak',[(x,0,f),(x*.98,H,f),(x*1.02,.755,f-.02)],.0165,10,WA);g_(m,(x,.15,b),(x,.15,f),.012);g_(m,(x,H-.07,b),(x,H-.07,f),.011);T(m,'oak',[(x*1.0,H,.01),(x*1.10,.62,.005),(x*1.14,.81,0)],.0095,8,WA)
    for z,y in((f,.075),(b,.20)):b_(m,'oak',W-.05,.030,.026,0,y,z,WA,.008)
    for z in(f,b):g_(m,(-W/2+.02,H-.07,z),(W/2-.02,H-.07,z),.011)
    b_(m,'oak',W+.02,.034,D+.02,0,H-.005,0,WA,.012);f_(m,'rattan',W-.09,.006,D-.09,0,H+.011,0,(.62,.46,.25))
    for i in range(8):v0,v1=i/8,(i+1)/8;L_=.47;y0=H+.01+v0*L_;zz=lambda v:b-.006-.020*sin(pi*v)-.065*v;l=hypot(L_/8,zz(v1)-zz(v0));g=M();b_(g,'oak',.16,l+.002,.012,0,l/2,0,WL,0);m.merge(g,(0,y0,zz(v0)),0,1,atan2(zz(v1)-zz(v0),L_/8),0)
    return m
def sid():   # a dining chair without arms, its back a tall plain board
    m=M();W,D,H=.48,.44,.47;f=D/2-.02;b=-D/2+.02
    for s in(-1,1):x=s*(W/2-.02);T(m,'oak',[(x,0,b),(x,H,b),(x*.97,.98,b-.045)],.015,9,WA);g_(m,(x,0,f),(x,H,f),.015);g_(m,(x,.16,b),(x,.16,f),.011);g_(m,(x,H-.06,b),(x,H-.06,f),.010)
    for z,y in((f,.085),(b,.21),(f,H-.06),(b,H-.06)):g_(m,(-W/2+.02,y,z),(W/2-.02,y,z),.011)
    b_(m,'oak',W+.01,.030,D+.01,0,H-.005,0,WA,.010);soft(m,W-.06,.040,D-.06,0,H+.024,.005,r=.018,p=.010);T(m,'oak',[(-.245,1.00,b-.045),(-.12,.985,b-.050),(0,1.0,b-.052),(.12,.985,b-.050),(.245,1.00,b-.045)],.016,9,WA)
    for i in range(6):v0,v1=i/6,(i+1)/6;L_=.50;zz=lambda v:b-.004-.014*sin(pi*v)-.045*v;l=hypot(L_/6,zz(v1)-zz(v0));g=M();b_(g,'oak',.125,l+.002,.011,0,l/2,0,WL,0);m.merge(g,(0,H+.01+v0*L_,zz(v0)),0,1,atan2(zz(v1)-zz(v0),L_/6),0)
    return m
def drum(st=0):   # a stool shaped like a drum, with two rows of studs
    m=M();C=(1,1,1);mt='limest' if st else 'gloss';H=.45;P=[(0,0),(.125,0),(.135,.02),(.172,.12),(.186,.225),(.172,.33),(.140,.43),(.130,H-.006),(.120,H),(0,H)];L(m,mt,P,(0,0,0),(.52,.51,.48) if st else C,36)
    for y,r in((.065,.155),(H-.065,.157)):
        ring(m,mt,r+.006,.005,(0,y-.026 if y<.2 else y+.026,0),(.44,.43,.40) if st else BL,36,0,6)
        for i in range(18):a=i*pi/9;S(m,mt,.0105,((r+.008)*cos(a),y,(r+.008)*sin(a)),(.44,.43,.40) if st else BL,1,7)
    if not st:
        for i in range(6):   # a round flower between the rows
            a=i*pi/3;o=M();[S(o,'gloss',.024,(.034*cos(q*pi/3),.034*sin(q*pi/3),-.003),BL,1,10) for q in range(6)];S(o,'gloss',.020,(0,0,0),BL,1,10);o2=M();o2.merge(o,(0,.225,.166),0);m.merge(o2,(0,0,0),a)
    return m
def squ():   # a square stool with curved rails under the seat
    m=M();W,H=.42,.48
    for s in(-1,1):
        for q in(-1,1):g_(m,(s*(W/2-.025),0,q*(W/2-.025)),(s*(W/2-.035),H-.02,q*(W/2-.035)),.0155)
    b_(m,'oak',W,.034,W,0,H-.017,0,WA,.012);f_(m,'rattan',W-.10,.004,W-.10,0,H+.001,0,(.62,.46,.25))
    for k in range(4):
        o=M();x=W/2-.03;T(o,'oak',[(-x,.345,x),(-x*.55,.350,x),(-x*.38,.405,x),(x*.38,.405,x),(x*.55,.350,x),(x,.345,x)],.0095,8,WA);[g_(o,(e*.05,.405,x),(e*.05,H-.03,x),.008) for e in(-1,1)];m.merge(o,(0,0,0),k*pi/2)
    return m
def cou():   # long enough to lie on: three low rails of lattice, a firm seat, two bolsters
    m=M();W,D,H=2.06,.98,.44;yr=.37
    b_(m,'oak',W,.065,D,0,H-.033,0,WA,.016);f_(m,'oak',W-.10,.10,.018,0,H-.110,D/2-.035,WJ);[f_(m,'oak',.018,.10,D-.10,s*(W/2-.035),H-.110,0,WJ) for s in(-1,1)]
    for s in(-1,1):
        for q in(-1,1):legc(m,s*(W/2-.075),q*(D/2-.075),H-.05,s*1.1,q*1.1,WA,.040)
    def rail(o,w,h):
        for s in(-1,1):b_(o,'oak',.032,h,.030,s*(w/2-.016),h/2,0,WA,.006);b_(o,'oak',w,.030,.030,0,(.015 if s<0 else h-.015),0,WA,.006)
        n=max(1,round(w/.62));v=(w-.064)/n
        for i in range(n):x=-w/2+.032+v*(i+.5);step_(o,v-.01,h-.06,x,.030,0,WL,.016,k=(.16,.24));(b_(o,'oak',.020,h-.05,.022,x-v/2,h/2,0,WA,.003) if i else None);g=M();cy(g,'oak',.052,.012,(0,-.006,0),WL,20);ring(g,'oak',.052,.006,(0,0,0),WA,20,0,7);o.merge(g,(x,h/2,0),0,1,pi/2,0)
    o=M();rail(o,W-.03,yr+.05);m.merge(o,(0,H-.002,-D/2+.030));
    for s in(-1,1):o=M();rail(o,D-.10,yr-.06);m.merge(o,(s*(W/2-.030),H-.002,.030),pi/2)
    soft(m,W-.13,.085,D-.13,0,H+.043,.020,r=.030,p=.010)
    for s in(-1,1):o=M();cy(o,'linen',.085,.62,(0,-.31,0),SA,22);[cy(o,'linen',.030,.012,(0,e*.316-.006,0),RO,16) for e in(-1,1)];m.merge(o,(s*(W/2-.17),H+.168,.02),0,1,pi/2,0)
    for x,C in((-.42,RO),(.42,JD)):o=M();BW(o,'linen',.44,.40,.13,(0,0,0),C,r=.05,seg=2,puff=.030);m.merge(o,(x,H+.275,-D/2+.165),0,1,-.24,0)
    return m
# ---- tables
def rtab(W,D,H,leg=.021,hump=1,f=0):   # round legs, a curved brace under every side
    m=M();b_(m,'oak',W,.036,D,0,H-.018,0,WA,.012);ix,iz=W/2-.055,D/2-.055;b_(m,'oak',W-.09,.045,.020,0,H-.058,iz,WJ,.004);b_(m,'oak',W-.09,.045,.020,0,H-.058,-iz,WJ,.004)
    for s in(-1,1):
        b_(m,'oak',.020,.045,D-.09,s*ix,H-.058,0,WJ,.004)
        for q in(-1,1):g_(m,(s*(ix+.008),0,q*(iz+.008)),(s*ix,H-.03,q*iz),leg,n=12)
    y0=H-.20;y1=H-.115
    def br(o,x,z):T(o,'oak',[(-x,y0,z),(-x+.13,y0+.004,z),(-x+.20,y1,z),(x-.20,y1,z),(x-.13,y0+.004,z),(x,y0,z)] if x>.24 else [(-x,y0,z),(-x*.5,y0+.006,z),(-x*.36,y1,z),(x*.36,y1,z),(x*.5,y0+.006,z),(x,y0,z)],.0115,9,WA)
    for k in range(4):o=M();a=(ix,iz) if k%2==0 else (iz,ix);br(o,*a);[g_(o,(e*a[0]*.35,y1,a[1]),(e*a[0]*.35,H-.06,a[1]),.008) for e in(-1,1)];m.merge(o,(0,0,0),k*pi/2)
    return m
def sidt():   # a long narrow table for the wall: the ends of its top turn up, its legs stand in from the ends
    m=M();W,D,H=1.90,.42,.88;b_(m,'oak',W-.06,.032,D,0,H-.016,0,WA,.005)
    for s in(-1,1):T(m,'oak',[(s*(W/2-.06),H-.006,0),(s*(W/2-.02),H+.004,0),(s*(W/2),H+.032,0),(s*(W/2-.008),H+.060,0)],.012,8,WA) if 0 else None;[b_(m,'oak',.030,.020,D,s*(W/2-.045+.016*i),H-.008+.0065*i*i,0,WA,.004) for i in range(4)];x=s*(W/2-.30);[g_(m,(x+s*.02,.045,q*(D/2-.07)),(x,H-.03,q*(D/2-.07)),.0215,n=12) for q in(-1,1)];b_(m,'oak',.055,.045,D-.02,x+s*.02,.0225,0,WA,.010);o=M();step_(o,D-.19,.52,0,.12,0,WL,.014);m.merge(o,(x+s*.006,0,0),pi/2);[b_(m,'oak',.020,.022,D-.14,x+s*.01,y,0,WA,.003) for y in(.12,.64)]
    for q in(-1,1):
        z=q*(D/2-.07);b_(m,'oak',W-.34,.050,.018,0,H-.058,z,WA,.003)
        for s in(-1,1):   # a small scroll of wood in the corner of each leg
            for e in(-1,1):x=s*(W/2-.30);o=M();[ring(o,'oak',.030-.009*i,.006,(0,0,0),WA,18,0,6) for i in range(2)];m.merge(o,(x+e*.052,H-.100,z),0,1,pi/2,0)
    return m
def low():   # a small low table that stands on the couch or the warm platform
    m=M();W,D,H=.84,.54,.29;b_(m,'oak',W,.030,D,0,H-.015,0,WA,.010);[b_(m,'oak',W-.10,.045,.016,0,H-.052,s*(D/2-.045),WJ,.004) for s in(-1,1)];[b_(m,'oak',.016,.045,D-.10,s*(W/2-.045),H-.052,0,WJ,.004) for s in(-1,1)]
    for s in(-1,1):
        for q in(-1,1):legc(m,s*(W/2-.055),q*(D/2-.055),H-.02,s*.7,q*.7,WA,.022)
    return m
def dsk(o=0):   # a writing table: two drawers on each side, room for the knees
    m=M();W,D,H=1.44,.70,.79;b_(m,'oak',W,.032,D,0,H-.016,0,WA,.010)
    for s in(-1,1):
        x=s*(W/2-.235);w=.40
        for a in(-1,1):
            for q in(-1,1):b_(m,'oak',.032,H-.03,.032,x+a*(w/2-.016),(H-.03)/2,q*(D/2-.035),WA,.006)
        f_(m,'oak',w-.05,.30,.010,x,H-.19,-D/2+.035,WJ);[f_(m,'oak',.010,.30,D-.09,x+a*(w/2-.016),H-.19,0,WJ) for a in(-1,1)];b_(m,'oak',w-.04,.014,D-.06,x,H-.345,0,WJ,0);b_(m,'oak',w-.03,.016,D-.07,x,H-.187,0,WJ,0)
        for j in(0,1):draw1(m,w-.070,.138,x,H-.337+.157*j,D/2-.036,.24 if o and j==1 and s>0 else .17 if o and j==0 and s<0 else 0,WL,.46)
        step_(m,w-.08,D-.10,x,0,0) if 0 else None;b_(m,'oak',w-.03,.020,.022,x,.11,D/2-.035,WA,.003);b_(m,'oak',w-.03,.020,.022,x,.11,-D/2+.035,WA,.003);[b_(m,'oak',.022,.020,D-.10,x+a*(w/2-.016),.11,0,WA,.003) for a in(-1,1)];[b_(m,'oak',.012,.012,D-.10,x-w/2+.05+.075*i,.113,0,WL,0) for i in range(5)]
    f_(m,'oak',.64,.090,.016,0,H-.080,D/2-.035,WJ);f_(m,'oak',.64,.090,.016,0,H-.080,-D/2+.035,WJ)
    if o:[b_(m,'paper',.19,.008,.26,W/2-.235,H-.165+.009*i,D/2+.06,[SI,CR][i%2],0) for i in range(4)]
    return m
def nst(o=0):
    m=M();W,D,H=.46,.38,.56
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.030,H-.02,.030,s*(W/2-.02),(H-.02)/2,q*(D/2-.02),WA,.006)
    b_(m,'oak',W+.03,.026,D+.03,0,H-.013,0,WA,.010);b_(m,'oak',W-.03,.016,D-.03,0,.17,0,WJ,0);b_(m,'oak',W-.03,.014,D-.03,0,H-.185,0,WJ,0);f_(m,'oak',W-.05,.150,.010,0,H-.105,-D/2+.02,WJ);[f_(m,'oak',.010,.150,D-.05,s*(W/2-.02),H-.105,0,WJ) for s in(-1,1)];draw1(m,W-.075,.132,0,H-.172,D/2-.020,.18 if o else 0,WL,.28);fold_(m,0,.178,0,SI,3,.28,.24);return m
# ---- to sleep on
def kan():   # the warm platform: bricks with a wooden edge, felt and mats on top, a small fire door in front, bedding for two
    m=M();W,D,H=3.24,1.95,.50;n=13;h=.066
    for j in range(7):
        k=n+(j%2);w=W/n
        for i in range(k):
            x0=max(-W/2,-W/2+w*(i-(j%2)*.5));x1=min(W/2,-W/2+w*(i+1-(j%2)*.5))
            if x1-x0>.02 and not(abs((x0+x1)/2-.9)<.22 and j in(1,2,3)):t=(.40+.05*((i*7+j*5)%4)/3);b_(m,'matte',x1-x0-.008,h-.008,.03,(x0+x1)/2,h*(j+.5),D/2-.017,(t,t*.99,t*.96),.004)
    f_(m,'matte',W-.01,H-.07,D-.045,0,(H-.07)/2,-.02,(.56,.55,.51));b_(m,'oak',W,.065,.085,0,H-.032,D/2-.035,WA,.016);f_(m,'rattan',W-.01,.012,D-.08,0,H-.026,-.04,(.66,.52,.30));soft(m,W-.05,.035,D-.13,0,H-.005,-.045,(.80,.74,.60),r=.014,p=.002)
    b_(m,'steel',.30,.19,.014,.9,.165,D/2+.002,IR,.004);b_(m,'steel',.22,.115,.012,.9,.170,D/2+.012,(.10,.10,.10),.004);S(m,'brass',.011,(.98,.170,D/2+.026),BZ,1,8);y=H+.012
    for x,C in((1.02,RO),(.02,JD)):
        soft(m,.92,.055,1.72,x,y+.028,-.06,(.86,.82,.72),.022,.006);soft(m,.96,.060,1.18,x,y+.085,.19,C,.026,.016);soft(m,.96,.022,.20,x,y+.120,-.31,WH,.009,.002);soft(m,.50,.11,.28,x,y+.105,-.73,WH,.05,.026);[b_(m,'linen',.90,.008,.010,x,y+.118,.19+q*.19,tuple(np.array(C)*.75),.002) for q in(-1,0,1,2)] if 0 else None
    quilt_(m,-1.24,y,-.55,.62,.70,[SA,RO,SI,JD],5,.085);return m
def bed(W=1.60,L_=2.06):   # a low frame, lattice at the head, round posts
    m=M();b_(m,'oak',W+.10,.075,L_+.06,0,.245,0,WA,.016);f_(m,'oak',W+.0,.03,L_-.02,0,.285,0,WJ)
    for s in(-1,1):
        for z in(-L_/2+.07,L_/2-.07):legc(m,s*(W/2-.03),z,.22,s*.8,(1 if z>0 else -1)*.8,WA,.036)
        g_(m,(s*(W/2+.02),.05,-L_/2-.015),(s*(W/2+.02),1.10,-L_/2-.015),.024,n=12);S(m,'oak',.030,(s*(W/2+.02),1.115,-L_/2-.015),WA,1,12)
    for y in(.42,1.06):b_(m,'oak',W+.04,.034,.034,0,y,-L_/2-.015,WA,.008)
    n=3 if W>1.2 else 2;v=(W)/n
    for i in range(n):x=-W/2+v*(i+.5);step_(m,v-.02,.60,x,.437,-L_/2-.015,WL,.016);(b_(m,'oak',.024,.61,.026,x-v/2,.74,-L_/2-.015,WA,.004) if i else None);b_(m,'silk' if 0 else 'linen',v*.50,.34,.006,x,.737,-L_/2-.015,SI,.001)
    soft(m,W-.03,.20,L_-.06,0,.395,.02,(.92,.90,.85),.05,.014);l=L_*.66;soft(m,W+.02,.060,l,0,.520,(L_-l)/2+.01,r=.028,p=.018);soft(m,W+.02,.024,.28,0,.557,(L_-l)/2+.01-l/2+.14,WH,.011,.002)
    k=2 if W>1.2 else 1
    for i in range(k):soft(m,.56,.13,.34,(i-(k-1)/2)*W/2,.560,-L_/2+.24,WH,.06,.030)
    return m
# ---- to put things in
def rpl(m,x,y,z,r=.075):   # a round brass plate across the gap between two doors, with two drops
    o=M();cy(o,'brass',r,.005,(0,0,0),BZ,32);ring(o,'brass',r*.93,.003,(0,.005,0),BZ,32,0,6);m.merge(o,(x,y,z),0,1,pi/2,0);[T(m,'brass',[(x+s*.022,y+.012,z+.006),(x+s*.022,y+.010,z+.016),(x+s*.024,y-.030,z+.014)],.0045,7,BZ) for s in(-1,1)]
def war(o=0):   # a tall cupboard a little narrower at the top than at the foot, two plain doors, a round brass plate
    m=M();W,D,H=1.10,.54,1.96;t=.022
    for s in(-1,1):
        for q in(-1,1):g_(m,(s*(W/2-.018),0,q*(D/2-.018)),(s*(W/2-.042),H-.03,q*(D/2-.030)),.021,n=12)
        o_=M();f_(o_,'oak',D-.07,H-.24,.014,0,(H-.24)/2,0,WJ);m.merge(o_,(s*(W/2-.034),.19,0),pi/2)
    b_(m,'oak',W+.03,.036,D+.03,0,H-.018,0,WA,.014);f_(m,'oak',W-.08,H-.24,.012,0,.19+(H-.24)/2,-D/2+.028,WJ);[b_(m,'oak',W-.07,.020,D-.05,0,y,0,WJ,0) for y in(.19,H-.045)];b_(m,'oak',W-.05,.030,.022,0,.165,D/2-.022,WA,.004);T(m,'oak',[(-W/2+.03,.06,D/2-.022),(-.34,.115,D/2-.022),(.34,.115,D/2-.022),(W/2-.03,.06,D/2-.022)],.010,8,WA)
    w=W/2-.045
    for s in(-1,1):leaf1(m,w-.003,H-.275,s*w,.205,D/2-.030,s,o,WA,WL)
    if not o:rpl(m,0,1.05,D/2-.018)
    for y in(.70,1.18):b_(m,'oak',W-.09,.016,D-.08,0,y,-.01,IN,0)
    if o:[quilt_(m,x,.205,-.02,.44,.38,[[RO,SI],[JD,SA]][i],4,.095) for i,x in enumerate((-.24,.24))];[fold_(m,-.33+.22*i,.712,-.02,[BL,SI,JD,RO][i],6,.19,.34) for i in range(4)];[fold_(m,-.33+.22*i,1.192,-.02,[SA,RO,SI,BL][i],5,.19,.34) for i in range(4)]
    return m
def sde(o=0):   # a long cupboard for the wall: three drawers over four doors
    m=M();W,D,H=1.64,.46,.87;b_(m,'oak',W+.05,.034,D+.03,0,H-.017,0,WA,.012)
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.038,H-.03,.038,s*(W/2-.022),(H-.03)/2,q*(D/2-.022),WA,.007)
        f_(m,'oak',.014,H-.20,D-.06,s*(W/2-.022),.15+(H-.20)/2,0,WJ)
    f_(m,'oak',W-.07,H-.20,.012,0,.15+(H-.20)/2,-D/2+.020,WJ);[b_(m,'oak',W-.06,.018,D-.05,0,y,0,WJ,0) for y in(.155,H-.215)];b_(m,'oak',W-.07,.026,.024,0,.135,D/2-.022,WA,.004);[b_(m,'oak',.07,.045,.014,s*(W/2-.075),.105,D/2-.022,WA,.004) for s in(-1,1)];w=(W-.088)/3
    for i in range(3):draw1(m,w-.014,.138,-W/2+.044+w*(i+.5),H-.196,D/2-.024,.20 if o and i==0 else 0,WL,.34)
    v=(W-.088)/4
    for i in range(4):s=-1 if i%2==0 else 1;leaf1(m,v-.005,H-.20-.220+.02,-W/2+.044+v*(i+(0 if s<0 else 1)),.172,D/2-.024,s,o,WA,WL)
    b_(m,'oak',.022,H-.38,D-.07,0,.165+(H-.38)/2,0,WJ,0)
    if o:[bowl(m,'gloss',.075,.060,-.62+.19*i,.166+.028*j,-.02,WH if (i+j)%2 else BL) for i in range(3) for j in range(3)];fold_(m,.20,.166,-.02,RO,7,.26,.30);fold_(m,.55,.166,-.02,SI,9,.26,.30)
    return m
def chs(o=0):   # a chest with a flat lid and brass corners
    m=M();W,D,H=.92,.52,.56;h=H-.11;t=.022
    for s in(-1,1):f_(m,'oak',t,h-.06,D,s*(W/2-t/2),.06+(h-.06)/2,0,WA);f_(m,'oak',W-2*t+.002,h-.06,t,0,.06+(h-.06)/2,s*(D/2-t/2),WA);b_(m,'oak',.09,.06,D-.01,s*(W/2-.05),.03,0,WD,.010)
    f_(m,'oak',W-.03,.016,D-.03,0,.070,0,IN);d=M();f_(d,'oak',W+.012,.022,D+.012,0,.098,D/2,WA);[f_(d,'oak',W+.012,.090,t,0,.046,D/2+q*(D/2-t/2+.006),WA) for q in(-1,1)];[f_(d,'oak',t,.090,D-.03,s*(W/2-t/2+.006),.046,D/2,WA) for s in(-1,1)]
    for s in(-1,1):
        for q in(-1,1):b_(d,'brass',.075,.004,.075,s*(W/2-.030),.1095,D/2+q*(D/2-.030),BZ,0)
    o_=M();cy(o_,'brass',.062,.005,(0,0,0),BZ,30);d.merge(o_,(0,.0,D+.008),0,1,pi/2,0);b_(d,'brass',.05,.075,.008,0,.0,D+.014,BZ,.003);m.merge(d,(0,h,-D/2),0,1,-1.35 if o else 0,0)
    for s in(-1,1):[b_(m,'brass',.070,.075,.004,s*(W/2-.034),y,D/2+.001,BZ,0) for y in(.10,h-.05)];T(m,'brass',[(s*(W/2+.002),.36,-.06),(s*(W/2+.030),.30,-.05),(s*(W/2+.030),.30,.05),(s*(W/2+.002),.36,.06)],.006,7,BZ)
    if o:quilt_(m,-.20,.080,0,.42,.44,[RO,SI,BL],4,.082);quilt_(m,.22,.080,0,.38,.44,[JD,SA],4,.078)
    return m
def cur():   # shelves of uneven sizes, each place for one thing only
    m=M();W,D,H=1.10,.34,1.84;b=.06
    for s in(-1,1):
        for q in(-1,1):b_(m,'oak',.030,H,.030,s*(W/2-.015),H/2,q*(D/2-.015),WA,.005)
    h_=lambda x0,x1,y:(b_(m,'oak',x1-x0,.020,D-.006,(x0+x1)/2,y,0,WA,.002));v_=lambda x,y0,y1:b_(m,'oak',.020,y1-y0,D-.010,x,(y0+y1)/2,0,WA,.002);X0,X1=-W/2+.015,W/2-.015
    for y in(.10,.56,H-.012):h_(X0,X1,y)
    v_(-.12,.57,1.02);h_(X0,.20,1.02);h_(-.12,X1,.80);v_(.20,.81,1.33);h_(.20,X1,1.33);v_(-.20,1.03,1.52);h_(X0,-.20,1.52);h_(-.20,.20,1.38);v_(.08,1.39,H-.02);h_(.20,X1,1.07) if 0 else None
    y=.11;h=.44;f_(m,'oak',W-.04,h,.010,0,y+h/2,-D/2+.014,WJ);[f_(m,'oak',.010,h,D-.05,s*(W/2-.014),y+h/2,0,WJ) for s in(-1,1)];w=(W-.064)/2;return m,w,y,h,D
def curo(o=0):
    m,w,y,h,D=cur();[leaf1(m,w-.003,h-.004,s*w,y+.002,D/2-.014,s,o,WA,WL) for s in(-1,1)]
    if o:[b_(m,'paper',.26,.09,.20,-.33+.33*i,y+.055,-.03,[RO,SI,BL][i],.004) for i in range(3)];[b_(m,'paper',.24,.08,.19,-.30+.33*i,y+.142,-.03,[SI,BL,SA][i],.004) for i in range(2)]
    return m
def hang(o=0,W=.90,h=.70,D=.30):   # a wall cupboard whose doors have stepped lattice
    m=M();C=(1,1,1);P='gloss';z0=D/2
    for s in(-1,1):b_(m,P,.020,h,D,s*(W/2-.010),0,z0,C,.002);b_(m,P,W,.020,D,0,s*(h/2-.010),z0,C,.002)
    b_(m,P,W-.02,h-.02,.008,0,0,.006,CR,0);b_(m,P,W-.04,.014,D-.05,0,0,z0-.02,CR,0);w=W/2-.006
    for s in(-1,1):
        d=M();c=-s*w/2;e=.040;H=h-.030
        for q in(-1,1):b_(d,P,e,H,.020,c+q*(w/2-e/2),H/2,0,C,.003);b_(d,P,w-2*e+.002,e,.020,c,H/2+q*(H/2-e/2),0,C,.003)
        f_(d,P,w-2*e+.004,H-2*e+.004,.008,c,H/2,-.004,(.93,.93,.92));step_(d,w-2*e,H-2*e,c,e,.006,C,.008,P);S(d,'brass',.011,(-s*(w-.022),H*.35,.020),BZ,1,10);m.merge(d,(s*(W/2-.004),-h/2+.015,D+.001),s*1.8 if o else 0)
    for i in range(5):[bowl(m,'gloss',.062,.050,-.33+.165*i,.010+.026*j,z0-.02,WH if (i+j)%2 else BL) for j in(0,1)]
    for i in range(6):cy(m,'gloss',.10,.010,(-.24,-h/2+.022+.011*i,z0-.02),[WH,BL][i%2],28)
    for i in range(4):cy(m,'gloss',.040,.075,(.02+.10*i,-h/2+.021,z0-.02),[WH,BL,WH,BL][i],18)
    return m
# ---- light
def lan6(m,y0,y1,r,C=WA,k=6,ears=1):   # a six-sided lantern: a frame of thin wood, pale silk, a little roof
    a=np.arange(k)*2*pi/k+pi/k;P=lambda q,y:(r*q*cos(t),y,r*q*sin(t));H=y1-y0;L(m,'shade',[(r*.96,y0+.02),(r*.96,y1-.02)],(0,0,0),(.96,.88,.70),k);S(m,'glow',min(.05,r*.3),(0,(y0+y1)/2,0),(1,.84,.58),1.3,14)
    for j,t in enumerate(a):
        u=t+2*pi/k;rod(m,'oak',P(1,y0-.01),P(1,y1+.01),.009,C,8)
        for y,q in((y0,1),(y1,1),(y0+H*.20,1),(y1-H*.20,1)):rod(m,'oak',(r*q*cos(t),y,r*q*sin(t)),(r*q*cos(u),y,r*q*sin(u)),.0075 if y in(y0,y1) else .0045,C,6)
        for f in(.33,.67):
            x,z=r*(cos(t)*(1-f)+cos(u)*f),r*(sin(t)*(1-f)+sin(u)*f);[rod(m,'oak',(x,c,z),(x,d,z),.004,C,5) for c,d in((y0,y0+H*.20),(y1-H*.20,y1))]
        if ears:T(m,'oak',[(r*.5*cos(t),y1+.055,r*.5*sin(t)),(r*1.02*cos(t),y1+.030,r*1.02*sin(t)),(r*1.28*cos(t),y1+.070,r*1.28*sin(t))],.007,7,C)
    L(m,'oak',[(r*1.04,y1+.006),(r*1.04,y1+.022),(r*.5,y1+.060),(0,y1+.070)],(0,0,0),WJ,k);L(m,'oak',[(0,y0-.018),(r*1.03,y0-.018),(r*1.03,y0-.004)],(0,0,0),WJ,k)
def tass(m,x,y,z,l=.16,C=RO):S(m,'matte',.014,(x,y,z),C,1,8);L(m,'matte',[(0,y-l),(.016,y-l),(.011,y-.03),(.004,y-.008)],(x,0,z),C,10)
def pen():
    m=M();cy(m,'oak',.055,.020,(0,-.020,0),WA,20);rod(m,'black',(0,-.02,0),(0,-.34,0),.004,SN,6);lan6(m,-.72,-.42,.19)
    for i in range(6):a=i*pi/3+pi/6;tass(m,.243*cos(a),-.365,.243*sin(a),.13)
    tass(m,0,-.755,0,.15);return m
def cei():
    m=M();W=.46;h=.10;b_(m,'oak',W,.016,W,0,-.008,0,WA,0)
    for s in(-1,1):b_(m,'oak',W,h,.018,0,-h/2,s*(W/2-.009),WA,.003);b_(m,'oak',.018,h,W,s*(W/2-.009),-h/2,0,WA,.003)
    f_(m,'glow',W-.04,.004,W-.04,0,-h+.014,0,(1,.90,.72));o=M();step_(o,W-.03,W-.03,0,-(W-.03)/2,0,WA,.012,k=(.22,.22));m.merge(o,(0,-h+.006,0),0,1,pi/2,0);return m
def lmp():
    m=M();lan6(m,.075,.30,.095,ears=0);[rod(m,'oak',(.085*cos(a),0,.085*sin(a)),(.085*cos(a),.07,.085*sin(a)),.010,WA,8) for a in np.arange(3)*2*pi/3];return m
def flo():
    m=M();cy(m,'oak',.15,.030,(0,0,0),WA,28);[legc(m,.10*cos(a),.10*sin(a),.06,cos(a),sin(a),WA,.014) for a in np.arange(4)*pi/2] if 0 else None;g_(m,(0,.03,0),(0,1.12,0),.018,n=12);[T(m,'oak',[(.13*cos(a),.03,.13*sin(a)),(.05*cos(a),.10,.05*sin(a)),(.017*cos(a),.26,.017*sin(a))],.010,8,WA) for a in np.arange(4)*pi/2];o=M();lan6(o,0,.34,.15);m.merge(o,(0,1.14,0));return m
def sco():   # a half lantern against the wall. origin at the wall
    m=M();b_(m,'oak',.13,.36,.014,0,0,.007,WA,.004);T(m,'oak',[(0,.13,.01),(0,.17,.06),(0,.165,.11)],.008,8,WA);o=M();lan6(o,-.11,.10,.072,ears=0);m.merge(o,(0,0,.11));tass(m,0,-.145,.11,.09);return m
def owl():   # a square lantern of black iron and milky glass. origin at the wall
    m=M();b_(m,'steel',.09,.18,.012,0,.05,.006,IR,.004);T(m,'steel',[(0,.11,.01),(0,.155,.05),(0,.150,.115)],.008,8,IR);z=.115;rod(m,'steel',(0,.15,z),(0,.10,z),.005,IR,6)
    L(m,'steel',[(0,.115),(.020,.105),(.060,.078),(.108,.074),(.108,.064),(0,.066)],(0,0,z),IR,4) if 0 else L(m,'steel',[(0,.115),(.020,.105),(.060,.080),(.102,.074),(.102,.064),(0,.066)],(0,0,z),IR,6);cy(m,'glow',.060,.155,(0,-.095,z),(1,.88,.66),6);cy(m,'steel',.080,.012,(0,-.110,z),IR,6)
    for i in range(6):a=i*pi/3;rod(m,'steel',(.068*cos(a),-.10,z+.068*sin(a)),(.068*cos(a),.068,z+.068*sin(a)),.0045,IR,6)
    return m
# ---- music, games, things to play with outside
def qin():   # a long flat zither with seven strings on a narrow table
    m=rtab(1.30,.38,.68,.018);y=.68;n=12;LQ=(.055,.022,.016);X=np.linspace(-.60,.60,n+1)
    for i in range(n):
        x=(X[i]+X[i+1])/2;u=(x+.60)/1.2;w=.088+.016*sin(pi*min(1,u*1.05))+.006*(u>.62)-(.014 if .74<u<.84 or .08<u<.20 else 0)
        for j in range(5):t=-1+.5*j;b_(m,'gloss',X[i+1]-X[i]+.0005,.022,w*.42,x,y+.038+.012*(1-t*t),w*t*.80,LQ,0)
    for x in(-.18,.52):[b_(m,'oak',.030,.020,.022,x,y+.012,s*.05,WJ,.004) for s in(-1,1)]
    b_(m,'oak',.014,.016,.170,.50,y+.062,0,WD,.003);b_(m,'oak',.014,.010,.120,-.595,y+.050,0,WD,.003)
    for i in range(7):z=-.060+.120*i/6;rod(m,'matte',(.50,y+.071,z),(-.595,y+.0655,z*.62),.0011,(.86,.82,.70),4);tass(m,.545,y-.005,z,.07,BL) if i%3==0 else None
    L_=1.09
    for i,f in enumerate((1/8,1/6,1/5,1/4,1/3,2/5,1/2,3/5,2/3,3/4,4/5,5/6,7/8)):cy(m,'gloss',.0062 if i==6 else .0045,.0012,(.50-L_*f,y+.0600,-.073),(.90,.89,.82),12)
    return m
def erh():   # a fiddle with two strings on a stand, its bow hanging from the pegs
    m=M();cy(m,'oak',.13,.022,(0,0,0),WA,26);[b_(m,'oak',.018,.13,.05,s*.062,.085,0,WA,.004) for s in(-1,1)];y=.20;o=M();cy(o,'oak',.046,.13,(0,-.065,0),WJ,6);cy(o,'leather',.044,.003,(0,.065,0),(.46,.36,.20),6);ring(o,'oak',.045,.004,(0,-.065,0),WD,24,0,6);m.merge(o,(0,y,0),0,1,pi/2,0);b_(m,'oak',.15,.014,.05,0,.150,0,WA,.004)
    T(m,'oak',[(0,y+.04,0),(0,.60,0),(0,.86,0),(0,.93,-.012),(0,.965,-.045)],.0095,9,WJ)
    for q,s in((.80,1),(.87,1)):o=M();cy(o,'oak',.008,.11,(0,-.03,0),WA,10);L(o,'oak',[(0,-.075),(.012,-.075),(.015,-.045),(.008,-.03)],(0,0,0),WA,12);m.merge(o,(0,q,-.02),0,1,-pi/2,0)
    for x,q in((-.003,.80),(.003,.87)):rod(m,'steel',(x,q,.012),(x,y+.01,.072),.0009,(.7,.7,.68),4)
    b_(m,'oak',.020,.008,.008,0,y+.008,.072,WL,.001);T(m,'bamboo',[(.030,.16,.040),(.045,.50,.050),(.034,.86,.035)],.0038,7,(.62,.46,.24));rod(m,'matte',(.030,.17,.046),(.034,.85,.041),.0026,(.88,.84,.74),5);return m
def dia():   # two hollow wheels on one axle, two sticks and a string
    m=M();o=M()
    for s in(-1,1):o2=M();cy(o2,'bamboo',.062,.034,(0,.020,0),(.66,.44,.20),30);ring(o2,'gloss',.062,.0045,(0,.022,0),RO,30,0,6);ring(o2,'gloss',.062,.0045,(0,.052,0),RO,30,0,6);cy(o2,'gloss',.040,.002,(0,.0545,0),JD,26);cy(o2,'gloss',.018,.003,(0,.055,0),SA,20);[b_(o2,'black',.022,.014,.004,.0615*cos(a),.037,.0615*sin(a),SN,0) for a in(0,pi/2,pi,1.5*pi)];o.merge(o2,(0,0,0),0,1,0 if s>0 else pi,0)
    cy(o,'oak',.009,.05,(0,-.025,0),WL,12);m.merge(o,(0,.067,0),.5,1,0,pi/2)
    for s in(-1,1):rod(m,'bamboo',(s*.02-.10,.007,.12+s*.018),(s*.05+.30,.007,.15+s*.03),.0065,(.68,.50,.27),9);rod(m,'matte',(s*.02-.10,.007,.12+s*.018),(s*.02-.02,.007,.124+s*.019),.0085,RO,9)
    T(m,'matte',[(.35,.005,.180),(.40,.004,.10),(.30,.004,.02),(.20,.004,.06),(.26,.004,.10),(.25,.005,.120)],.0016,5,(.86,.83,.74));return m
def jia():   # a kicking shuttlecock: a few bright feathers over a flat washer
    m=M();cy(m,'steel',.020,.006,(0,0,0),(.60,.52,.34),22);cy(m,'leather',.018,.005,(0,.006,0),(.30,.14,.07),20);cy(m,'matte',.006,.03,(0,.01,0),CR,10)
    for i in range(7):
        a=i*2*pi/7;C=[RO,OC,JD,BL][i%4];d=(cos(a)*.42,1,sin(a)*.42);rod(m,'matte',(0,.03,0),(d[0]*.15,.03+.15*.92,d[2]*.15),.0012,CR,5)
        for s in(-1,1):leaf_(m,[np.array((d[0]*.035*k,.03+.033*k,d[2]*.035*k)) for k in(1,2,3,4)],[np.array((d[0]-s*sin(a)*.5,1,d[2]+s*cos(a)*.5))]*4,[np.array((cos(a),-.3,sin(a)))]*4,.050,.026,[C]*4)
    return m
def sil(m,Q,z,C,d=.002):poly(m,Q,z,C);poly_b(m,Q,z-.0006,C)
def poly_b(m,Q,z,C,mat='paper'):
    Q=[(float(x),float(y)) for x,y in Q];a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(Q,Q[1:]+Q[:1]));Q=Q[::-1] if a>0 else Q;V=np.array([(x,y,z) for x,y in Q]);F=np.array([(0,i,i+1) for i in range(1,len(Q)-1)]);m.add(mat,V,F,np.zeros((len(V),2)),np.array([C]*len(V),float),np.tile((0,0,-1.),(len(V),1)))
def swa():   # a swallow kite: broad curved wings, a forked tail, painted in black, blue and red. origin: wall, middle
    m=M();z=.014;K_=(.05,.055,.07)
    for s in(-1,1):   # wings in strips, so the curved edge stays clean
        t=np.linspace(0,1,13);top=.17+.06*np.sin(t*pi*.85)-.02*t;bot=.00+.10*np.sin(t*pi*.5)**1.5;X=s*(.055+.445*t)
        for i in range(12):sil(m,[(X[i],bot[i]),(X[i+1],bot[i+1]),(X[i+1],top[i+1]),(X[i],top[i])],z,K_ if 2<=i else BL)
        for i in range(3,11):c=(X[i]+X[i+1])/2;y=(top[i]+bot[i]+top[i+1]+bot[i+1])/4;h=(top[i]-bot[i])*.30;[poly(m,[(c+e*.010+.007*cos(a),y+h*.6*sin(a)) for a in np.arange(10)*pi/5],z+.0010,[CR,RO][i%2]) for e in(0,)]
        for i in range(2,12):poly(m,[(X[i],top[i]-.020),(X[i+1],top[i+1]-.020),(X[i+1],top[i+1]-.008),(X[i],top[i]-.008)],z+.0010,JD)
        sil(m,[(s*.005,-.16),(s*.055,-.14),(s*.215,-.50),(s*.150,-.50)],z+.0004,K_);[poly(m,[(s*(.055+.035*k)+.013*cos(a),-.215-.075*k+.020*sin(a)) for a in np.arange(10)*pi/5],z+.0016,[BL,RO,CR,JD][k]) for k in range(4)]
    a=np.arange(28)*2*pi/28;sil(m,[(.078*cos(t),.035+.215*sin(t)) for t in a],z+.0020,K_);poly(m,[(.056*cos(t),.000+.155*sin(t)) for t in a],z+.0032,CR);poly(m,[(.062*cos(t),.245+.060*sin(t)) for t in a],z+.0036,K_)
    for s in(-1,1):poly(m,[(s*.027+.017*cos(t),.255+.021*sin(t)) for t in a],z+.0046,CR);poly(m,[(s*.025+.009*cos(t),.255+.012*sin(t)) for t in a],z+.0054,K_)
    poly(m,[(-.012,.222),(.012,.222),(0,.190)],z+.0050,OC)
    for k,(r,C) in enumerate(((.040,RO),(.026,CR),(.013,BL))):poly(m,[(r*cos(t),.060+r*sin(t)) for t in a],z+.0044+.0009*k,C)
    for k in range(3):poly(m,[((.040-.008*k)*cos(t),-.030-.045*k+.012*sin(t)) for t in a],z+.0044,[BL,JD,RO][k])
    for p,q in(((-.50,.19),(.50,.19)),((0,.28),(0,-.16)),((-.18,-.49),(.0,-.15)),((.18,-.49),(0,-.15))):rod(m,'bamboo',(*p,z-.006),(*q,z-.006),.0032,(.70,.55,.30),6)
    return m
def tan():   # a square cut into seven pieces, in its flat box
    m=M();W=.24;b_(m,'oak',W+.03,.012,W+.03,0,.006,0,WA,.003);[b_(m,'oak',W+.03,.014,.010,0,.017,s*(W/2+.010),WA,.002) for s in(-1,1)];[b_(m,'oak',.010,.014,W+.03,s*(W/2+.010),.017,0,WA,.002) for s in(-1,1)]
    P=[([(0,0),(4,0),(2,2)],RO),([(0,0),(2,2),(0,4)],OC),([(4,0),(4,2),(3,1)],JD),([(2,2),(3,1),(4,2),(3,3)],BL),([(1,3),(2,2),(3,3)],SA),([(0,4),(1,3),(3,3),(2,4)],SG),([(4,2),(4,4),(2,4)],(.42,.22,.40))]
    def pc(Q,C,y):   # a thin tile of any outline
        Q=np.array(Q,float);c=Q.mean(0);Q=c+(Q-c)*(1-.012/np.linalg.norm(Q-c,axis=1,keepdims=True)*3.2*.12);a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(Q,np.roll(Q,-1,0)));Q=Q if a<0 else Q[::-1];n=len(Q);h=.007
        V=np.array([(x,y+h,z) for x,z in Q]);F=np.array([(0,i,i+1) for i in range(1,n-1)]);nn=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]])[1];F=F if nn>0 else F[:,::-1];m.add('gloss',V,F,np.zeros((n,2)),np.array([C]*n,float),np.tile((0,1.,0),(n,1)))
        for p,q in zip(Q,np.roll(Q,-1,0)):
            V=np.array([(p[0],y,p[1]),(q[0],y,q[1]),(q[0],y+h,q[1]),(p[0],y+h,p[1])]);N=np.cross(V[1]-V[0],V[2]-V[0]);N/=np.linalg.norm(N);o=np.array(((p[0]+q[0])/2-Q.mean(0)[0],0,(p[1]+q[1])/2-Q.mean(0)[1]));F=np.array([(0,1,2),(0,2,3)])
            if N@o<0:N=-N;F=F[:,::-1]
            m.add('gloss',V,F,np.zeros((4,2)),np.array([C]*4,float),np.tile(N,(4,1)))
    u=W/4
    for Q,C in P:pc([(-W/2+x*u,-W/2+z*u) for x,z in Q],C,.012)
    return m
def bur():   # a puzzle of six notched bars that lock into one another
    m=M();a=.028;l=.13;y=l/2+.004;w=[WL,(.62,.42,.20),WA]
    for s in(-1,1):b_(m,'oak',l,a-.001,a-.001,0,y+s*a/2,0,w[0],.002) if 0 else None
    for s in(-1,1):b_(m,'oak',l,2*a-.001,a-.001,0,y,s*a/2,w[0],.002);b_(m,'oak',a-.001,l,2*a-.0012,s*a/2,y,0,w[1],.002);b_(m,'oak',2*a-.0012,a-.001,l,0,y+s*a/2,0,w[2],.002)
    return m
# ---- the court
def fis():   # a wide glazed bowl on a stone ring, with goldfish and two floating leaves
    m=M();cy(m,'limest',.27,.16,(0,0,0),(.50,.49,.46),28);R=.40;L(m,'gloss',[(0,.16),(.24,.16),(.27,.18),(.37,.34),(R,.52),(R-.005,.62),(R+.030,.645),(R+.030,.665),(R-.020,.665),(R-.032,.62),(R-.030,.52),(.33,.34),(.22,.21),(0,.20)],(0,0,0),(.085,.20,.17),44)
    for y,r in((.50,R-.004),(.30,.348)):ring(m,'gloss',r,.006,(0,y,0),(.12,.26,.21),44,0,6)
    cy(m,'gloss',R-.033,.002,(0,.585,0),(.045,.10,.085),40)
    for i,(x,z,a,C,l) in enumerate(((.10,.12,.6,(.85,.20,.03),.075),(-.12,.05,2.6,(.88,.30,.05),.065),(.02,-.16,4.2,(.90,.84,.74),.07),(-.05,.20,1.7,(.80,.14,.04),.055))):
        o=M();S(o,'gloss',l*.34,(0,0,0),C,.55,12);b=M();b.merge(o,(0,0,0),0,1);o2=M();S(o2,'gloss',l*.22,(l*.30,0,0),C,.6,10);S(o2,'gloss',l*.20,(-l*.30,0,0),C,.5,10);b.merge(o2,(0,0,0))
        for s in(-1,1):leaf_(b,[np.array((-l*.40,0,0.))],[np.array((-1,0,s*.55))],[np.array((0,1.,0))],l*.75,l*.42,[tuple(np.array(C)*1.1)]);leaf_(b,[np.array((l*.05,.001,s*l*.16))],[np.array((-.7,0,s))],[np.array((0,1.,0))],l*.30,l*.20,[C])
        m.merge(b,(x,.5885,z),a)
    for x,z,r,q in((-.19,-.14,.088,.3),(.23,-.07,.070,2.0),(.16,-.21,.050,4.)):
        n=22;V=[(x,.591,z)]+[(x+r*cos(q+.22+5.84*i/n),.593+.004*sin(3*i),z+r*sin(q+.22+5.84*i/n)) for i in range(n+1)];F=np.array([(0,i+1,i) for i in range(1,n+1)]);m.add('leafm',np.array(V),F,np.zeros((len(V),2)),np.array([(.10,.30,.07)]*len(V)),np.tile((0,1.,0),(len(V),1)))
    for k in range(2):
        for i in range(8):a=i*pi/4+k*.4;leaf_(m,[np.array((-.16,.595,-.10))],[np.array((cos(a),.9+k*.9,sin(a)))],[np.array((-cos(a),.6,-sin(a)))],.048-.008*k,.024,[(.88,.42,.50)])
    S(m,'matte',.011,(-.16,.608,-.10),OC,.7,10);return m
def stb():   # a round stone table on a drum-shaped foot
    m=M();L(m,'limest',[(0,0),(.20,0),(.215,.03),(.165,.16),(.155,.34),(.175,.52),(.24,.635),(0,.635)],(0,0,0),(.50,.49,.46),36);L(m,'limest',[(0,.635),(.43,.635),(.455,.655),(.455,.695),(.44,.71),(0,.71)],(0,0,0),(.58,.57,.54),48)
    for r in(.06,.13,.20):pass
    for i in range(17):u=-.16+.02*i;b_(m,'matte',.0016,.0010,.32,u,.7106,0,(.24,.24,.23),0) if i%2==0 else None;b_(m,'matte',.32,.0010,.0016,0,.7108,u,(.24,.24,.23),0) if i%2==0 else None
    return m
def rck():   # a tall stone that water has eaten into holes, on a low stone tray
    m=M();rs=np.random.RandomState(9);C=(.52,.51,.48);b_(m,'limest',.95,.13,.56,0,.065,0,(.46,.45,.42),.020);b_(m,'limest',.84,.03,.45,0,.140,0,(.36,.35,.32),.006)
    K_=[((-.20,.14,0),(-.23,.45,.03),(-.15,.72,.0),(-.02,.90,-.03),(.10,1.10,.0),(.07,1.34,.02)),((.20,.14,.02),(.25,.38,-.02),(.17,.62,.03),(.22,.84,.0),(.12,1.06,.0)),((-.23,.45,.03),(-.05,.50,.05),(.10,.44,.0),(.24,.40,-.02)),((-.15,.72,.0),(-.28,.88,.03),(-.22,1.08,.0),(-.06,1.14,.02),(.10,1.16,.0)),((.0,.14,-.04),(.02,.32,-.05),(-.05,.50,.02))]
    h=.022;ax=[np.arange(a,b,h) for a,b in((-.42,.42),(.10,1.50),(-.24,.24))];G_=np.stack(np.meshgrid(*ax,indexing='ij'),-1);F=np.full(G_.shape[:3],9.)
    for j,P in enumerate(K_):
        r0=(.088,.080,.056,.064,.056)[j]
        for p,q in zip(P,P[1:]):p,q=np.array(p),np.array(q);d=q-p;t=np.clip(((G_-p)@d)/(d@d),0,1)[...,None];e=np.linalg.norm((G_-p-t*d)*(1,.9,1.15),axis=-1)-r0;k=.045;u=np.clip(.5+.5*(F-e)/k,0,1);F=F*(1-u)+e*u-k*u*(1-u)
    x,y,z=np.moveaxis(G_,-1,0);F=F+.016*np.sin(19*x+3*np.sin(11*y))*np.sin(15*y+2*np.sin(13*z))+.010*np.sin(37*x+1)*np.sin(33*y+2*np.sin(20*x))*np.sin(31*z+2);F=np.maximum(F,.125-y)
    sg=F<0;cell={};V=[]   # one corner for every small cube the surface passes through, a square for every edge it crosses
    c=np.zeros(tuple(n-1 for n in sg.shape),int)
    for o in np.ndindex(2,2,2):c+=sg[tuple(slice(k,(k-1) or None) for k in o)]
    for i,j,k in np.argwhere((c>0)&(c<8)):
        w=[]
        for a in np.ndindex(2,2,2):
            for q in range(3):
                if a[q]==0:
                    b=list(a);b[q]=1;p=(i+a[0],j+a[1],k+a[2]);g=(i+b[0],j+b[1],k+b[2])
                    if sg[p]!=sg[g]:t=F[p]/(F[p]-F[g]);w.append(G_[p]*(1-t)+G_[g]*t)
        cell[i,j,k]=len(V);V.append(np.mean(w,0))
    V=np.array(V);T_=[]
    for q in range(3):
        a,b=[(1,2),(2,0),(0,1)][q];s0=[slice(None)]*3;s1=[slice(None)]*3;s0[q]=slice(None,-1);s1[q]=slice(1,None)
        for p in np.argwhere(sg[tuple(s0)]!=sg[tuple(s1)]):
            Q=[]
            for da,db in((0,0),(-1,0),(-1,-1),(0,-1)):g=p.copy();g[a]+=da;g[b]+=db;Q.append(cell.get(tuple(int(v) for v in g),-1))
            if min(Q)<0:continue
            Q=Q if sg[tuple(p)] else Q[::-1];T_+=[(Q[0],Q[1],Q[2]),(Q[0],Q[2],Q[3])]
    T_=np.array(T_);n=np.cross(V[T_[:,1]]-V[T_[:,0]],V[T_[:,2]]-V[T_[:,0]]);N=np.zeros_like(V);[np.add.at(N,T_[:,k],n) for k in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    if (N*(V-V.mean(0)))[:,0].sum()<0:T_=T_[:,::-1];N=-N
    m.add('limest',V,T_,np.c_[V[:,0]+V[:,2],V[:,1]],np.array(C)*(.80+.34*np.clip((V[:,1:2]-.1)/1.3,0,1)),N)
    for i in range(16):a=rs.rand()*2*pi;S(m,'matte',.018+.014*rs.rand(),(.38*cos(a)*rs.rand()**.3,.158,.20*sin(a)),(.16,.24,.08),.5,8)
    return m
def pom():   # a small pomegranate tree in a glazed pot, with ripe fruit
    m=M();rs=np.random.RandomState(6);L(m,'gloss',[(0,0),(.17,0),(.19,.02),(.235,.20),(.25,.34),(.275,.36),(.275,.385),(.235,.385),(.225,.34),(0,.34)],(0,0,0),(.055,.13,.30),36);cy(m,'soil',.228,.006,(0,.345,0),(.16,.10,.06),28);K_=(.28,.20,.13);T(m,'oak',[(0,.34,0),(.03,.55,.01),(-.02,.78,.0),(.01,.96,.02)],.028,9,K_)
    E=[]
    for i in range(11):
        a=i*2.4;y=.72+.030*i;l=.34-.012*i;p=(.0,y,.01);q=(l*.55*cos(a),y+.14,l*.55*sin(a));e=(l*cos(a),y+.25,l*sin(a));T(m,'oak',[p,q,e],.011,6,K_);E+=[np.array(q),(np.array(q)+e)/2,np.array(e)]
    P=[];D_=[];N=[];C=[]
    for e in E:
        for k in range(30):d=rs.randn(3);d/=np.linalg.norm(d);P.append(e+d*.095*rs.rand()**.5);D_.append(d+(0,.25,0));v=np.cross(d,rs.randn(3));N.append(v*.35+(0,1.,0)+d*.35);g=.8+.5*rs.rand();C.append((.085*g,.24*g,.050*g))
    leaf_(m,P,D_,N,.058,.018,C)
    for i in(2,7,11,16,20,26,31):
        e=E[i]+np.array((0,-.085,0))+rs.randn(3)*.015;r=.033+.008*rs.rand();S(m,'gloss',r,e,(.68,.11,.045),.95,14);rod(m,'oak',e,e+np.array((0,.075,0)),.003,K_,5);[leaf_(m,[e+np.array((0,-r*.85,0))],[np.array((cos(a)*.6,-1,sin(a)*.6))],[np.array((cos(a),.4,sin(a)))],.016,.010,[(.70,.22,.06)]) for a in np.arange(5)*2*pi/5]
    return m
# ---- pictures and small things
def scrn():   # a folding screen: four leaves, silk behind stepped lattice, solid feet
    m=M();w,h=.50,1.78;x=-2*w*cos(.26);z0=0
    for i in range(4):
        o=M();a=.26*(1 if i%2 else -1)
        for s in(-1,1):b_(o,'oak',.034,h,.030,s*(w/2-.019),h/2,0,WA,.005)
        for y in(.13,.52,.60,h-.05):b_(o,'oak',w-.06,.032,.028,0,y,0,WA,.004)
        f_(o,'oak',w-.065,.37,.012,0,.325,0,WL);b_(o,'oak',w-.18,.25,.018,0,.325,0,WA,.008);H=h-.05-.60-.032;f_(o,'linen',w-.065,H,.004,0,.616+H/2,-.004,SI);step_(o,w-.068,H,0,.616,.003,WA,.016)
        m.merge(o,(x+w/2*cos(a),0,z0-(w/2)*sin(a)),a);x+=w*cos(a);z0-=w*sin(a)
    return m
def scl():   # a hanging scroll: bamboo in a few strokes of ink. origin: wall, middle
    m=M();W,H=.52,1.50;f_(m,'linen',W,H,.004,0,0,.008,(.52,.56,.48));f_(m,'paper',W-.10,H*.66,.003,0,-.02,.0105,(.90,.87,.78));z=.0125;I_=(.07,.075,.075)
    for y,r in((H/2,.009),(-H/2,.014)):rod(m,'oak',(-W/2-.035,y,.018),(W/2+.035,y,.018),r,WD,10)
    T(m,'matte',[(-.14,H/2,.018),(0,H/2+.10,.008),(.14,H/2,.018)],.0022,5,RO)
    def st(x0,y0,x1,y1,w0,w1,C=I_):
        d=np.array((x1-x0,y1-y0));l=np.linalg.norm(d);n=np.array((-d[1],d[0]))/l;p,q=np.array((x0,y0)),np.array((x1,y1));poly(m,[tuple(p+n*w0),tuple(p-n*w0),tuple(q-n*w1),tuple(q+n*w1)],z,C)
    for x,l,t,C in((-.08,8,.018,I_),(.06,6,.009,(.20,.21,.21))):
        for k in range(l):y=-.49+.112*k;xx=lambda v:x+.05*sin(v*1.6);st(xx(y),y,xx(y+.104),y+.104,t/2,t/2,C)
    rs=np.random.RandomState(3)
    for k in range(13):
        bx=-.07+.05*rs.randn()*.6+.03*(k%3);by=-.20+.050*k
        if by>.42:continue
        for e in range(rs.randint(3,6)):
            a=-pi/2+rs.choice((-1,1))*(.35+.75*rs.rand());l=.085+.055*rs.rand();c=min(.19,max(-.19,bx+l*cos(a)));d_=by+l*sin(a);mx,my=(bx+c)/2,(by+d_)/2;n=np.array((-(d_-by),c-bx));n=n/np.linalg.norm(n)*.0085;poly(m,[(bx,by),(mx-n[0],my-n[1]),(c,d_),(mx+n[0],my+n[1])],z+.0003*(1+(k*5+e)%6),I_ if rs.rand()<.65 else (.26,.27,.27))
    return m
def vin(m,prof,y0,y1,k,rs,C=BL):   # a running vine painted round a pot; prof gives the radius at a height
    for j in range(k):
        a0=2*pi*j/k;P=[]
        for t in np.linspace(0,1,19):y=(y0+y1)/2+(y1-y0)*.30*sin(t*2*pi);r=prof(y)+.0012;a=a0+t*2*pi/k;P.append((r*cos(a),y,r*sin(a)))
        T(m,'gloss',P,.0022,5,C)
        for i,t in enumerate((.25,.75)):y=(y0+y1)/2+(y1-y0)*.02*(-1)**i;r=prof(y)-.0062;a=a0+t*2*pi/k;[S(m,'gloss',.0095,((r)*cos(a+.11*cos(q)*.09/prof(y)),y+.012*sin(q),(r)*sin(a+.11*cos(q)*.09/prof(y))),C,1,8) for q in np.arange(5)*2*pi/5]
def vas():   # a tall bottle with a round body, white with blue painting
    m=M();P=[(0,0),(.062,0),(.066,.012),(.060,.022),(.085,.07),(.108,.13),(.112,.17),(.095,.225),(.055,.275),(.034,.32),(.030,.38),(.036,.43),(.046,.445),(.040,.447),(.026,.42),(0,.41)];L(m,'gloss',P,(0,0,0),WH,44);pr=lambda y:float(np.interp(y,[p[1] for p in P[3:12]],[p[0] for p in P[3:12]]))
    for y,t in((.030,.0025),(.085,.0022),(.215,.0022),(.285,.0030),(.345,.0018),(.405,.0030)):ring(m,'gloss',pr(y)+.0008,t,(0,y,0),BL,44,0,5)
    vin(m,pr,.095,.205,6,None);return m
def gin():   # a round-shouldered jar with a lid
    m=M();P=[(0,0),(.075,0),(.078,.010),(.088,.04),(.112,.12),(.122,.18),(.112,.235),(.075,.270),(.060,.275),(0,.275)];L(m,'gloss',P,(0,0,0),WH,44);L(m,'gloss',[(.066,.270),(.068,.300),(.058,.315),(.016,.322),(.016,.330),(.020,.340),(.012,.352),(0,.354)],(0,0,0),WH,36);pr=lambda y:float(np.interp(y,[p[1] for p in P[1:8]],[p[0] for p in P[1:8]]))
    for y in(.020,.055,.245):ring(m,'gloss',pr(y)+.0008,.0026,(0,y,0),BL,44,0,5)
    ring(m,'gloss',.0685,.0028,(0,.290,0),BL,36,0,5);vin(m,pr,.07,.235,5,None);return m
def brs():   # a rack with four brushes, an ink stone, a stick of ink, a roll of paper
    m=M();[b_(m,'oak',.016,.20,.020,s*.13,.11,-.05,WA,.003) for s in(-1,1)];[b_(m,'oak',.030,.016,.10,s*.13,.008,-.05,WA,.004) for s in(-1,1)];T(m,'oak',[(-.155,.222,-.05),(-.13,.210,-.05),(.13,.210,-.05),(.155,.222,-.05)],.0075,8,WA)
    for i,(x,l) in enumerate(((-.085,.13),(-.030,.12),(.030,.125),(.085,.11))):rod(m,'bamboo',(x,.198,-.05),(x,.198-l*.75,-.05),.0042,(.66,.50,.28),8);L(m,'matte',[(0,.198-l*1.12),(.0055,.198-l*.93),(.0048,.198-l*.75),(0,.198-l*.75)],(x,0,-.05),(.30,.20,.12) if i%2 else (.84,.80,.70),12)
    b_(m,'slate' if 0 else 'matte',.12,.020,.085,-.05,.010,.06,(.055,.057,.060),.006);cy(m,'gloss',.030,.0012,(-.058,.0198,.06),(.015,.016,.018),24);b_(m,'gloss',.060,.010,.016,.055,.006,.045,(.02,.02,.022),.002);o=M();cy(o,'paper',.016,.24,(0,-.12,0),CR,16);m.merge(o,(.02,.016,.125),0,1,0,pi/2);b_(m,'matte',.014,.007,.014,.110,.0035,.06,RO,.002) if 0 else None;return m
def teas():   # three cups with lids on saucers, and a small pot
    m=M();b_(m,'oak',.44,.018,.28,0,.012,0,WA,.005);[b_(m,'oak',.44,.016,.010,0,.026,s*.135,WJ,.002) for s in(-1,1)];y=.021;L(m,'gloss',[(0,y),(.034,y),(.052,y+.035),(.050,y+.062),(.030,y+.082),(0,y+.083)],(-.12,0,-.03),WH,28);S(m,'gloss',.009,(-.12,y+.092,-.03),BL,1,10);T(m,'gloss',[(-.073,y+.03,-.03),(-.050,y+.045,-.03),(-.040,y+.072,-.03)],[.012,.008,.006],8,WH);T(m,'gloss',[(-.168,y+.068,-.03),(-.198,y+.060,-.03),(-.196,y+.028,-.03),(-.170,y+.020,-.03)],.0055,7,BL);ring(m,'gloss',.0523,.002,(-.12,y+.040,-.03),BL,28,0,5)
    for x,z in((.02,.055),(.13,.045),(.07,-.065)):L(m,'gloss',[(0,y),(.022,y),(.050,y+.010),(.050,y+.013),(.022,y+.006),(0,y+.006)],(x,0,z),WH,26);bowl(m,'gloss',.043,.042,x,y+.006,z,WH,.003,26);L(m,'gloss',[(.039,y+.046),(.030,y+.056),(.012,y+.060),(.014,y+.068),(0,y+.068)],(x,0,z),WH,26);ring(m,'gloss',.0425,.0018,(x,y+.044,z),BL,26,0,5);ring(m,'gloss',.050,.0016,(x,y+.0125,z),BL,26,0,5)
    return m
def haw():   # sugar-coated hawthorn on sticks, standing in a jar
    m=M();L(m,'gloss',[(0,0),(.045,0),(.052,.04),(.050,.10),(.054,.115),(.046,.115),(.044,.02),(0,.015)],(0,0,0),JD,26)
    for i,(a,t) in enumerate(((0,.16),(1.6,.18),(3.1,.15),(4.6,.19))):
        d=np.array((cos(a)*t,1,sin(a)*t));d/=np.linalg.norm(d);p=np.array((cos(a)*.012,.02,sin(a)*.012));rod(m,'bamboo',p,p+d*.36,.0024,(.74,.60,.36),6);[S(m,'gloss',.0165,p+d*(.15+.031*k),(.62,.035,.025),.95,12) for k in range(6)]
    return m
def noo():   # a bowl of noodles with dark sauce, shreds of cucumber and radish
    m=M();bowl(m,'gloss',.105,.085,0,0,0,WH,.005,34);ring(m,'gloss',.104,.002,(0,.074,0),BL,34,0,5);rs=np.random.RandomState(4)
    for i in range(34):a=rs.rand()*6.28;r=.030+.050*rs.rand();P=[(r*cos(a+t)*(1+.1*sin(3*t)),.066+.014*(1-r/.085)+.005*sin(5*t+i),r*sin(a+t)) for t in np.linspace(0,1.8+1.5*rs.rand(),8)];T(m,'matte',P,.0029,5,(.84,.72,.46))
    S(m,'gloss',.032,(0,.083,0),(.10,.040,.018),.40,16);[b_(m,'matte',.045,.004,.005,-.045+.010*cos(k),.088+.002*(k%3),.030+.004*k-.01,(.28,.50,.16) if k%3 else (.80,.86,.66),.001) for k in range(7)];[b_(m,'matte',.040,.004,.005,.045,.088+.002*(k%3),-.030-.004*k+.01,(.84,.34,.38) if k%2 else CR,.001) for k in range(6)]
    [rod(m,'bamboo',(.05,.094,.02+.012*s),(.20,.088,.085+.014*s),.0032,(.45,.22,.10),6) for s in(-1,1)];return m
def bao():   # two bamboo steamers, the upper one open, with round buns
    m=M();C=(.72,.55,.30)
    def ste(y,r=.14,h=.065):
        L(m,'bamboo',[(r,y),(r+.002,y+h*.5),(r,y+h),(r-.010,y+h),(r-.010,y)],(0,0,0),C,36);[ring(m,'bamboo',r+.001,.0045,(0,y+h*v,0),(.60,.43,.22),36,0,6) for v in(.10,.88)];[b_(m,'bamboo',2*sqrt(max(0,(r-.012)**2-z*z)),.004,.014,0,y+.014,z,(.66,.50,.28),0) for z in np.arange(-.12,.121,.018)]
    ste(0);ste(.068);y=.086
    for i in range(6):
        a=i*pi/3;r=.083;x,z=(r*cos(a),r*sin(a));L(m,'matte',[(0,y),(.030,y),(.038,y+.014),(.030,y+.032),(.010,y+.042),(0,y+.040)],(x,0,z),(.93,.91,.86),22);[T(m,'matte',[(x+.030*cos(b),y+.030,z+.030*sin(b)),(x+.016*cos(b+.3),y+.040,z+.016*sin(b+.3)),(x+.004*cos(b+.6),y+.043,z+.004*sin(b+.6))],.0022,5,(.90,.88,.82)) for b in np.arange(8)*pi/4]
    L(m,'matte',[(0,y),(.030,y),(.038,y+.014),(.030,y+.032),(.010,y+.042),(0,y+.040)],(0,0,0),(.93,.91,.86),22);o=M();L(o,'bamboo',[(.146,0),(.146,.020),(.10,.042),(0,.050)],(0,0,0),C,36);ring(o,'bamboo',.146,.005,(0,.012,0),(.60,.43,.22),36,0,6);T(o,'jute',[(-.025,.049,0),(0,.072,0),(.025,.049,0)],.005,6,(.55,.40,.22));m.merge(o,(.235,.128,0),0,1,0,-1.05);return m
def htr():   # an electric heater that fills up with warmth at night. stands in front of the wall
    m=M();W,D,H=.96,.21,.68;C=(.84,.84,.81);b_(m,'enamel',W,H-.06,D,0,.06+(H-.06)/2,0,C,.016);[b_(m,'black',.09,.06,D-.03,s*(W/2-.11),.03,0,SN,.006) for s in(-1,1)];b_(m,'enamel',W-.10,.012,.012,0,.15,D/2+.002,(.62,.62,.60),.002);[b_(m,'black',W-.14,.007,.006,0,.085+.016*i,D/2+.001,SN,0) for i in range(4)];[b_(m,'black',.016,.005,D-.07,-W/2+.09+.030*i,H+.001,0,SN,0) for i in range(27)]
    for x in(.30,.38):o=M();cy(o,'plas',.020,.014,(0,0,0),(.90,.90,.88),20);b_(o,'black',.004,.003,.016,0,.015,-.008,SN,0);m.merge(o,(x,H-.09,D/2),0,1,pi/2,0)
    S(m,'neon',.005,(.22,H-.09,D/2+.002),(.9,.25,.08),1,8);return m
# ---- a door: glass behind stepped lattice above, a solid field below
def _geh(o,s,g,c,H):
    C=(1,1,1);e=.060 if g>.55 else .046;P='gloss';t=.040
    for q in(-1,1):b_(o,P,e,H,t,c+q*(g/2-e/2),H/2,0,C,.004)
    y1,y2,y3=.16,.66,.80
    for a,b in((0,.10),(y2,y2+.045),(y3,y3+.045),(H-.07,H)):b_(o,P,g-2*e+.002,b-a,t-.002,c,(a+b)/2,0,C,.003)
    f_(o,P,g-2*e+.004,y2-.10+.002,.014,c,(y2+.10)/2,0,(.92,.92,.92));f_(o,P,g-2*e+.004,y3-y2-.043,.014,c,(y3+y2+.045)/2,0,(.92,.92,.92))
    for z in(1,-1):BW(o,P,g-2*e-.07,y2-.10-.09,.012,(c,(y2+.10)/2,z*.011),C,r=.005);BW(o,P,g-2*e-.07,.045,.010,(c,(y3+y2+.045)/2,z*.010),C,r=.004)
    y0=y3+.045;h=H-.07-y0;f_(o,'clear',g-2*e+.004,h+.004,.004,c,y0+h/2,0,(1,1,1));step_(o,g-2*e,h,c,y0,0,C,.018,P,k=(.24,.17));X=c+s*(g/2-e/2)
    for z in(1,-1):o2=M();cy(o2,'brass',.019,.004,(0,0,0),BZ,20);o.merge(o2,(X,.98,z*(t/2+.001)),0,1,pi/2*z,0);ring(o,'brass',.017,.0028,(X,.962,z*(t/2+.010)),BZ,18,pi/2,6)
def dgeh(j,op):
    W=(.92,1.62,2.72)[j];H=2.10;m=M();L_=(1,2,4)[j];w=W/L_
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M()
        if j==2 and op:s=1 if i<2 else -1;x=s*(-W/2+(.0,.060)[i%2])
        _geh(o,s,w-.005,s*w/2,H);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
S_='Beijing courtyard';_h='chinese beijing china courtyard';_1=['#ffffff'];_w=['#ffffff','#d9a878','#9a7a62'];_l=['#a33a2c','#4f6f5c','#33527a','#d8b46a','#ece2cd','#5a4a44'];_p=['#f0ece2','#35584a','#7c2f28','#8fa39a','#39566e','#c9b48e']
add12(S_,'Seating',[('si_hat','Armchair with a lifted back rail','official hat yokeback hall '+_h,hat,_w),('si_rnd','Round-backed armchair','horseshoe back study '+_h,rnd,_w),('si_sid','Dining chair with a tall back board','side '+_h,sid,_l),('si_squ','Square stool','seat low '+_h,squ,_w),('si_drm','Blue and white drum stool','porcelain garden seat '+_h,drum,_1),('si_cou','Couch bed with lattice rails','sofa daybed settee living '+_h,cou,_l)])
add12(S_,'Outdoors',[('si_sst','Stone drum stool','garden seat court '+_h,lambda:drum(1),_1),('si_stb','Round stone table with a game board on top','garden court chess '+_h,stb,_1),('si_fis','Goldfish in a big glazed bowl','fish tank pond lotus court '+_h,fis,_1),('si_rck','Tall stone full of holes','garden rock scholar sculpture '+_h,rck,_1)])
add12(S_,'Plants',[('si_pom','Pomegranate tree in a pot','fruit shrub court garden '+_h,pom,_1)])
add12(S_,'Tables',[('si_tab','Square dining table','kitchen dining '+_h,lambda:rtab(.98,.98,.78),_w),('si_lon','Long dining table with curved braces','kitchen eight '+_h,lambda:rtab(1.90,.90,.76,.024),_w),('si_sdt','Long side table with turned-up ends','console hall wall '+_h,sidt,_w),('si_low','Low table for a couch or a warm platform','kang tea tray '+_h,low,_w),('si_cof','Low tea table with curved braces','coffee living '+_h,lambda:rtab(1.16,.62,.44,.018),_w),('si_dsk','Writing table with four drawers','desk study '+_h,dsk,_w),('si_nst','Bedside table with a drawer','nightstand '+_h,nst,_w)])
add12(S_,'Beds',[('si_kan','Warm brick platform with bedding for two','kang heated bed winter '+_h,kan,_1),('si_bed','Bed with a lattice headboard','double bedroom '+_h,bed,_l),('si_sgl','Single bed with a lattice headboard','twin guest kids '+_h,lambda:bed(.95),_l)])
add12(S_,'Storage',[('si_war','Tall cupboard with a round brass plate','wardrobe cabinet clothes '+_h,war,_w),('si_sde','Long cupboard with drawers and doors','sideboard buffet dining '+_h,sde,_w),('si_chs','Chest with brass corners','trunk blanket box '+_h,chs,_w),('si_cur','Display shelves of uneven sizes','curio bookcase study '+_h,curo,_w)])
add12(S_,'Kitchen',[('si_kit','Painted kitchen cabinet with a stone top','counter base drawers '+_h,lambda:kitu(0),_p),('si_snk','Painted sink cabinet with a stone top','kitchen sink '+_h,lambda:kitu(1),_p)])
add12(S_,'Kitchen',[('si_hng','Wall cupboard with stepped lattice','kitchen hanging cabinet bowls '+_h,hang,_p)],'w')
add12(S_,'Lamps',[('si_pen','Six-sided lantern with tassels','hanging pendant silk hall '+_h,pen,_w),('si_cei','Square ceiling lamp with stepped lattice','flush '+_h,cei,_w)],'c')
add12(S_,'Lamps',[('si_flo','Standing six-sided lantern','floor lamp reading '+_h,flo,_w),('si_lmp','Small six-sided lantern','table bedside desk '+_h,lmp,_w)])
add12(S_,'Lamps',[('si_sco','Wall lantern with a tassel','sconce '+_h,sco,_w),('si_owl','Six-sided iron lantern','outdoor gate court wall '+_h,owl,_1)],'w')
add12(S_,'Music',[('si_qin','Seven-string zither on a table','guqin qin strings instrument '+_h,qin,_1),('si_erh','Two-string fiddle on a stand','erhu bow instrument '+_h,erh,_1)])
add12(S_,'Play',[('si_tan','Seven-piece picture puzzle','tangram shapes game '+_h,tan,_1),('si_bur','Puzzle of six locking bars','burr wooden brain '+_h,bur,_1)])
add12(S_,'Outdoor sports',[('si_dia','Diabolo with two sticks','kongzhu yo-yo spinning '+_h,dia,_1),('si_jia','Feather shuttlecock for kicking','jianzi hacky sack '+_h,jia,_1)])
add12(S_,'Wall art',[('si_scr','Folding screen with stepped lattice','room divider four panels '+_h,scrn,_w)])
add12(S_,'Wall art',[('si_scl','Hanging scroll with bamboo in ink','painting picture '+_h,scl,_1),('si_swa','Swallow kite','paper flying bird '+_h,swa,_1)],'w')
add12(S_,'Little things',[('si_vas','Blue and white bottle vase','porcelain ceramic '+_h,vas,_1),('si_gin','Blue and white jar with a lid','porcelain ginger tea '+_h,gin,_1),('si_brs','Brush rack, ink stone and paper','calligraphy painting writing study '+_h,brs,_1)])
add12(S_,'Dishes',[('si_tea','Tea set with lidded cups','teapot porcelain tray '+_h,teas,_1)])
add12(S_,'Food',[('si_haw','Candied hawthorn on sticks','tanghulu sweet snack '+_h,haw,_1),('si_noo','Noodles with dark bean sauce','zhajiangmian dinner bowl '+_h,noo,_1),('si_bao','Steamed buns in bamboo steamers','baozi dumpling breakfast '+_h,bao,_1)])
add12(S_,'Heating and cooling',[('si_htr','Electric heater that stores warmth overnight','storage radiator '+_h,htr,_1)])
LAMP.update(si_pen=(-.57,1.5),si_cei=(-.12,1.3),si_flo=(.80,1.1),si_lmp=(.55,.7),si_sco=(.5,.7),si_owl=(.42,.9))
KIT2+=KIT12[K148:]
for _j,_x in enumerate(('','w','q')):
    for _o in(0,1):KIT2.append(('drgeh'+_x+('_o' if _o else ''),'Lattice door over glass' if not(_j or _o) else '','chinese beijing courtyard geshan folding doorway door' if not(_j or _o) else '','d','Doors',lambda _j=_j,_o=_o:dgeh(_j,_o),['#7c2f28','#35584a','#6a4b38','#94765a','#ece2cd']))
import opener
for _i,_f in dict(si_dsk=dsk,si_nst=nst,si_war=war,si_sde=sde,si_chs=chs,si_cur=curo,si_kit=lambda o:kitu(0,o),si_snk=lambda o:kitu(1,o),si_hng=hang).items():opener.OWN[_i]=lambda _f=_f:_f(1)
