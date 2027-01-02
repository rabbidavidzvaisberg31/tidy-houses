"""A public library of 1912: bookcases to the gallery with a rolling ladder, the round delivery desk, reading tables, the card catalog, steel stacks, book repair, a story corner. Our own designs."""
from math import pi
K112=len(KIT12);_n='Public library';_h='public library reading room books '
OK=(.66,.47,.29);OKD=(.50,.34,.20);BZ=(.60,.44,.24);BZD=(.42,.30,.17);IRN_=(.09,.10,.10);GRN=(.16,.36,.27);PPR=(.90,.87,.79);STL=(.34,.42,.37)
CLO=[(.45,.16,.14),(.16,.30,.42),(.22,.38,.24),(.70,.52,.24),(.36,.22,.38),(.62,.30,.18),(.20,.22,.28),(.55,.52,.40)]
WTL=['#ffffff','#c98f60','#6d4630','#3a2a22','#e9e4d6','#5f7f6e'];CLT=['#2f6148','#8e2a2e','#2b3f66','#b98a35','#6a3b5e','#d8c9a6']
def pbx(m,mat,w,h,d,x,y,z,C=(1,1,1)):pb9(m,mat,w,h,d,x,y,z,C)
def lgrn(m,x,y,z,s=1,ax=0):   # a green glass shade like a half barrel on a brass arm: the light of the reading rooms
    n=14;t=np.linspace(-pi*.46,pi*.46,n+1);L_=.30*s;R=.085*s;V=[];U=[];N=[];F=[]
    for k,(rr,sg) in enumerate(((R,1),(R-.004,-1))):
        b=len(V)
        for e in(-L_/2,L_/2):
            for q in t:V.append((e,y+rr*np.cos(q),rr*np.sin(q)));N.append((0,sg*np.cos(q),sg*np.sin(q)));U.append((e,q*rr))
        for i in range(n):a,c,d,f=b+i,b+i+1,b+n+1+i,b+n+2+i;F+=[[a,c,d],[c,f,d]] if sg>0 else [[a,d,c],[c,d,f]]
    V=np.array(V);F=np.array(F);N=np.array(N);q=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])@N[F[0,0]]
    if q<0:F=F[:,::-1]
    o=M();o.add('ceramic',V-np.array([0,y,0]),F,np.array(U),(.10,.42,.27),N);cX(o,'glow',.013*s,L_*.72,0,.028*s,0,(1,1,1),n=10);cX(o,'brass',.007,L_+.02,0,R+.001,0,BR4,n=8)
    m.merge(o,(x,y,z),ry=ax)
def books_(m,x0,L_,y,z,H,g,d=.19,ry=0,o=(0,0,0)):   # a filled shelf facing +z, z = the line of the backs
    shelf4.rear=REAR[0];m.merge(shelf4(lambda x:(np.array([x0+x,0,z]),0),L_,y,H,g,d),o,ry=ry);shelf4.rear=0
REAR=[0]   # shelves open on both sides show the edges of the pages from behind
def rear(f):
    def q(*a,**k):
        REAR[0]=1
        try:return f(*a,**k)
        finally:REAR[0]=0
    return q
def grand(W=1.50,H=3.46,D=.44,seed=21):   # a bookcase as tall as the wall below a gallery: cupboards, a ledge, five shelves and a cornice
    m=M();g=rnd(seed);B0=.78;D1=.30;zb=-D/2;b8(m,'oak',W,.10,D-.05,0,.05,-.02,OKD,r=.004);pbx(m,'oak',W+.038,H-.10,.016,0,H/2,zb+.009,OKD)
    pbx(m,'oak',W-.01,B0-.10,D-.03,0,.10+(B0-.10)/2,-.012,OK);b8(m,'oak',W+.012,.036,D+.03,0,B0+.018,.004,OK,r=.008);nb=2;zf=zb+D1
    for i in range(nb):
        x=-W/4+i*W/2;w=W/2-.05;b8(m,'oak',w,B0-.18,.020,x,.10+(B0-.10)/2,D/2-.020,OK,r=.004);b8(m,'oak',w-.14,B0-.33,.014,x,.10+(B0-.10)/2,D/2-.008,OKD,r=.010);S(m,'brass',.014,(x+(w/2-.035)*(1 if i==0 else -1),.52,D/2+.004),BR4,n=10)
    ys=[B0+.036,1.20,1.55,1.90,2.25,2.60];top=H-.26
    for y in ys[1:]+[top]:b8(m,'oak',W-.02,.028,D1-.02,0,y+.014,zb+D1/2+.004,OK,r=.003)
    b8(m,'oak',W-.004,.17,D1+.012,0,top+.113,zb+D1/2+.008,OK,r=.004)
    for k,(h,e,y) in enumerate(((.022,.030,H-.075),(.030,.058,H-.050),(.024,.085,H-.020))):b8(m,'oak',W+(0 if k<2 else .004),h,D1+e,0,y,zb+(D1+e)/2,OK if k!=1 else OKD,r=.007)
    n=int(W/.070)
    for i in range(n):pbx(m,'oak',.034,.026,.030,-W/2+W*(i+.5)/n,H-.100,zf+.028,OK)
    for i in range(nb+1):
        x=np.clip(-W/2+i*W/nb,-W/2+.040,W/2-.040);w=.080 if i in(0,nb) else .072;b8(m,'oak',.034,top-B0,D1-.02,np.clip(x,-W/2+.019,W/2-.019),(top+B0)/2,zb+D1/2,OK,r=.003);b8(m,'oak',w,top-B0-.02,.022,x,(top+B0)/2+.01,zf+.004,OK,r=.004)
        for q in(-.018,0,.018):b8(m,'oak',.008,top-B0-.34,.006,x+q,(top+B0)/2+.02,zf+.016,OKD,r=.002)
        b8(m,'oak',w+.022,.030,.040,x,top-.028,zf+.010,OK,r=.006);b8(m,'oak',w+.016,.080,.034,x,B0+.076,zf+.008,OK,r=.005)
    for i in range(nb):
        x0=-W/2+i*W/2+.042;L_=W/2-.080
        for j,y in enumerate(ys):
            y_=y+(.028 if j else 0);hh=(ys+[top])[j+1]-y_
            if g.rand()<.10 and j:
                _obj4(m,np.array([x0+L_/2,y_,zf-.13]),0,g,hh)
                for q in(0,L_/2+.13):books_(m,x0+q,L_/2-.13,y_,zf-.035,hh,g)
                continue
            books_(m,x0,L_,y_,zf-.035,hh,g)
    rail4(m,[(x,2.93,zf+.085) for x in np.linspace(-W/2,W/2,13)],lambda i:(0,0,1),3)
    for x in(-W/4,W/4):T(m,'brass',[(x,top+.10,zf+.012),(x,top+.15,zf+.08),(x,top+.10,zf+.15)],.006,7,BR4,k=4);S(m,'glow',.022,(x,top+.080,zf+.152),n=10)
    return m
def deskr():   # the round desk in the middle of the hall: a ledge for the readers, a lower table and drawers all round inside, open at the back
    m=M();R=1.62;a=np.radians(146);z=0;arcb(m,'oak',R-.045,R-.015,-a,a,.10,1.02,z,OK,60,bot=False,top=False);arcb(m,'oak',R-.09,R-.035,-a,a,0,.10,z,OKD,60,bot=False)
    arcb(m,'oak',R-.33,R+.035,-a-.012,a+.012,1.02,1.055,z,OK,64);arcb(m,'oak',R-.03,R+.012,-a,a,.965,1.02,z,OKD,60);arcb(m,'oak',R-.80,R-.045,-a,a,.735,.765,z,OK,56);arcb(m,'oak',R-.34,R-.32,-a,a,.765,1.02,z,OK,48,bot=False,top=False)
    n=16
    for i in range(n+1):
        t=-a+2*a*i/n;o=M();b8(o,'oak',.085,.92,.030,0,.52,0,OK,r=.004);b8(o,'oak',.105,.045,.044,0,.935,0,OK,r=.006);b8(o,'oak',.105,.10,.044,0,.15,0,OK,r=.006);[b8(o,'oak',.008,.60,.006,q,.54,-.0165,OKD,r=.002) for q in(-.022,0,.022)];m.merge(o,(R*np.sin(t),0,-R*np.cos(t)),ry=-t)
    for i in range(n):
        t=-a+2*a*(i+.5)/n;h=.18
        for y0,y1 in((.20,.24),(.86,.90)):arcb(m,'oak',R-.020,R-.004,t-a/n+.040,t+a/n-.040,y0,y1,z,OKD,4)
        arcb(m,'oak',R-.020,R-.007,t-a/n+.075,t+a/n-.075,.30,.80,z,OKD,4)
    for i in range(12):   # drawers on the inside
        t=-a+2*a*(i+.5)/12;w=2*a/12*(R-.80)-.02
        for y,h in((.640,.13),(.475,.15),(.28,.19)):
            if i%3==1 and y<.6:continue
            o=M();b8(o,'oak',w-.02,h,.018,0,y,0,OK,r=.004);S(o,'brass',.012,(0,y,.018),BR4,n=8);m.merge(o,((R-.80)*np.sin(t),0,-(R-.80)*np.cos(t)),ry=-t)
        if i%3!=1:arcb(m,'oak',R-.79,R-.76,t-a/12,t+a/12,.16,.735,z,OK,4,bot=False,top=False)
    for s in(-1,1):o=M();b8(o,'oak',.79,.92,.030,0,.51,0,OK,r=.004);t=s*(a-.012);m.merge(o,((R-.42)*np.sin(t),0,-(R-.42)*np.cos(t)),ry=-t+pi/2)
    for t in(-1.25,-.35,.55,1.45):   # flat trays of cards, the slot for books that come back
        o=M();b8(o,'oak',.34,.045,.20,0,.0225,0,OKD,r=.004);g=rnd(int(t*10)+30)
        for k in range(26):pbx(o,'paper',.125,.055+.012*(g.rand()<.2),.0016,-.078,.050,-.085+.0066*k,(PPR,(.80,.74,.60),(.78,.84,.80))[g.randint(3)]);pbx(o,'paper',.125,.055+.012*(g.rand()<.2),.0016,.078,.050,-.085+.0066*k,(PPR,(.80,.74,.60),(.78,.84,.80))[g.randint(3)])
        m.merge(o,((R-.52)*np.sin(t),.766,-(R-.52)*np.cos(t)),ry=-t)
    o=M();b8(o,'brass',.40,.16,.006,0,.78,0,BZ,r=.004);b8(o,'black',.34,.07,.004,0,.79,.004,(.03,.03,.03),r=.002);m.merge(o,(0,0,-R-.004),ry=pi)
    r=M();r.merge(m,(0,0,0),ry=pi);return r
def longt():   # a reading table for six with a brass rail down the middle and two pairs of green lamps
    m=M();W=2.30;D=1.14;H=.755;b8(m,'oak',W,.036,D,0,H-.018,0,OK,r=.008);b8(m,'leather',W-.20,.004,D-.18,0,H+.001,0,(.20,.34,.26),r=.001);b8(m,'oak',W-.14,.095,D-.14,0,H-.083,0,OKD,r=.004)
    for s in(-1,1):
        x=s*(W/2-.27);b8(m,'oak',.085,.075,D-.10,x,.050,0,OK,r=.012);b8(m,'oak',.085,.06,D-.20,x,H-.150,0,OK,r=.008)
        for z in(-.30,.30):b8(m,'oak',.080,.52,.080,x,.345,z,OK,r=.010);[b8(m,'oak',.006,.40,.010,x+q*.041,.345,z+e,OKD,r=.002) for q in(-1,1) for e in(-.018,.018)]
        b8(m,'oak',.030,.40,.40,x,.345,0,OK,r=.004);ring(m,'oak',.085,.012,(x+.016*s,.36,0),OKD,n=24,rx=0,q=6) if 0 else None
        for z in(-D/2+.09,D/2-.09):cY(m,'oak',.030,.014,x,0,z,OKD,n=12)
    b8(m,'oak',W-.60,.060,.045,0,.20,0,OK,r=.008);T(m,'brass',[(-W/2+.32,H+.075,0),(W/2-.32,H+.075,0)],.009,8,BR4)
    for x in(-W/2+.32,0,W/2-.32):cY(m,'brass',.022,.006,x,H+.002,0,BR4,n=14);cY(m,'brass',.007,.070,x,H+.006,0,BR4,n=8)
    for s in(-1,1):
        x=s*.52;L(m,'brass',[(0,0),(.075,0),(.078,.010),(.040,.022),(.016,.040),(.012,.10),(.017,.115),(.010,.13),(.009,.36),(.016,.37),(.012,.385),(0,.40)],(x,H+.003,0),BR4,n=20)
        for e in(-1,1):T(m,'brass',[(x,H+.33,0),(x,H+.385,e*.07),(x,H+.375,e*.15),(x,H+.355,e*.19)],.0065,7,BR4,k=4);lgrn(m,x,H+.270,e*.19)
        T(m,'brass',[(x,H+.27,0),(x+.03,H+.22,0)],.003,5,BR4);S(m,'brass',.006,(x+.03,H+.215,0),BR4,n=6)
    return m
@rear
def truck():   # a cart with two sloping sides of shelves, for books on their way back to the shelf
    m=M();g=rnd(7);W=.92;H=1.06;D=.42
    for s in(-1,1):b8(m,'oak',.026,H-.16,D,s*(W/2-.013),.16+(H-.16)/2,0,OK,r=.010);b8(m,'oak',.030,.05,D+.02,s*(W/2-.013),H-.02,0,OKD,r=.010)
    for j,y in enumerate((.20,.52,.84)):
        b8(m,'oak',W-.05,.022,D-.02,0,y,0,OK,r=.004);b8(m,'oak',W-.05,.20 if j<2 else .12,.014,0,y+.11 if j<2 else y+.07,0,OK,r=.003)
        for f in(0,1):o=M();books_(o,-W/2+.035,(W-.07)*(.96 if j<2 else (.62,.80)[f]),0,.165,.29 if j<2 else .27,g,d=.15);m.merge(o,(0,y+.011,0),ry=f*pi)
    for x in(-W/2+.09,W/2-.09):
        for z in(-.14,.14):cX(m,'black',.056,.024,x,.056,z,IRN_,n=20);b8(m,'steel',.040,.055,.036,x,.115,z,(.45,.46,.47),r=.004);cX(m,'steel',.012,.036,x,.056,z,(.7,.7,.7),n=10)
    T(m,'brass',[(W/2,.86,-.13),(W/2+.055,.88,-.12),(W/2+.055,.88,.12),(W/2,.86,.13)],.010,8,BR4,k=4);return m
def lift(H=2.30):   # the book lift: a boxed-in shaft with a hatch, its car standing at the opening
    m=M();W=.80;D=.52;g=rnd(4);zf=D/2;y0,y1=.82,1.58;w=.52
    for s in(-1,1):pbx(m,'oak',(W-w)/2,H,D,s*(w/2+(W-w)/4),H/2,0,OK)
    pbx(m,'oak',w,y0,D,0,y0/2,0,OK);pbx(m,'oak',w,H-y1,D,0,(H+y1)/2,0,OK);pbx(m,'oak',w,y1-y0,.02,0,(y0+y1)/2,-D/2+.01,OKD);b8(m,'oak',W+.03,.14,D+.03,0,.07,0,OKD,r=.008)
    for x in(-w/2-.035,w/2+.035):b8(m,'oak',.07,y1-y0+.14,.022,x,(y0+y1)/2,zf+.010,OK,r=.004)
    b8(m,'oak',w+.18,.09,.030,0,y1+.045,zf+.012,OK,r=.006);b8(m,'oak',w+.20,.034,.075,0,y0-.012,zf+.028,OK,r=.008)
    b8(m,'oak',w-.10,.44,.014,0,.45,zf+.006,OKD,r=.008);b8(m,'oak',w-.10,.30,.014,0,1.93,zf+.006,OKD,r=.008);b8(m,'oak',w-.01,.36,.024,0,y1-.17,zf-.040,OK,r=.004);b8(m,'oak',w-.14,.23,.010,0,y1-.17,zf-.026,OKD,r=.006);T(m,'brass',[(-.06,y1-.31,zf-.028),(-.06,y1-.31,zf-.006),(.06,y1-.31,zf-.006),(.06,y1-.31,zf-.028)],.005,6,BR4)   # the sliding hatch, half up
    pbx(m,'oak',w-.05,.018,D-.10,0,y0+.030,0,OK)
    for s in(-1,1):pbx(m,'oak',.014,y1-y0-.05,D-.10,s*(w/2-.032),(y0+y1)/2,0,OK)
    books_(m,-.20,.26,y0+.040,.13,.28,g);[b8(m,'leather',.20-.012*i,.036,.15,.14,y0+.058+.037*i,.04,CLO[i*3%8],r=.003,ry=.1*(i-1)) for i in range(3)]
    for x in(.325,.350):cY(m,'cord',.0065,1.05,x,.80,zf+.030,(.80,.70,.50),n=6)
    b8(m,'brass',.075,.13,.008,.337,1.90,zf+.006,BR4,r=.004);S(m,'brass',.020,(-.325,1.42,zf+.020),BR4,n=12);cZ(m,'brass',.030,.010,-.325,1.42,zf+.002,BR4,n=18);return m
def slope():   # a standing desk with two sloping sides for the big newspapers, a brass rod holds the pages
    m=M();W=1.62;D=.98;ya,yb=1.04,1.30;an=np.arctan2(yb-ya,D/2-.03);ln=np.hypot(yb-ya,D/2-.03)
    for s in(-1,1):
        for z in(-D/2+.09,D/2-.09):b8(m,'oak',.060,1.02,.060,s*(W/2-.09),.51,z,OK,r=.006)
        b8(m,'oak',.040,.07,D-.20,s*(W/2-.09),.20,0,OK,r=.006);b8(m,'oak',.034,.14,D-.16,s*(W/2-.09),.97,0,OK,r=.006);b8(m,'oak',.034,.14,.40,s*(W/2-.09),1.10,0,OK,r=.006)
    b8(m,'oak',W-.18,.05,.05,0,.20,0,OK,r=.006);b8(m,'oak',W,.030,.10,0,yb+.012,0,OK,r=.010);b8(m,'oak',W-.20,.022,D-.24,0,.42,0,OK,r=.004);g=rnd(5)
    for f in(0,1):
        o=M();b8(o,'oak',W,.024,ln,0,0,0,OK,r=.006);b8(o,'oak',W,.040,.024,0,.020,ln/2-.012,OKD,r=.006)
        for i in(0,1):
            x0=-.40+.80*i
            for p in(-1,1):
                b8(o,'paper',.350,.006,.415,x0+p*.176,.016,-.005,(PPR[0]*(1-.02*p),PPR[1],PPR[2]),r=.002);x_=x0+p*.176
                pbx(o,'paper',.27,.0006,.022,x_,.0196,-.175,(.30,.29,.28))
                for c in range(4):
                    pic=(c+i+f+(p>0))%4==0;xc=x_-.120+.080*c
                    if pic:pbx(o,'paper',.070,.0006,.095,xc,.0196,-.085,(.52,.50,.46))
                    for l in range(28):
                        z=-.140+.0112*l
                        if pic and l<11:continue
                        pbx(o,'paper',.068*(1 if g.rand()<.85 else .55),.0005,.0040,xc,.0195,z,(.50,.49,.46))
            T(o,'brass',[(x0,.028,-ln/2+.02),(x0,.028,ln/2-.03)],.0045,6,BR4)
        q=M();q.merge(o,(0,(ya+yb)/2,(D/2+.03)/2-.005),rx=an);m.merge(q,(0,0,0),ry=f*pi)
    for i,x in enumerate((-.48,-.05,.42)):[b8(m,'paper',.36,.008,.28,x+.01*(k%2),.437+.0085*k,.01*(k%3),(PPR[0]*(.94+.02*(k%3)),PPR[1]*.95,PPR[2]*.94),r=.002) for k in range(5+2*i)]
    return m
@rear
def stackd(W=1.84,two=True,seed=9):   # steel shelving of the closed stacks: seven feet high at most, so nobody needs a ladder
    m=M();g=rnd(seed);H=2.10;D=.50 if two else .27;nb=2 if W>1.2 else 1;w=W/nb;zc=0 if two else -D/2+.02;E='enamel'
    for i in range(nb+1):
        x=np.clip(-W/2+i*w,-W/2+.012,W/2-.012);b8(m,E,.022,H,.055 if two else .03,x,H/2,zc,STL,r=.003)
        if i in(0,nb):
            b8(m,E,.018,H-.06,D-.02,x,(H-.06)/2+.03,0,STL,r=.004);b8(m,E,.010,.80,D-.16,x+(-.012 if i==0 else .012),1.30,0,(.42,.50,.45),r=.004);b8(m,'brass',.004,.075,.115,x+(-.019 if i==0 else .019),1.55,0,BR4,r=.002);b8(m,'paper',.003,.055,.095,x+(-.0215 if i==0 else .0215),1.55,0,PPR,r=.001)
    b8(m,E,W+.02,.030,D+.02,0,H+.005,0,STL,r=.006);b8(m,E,W-.02,.07,D-.05,0,.035,0,(.24,.30,.27),r=.004)
    for f in range(2 if two else 1):
        o=M();d=.225;zf=D/2-.012
        for i in range(nb):
            x0=-W/2+i*w+.016;L_=w-.032
            for y in(.085,.42,.75,1.08,1.41,1.74):
                b8(o,E,L_,.012,d-.02,x0+L_/2,y,zf-d/2+.005,STL,r=.002);b8(o,E,L_,.024,.006,x0+L_/2,y-.004,zf-.002,(.42,.50,.45),r=.002);full=g.uniform(.80,1.) if g.rand()<.4 else 1.
                books_(o,x0,L_*full,y+.006,zf-.018,.30,g,d=.17)
                if full<1:b8(o,'steel',.004,.13,.11,x0+L_*full+.004,y+.071,zf-.09,(.6,.61,.62),r=.001)
        m.merge(o,(0,0,0),ry=f*pi)
    return m
def press():   # the iron press that holds a mended book while the glue dries
    m=M();C=(.12,.20,.17);G=(.78,.60,.28);b8(m,'enamel',.48,.05,.36,0,.045,0,C,r=.012);[cY(m,'enamel',.028,.022,x,0,z,C,n=12) for x in(-.19,.19) for z in(-.13,.13)]
    for x in(-.205,.205):L(m,'enamel',[(0,.05),(.036,.05),(.036,.075),(.022,.095),(.019,.25),(.023,.27),(.019,.29),(.021,.42),(.032,.44),(0,.46)],(x,0,0),C,n=16)
    lmb6(m,'enamel',[(-.215,.455,0),(-.10,.520,0),(0,.540,0),(.10,.520,0),(.215,.455,0)],[.060,.075,.085,.075,.060],[.09]*5,C,up=(0,0,1));cY(m,'steel',.021,.34,0,.31,0,(.62,.63,.64),n=16);[ring(m,'steel',.0215,.0022,(0,.32+.012*k,0),(.50,.51,.52),n=14,q=4) for k in range(14)]
    b8(m,'enamel',.35,.032,.29,0,.305,0,C,r=.008);b8(m,'enamel',.10,.040,.10,0,.335,0,C,r=.010);ring(m,'enamel',.150,.012,(0,.665,0),C,n=36,q=8);L(m,'enamel',[(0,.62),(.034,.62),(.036,.66),(.024,.69),(0,.695)],(0,0,0),C,n=16)
    for k in range(4):t=pi/2*k+.5;T(m,'enamel',[(.02*np.cos(t),.655,.02*np.sin(t)),(.148*np.cos(t),.665,.148*np.sin(t))],.009,6,C)
    S(m,'brass',.017,(.15*np.cos(.5),.695,.15*np.sin(.5)),G,n=10);y=.070
    for i in range(4):b8(m,'oak',.32,.014,.25,0,y+.007,0,OK,r=.003);y+=.014;b8(m,'leather',.255-.02*(i%2),.036,.185,.008*(i%3-1),y+.018,.004*i,CLO[(i*5+1)%8],r=.003);b8(m,'paper',.248-.02*(i%2),.028,.180,.008*(i%3-1)+.007,y+.018,.004*i+.004,PPR,r=.002);y+=.036
    b8(m,'oak',.32,.014,.25,0,y+.007,0,OK,r=.003);return m
def sewfr():   # a sewing frame: the folded pages of a book are sewn one after another to the upright cords
    m=M();b8(m,'oak',.58,.026,.32,0,.013,0,OK,r=.005)
    for x in(-.24,.24):cY(m,'oak',.015,.44,x,.02,.11,OKD,n=12);[ring(m,'oak',.0155,.0024,(x,.24+.013*k,.11),OK,n=10,q=4) for k in range(13)];cY(m,'oak',.026,.024,x,.335,.11,OK,n=12)
    b8(m,'oak',.56,.030,.034,0,.375,.11,OK,r=.008)
    for x in(-.085,-.030,.030,.085):T(m,'cord',[(x,.02,.125),(x,.385,.130),(x,.393,.110),(x,.375,.092)],.0028,5,(.86,.78,.60))
    g=rnd(3)
    for i in range(9):b8(m,'paper',.235,.0085,.165,.002*(i%3-1),.031+.0088*i,.038,(PPR[0]*(.96+.02*(i%3)),PPR[1]*.97,PPR[2]*.95),r=.003)
    b8(m,'paper',.235,.0085,.165,.03,.116,.03,PPR,r=.003,ry=.12);T(m,'steel',[(.13,.125,.12),(.16,.128,.05)],.0012,4,(.75,.76,.78));T(m,'cord',[(.13,.125,.12),(.10,.115,.13),(.03,.108,.127)],.0008,4,(.95,.93,.86),k=4);return m
def gluek():   # paste pot, brushes, thread, a bone folder and rolls of mending cloth in a tray
    m=M();b8(m,'oak',.46,.014,.30,0,.007,0,OK,r=.004)
    for x,z,w,d in((0,-.145,.46,.012),(0,.145,.46,.012),(-.225,0,.012,.30),(.225,0,.012,.30)):b8(m,'oak',w,.045,d,x,.0225,z,OK,r=.003)
    L(m,'ceramic',[(0,0),(.052,0),(.058,.02),(.056,.09),(.050,.105),(.053,.112),(.046,.112),(.044,.09),(0,.088)],(-.14,.014,-.05),(.86,.82,.72),n=24);cY(m,'matte',.044,.004,-.14,.100,-.05,(.93,.90,.80),n=20)
    for a,r_ in((.5,.18),(-.4,.15)):T(m,'oak',[(-.14+.02*a,.10,-.05),(-.14+.09*a,.26,-.07)],.0065,7,(.75,.55,.32));b8(m,'wool',.018,.045,.018,-.14+.016*a,.105,-.049,(.30,.24,.18),r=.004)
    for i,(x,z,C) in enumerate(((.03,-.09,(.92,.90,.84)),(.08,-.09,(.42,.30,.22)),(.13,-.09,(.20,.30,.26)))):cY(m,'oak',.018,.006,x,.014,z,OK,n=14);cY(m,'cord',.015,.040,x,.020,z,C,n=14);cY(m,'oak',.018,.006,x,.060,z,OK,n=14)
    for i,(z,C) in enumerate(((.03,CLO[0]),(.075,CLO[1]),(.12,CLO[2]))):cX(m,'linen',.020,.26,.06,.034,z-.02,C,n=14);cX(m,'paper',.008,.262,.06,.034,z-.02,PPR,n=8)
    b8(m,'ceramic',.030,.006,.17,-.17,.018,.055,(.94,.91,.84),r=.003,ry=.25);b8(m,'steel',.018,.003,.12,-.115,.017,.075,(.80,.81,.82),r=.001,ry=-.2);b8(m,'oak',.020,.012,.09,-.095,.020,.155-.02,OKD,r=.004,ry=-.2);return m
def chand(drop=3.1):   # a wide bronze ring with twelve frosted globes and a bowl of glass in the middle, on a long chain
    m=M();L(m,'brass',[(0,0),(.10,0),(.095,-.02),(.05,-.05),(.014,-.07),(0,-.07)][::-1],(0,0,0),BZ,n=24);yr=-drop+.42;R=.68;ch=-drop+1.02
    k=int((-.07-ch)/.062)
    for i in range(k):o=M();ring(o,'brass',.022,.0045,(0,0,0),BZ,n=12,q=5,rx=pi/2);m.merge(o,(0,-.09-.062*i,0),ry=pi/2*(i%2))
    L(m,'brass',[(0,ch+.02),(.02,ch+.02),(.045,ch-.02),(.030,ch-.06),(.055,ch-.10),(.02,ch-.14),(0,ch-.14)][::-1],(0,0,0),BZ,n=20)
    for i in range(6):t=2*pi*i/6;T(m,'brass',[(.04*np.cos(t),ch-.06,.04*np.sin(t)),(.30*np.cos(t),ch-.14,.30*np.sin(t)),(.55*np.cos(t),yr+.22,.55*np.sin(t)),(R*np.cos(t),yr+.03,R*np.sin(t))],.009,7,BZ,k=5)
    ring(m,'brass',R,.022,(0,yr,0),BZ,n=60,q=8);ring(m,'brass',R,.010,(0,yr+.045,0),BR4,n=60,q=6);ring(m,'brass',R,.010,(0,yr-.040,0),BR4,n=60,q=6)
    for i in range(12):
        t=2*pi*(i+.5)/12;x,z=R*np.cos(t),R*np.sin(t);T(m,'brass',[(x,yr,z),(x*1.10,yr-.05,z*1.10),(x*1.13,yr+.03,z*1.13)],.007,6,BZ,k=4);cY(m,'brass',.030,.016,x*1.13,yr+.03,z*1.13,BZ,n=14);S(m,'glow',.066,(x*1.13,yr+.105,z*1.13),n=16)
    for i in range(3):t=2*pi*i/3+.4;T(m,'brass',[(R*np.cos(t),yr,R*np.sin(t)),(.33*np.cos(t),yr-.10,.33*np.sin(t))],.006,6,BZ)
    L(m,'glow',[(.33,yr-.10),(.30,yr-.19),(.20,yr-.27),(.08,yr-.31),(0,yr-.315)][::-1],(0,0,0),n=36,sm=2);ring(m,'brass',.332,.012,(0,yr-.10,0),BZ,n=44,q=6);S(m,'brass',.022,(0,yr-.335,0),BZ,n=12);return m
def torch_():   # a bronze standing lamp as tall as a door that lights the ceiling
    m=M();L(m,'brass',[(0,0),(.21,0),(.215,.02),(.19,.045),(.12,.07),(.075,.12),(.060,.17),(.085,.20),(.050,.235),(.036,.30),(.032,.60),(.045,.63),(.032,.66),(.028,1.50),(.050,1.53),(.040,1.57),(.026,1.60),(.030,1.74),(.075,1.79),(.05,1.82),(0,1.82)],(0,0,0),BZ,n=36)
    for i in range(8):t=2*pi*i/8;T(m,'brass',[(.034*np.cos(t),.68,.034*np.sin(t)),(.031*np.cos(t),1.48,.031*np.sin(t))],.006,5,BZD)
    for i in range(3):t=2*pi*i/3;o=M();S(o,'brass',.040,(0,.030,.20),BZD,n=12,sy=.8);m.merge(o,(0,0,0),ry=t)
    L(m,'glow',[(.05,1.82),(.14,1.86),(.21,1.94),(.235,2.02),(.225,2.02),(.19,1.94),(.05,1.86),(0,1.85)],(0,0,0),n=40,sm=2);ring(m,'brass',.234,.007,(0,2.02,0),BR4,n=44,q=6);return m
def platf():   # a platform one foot high, with doors in front for the folding chairs
    m=M();W=3.60;D=1.70;H=.305;pbx(m,'oak',W-.04,H-.03,D-.04,0,(H-.03)/2,0,OKD);n=14
    for i in range(n):b8(m,'oak',W,.028,D/n-.003,0,H-.014,-D/2+D*(i+.5)/n,(OK[0]*(1-.04*(i%3)),OK[1]*(1-.04*(i%3)),OK[2]),r=.003)
    b8(m,'oak',W+.02,.034,.03,0,H-.016,D/2+.005,OK,r=.008)
    for i in range(5):x=-W/2+W*(i+.5)/5;b8(m,'oak',W/5-.05,.20,.018,x,.135,D/2-.014,OK,r=.004);b8(m,'oak',W/5-.17,.11,.010,x,.135,D/2-.003,OKD,r=.006);S(m,'brass',.011,(x+W/10-.05,.135,D/2+.004),BR4,n=8)
    for s in(-1,):b8(m,'oak',.80,.150,.30,s*(W/2+.40)*0-W/2+.50,.075,D/2+.16,OK,r=.006)
    return m
def lanter():   # a magic lantern on a stand: a lamp, a lens and glass slides
    m=M();BK=(.07,.07,.075)
    for x in(-.17,.17):
        for z in(-.20,.20):b8(m,'oak',.034,.86,.034,x*1.12,.43,z*1.12,OK,r=.005)
    b8(m,'oak',.46,.026,.56,0,.873,0,OK,r=.006);b8(m,'oak',.40,.018,.48,0,.30,0,OK,r=.004);[b8(m,'oak',.13,.10,.30,-.10+.20*i,.36,0,(OKD,(.24,.14,.09))[i],r=.005) for i in range(2)];[b8(m,'brass',.03,.014,.004,-.10+.20*i,.37,.152,BR4,r=.001) for i in range(2)]
    y=.90;b8(m,'black',.26,.025,.54,0,y,0,BK,r=.004);b8(m,'black',.21,.27,.26,0,y+.15,-.11,BK,r=.012);b8(m,'black',.23,.018,.28,0,y+.295,-.11,BK,r=.006);cY(m,'black',.055,.14,0,y+.30,-.11,BK,n=22);cY(m,'black',.070,.020,0,y+.415,-.11,BK,n=22,r2=.05)
    for x in(-.107,.107):b8(m,'brass',.004,.13,.13,x,y+.15,-.11,BR4,r=.002);cX(m,'glow',.026,.006,x,y+.15,-.11,(1,1,1),n=14)
    b8(m,'brass',.20,.17,.034,0,y+.15,.045,BR4,r=.004);b8(m,'oak',.30,.105,.016,.055,y+.15,.072,OKD,r=.003);b8(m,'clear',.085,.075,.018,.14,y+.15,.072,(.8,.85,.85),r=.001)
    n=9
    for i in range(n):t=i/(n-1);b8(m,'leather',.17-.05*t,.17-.05*t,.013,0,y+.15,.092+.013*i,(.42,.12,.10) if i%2 else (.34,.09,.08),r=.004)
    cZ(m,'brass',.056,.075,0,y+.15,.205,BR4,n=28);cZ(m,'brass',.064,.014,0,y+.15,.272,BR4,n=28);cZ(m,'glow',.046,.004,0,y+.15,.285,(1,1,1),n=24)
    cX(m,'brass',.013,.03,.075,y+.10,.235,BR4,n=12);return m
def _case(m,W,D,H,y0,C=OK):   # a table case: turned legs, a tray and a glass top in a brass frame
    for x in(-W/2+.05,W/2-.05):
        for z in(-D/2+.05,D/2-.05):turn(m,'oak',x,z,0,y0-.10,.034,C)
    b8(m,'oak',W,.11,D,0,y0-.055,0,C,r=.006);b8(m,'velvet',W-.05,.006,D-.05,0,y0+.002,0,(.24,.32,.36),r=.002);b8(m,'oak',W-.07,.018,D-.07,0,.20,0,C,r=.004)
    for x in(-W/2+.008,W/2-.008):
        for z in(-D/2+.008,D/2-.008):b8(m,'brass',.014,H,.014,x,y0+H/2,z,BR4,r=.002)
        b8(m,'brass',.014,.014,D,x,y0+H-.007,0,BR4,r=.002);pbx(m,'clear',.004,H-.014,D-.03,x,y0+H/2,0,(.92,.96,.95))
    for z in(-D/2+.008,D/2-.008):b8(m,'brass',W,.014,.014,0,y0+H-.007,z,BR4,r=.002);pbx(m,'clear',W-.03,H-.014,.004,0,y0+H/2,z,(.92,.96,.95))
    pbx(m,'clear',W-.02,.004,D-.02,0,y0+H-.004,0,(.92,.96,.95));cZ(m,'brass',.010,.012,0,y0-.05,D/2-.002,BR4,n=12)
def cabine():   # shells, minerals and fossils under glass
    m=M();W=1.36;D=.66;y=.86;_case(m,W,D,.20,y);g=rnd(11);y+=.006
    a=np.linspace(0,5.2*pi,90);r=.008+.0040*a**1.02;p=[(-.50+r_*np.cos(t),y+.020,.13+r_*np.sin(t)) for r_,t in zip(r,a)]   # an ammonite: a coil that grows
    for i in range(0,84,3):T(m,'stone',p[i:i+4],.004+.00022*i,8,(.62,.50,.36))
    for x,z,C,n in((-.47,-.16,(.62,.42,.80),13),(.02,-.16,(.92,.94,.95),15)):   # crystals on their rock
        S(m,'stone',.075,(x,y+.012,z),(.42,.40,.38),sy=.45,n=14)
        for k in range(n):t=g.uniform(0,2*pi);q=g.uniform(0,.05);h=g.uniform(.035,.085);o=M();cy(o,'gloss',.011,h,(0,0,0),C,n=6);cy(o,'gloss',.011,.016,(0,h,0),C,r2=.001,n=6);m.merge(o,(x+q*np.cos(t),y+.025,z+q*np.sin(t)),rx=q*9*np.sin(t),rz=-q*9*np.cos(t))
    for k in range(4):o=M();b8(o,'brass',.035-.004*k,.035-.004*k,.035-.004*k,0,0,0,(.86,.74,.40),r=.001);m.merge(o,(-.22+.030*(k%2),y+.018+.018*(k//2),-.14+.022*k),ry=.5*k,rx=.2*k)   # pyrite cubes
    b8(m,'slate' if 0 else 'stone',.20,.018,.15,-.21,y+.010,.13,(.36,.35,.34),r=.008,ry=.15)   # a fern in slate
    T(m,'matte',[(-.29,y+.021,.17),(-.21,y+.021,.13),(-.13,y+.021,.10)],.0016,4,(.70,.62,.50),k=6)
    for k in range(11):
        q=(k+.5)/11;x_,z_=-.285+.15*q,.168-.066*q
        for s in(-1,1):T(m,'matte',[(x_,y+.021,z_),(x_+.014,y+.021,z_+s*.042*(1-q*.75))],.0018,4,(.70,.62,.50))
    for k in range(3):   # scallops
        o=M();n=13;t=np.linspace(-1.15,1.15,n);R=.058-.008*k
        for i,a_ in enumerate(t):T(o,'ceramic',[(0,.004,0),(R*.6*np.sin(a_),.020,R*.6*np.cos(a_)),(R*np.sin(a_),.004,R*np.cos(a_))],.0062,5,((.92,.66,.52),(.90,.82,.70),(.74,.48,.50))[k],k=4)
        m.merge(o,(.08+.13*k,y,.07+.03*(k%2)),ry=.4*k)
    for k in range(3):   # turret shells
        o=M();h=.12-.015*k;[ring(o,'ceramic',max(.003,.020*(1-j/9)),max(.003,.012*(1-j/9)),(0,h*j/9,0),((.88,.76,.58),(.70,.50,.36),(.93,.88,.80))[k],n=12,q=6) for j in range(9)];m.merge(o,(.22+.10*k,y+.024,-.17),rx=pi/2,ry=.5+.7*k)
    for k in range(3):S(m,'gloss',.040-.006*k,(.52+.02*k,y+.030,-.16+.11*k),((.26,.52,.42),(.72,.36,.22),(.28,.38,.60))[k],sy=.62,n=20)
    for x,z in((-.50,.26),(-.21,.26),(.08,.26),(.34,.26),(-.47,-.28),(.02,-.28),(.40,-.28)):b8(m,'paper',.085,.002,.028,x,y+.001,z,PPR,r=.0005);[pbx(m,'paper',.060-.02*q,.0004,.002,x,y+.0024,z-.005+.008*q,(.45,.42,.38)) for q in(0,1)]
    return m
def rarec():   # old books under glass, one lies open on a cushion
    m=M();W=1.36;D=.66;y=.86;_case(m,W,D,.26,y);y+=.006
    b8(m,'velvet',.52,.045,.38,-.26,y+.022,0,(.46,.16,.18),r=.018);b8(m,'leather',.44,.010,.29,-.26,y+.050,0,(.36,.20,.12),r=.003)
    for s in(-1,1):
        u,v,F=grid(8,2);X=u*.205;Y=.022*np.sin(np.minimum(1,u*3)*pi/2)*(1-u*.45);P=np.c_[s*X,Y,(v-.5)*.265];Z=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]]);m2=M();m2.add('paper',P,F if Z[1]>0 else F[:,::-1],np.c_[u,v],(.90,.84,.70));m.merge(m2,(-.26,y+.056,0))
        for l in range(13):
            pbx(m,'paper',.135,.0005,.0045,-.26+s*.112,y+.056+.0205,-.100+.0165*l,(.40,.33,.26)) if not(s>0 and l<6) else None
        if s>0:pbx(m,'paper',.13,.0006,.085,-.26+.112,y+.0768,-.062,(.62,.50,.34));S(m,'paper',.022,(-.26+.112,y+.0765,-.066),(.42,.50,.36),sy=.03,n=14);T(m,'paper',[(-.148,y+.0775,-.040),(-.148,y+.0775,-.022)],.002,4,(.36,.28,.20))
    T(m,'satnn' if 0 else 'velvet',[(-.26,y+.080,-.13),(-.255,y+.078,.06),(-.24,y+.060,.150),(-.235,y+.044,.20)],.0035,4,(.62,.16,.18),k=6)
    for i,(x,z,r_) in enumerate(((.18,.02,.1),(.20,-.02,-.12),(.17,.01,.05))):b8(m,'leather',.24-.02*i,.040,.17,x,y+.020+.041*i,z,(CLO[0],CLO[5],CLO[2])[i],r=.004,ry=r_);b8(m,'paper',.232-.02*i,.030,.164,x+.007,y+.020+.041*i,z+.005,(.86,.80,.66),r=.002,ry=r_);[b8(m,'brass',.004,.041,.05,x-(.12-.01*i)+.0,y+.020+.041*i,z+q,(.86,.70,.34),r=.001,ry=r_) for q in(-.045,.045)]
    for i in range(4):b8(m,'leather',.030+.006*(i%2),.17-.012*i,.12,.42+.045*i,y+.085-.006*i,-.03,CLO[(i*3+4)%8],r=.004);[b8(m,'brass',.031+.006*(i%2),.004,.121,.42+.045*i,y+.05+q,-.03,(.86,.70,.34),r=.001) for q in(0,.06)]
    for s,x in((-1,.385),(1,.605)):b8(m,'brass',.010,.10,.11,x,y+.05,-.03,BZ,r=.002)
    b8(m,'paper',.10,.002,.035,-.26,y+.001,.255,PPR,r=.0005);b8(m,'paper',.10,.002,.035,.36,y+.001,.255,PPR,r=.0005);return m
def catal():   # sixty drawers of cards, one for every book in the house; the boards under the middle row pull out to write on
    m=M();W=2.10;D=.50;H=1.44;g=rnd(2);b8(m,'oak',W+.03,.032,D+.05,0,H-.016,.01,OK,r=.008);b8(m,'oak',W,.95,D-.02,0,.93,-.01,OKD,r=.004);b8(m,'oak',W+.02,.04,D+.02,0,.44,0,OK,r=.006);n=10;w=(W-.05)/n
    for x in(-W/2+.045,0,W/2-.045):
        for z in(-D/2+.05,D/2-.05):b8(m,'oak',.06,.42,.06,x,.21,z,OK,r=.006)
    for x in(-W/2+.012,W/2-.012):b8(m,'oak',.026,.96,D,x,.94,0,OK,r=.004)
    b8(m,'oak',W-.09,.05,.03,0,.12,-D/2+.05,OK,r=.004)
    for j in range(6):
        y=.545+.140*j+(.030 if j>2 else 0);
        for i in range(n):
            x=-W/2+.025+w*(i+.5);o=.10 if (i,j)==(6,4) else 0;b8(m,'oak',w-.010,.128,.020,x,y,D/2-.004+o,(OK[0]*g.uniform(.94,1.04),OK[1]*g.uniform(.94,1.04),OK[2]),r=.003);b8(m,'brass',.078,.044,.004,x,y+.018,D/2+.008+o,BR4,r=.002);b8(m,'paper',.064,.030,.003,x,y+.018,D/2+.0095+o,PPR,r=.001);pbx(m,'paper',.040,.004,.0006,x,y+.020,D/2+.0114+o,(.35,.33,.30))
            S(m,'brass',.0095,(x,y-.030,D/2+.016+o),BR4,n=8);cZ(m,'brass',.005,.014,x,y-.030,D/2+.004+o,BR4,n=6)
            if o:
                pbx(m,'oak',.012,.09,o,x-w/2+.015,y-.01,D/2-.014+o/2,OK);pbx(m,'oak',.012,.09,o,x+w/2-.015,y-.01,D/2-.014+o/2,OK);pbx(m,'oak',w-.03,.010,o,x,y-.058,D/2-.014+o/2,OK);[pbx(m,'paper',w-.045,.080+(.012 if k%4==0 else 0),.0022,x,y-.008,D/2-.006+.0055*k,(PPR,(.80,.86,.82))[k%4==0]) for k in range(16)]
    for x in(-W/4,W/4):b8(m,'oak',.34,.016,.10,x,.545+.42-.055,D/2+.01,OK,r=.004);S(m,'brass',.009,(x,.545+.42-.055,D/2+.066),BR4,n=8)
    return m
def disc(o,r,x,y,z,C,n=14):t=2*pi*np.arange(n)/n;P=np.c_[x+r*np.cos(t),y+r*np.sin(t),0*t+z];o.add('paper',P,np.array([[0,i,i+1] for i in range(1,n-1)]),P[:,:2],C,np.tile((0,0,1.),(n,1)))
def cover_(o,w,h,k,z=.0):   # a big, plain picture on the front of a children's book: no writing
    f=lambda W_,H_,x,y,C,d=.0012:pbx(o,'paper',W_,H_,.0010,x,y,z+d,C);dsk=lambda r,x,y,C,d=.0014:disc(o,r,x,y,z+d,C)
    k%=8;Y=h/2
    if k==0:f(w*.86,h*.40,0,Y-h*.24,(.24,.50,.62));dsk(w*.16,w*.18,Y+h*.20,(.98,.78,.26));f(w*.40,h*.07,-w*.08,Y-h*.02,(.70,.26,.18),.0024);f(w*.02,h*.26,-w*.08,Y+h*.13,(.30,.20,.14),.0024);f(w*.20,h*.18,w*.03,Y+h*.13,(.95,.93,.86),.0024)
    elif k==1:f(w*.86,h*.26,0,Y-h*.32,(.34,.56,.28));f(w*.07,h*.30,0,Y-h*.10,(.42,.28,.18));dsk(w*.26,0,Y+h*.14,(.22,.46,.26));[dsk(w*.035,w*.13*np.cos(q),Y+h*.14+w*.13*np.sin(q),(.86,.24,.18),.0024) for q in(.3,1.7,3.0,4.4,5.4)]
    elif k==2:dsk(w*.30,0,Y+h*.06,(.96,.90,.66));dsk(w*.26,w*.12,Y+h*.10,(.20,.24,.42),.0022);[dsk(w*.022,x*w,Y+y*h,(.96,.90,.66)) for x,y in((-.32,.32),(.30,-.20),(-.28,-.26),(.10,-.32))]
    elif k==3:dsk(w*.25,0,Y,(.92,.50,.24));f(w*.14,h*.20,-w*.30,Y,(.92,.50,.24));dsk(w*.03,w*.12,Y+h*.05,(.1,.1,.1),.0024);[dsk(w*.03,w*(.26+.05*q),Y+h*(.18+.08*q),(.85,.94,.96)) for q in range(3)]
    elif k==4:[f(w*(.60-.10*q),h*.12,0,Y-h*.28+h*.13*q,((.80,.30,.24),(.94,.72,.26),(.30,.52,.66),(.46,.62,.32),(.62,.36,.60))[q]) for q in range(5)]
    elif k==5:dsk(w*.22,0,Y+h*.10,(.80,.30,.36));f(w*.012,h*.26,0,Y-h*.20,(.4,.3,.2));f(w*.14,h*.09,0,Y-h*.36,(.66,.46,.28));f(w*.07,h*.40*.55,0,Y+h*.10,(.95,.86,.60),.0024)
    elif k==6:f(w*.50,h*.32,0,Y-h*.12,(.88,.80,.62));f(w*.58,h*.07,0,Y+h*.06,(.62,.24,.18));f(w*.38,h*.07,0,Y+h*.13,(.62,.24,.18));f(w*.18,h*.07,0,Y+h*.20,(.62,.24,.18));f(w*.12,h*.17,0,Y-h*.195,(.30,.42,.50),.0024)
    else:dsk(w*.20,0,Y-h*.06,(.62,.52,.42));dsk(w*.13,0,Y+h*.17,(.62,.52,.42));[dsk(w*.05,s*w*.11,Y+h*.27,(.62,.52,.42)) for s in(-1,1)];[dsk(w*.016,s*w*.05,Y+h*.19,(.1,.08,.06),.0024) for s in(-1,1)]
PCB=[(.80,.88,.92),(.94,.90,.78),(.18,.22,.40),(.56,.78,.80),(.96,.94,.88),(.70,.84,.92),(.74,.86,.74),(.94,.80,.62)]
def pbook(k,w=.21,h=.26,t=.012,pic=True):
    o=M();b8(o,'matte',w,h,t,0,h/2,0,PCB[k%8],r=.003);pbx(o,'paper',w-.008,h-.005,t-.005,.0045,h/2,-.001,PPR)
    if pic:cover_(o,w,h,k,t/2)
    return o
def bins(seed=1):   # picture books stand face to the front in troughs, so that someone who can't read yet can choose too
    m=M();W=1.12;g=rnd(seed)
    for s in(-1,1):b8(m,'oak',.024,.70,.52,s*(W/2-.012),.37,-.02,OK,r=.012)
    for j,(y,z) in enumerate(((.10,.10),(.36,-.10))):
        b8(m,'oak',W-.05,.018,.22,0,y,z,OK,r=.004);b8(m,'oak',W-.05,.14,.016,0,y+.07,z+.112,OK,r=.005);o=M();b8(o,'oak',W-.05,.32,.014,0,.16,0,OK,r=.004);m.merge(o,(0,y,z-.075),rx=-.22)
        for i in range(4):
            for q in range(3):b=pbook(int(g.randint(8)) if q<2 else i*3+j*4+seed,h=.24+.03*g.rand(),pic=q==2);m.merge(b,(-W/2+.165+.262*i+.006*g.rand(),y+.010,z-.030+.030*q),rx=-.22,rz=g.uniform(-.03,.03))
    for x in(-W/2+.08,W/2-.08):
        for z in(-.18,.16):S(m,'black',.024,(x,.024,z),IRN_,n=10)
    return m
def lowt():   # a round table at the height of a six-year-old
    m=M();H=.555;R=.48;cY(m,'oak',R,.028,0,H-.028,0,OK,n=48);cY(m,'oak',R-.07,.06,0,H-.088,0,OKD,n=40)
    for i in range(4):t=pi/4+pi/2*i;T(m,'oak',[(.33*np.cos(t),H-.05,.33*np.sin(t)),(.40*np.cos(t),.004,.40*np.sin(t))],.024,10,OK)
    b=pbook(1);m.merge(b,(-.20,H+.008,.13),rx=-pi/2,ry=.4);b=pbook(3);m.merge(b,(.20,H+.008,-.02),rx=-pi/2,ry=-.7)
    for s in(-1,1):b8(m,'paper',.19,.010,.24,-.03+s*.096,H+.008,-.20,PPR,r=.003);[pbx(m,'paper',.13,.0006,.006,-.03+s*.096,H+.0136,-.26+.02*q,(.5,.48,.44)) for q in range(3)]
    pbx(m,'paper',.13,.0006,.09,-.126,H+.0138,-.15,(.60,.76,.84));pbx(m,'paper',.13,.0006,.09,.066,H+.0138,-.15,(.94,.80,.50));return m
def smchr(C=(1,1,1)):   # a small bentwood chair
    m=M();H=.315;cY(m,'oak',.150,.020,0,H-.020,.0,OK,n=30);ring(m,'oak',.150,.011,(0,H-.012,0),OK,n=30,q=7)
    for i in range(4):
        t=pi/4+pi/2*i;x,z=.115*np.cos(t),.115*np.sin(t);T(m,'oak',[(x,H-.02,z),(x*1.15,H*.5,z*1.15),(x*1.32,.004,z*1.32)],.0115,8,OK,k=4)
    ring(m,'oak',.118,.006,(0,.14,0),OK,n=26,q=6);T(m,'oak',[(-.130,H-.02,-.075),(-.140,H+.12,-.115),(-.115,H+.235,-.140),(0,H+.275,-.150),(.115,H+.235,-.140),(.140,H+.12,-.115),(.130,H-.02,-.075)],.0115,8,OK,k=7)
    T(m,'oak',[(-.060,H-.01,-.125),(-.075,H+.10,-.137),(-.045,H+.185,-.146),(0,H+.205,-.148),(.045,H+.185,-.146),(.075,H+.10,-.137),(.060,H-.01,-.125)],.0085,7,OK,k=6);return m
def lowcs(seed=6):   # a low bookcase; the top is a place to stand things
    m=M();g=rnd(seed);W=1.24;H=.96;D=.32;b8(m,'oak',W+.02,.028,D+.02,0,H-.014,0,OK,r=.008);b8(m,'oak',W-.02,.07,D-.04,0,.035,-.01,OKD,r=.004);pbx(m,'oak',W-.02,H-.06,.014,0,H/2,-D/2+.008,OK)
    for x in(-W/2+.013,0,W/2-.013):b8(m,'oak',.026,H-.05,D-.01,x,(H-.05)/2+.02,0,OK,r=.004)
    for y in(.07,.355,.64):
        b8(m,'oak',W-.03,.022,D-.02,0,y+.011,0,OK,r=.003)
        for i in(0,1):
            x0=-W/2+.030+i*W/2
            if (i,y) in((0,.355),(1,.64)):
                for q in range(2):b=pbook(int(g.randint(8)),h=.235);m.merge(b,(x0+.15+.255*q,y+.022,.06),rx=-.14)
            else:books_(m,x0,W/2-.055,y+.022,D/2-.045,.262,g,d=.17)
    return m
def arclow(seed=8):   # low shelves that follow the wall of a round room (2.2 m from its middle)
    m=M();g=rnd(seed);R1=2.17;D=.32;R0=R1-D;A=np.radians(34);z0=R1-D/2;H=.96;pt=lambda r,t,y:np.array([r*np.sin(t),y,z0-r*np.cos(t)]);arcb(m,'oak',R1-.016,R1,-A,A,.03,H-.02,z0,OK,18,top=False,bot=False);arcb(m,'oak',R0+.03,R1-.02,-A,A,0,.07,z0,OKD,18,bot=False);arcb(m,'oak',R0-.014,R1,-A-.006,A+.006,H-.028,H,z0,OK,22)
    for y in(.07,.355,.64):arcb(m,'oak',R0+.004,R1-.016,-A,A,y,y+.022,z0,OK,18)
    nb=4
    for i in range(nb+1):t=np.clip(-A+2*A*i/nb,-A+.007,A-.007);o=M();b8(o,'oak',.026,H-.05,D-.02,0,(H-.05)/2+.02,0,OK,r=.004);m.merge(o,tuple(pt((R0+R1)/2-.003,t,0)),ry=-t)
    for i in range(nb):
        t0=-A+2*A*i/nb+.012;t1=-A+2*A*(i+1)/nb-.012;rb=R0+.045
        for j,y in enumerate((.07,.355,.64)):
            if (i+j)%3==1:
                for q in(.27,.73):t=t0+(t1-t0)*q;b=pbook(int(g.randint(8)),h=.235,w=.19);o=M();o.merge(b,(0,0,0),rx=-.14);m.merge(o,tuple(pt(R0+.10,t,y+.022)),ry=-t)
            else:m.merge(shelf4(lambda x,t0=t0:(pt(rb,t0+x/rb,0),-(t0+x/rb)),(t1-t0)*rb,y+.022,.262,g,d=.17))
    return m
def steps_():   # two round steps with cushions for story time
    m=M();R1=2.15;A=np.radians(39);z0=1.66;C=[(.80,.36,.30),(.93,.70,.32),(.36,.56,.50),(.34,.46,.66),(.58,.40,.56)]
    for k,(r0,r1,y) in enumerate(((1.74,R1,.44),(1.32,1.74,.22))):
        arcb(m,'oak',r0+.018,r1,-A,A,0,y-.026,z0,OKD,26,top=False,bot=False);arcb(m,'oak',r0,r1,-A-.008,A+.008,y-.026,y,z0,OK,28);n=5 if k==0 else 4
        for i in range(n):
            t=-A+2*A*(i+.5)/n;w=.50;o=M();uu,vv,F=grid(12,10);e=(1-(2*uu-1)**4)**.5*(1-(2*vv-1)**4)**.5
            for s in(1,-1):P=np.c_[(uu-.5)*w,s*.042*e,(vv-.5)*.34];o.add('linen',P,F if (np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])[1]>0)==(s>0) else F[:,::-1],np.c_[uu*w,vv*.34],C[(i*2+k*3)%5])
            r=(r0+r1)/2;m.merge(o,(r*np.sin(t),y+.040,z0-r*np.cos(t)),ry=-t+.06*(i%3-1))
        for i in range(7):
            t=-A+2*A*(i+.5)/7;o=M();b8(o,'oak',.24,y-.10,.008,0,(y-.026)/2,0,OK,r=.004);m.merge(o,((r0+.014)*np.sin(t),0,z0-(r0+.014)*np.cos(t)),ry=-t)
    return m
LEA=[(.40,.22,.13),(.30,.15,.09),(.52,.33,.18),(.42,.12,.11),(.24,.16,.12),(.17,.24,.18),(.20,.21,.30),(.78,.70,.54),(.58,.42,.26)]
def oldrow(L_=.86,seed=3,H=.29):   # a shelf of old books: leather backs with raised bands, gilt lines and a colored label, some in matching sets
    m=M();g=rnd(seed);x=-L_/2
    while x<L_/2-.03:
        k=1 if g.rand()<.45 else 3+int(g.rand()*4);w=.024+.024*g.rand();h=H*(.66+.34*g.rand());d=.13+.055*g.rand();c=np.array(LEA[int(g.rand()*len(LEA))])*.60;lb=tuple(np.array(LEA[(3,5,6)[int(g.rand()*3)]])*.55);nb=3+int(g.rand()*3)
        for i in range(k):
            if x+w>L_/2:break
            C=tuple(c*(.92+.16*g.rand()));X=x+w/2;f=.085;[pbx(m,'leather',.003,h,d,X+s*(w/2-.0015),h/2,f-d/2,C) for s in(-1,1)];pbx(m,'paper',w-.006,h-.010,d-.012,X,h/2,f-d/2-.004,(.82,.74,.58));b8(m,'leather',w,h,.012,X,h/2,f,C,r=.0045)
            for j in range(nb):pbx(m,'leather',w*.96,.005,.010,X,h*(j+1)/(nb+1),f+.0035,C)
            for q in(.035,.965):pbx(m,'brass',w*.80,.0022,.003,X,h*q,f+.0055,(.86,.70,.34))
            if c.sum()<1.02:pbx(m,'leather',w*.80,h/(nb+1)*.72,.003,X,h*(nb-.5)/(nb+1),f+.0055,lb)
            x+=w+.0012
        x+=.004
    return m
def stallw(op=False):   # one bathroom stall: slabs of gray marble, a paneled door, brass hardware
    m=M();W=.98;D=1.52;H=2.02;MB=(.86,.86,.85);y0=.22
    for s in(-1,1):b8(m,'stone',.026,H-y0,D-.02,s*(W/2-.013),(H+y0)/2,0,MB,r=.004);[cY(m,'brass',.017,y0+.02,s*(W/2-.013),0,z,BR4,n=12) for z in(-D/2+.10,D/2-.12)]
    for s in(-1,1):b8(m,'stone',.145,H-.0,.030,s*(W/2-.0725),H/2,D/2-.015,MB,r=.004);cY(m,'brass',.030,.012,s*(W/2-.0725),0,D/2-.015,BR4,n=16)
    b8(m,'brass',W,.030,.030,0,H+.015,D/2-.015,BR4,r=.004);w=W-.30;o=M()   # the door, hung on the left
    b8(o,'oak',w-.008,1.56,.030,w/2,.26+.78,0,OK,r=.004)
    for z in(-1,1):b8(o,'oak',w-.18,.60,.008,w/2,.70,z*.017,OKD,r=.006);b8(o,'oak',w-.18,.56,.008,w/2,1.42,z*.017,OKD,r=.006);S(o,'brass',.022,(w-.06,1.02,z*.045),BR4,n=12);cZ(o,'brass',.010,.045,w-.06,1.02,-.045 if z<0 else 0,BR4,n=8)
    [cY(o,'brass',.011,.09,-.004,y,.0,BR4,n=10) for y in(.45,1.62)];m.merge(o,(-w/2,0,D/2-.015),ry=(1.45 if op else 0));T(m,'brass',[(-W/2+.027,1.62,-.10),(-W/2+.075,1.60,-.10),(-W/2+.075,1.66,-.10)],.006,6,BR4,k=4);return m
add12(_n,'Storage',[('lr_bks','Grand library bookcase with a ladder rail',_h+'shelves tall wall cupboards rolling ladder brass',grand,WTL),('lr_bk2','Narrow grand library bookcase',_h+'shelves tall wall cupboards rolling ladder brass',lambda:grand(.94,seed=33),WTL),('lr_lad','Tall rolling library ladder',_h+'wheels steps brass rail shelves',lambda:lblad(3.00),WTL),
 ('lr_trk','Book truck',_h+'cart wheels shelving trolley',truck,WTL),('lr_cat','Big card catalog with sixty drawers',_h+'index cards file cabinet',catal,WTL),('lr_stk','Double steel book stack',_h+'metal shelves shelving aisle',stackd,['#ffffff','#c9cfc4','#8fa39a','#a9a08c','#5e6a70']),('lr_sts','Single steel book stack',_h+'metal shelves shelving',lambda:stackd(.94,seed=15),['#ffffff','#c9cfc4','#8fa39a','#a9a08c','#5e6a70']),('lr_stw','Steel book stack for a wall',_h+'metal shelves shelving',lambda:stackd(1.84,False,19),['#ffffff','#c9cfc4','#8fa39a','#a9a08c','#5e6a70']),
 ('lr_lft','Book lift with a hatch',_h+'dumbwaiter elevator shaft rope',lift,WTL)])
add12(_n,'Tables',[('lr_dsk','Round library desk',_h+'delivery checkout counter librarian circle circulation',deskr,WTL),('lr_tab','Long reading table with green lamps',_h+'desk study oak brass lamp',longt,WTL),('lr_slp','Sloping newspaper desk',_h+'standing reading papers magazine',slope,WTL),('lr_plt','Speaker’s platform',_h+'lecture stage podium riser storage',platf,WTL)])
add12(_n,'Kids',[('lr_lcs','Low bookcase for children',_h+'kids picture books shelves',lowcs,WTL),('lr_arc','Low bookcase for a round room',_h+'kids curved shelves story picture books',arclow,WTL),('lr_bin','Picture book bins',_h+'kids children face out display',bins,WTL),('lr_ctb','Low round table with picture books',_h+'kids children table',lowt,WTL)])
add12(_n,'Seating',[('lr_cch','Small bentwood chair',_h+'kids children chair',smchr,WTL),('lr_sst','Story steps with cushions',_h+'kids children round bench reading corner curved',steps_,WTL)])
add12(_n,'Lamps',[('lr_tor','Tall bronze standing lamp',_h+'torchere floor lamp uplight',torch_)])
add12(_n,'Lamps',[('lr_chn','Bronze ring light with twelve globes',_h+'chandelier hanging hall chain',chand),('lr_ch2','Bronze ring light on a short chain',_h+'chandelier hanging',lambda:chand(1.32))],'c')
add12(_n,'Workshop',[('lr_prs','Book press',_h+'binding mending repair glue iron screw',press),('lr_sew','Book sewing frame',_h+'binding mending repair thread cords pages',sewfr),('lr_glu','Tray of book mending tools',_h+'binding repair paste brush thread cloth',gluek)])
add12(_n,'Little things',[('lr_cas','Glass case with shells, crystals and fossils',_h+'museum display science minerals ammonite',cabine,WTL),('lr_rar','Glass case with old books',_h+'museum display rare books',rarec,WTL),('lr_lan','Magic lantern on a stand',_h+'slide projector lecture lens slides',lanter)])
add12(_n,'Little things',[('lr_old','Shelf of old leather books',_h+'antique rare volumes set row',oldrow,WTL),('lr_ol2','Another shelf of old leather books',_h+'antique rare volumes set row',lambda:oldrow(seed=11),WTL)])
add12(_n,'Bathroom',[('lr_stl','Marble bathroom stall',_h+'toilet partition cubicle door public',stallw),('lr_stl_o','','',lambda:stallw(True))])
LAMP.update(lr_bks=(0,.10),lr_bk2=(0,.10),lr_tab=(1,.45),lr_tor=(0,.7),lr_lan=(0,.25),lr_chn=(1,1.5),lr_ch2=(1,1.4))
KIT2+=KIT12[K112:]
