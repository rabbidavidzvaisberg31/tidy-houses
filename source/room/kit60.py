"""For the white house of 1926: steel tube, black boards and plain color, our own designs after the ideas of the Bauhaus school, not copies of any known piece (kit2's namespace, after kit59)."""
K60=len(KIT12);BRD,BBL,BYE,BBK,BGY,BWH=(.56,.05,.035),(.035,.12,.36),(.82,.52,.035),(.035,.035,.04),(.42,.43,.44),(.86,.85,.82);STL='chromes' if 'chromes' in globals() else 'steel';CR0=(.86,.87,.88)
tb0=lambda m,P,r=.0125,k=5,C=CR0:T(m,'steel',P,r,9,C,k=k)
def rnd0(P,r=.05,loop=False):   # a path with its corners rounded, as a bent tube has
    P=[np.array(p,float) for p in P];O=[] if loop else [P[0]];n=len(P)
    for i in (range(n) if loop else range(1,n-1)):
        a,b,c=P[i-1],P[i],P[(i+1)%n];u=(a-b)/np.linalg.norm(a-b);v=(c-b)/np.linalg.norm(c-b);q=min(r,np.linalg.norm(a-b)*.45,np.linalg.norm(c-b)*.45)
        for t in(0,.25,.5,.75,1):O.append((1-t)**2*(b+u*q)+2*t*(1-t)*b+t*t*(b+v*q))
    O+= [O[0]] if loop else [P[-1]];return [tuple(p) for p in O]
def bh_cha(C=BRD):   # chair: two side frames of one bent tube each, a sling for the seat, a sling for the back
    m=M();W,D=.50,.50
    for s in(-1,1):x=s*W/2;tb0(m,rnd0([(x,.02,D/2),(x,.445,D/2),(x,.445,-D/2+.02),(x,.02,-D/2-.02)],.06),k=1);tb0(m,[(x,.02,D/2),(x,.02,-D/2-.02)],k=1);tb0(m,rnd0([(x,.445,-D/2+.06),(x,.62,-D/2+.02),(x,.86,-D/2-.06)],.05),k=1)
    for z in(D/2-.05,-D/2+.06):tb0(m,[(-W/2,.445,z),(W/2,.445,z)],k=1)
    tb0(m,[(-W/2,.86,-D/2-.06),(W/2,.86,-D/2-.06)],k=1);tb0(m,[(-W/2,.02,-.02),(W/2,.02,-.02)],k=1);BW(m,'linen',W-.05,.030,D-.02,(0,.462,0),C,r=.013,puff=.006,seg=.06);o=M();BW(o,'linen',W-.05,.24,.028,(0,0,0),C,r=.012,puff=.006,seg=.06);m.merge(o,(0,.75,-D/2-.015),rx=-.30);return m
def bh_arm():   # armchair: a cube of black tube holding two square cushions
    m=M();W,D,H_=.74,.72,.64
    for s in(-1,1):x=s*W/2;tb0(m,rnd0([(x,.03,D/2),(x,H_,D/2),(x,H_,-D/2),(x,.03,-D/2)],.07,True),k=1);b0(m,'walnut',.045,.022,D-.18,x,H_+.018,0,BBK,r=.008)
    for y,z in((.20,D/2),(.20,-D/2),(.52,-D/2),(.03,-D/2)):tb0(m,[(-W/2,y,z),(W/2,y,z)],k=1)
    BW(m,'wool',W-.06,.19,D-.06,(0,.31,.01),BBL,r=.035,puff=.018,seg=.07);o=M();BW(o,'wool',W-.06,.42,.16,(0,0,0),BBL,r=.035,puff=.018,seg=.07);m.merge(o,(0,.60,-D/2+.13),rx=-.14);return m
def bh_sof():   # sofa: long frame of tube, a black board, three gray cushions and a red one
    m=M();W,D=2.02,.80
    for s in(-1,1):x=s*W/2;tb0(m,rnd0([(x,.03,D/2),(x,.60,D/2),(x,.60,-D/2),(x,.03,-D/2)],.08,True),.015,k=1);b0(m,'walnut',.05,.024,D-.20,x,.620,0,BBK,r=.008)
    for y,z in((.19,D/2-.02),(.19,-D/2),(.60,-D/2),(.03,-D/2)):tb0(m,[(-W/2,y,z),(W/2,y,z)],.015,k=1)
    b0(m,'walnut',W-.05,.03,D-.03,0,.215,0,BBK,r=.006)
    for i in(-1,0,1):BW(m,'wool',.635,.18,D-.10,(i*.645,.32,.03),BGY,r=.035,puff=.018,seg=.08);o=M();BW(o,'wool',.635,.44,.17,(0,0,0),BGY,r=.035,puff=.018,seg=.08);m.merge(o,(i*.645,.60,-D/2+.13),rx=-.14)
    o=M();BW(o,'wool',.42,.42,.12,(0,0,0),BRD,r=.045,puff=.04,seg=.05);m.merge(o,(-.72,.60,-.10),rx=-.35,ry=.25);return m
def bh_tab():   # low table: a black disc on a cross of colored boards
    m=M();cY(m,'gloss',.42,.022,0,.418,0,BBK,n=48);ring(m,'steel',.42,.006,(0,.429,0),CR0,n=48,q=6);[b0(m,'gloss',.74,.40,.020,0,.215,0,BRD,r=.003),b0(m,'gloss',.020,.40,.36,0,.215,.19,BBL,r=.003),b0(m,'gloss',.020,.40,.36,0,.215,-.19,BYE,r=.003)];return m
def bh_dsk():   # studio desk: black board on a frame of tube, a cabinet with three drawers in three colors
    m=M();W,D=1.50,.72;b0(m,'gloss',W,.028,D,0,.746,0,BBK,r=.004);tb0(m,rnd0([(-W/2+.05,.02,D/2-.05),(-W/2+.05,.718,D/2-.05),(-W/2+.05,.718,-D/2+.05),(-W/2+.05,.02,-D/2+.05)],.06,True),.015,k=1);[tb0(m,[(-W/2+.05,.718,z),(W/2-.10,.718,z)],.012,k=1) for z in(-D/2+.05,D/2-.05)];tb0(m,[(-W/2+.05,.10,-D/2+.05),(W/2-.40,.10,-D/2+.05)],.012,k=1)
    b0(m,'matte',.46,.66,D-.08,W/2-.26,.375,0,BWH,r=.004);b0(m,'black',.42,.045,D-.14,W/2-.26,.0225,0,BBK)
    for k,(c,h,y) in enumerate(((BRD,.13,.625),(BYE,.17,.465),(BBL,.27,.235))):b0(m,'gloss',.435,h,.018,W/2-.26,y,D/2-.030,c,r=.003);tb0(m,[(W/2-.33,y+h/2-.03,D/2-.012),(W/2-.19,y+h/2-.03,D/2-.012)],.006,k=1)
    return m
def bh_shl():   # shelves: a grid of white boards, a few squares closed with color
    m=M();W,H_,D=1.80,1.86,.34;xs=[-W/2,-.30,.30,W/2];ys=[.0,.42,.98,1.38,H_];b0(m,'matte',W,H_-.10,.012,0,H_/2+.05,-D/2+.006,[q*.93 for q in BWH],r=.002)
    for x in xs:b0(m,'matte',.026,H_-.08,D,min(max(x,-W/2+.013),W/2-.013),H_/2+.04,0,BWH,r=.003)
    for y in(.093,.42,.98,1.38,H_-.013):b0(m,'matte',W,.026,D,0,y,0,BWH,r=.003)
    [b0(m,'black',.03,.08,D-.04,x,.04,0,BBK) for x in(-W/2+.05,W/2-.05)]
    for i,j,c in((0,0,BBL),(2,0,BBK),(1,1,BRD),(2,2,BYE),(0,3,BGY)):
        x0,x1=xs[i]+.018,xs[i+1]-.018;y0=(.106,.433,.993,1.393)[j];y1=(.407,.967,1.367,H_-.026)[j];b0(m,'gloss',x1-x0,y1-y0,.016,(x0+x1)/2,(y0+y1)/2,D/2-.012,c,r=.002);S(m,'steel',.013,(x1-.05,(y0+y1)/2,D/2+.008),CR0,n=10)
    return m
def bh_bed():   # bed of steel tube with a striped blanket
    m=M();W,Lh=1.46,2.06
    for z,h in((-Lh/2,.92),(Lh/2,.52)):
        tb0(m,rnd0([(-W/2,.0,z),(-W/2,h,z),(W/2,h,z),(W/2,.0,z)],.12),.018,k=1);tb0(m,[(-W/2,.30,z),(W/2,.30,z)],.012,k=1);[tb0(m,[(-W/2+W*i/8,.30,z),(-W/2+W*i/8,h,z)],.006,k=1) for i in range(1,8)]
    for s in(-1,1):b0(m,'steel',.03,.05,Lh,s*(W/2-.01),.30,0,CR0,r=.004)
    BW(m,'linen',W-.06,.20,Lh-.06,(0,.42,0),BWH,r=.05,puff=.015,seg=.14)
    for k,(z0,z1,c) in enumerate(((-.32,.16,BGY),(.16,.30,BYE),(.30,.60,BBK),(.60,.68,BRD),(.68,.96,BBL))):BW(m,'wool',W-.02,.13,z1-z0+.006,(0,.475,(z0+z1)/2),c,r=.012,puff=.0,seg=.16)
    [BW(m,'linen',.58,.13,.38,(s*.34,.58,-.76),BWH,r=.055,puff=.04,seg=.07) for s in(-1,1)];return m
def bh_flr():   # floor lamp: a steel stem on a black disc, an opal ball held to one side by a ring
    m=M();cY(m,'gloss',.15,.028,0,0,0,BBK,n=36);cY(m,'steel',.010,1.62,0,.02,0,CR0,n=10);cX(m,'steel',.008,.26,.10,1.50,0,CR0,n=8);S(m,'shade',.145,(.24,1.50,0),(1.,.95,.86),n=24);ring(m,'steel',.147,.005,(.24,1.50,0),CR0,n=40,q=6,rx=pi/2);S(m,'gloss',.022,(0,1.65,0),BRD,n=12);S(m,'gloss',.022,(-.04,1.50,0),BYE,n=12);return m
def bh_cei():   # ceiling lamp: an opal ball under two thin rings
    m=M();cY(m,'steel',.07,.02,0,-.02,0,CR0,n=28);cY(m,'steel',.008,.34,0,-.36,0,CR0,n=10);S(m,'shade',.15,(0,-.50,0),(1.,.95,.86),n=24);cY(m,'steel',.05,.05,0,-.385,0,CR0,n=24);[ring(m,'steel',r,.0045,(0,y,0),CR0,n=44,q=6) for r,y in((.22,-.46),(.22,-.54))]
    for a in range(3):t=a*2*pi/3;x,z=.22*np.cos(t),.22*np.sin(t);tb0(m,[(x,-.54,z),(x,-.46,z),(x*.22,-.375,z*.22)],.0035,k=1)
    return m
def bh_blk():   # wooden building blocks: a tray and a tower
    m=M();b0(m,'pine',.40,.010,.30,0,.005,0,(.85,.70,.50),r=.002);[b0(m,'pine',.40,.045,.010,0,.027,s*.145,(.85,.70,.50),r=.002) for s in(-1,1)];[b0(m,'pine',.010,.045,.28,s*.195,.027,0,(.85,.70,.50),r=.002) for s in(-1,1)];R=np.random.default_rng(4);CS=(BRD,BBL,BYE,BWH,(.10,.28,.12),BBK);k=0
    for i in range(6):
        for j in range(4):b0(m,'gloss',.054,.04,.054,-.155+.062*i,.031,-.10+.066*j,CS[(i*5+j*3+i*j)%6],r=.003)
    for x,y,z,w,h,d,c in((.33,.025,0,.05,.05,.05,BRD),(.46,.025,0,.05,.05,.05,BRD),(.395,.0625,0,.20,.025,.05,BBL),(.395,.10,0,.10,.05,.05,BYE),(.36,.165,0,.03,.08,.05,BWH),(.43,.165,0,.03,.08,.05,BWH),(.395,.2175,0,.12,.025,.05,BBK)):b0(m,'gloss',w,h,d,x,y,z,c,r=.003)
    fan7(m,'gloss',[(.335,.23),(.455,.23),(.395,.29)],-.025,.05,BRD);o=M();fan7(o,'gloss',[(.455,.23),(.335,.23),(.395,.29)],.0,.0005,BRD);m.merge(o,(.79,0,-.025),ry=pi) if 0 else None;cY(m,'gloss',.022,.05,.30,.0,.13,BYE,n=20);S(m,'gloss',.026,(.40,.026,.14),BBL,n=16);S(m,'gloss',.022,(.50,.022,.10),BRD,n=16);return m
def comp0(m,W,H_,seed,mat,up,z=0,t=.002,CS=(BRD,BBL,BYE,BBK,BGY,BWH)):   # our own arrangement of strips and squares: split a field again and again
    R=np.random.default_rng(seed);Q=[(-W/2,-H_/2,W,H_)];last=None
    for n in range(26):
        k=int(np.argmax([q[2]*q[3]*R.uniform(.6,1.4) for q in Q]));x,y,w,h=Q.pop(k);f=R.choice([.25,.375,.5,.625,.75])
        if w*R.uniform(.8,1.25)>h:Q+=[(x,y,w*f,h),(x+w*f,y,w*(1-f),h)]
        else:Q+=[(x,y,w,h*f),(x,y+h*f,w,h*(1-f))]
    for i,(x,y,w,h) in enumerate(Q):
        c=CS[(i*7+int(R.integers(0,2)))%len(CS)] if w*h<W*H_*.07 else (CS[-1] if i%2 else CS[-2]);c=[v*R.uniform(.92,1.05) for v in c]
        if up:pb9(m,mat,w,h,t,x+w/2,y+h/2,z,c)
        else:pb9(m,mat,w,t,h,x+w/2,z,y+h/2,c)
        if min(w,h)>.10 and i%3==0:   # finer stripes woven into some of the squares
            for j in range(4):
                c2=CS[(i+j)%len(CS)]
                if up:pb9(m,mat,w,h*.05,t,x+w/2,y+h*(.2+.2*j),z+.0008,c2)
                else:pb9(m,mat,w,t,h*.05,x+w/2,z+.0008,y+h*(.2+.2*j),c2)
def bh_hng():m=M();comp0(m,.90,1.36,11,'wool',True,.006,.006);cX(m,'black',.012,1.02,0,.70,.010,BBK,n=10);[pb9(m,'wool',.006,.07,.004,-.44+.022*i,-.715,.006,BBK) for i in range(41)];return m
def bh_hn2():m=M();comp0(m,1.30,.80,29,'wool',True,.006,.006,(BBK,BYE,(.55,.25,.08),BRD,(.62,.52,.40),(.80,.74,.62)));cX(m,'black',.012,1.42,0,.42,.010,BBK,n=10);return m
def bh_rug():m=M();pb9(m,'wool',2.4,.012,1.7,0,.006,0,BGY);comp0(m,2.36,1.66,5,'wool',False,.0125,.003);return m
def bh_rg2():m=M();pb9(m,'wool',1.8,.012,1.2,0,.006,0,(.62,.52,.40));comp0(m,1.76,1.16,17,'wool',False,.0125,.003,(BBK,BYE,(.55,.25,.08),BRD,(.62,.52,.40),(.80,.74,.62)));return m
def bh_ktc():   # kitchen wall unit: glass doors above, a rack of tin scoop drawers for rice, flour and sugar below
    m=M();W,D=1.20,.34;CB=(.30,.44,.52);b0(m,'matte',W,.72,D,0,0,D/2,CB,r=.004)
    for i in(-1,0,1):
        x=i*.392;b0(m,'black',.352,.36,.006,x,.15,D+.001,(.10,.13,.15),r=.001);[b0(m,'matte',.375 if h_ else .020,.020 if h_ else .39,.020,x+(0 if h_ else e*.178),.15+(e*.186 if h_ else 0),D+.008,CB,r=.002) for h_ in(0,1) for e in(-1,1)];b0(m,'black',.012,.05,.02,x+.15,.02,D+.026,BBK,r=.004)
        for j in range(2):b0(m,'gloss',.33,.010,.004,x,.10+.13*j,D+.005,(.5,.5,.5),r=.001);[cY(m,'gloss',.030,.055,x-.12+.08*k,.106+.13*j-.0,D-.03+.034,(BWH,BYE,BWH,BRD)[(k+j+i)%4],n=12) if 0 else b0(m,'gloss',.055,.060,.004,x-.12+.08*k,.137+.13*j,D+.005,(BWH,BYE,BWH,BRD)[(k+j+i)%4],r=.001) for k in range(4)]
    for r_ in range(2):
        for i in range(6):x=-.49+.196*i;y=-.115-.125*r_;b0(m,'alu',.178,.108,.020,x,y,D+.006,(.80,.81,.82),r=.006);b0(m,'alu',.10,.022,.030,x,y+.020,D+.022,(.70,.71,.72),r=.008);b0(m,'gloss',.07,.028,.003,x,y-.026,D+.0175,BWH,r=.001)
    b0(m,'black',W,.02,D-.02,0,-.352,D/2,BBK,r=.002);return m
_k='bauhaus modern 1920s steel tube';_s='Bauhaus'
add12(_s,'Seating',[('bh_cha','Steel tube chair with a sling seat','dining desk '+_k,bh_cha,['#ffffff','#8fb0e0','#ffe08a','#b8b8b8']),('bh_arm','Cube armchair of steel tube','club '+_k,bh_arm,['#ffffff','#ffb0a0','#b8b8b8','#ffe08a']),('bh_sof','Sofa on a steel tube frame','three seat couch '+_k,bh_sof)])
add12(_s,'Tables',[('bh_tab','Low round table on colored boards','coffee primary colors '+_k,bh_tab),('bh_dsk','Studio desk with three colored drawers','writing drawing '+_k,bh_dsk)])
add12(_s,'Storage',[('bh_shl','White grid shelves with color panels','bookcase room divider '+_k,bh_shl)])
add12(_s,'Kitchen',[('bh_ktc','Kitchen wall unit with tin scoop drawers','cabinet fitted kitchen flour sugar '+_k,bh_ktc)],'w')
add12(_s,'Beds',[('bh_bed','Steel tube bed with a striped blanket','double '+_k,bh_bed)])
add12(_s,'Lamps',[('bh_flr','Floor lamp with an opal ball','standing globe '+_k,bh_flr)])
add12(_s,'Lamps',[('bh_cei','Opal ball lamp with two rings','ceiling pendant globe '+_k,bh_cei)],'c')
add12(_s,'Kids',[('bh_blk','Colored building blocks','toy wooden play '+_k,bh_blk)])
add12(_s,'Rugs',[('bh_rug','Rug of colored squares','geometric wool abstract '+_k,bh_rug),('bh_rg2','Rug of warm squares','geometric wool abstract '+_k,bh_rg2)])
add12(_s,'Wall art',[('bh_hng','Woven wall hanging in bright squares','tapestry textile '+_k,bh_hng),('bh_hn2','Woven wall hanging in earth colors','tapestry textile '+_k,bh_hn2)],'w')
LAMP.update(bh_flr=(1.50,1.0),bh_cei=(-.50,1.1));KM60={};KIT2+=KIT12[K60:]
