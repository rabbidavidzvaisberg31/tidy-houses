"""For the house of 1986: brass and glass, mauve and teal, neon, tape and tubes. Our own designs in the spirit of the time, no make copied and nothing written on them (kit2's namespace, after kit60)."""
K61=len(KIT12);EMA,ETE,EPK,ECR,EBK,EBR,EGR=(.50,.29,.33),(.045,.27,.28),(.80,.30,.42),(.80,.74,.66),(.030,.030,.034),(.95,.72,.34),(.40,.41,.43)
br61=lambda m,P,r=.012,k=1:T(m,'brass',P,r,10,(1,1,1),k=k)
def ei_sec():   # corner sofa in fat channels
    m=M();D=.98
    for x,z,w,d in((-.52,-.0,1.96,D),(1.0,.52,D+.10,2.02)):b0(m,'wool',w,.24,d,x,.15,z,EMA,r=.05)
    for i in range(3):BW(m,'wool',.66,.20,.78,(-1.18+.665*i,.36,.12),EMA,r=.07,puff=.035,seg=.17)
    for j in range(2):BW(m,'wool',.82,.20,.74,(.93,.36,.40+.75*j-.06+.12),EMA,r=.07,puff=.035,seg=.17)
    BW(m,'wool',.86,.20,.50,(.92,.36,-.20),EMA,r=.07,puff=.03,seg=.17)
    for i in range(10):BW(m,'wool',.202,.62,.24,(-1.40+.198*i,.54,-.38),EMA,r=.09,puff=.02,seg=.32)
    for j in range(9):BW(m,'wool',.24,.62,.202,(1.43,.54,-.24+.20*j+.0),EMA,r=.09,puff=.02,seg=.32)
    BW(m,'wool',.30,.62,.26,(1.38,.54,-.38),EMA,r=.09,puff=.02,seg=.32);BW(m,'wool',.24,.52,D,(-1.60,.32,.0),EMA,r=.10,puff=.02,seg=.17);BW(m,'wool',D,.52,.22,(1.05,.32,1.52),EMA,r=.10,puff=.02,seg=.17)
    for x,z,c,a in((-1.26,-.10,ETE,.2),(-.96,-.06,EPK,-.25),(1.18,1.18,ETE,-1.3)):o=M();BW(o,'linen',.42,.42,.14,(0,0,0),c,r=.05,puff=.05,seg=.10);m.merge(o,(x,.64,z),rx=-.32,ry=a)
    return m
def ei_eta():   # tall shelves of brass tube and smoked glass
    m=M();W,D,H_=.96,.36,1.98
    for s in(-1,1):
        for z in(-D/2,D/2):br61(m,[(s*W/2,0,z),(s*W/2,H_,z)],.012,0);S(m,'brass',.020,(s*W/2,H_+.012,z),n=12)
        for y in(.08,H_-.02):br61(m,[(s*W/2,y,-D/2),(s*W/2,y,D/2)],.009,0)
    for y in(.12,.56,1.0,1.44,1.88):
        b0(m,'clear',W-.01,.012,D-.01,0,y,0,(.55,.50,.46),r=.002);[br61(m,[(-W/2,y-.012,z),(W/2,y-.012,z)],.007,0) for z in(-D/2,D/2)]
    return m
def ei_cof():   # coffee table: thick glass over two brass half circles
    m=M();b0(m,'clear',1.22,.019,.72,0,.415,0,(.80,.90,.88),r=.006)
    for z in(-.20,.20):T(m,'brass',[(-.44*np.cos(t),.395-.375*np.sin(t),z) for t in np.linspace(0,pi,17)],.018,12)
    [br61(m,[(x,.395,-.20),(x,.395,.20)],.014,0) for x in(-.44,.44)];br61(m,[(0,.022,-.20),(0,.022,.20)],.016,0);return m
def ei_tv():   # big tube television on a stand with a swivel
    m=M();W,H_=.74,.60;b0(m,'matte',.62,.05,.42,0,.025,0,EBK,r=.012);cY(m,'matte',.17,.03,0,.045,0,EBK,n=30);b0(m,'gloss',W,H_,.34,0,.075+H_/2,.07,EBK,r=.022);b0(m,'matte',W-.14,H_-.14,.22,0,.085+H_/2,-.19,EBK,r=.05)
    b0(m,'matte',W-.10,H_-.17,.012,0,.075+H_/2+.045,.242,(.09,.09,.10),r=.004);o=M();S(o,'scrn' if 'scrn' in globals() else 'gloss',.5,(0,0,0),(.055,.065,.062),n=36,sy=.71);
    # a tube bulges a little: a shallow pillow
    BW(m,'gloss',W-.15,H_-.215,.05,(0,.075+H_/2+.045,.236),(.05,.062,.058),r=.022,puff=.012,seg=.05)
    b0(m,'gloss',W-.10,.055,.010,0,.125,.243,(.10,.10,.11),r=.003);[cZ(m,'steel',.010,.010,-.10+.045*i,.125,.246,(.8,.8,.82),n=14) for i in range(5)];b0(m,'gloss',.012,.012,.006,.27,.125,.249,(.8,.03,.02),r=.002)
    [b0(m,'matte',.14,.004,.006,-.24,.112+.009*i,.248,(.02,.02,.02),r=0) for i in range(4)];return m
def ei_vcr():   # tape machine with green digits all at twelve
    m=M();b0(m,'gloss',.43,.10,.34,0,.060,0,EBK,r=.006);b0(m,'alu',.425,.030,.006,0,.026,.171,(.55,.55,.57),r=.002);b0(m,'matte',.20,.034,.004,-.09,.078,.1715,(.012,.012,.014),r=.002);b0(m,'gloss',.13,.034,.004,.12,.078,.1715,(.02,.03,.03),r=.002)
    seg=lambda x,q:[b0(m,'gloss',*(( .0085,.0018,.0012) if h else(.0018,.0085,.0012)),x+dx,.078+dy,.1742,(.10,.95,.62),r=0) for k,(dx,dy,h) in enumerate(((0,.0095,1),(.0050,.0048,0),(.0050,-.0048,0),(0,-.0095,1),(-.0050,-.0048,0),(-.0050,.0048,0),(0,0,1))) if k in q]
    seg(.092,(1,2));seg(.108,(0,1,6,4,3));seg(.130,(0,1,2,3,4,5));seg(.146,(0,1,2,3,4,5));[b0(m,'gloss',.002,.002,.0012,.119,.078+e*.004,.1742,(.10,.95,.62),r=0) for e in(-1,1)]
    [b0(m,'gloss',.030,.012,.006,-.18+.038*i,.026,.175,(.16,.16,.17),r=.002) for i in range(7)];[cY(m,'black',.014,.012,x,0,z,n=12) for x in(-.17,.17) for z in(-.12,.12)];return m
def ei_tap():   # video tapes in card sleeves
    m=M();R=np.random.default_rng(6);x=-.155;CS=(EPK,ETE,(.85,.62,.10),(.10,.12,.35),ECR,(.35,.10,.40),(.75,.12,.08),EBK)
    for i in range(10):
        c=CS[(i*3)%8];h=.19;b0(m,'gloss',.0265,h,.105,x,h/2,0,c,r=.002);b0(m,'gloss',.022,.035,.001,x,.14,.053,CS[(i*3+2)%8],r=0);b0(m,'gloss',.022,.012,.001,x,.05,.053,ECR,r=0);x+=.0285
    o=M();b0(o,'gloss',.0265,.19,.105,0,.095,0,CS[5],r=.002);m.merge(o,(x+.018,.003,0),rz=.16);b0(m,'matte',.187,.025,.103,.27,.0125,.04,EBK,r=.002);b0(m,'clear',.06,.002,.03,.27,.0255,.04,(.6,.6,.6),r=0);[cY(m,'gloss',.012,.0015,.27+e*.045,.0250,.04,ECR,n=16) for e in(-1,1)];return m
def ei_box():   # big portable tape player
    m=M();W=.62;b0(m,'alu',W,.27,.13,0,.145,0,(.62,.63,.66),r=.014);b0(m,'gloss',W-.02,.060,.012,0,.245,.060,EBK,r=.004)
    for s in(-1,1):
        x=s*.205;cZ(m,'gloss',.098,.012,x,.118,.062,EBK,n=36);cZ(m,'steel',.100,.004,x,.118,.062,(.85,.85,.87),r2=.096,n=40);L(m,'matte',[(0,.004),(.022,.012),(.034,.004),(.080,.014),(.090,.012)],(0,0,0),(.05,.05,.055),n=36) if 0 else None
        S(m,'gloss',.030,(x,.118,.072),(.10,.10,.11),n=20);[ring(m,'black',r,.0022,(x,.118,.0755),EGR,n=36,q=5,rx=pi/2) for r in(.045,.060,.075,.088)];cZ(m,'gloss',.026,.012,s*.080,.195,.062,EBK,n=20)
    b0(m,'gloss',.155,.105,.012,0,.105,.066,(.05,.05,.055),r=.005);b0(m,'clear',.12,.050,.004,0,.115,.073,(.6,.6,.62),r=.001);[cZ(m,'gloss',.013,.003,e*.030,.115,.0725,ECR,n=14) for e in(-1,1)];[b0(m,'steel',.020,.014,.014,-.0625+.025*i,.040,.066,(.8,.8,.82) if i else (.8,.05,.03),r=.003) for i in range(6)]
    b0(m,'gloss',.34,.018,.003,-.08,.255,.067,(.85,.84,.78),r=.001);[b0(m,'black',.002,.010,.001,-.235+.0155*i,.255,.0687,EBK,r=0) for i in range(20)];b0(m,'gloss',.003,.020,.002,-.12,.255,.0690,(.9,.05,.03),r=0);cZ(m,'steel',.018,.014,.18,.250,.064,(.85,.85,.87),n=24);cZ(m,'steel',.018,.014,.24,.250,.064,(.85,.85,.87),n=24)
    T(m,'steel',rnd0([(-W/2+.02,.24,-.01),(-W/2+.02,.345,-.01),(W/2-.02,.345,-.01),(W/2-.02,.24,-.01)],.03),.008,10,(.85,.85,.87),k=1);cX(m,'black',.012,.24,0,.345,-.01,n=14);T(m,'steel',[(W/2-.06,.275,-.05),(W/2+.10,.62,-.07)],.0025,7,(.9,.9,.9));return m
def ei_com():   # home computer of beige plastic: box, two disk slots, green letters without words
    m=M();CB=(.66,.61,.50);b0(m,'matte',.44,.13,.38,0,.070,-.06,CB,r=.010)
    for e in(0,1):b0(m,'matte',.155,.044,.006,.115,.045+.054*e,.131,(.09,.09,.09),r=.003);b0(m,'matte',.13,.004,.004,.115,.048+.054*e,.135,(.01,.01,.01),r=0);b0(m,'matte',.020,.024,.012,.115,.045+.054*e,.137,(.15,.15,.15),r=.003)
    b0(m,'gloss',.010,.006,.004,-.18,.030,.132,(.05,.9,.25),r=.001);[b0(m,'matte',.10,.003,.004,-.12,.050+.012*i,.131,(.35,.32,.26),r=0) for i in range(5)]
    b0(m,'matte',.22,.025,.20,0,.148,-.07,CB,r=.008);b0(m,'matte',.35,.29,.16,0,.305,.02,CB,r=.018);b0(m,'matte',.27,.22,.18,0,.305,-.13,CB,r=.04);BW(m,'gloss',.262,.200,.03,(0,.318,.093),(.012,.030,.020),r=.018,puff=.008,seg=.04)
    R=np.random.default_rng(3)
    for r_ in range(8):
        x=-.110+(.018 if r_%3 else 0)
        while x<.07-.012*(r_%4):w=R.uniform(.008,.028);b0(m,'gloss',w,.0055,.0008,x+w/2,.395-.021*r_,.1175,(.10,.95,.35),r=0);x+=w+.007
    b0(m,'gloss',.007,.010,.0008,-.106,.395-.021*8,.1175,(.10,.95,.35),r=0);[cZ(m,'matte',.009,.010,.10+.03*i,.182,.098,(.30,.28,.22),n=14) for i in range(2)]
    o=M();b0(o,'matte',.46,.030,.17,0,.015,0,CB,r=.008)
    for r_ in range(5):
        for i in range(14):b0(o,'matte',.0235,.014,.0225,-.200+.0275*i+(.006*(r_%2)),.036,-.055+.0275*r_,(.30,.27,.21) if i in(0,13) or r_==0 else (.74,.70,.60),r=.004)
    m.merge(o,(0,0,.27),rx=.06);return m
def ei_crd():   # cordless telephone with a long aerial, on its base
    m=M();CB=(.74,.71,.64);b0(m,'gloss',.15,.045,.21,0,.0225,0,CB,r=.012);o=M();b0(o,'gloss',.058,.045,.21,0,0,0,CB,r=.014);[b0(o,'gloss',.012,.006,.010,-.016+.016*i,.024,-.035+.016*j,(.14,.14,.15),r=.003) for i in range(3) for j in range(4)];[b0(o,'matte',.026,.002,.003,0,.0232,z,(.1,.1,.1),r=0) for z in(-.085,-.079,-.073,.080,.086)];T(o,'steel',[(.020,.0,-.10),(.020,.0,-.34)],.0025,7,(.9,.9,.9));S(o,'black',.005,(.020,0,-.34),n=8);m.merge(o,(-.030,.062,.0),rx=.10);[b0(m,'gloss',.018,.008,.014,.045,.047,-.05+.03*i,(.14,.14,.15),r=.002) for i in range(3)];return m
def ei_bld():   # upright blinds for a wide glass door, drawn half aside
    m=M();W,H_=2.10,2.12;b0(m,'alu',W,.045,.05,0,H_/2-.022,.035,ECR,r=.006);n=21
    for i in range(n):
        o=M();b0(o,'linen',.089,H_-.09,.0022,0,0,0,(.74,.62,.60),r=0);b0(o,'alu',.080,.012,.006,0,-H_/2+.052,0,ECR,r=.001);x=-W/2+.05+(i*.036 if i<9 else .36+(i-9)*.142);m.merge(o,(x,-.022,.052),ry=1.25 if i<9 else .62)
    [T(m,'steel',[(W/2-.03,H_/2-.05,.05+.012*k),(W/2-.03,-.40,.05+.012*k)],.002,6,(.9,.9,.88)) for k in(0,1)];return m
def ei_trk():   # track lights: four cans on a rail
    m=M();b0(m,'matte',1.30,.022,.036,0,-.011,0,(.84,.83,.80),r=.004)
    for i,(a,b) in enumerate(((.5,.55),(-.7,.65),(.2,.7),(-.35,.5))):
        x=-.51+.34*i;cY(m,'matte',.009,.07,x,-.090,0,(.84,.83,.80),n=10);o=M();cZ(o,'matte',.046,.145,0,0,-.070,(.84,.83,.80),n=24);cZ(o,'shade',.038,.003,0,0,.074,(1.,.94,.82),n=24);m.merge(o,(x,-.115,0),rx=b,ry=a)
    return m
def ei_tor():   # standing lamp that lights the ceiling: black stem, shallow bowl
    m=M();cY(m,'gloss',.145,.030,0,0,0,EBK,n=36);cY(m,'gloss',.013,1.70,0,.02,0,EBK,n=12);cY(m,'brass',.020,.05,0,1.0,0,n=16);L(m,'gloss',[(.0,1.70),(.05,1.705),(.13,1.75),(.175,1.81),(.168,1.812),(.12,1.765),(.04,1.725),(0,1.722)],(0,0,0),EBK,n=40);cY(m,'shade',.085,.004,0,1.752,0,(1.,.95,.84),n=28);return m
def ei_neo():   # neon palm and sun on a black base
    m=M();b0(m,'gloss',.36,.045,.12,0,.0225,0,EBK,r=.008);G=lambda P,c,r=.0065,k=4:T(m,'neon',P,r,9,c,k=k)
    G([(-.03,.045,0),(-.045,.18,0),(-.02,.30,0),(.02,.40,0)],(1.,.45,.12))
    for dx,dy,h in((-.15,-.03,.05),(-.12,.05,.05),(-.03,.10,.0),(.07,.09,.02),(.14,.02,.05),(.13,-.06,.05)):G([(.02,.40,0),(.02+dx*.5,.40+dy*.5+h,0),(.02+dx,.40+dy,0)],(.12,1.,.55))
    G([(-.13+.10*np.cos(t),.15+.10*np.sin(t),-.02) for t in np.linspace(0,2*pi,22)],(1.,.16,.48),.0065,0);[G([(-.21+.02*j,.10-.02*j+.0,-.02),(-.05-.02*j,.10-.02*j,-.02)],(1.,.16,.48),.0045,0) for j in(0,1)];return m
def ei_bed():   # brass bed under a comforter of zigzags and dots
    m=M();W,Lh=1.56,2.06
    for z,h in((-Lh/2,1.12),(Lh/2,.72)):
        for s in(-1,1):br61(m,[(s*W/2,0,z),(s*W/2,h-.10,z)],.022,0);S(m,'brass',.034,(s*W/2,h-.08,z),n=18)
        T(m,'brass',[(W/2*np.sin(t),h-.16+.16*np.cos(t),z) for t in np.linspace(-pi/2,pi/2,15)],.016,12);br61(m,[(-W/2,.34,z),(W/2,.34,z)],.014,0);n=9
        for i in range(1,n):x=-W/2+W*i/n;t=np.arcsin(2*x/W);y=h-.16+.16*np.cos(t);br61(m,[(x,.34,z),(x,y,z)],.008,0)
    BW(m,'linen',W-.06,.24,Lh-.06,(0,.44,0),(.85,.82,.78),r=.05,puff=.015,seg=.14);BW(m,'linen',W+.05,.30,1.52,(0,.455,.27),(.72,.62,.63),r=.055,puff=.012,seg=.12);y=.6165
    for r_,c in enumerate((ETE,EPK,EMA)):
        z=-.28+.50*r_;P=[(-W/2+.10+.17*i,z+(.075 if i%2 else -.075)) for i in range(9)]
        for a,b in zip(P[:-1],P[1:]):l=np.hypot(b[0]-a[0],b[1]-a[1]);o=M();pb9(o,'linen',l+.02,.004,.045,0,0,0,c);m.merge(o,((a[0]+b[0])/2,y,(a[1]+b[1])/2),ry=-np.arctan2(b[1]-a[1],b[0]-a[0]))
        [cY(m,'linen',.032,.004,-W/2+.18+.34*i,y-.002,z+.20,(ETE,EPK,(.85,.62,.15))[(i+r_)%3],n=16) for i in range(5)]
    [BW(m,'linen',.66,.15,.42,(s*.36,.62,-.74),(.72,.62,.63),r=.06,puff=.045,seg=.07) for s in(-1,1)];o=M();BW(o,'linen',.36,.36,.12,(0,0,0),ETE,r=.05,puff=.04,seg=.05);m.merge(o,(0,.75,-.52),rx=-.7);return m
def ei_stp():   # exercise corner: a mat, a step, hand weights, leg warmers
    m=M();b0(m,'gloss',.60,.014,1.60,-.42,.007,0,EPK,r=.005);b0(m,'matte',.90,.10,.36,.52,.10,-.30,ETE,r=.03);b0(m,'matte',.80,.006,.28,.52,.152,-.30,(.08,.08,.09),r=.002);[b0(m,'matte',.12,.05,.38,.52+s*.33,.026,-.30,(.45,.22,.46),r=.012) for s in(-1,1)]
    for x,z,c in((.30,.22,EPK),(.30,.36,EPK)):cX(m,'gloss',.014,.12,x,.034,z,c,n=12);[S(m,'gloss',.034,(x+s*.065,.034,z),c,n=16) for s in(-1,1)]
    for k,a in((0,.3),(1,1.0)):
        o=M();[L(o,'wool',[(.045,.030*i),(.060,.030*i+.010),(.060,.030*i+.022),(.045,.030*i+.032)],(0,0,0),((.95,.62,.10),(.45,.22,.46))[i%2],n=20) for i in range(9)];m.merge(o,(.62+.16*k,.060,.36),rz=pi/2,ry=a)
    return m
def ei_rug():   # wall of confetti laid on the floor
    m=M();W,D=2.6,1.8;pb9(m,'wool',W,.012,D,0,.006,0,(.66,.62,.58));R=np.random.default_rng(8);CS=(EMA,ETE,EPK,(.80,.58,.16),(.12,.13,.20));Q=[]
    for i in range(46):
        for _ in range(40):
            x,z=R.uniform(-W/2+.14,W/2-.14),R.uniform(-D/2+.14,D/2-.14)
            if all((x-a)**2+(z-b)**2>.21**2 for a,b in Q):break
        else:continue
        Q.append((x,z));c=CS[i%5];a=R.uniform(0,pi);o=M();k=i%4
        if k==0:
            P=[(-.10+.05*j,(.03 if j%2 else -.03)) for j in range(5)]
            for p,q in zip(P[:-1],P[1:]):t=M();pb9(t,'wool',np.hypot(q[0]-p[0],q[1]-p[1])+.012,.003,.022,0,0,0,c);o.merge(t,((p[0]+q[0])/2,0,(p[1]+q[1])/2),ry=-np.arctan2(q[1]-p[1],q[0]-p[0]))
        elif k==1:cY(o,'wool',.055,.003,0,-.0015,0,c,n=20)
        elif k==2:pb9(o,'wool',.17,.003,.030,0,0,0,c)
        else:cY(o,'wool',.075,.003,0,-.0015,0,c,n=3)
        m.merge(o,(x,.0128+.0001*(i%5),z),ry=a)
    return m
def ei_pst():   # framed print: a sun in stripes over a grid that runs to the horizon
    m=M();W,H_=.86,.62;b0(m,'gloss',W,H_,.022,0,0,.011,EBK,r=.004);w,h=W-.05,H_-.05
    for i in range(10):t=i/9;pb9(m,'gloss',w,h*.6/10+.001,.001,0,-h/2+h*.4+h*.6*(i+.5)/10,.0225,tuple(np.array((.62,.12,.30))*(1-t)+np.array((.05,.03,.16))*t))
    pb9(m,'gloss',w,h*.4,.001,0,-h/2+h*.2,.0225,(.03,.02,.09));y0=-h/2+h*.4;r=.155
    for i in range(16):
        a,b=i*r*1.0/16*1.0,(i+1)*r/16
        if i<8 and i%2==0 and i>0:continue
        x=np.sqrt(max(r*r-((a+b)/2)**2,0));t=i/15;pb9(m,'gloss',2*x,b-a-(.003 if i<8 else -.0004),.001,.10,y0+(a+b)/2,.0235,tuple(np.array((.95,.12,.32))*(1-t)+np.array((1.,.62,.10))*t))
    for k in range(1,8):y=y0-h*.4*(1-1/(1+k*.28))*1.45;(pb9(m,'gloss',w,.0022,.0008,0,y,.0236,(.05,.75,.80)) if y>-h/2 else None)
    pb9(m,'gloss',w,.003,.0008,0,y0,.0238,(.95,.30,.60))
    for i in range(-9,10):
        x0=i*.028;x1=i*.115;ye=-h/2
        if abs(x1)>w/2:f=(w/2-abs(x0))/(abs(x1)-abs(x0));ye=y0+(ye-y0)*f;x1=np.sign(x1)*w/2
        l=np.hypot(x1-x0,ye-y0);o=M();pb9(o,'gloss',.0020,l,.0008,0,0,0,(.05,.75,.80));m.merge(o,((x0+x1)/2,(y0+ye)/2,.0236),rz=np.arctan2(x1-x0,y0-ye))
    return m
def ei_dsk():   # computer desk: a shelf above, a tray that slides out, on casters
    m=M();W,D=1.10,.60;CW=(.62,.46,.30)
    for s in(-1,1):b0(m,'oak',.022,1.20,D-.10,s*(W/2-.011),.64,-.05,CW,r=.002);[cY(m,'black',.022,.040,s*(W/2-.03),0,z,n=14) for z in(-.27,.16)];b0(m,'black',.03,.012,D-.10,s*(W/2-.015),.042,-.05,r=.002)
    b0(m,'oak',W,.024,D,0,.735,0,CW,r=.003);b0(m,'oak',W-.044,.020,.26,0,1.235,-.17,CW,r=.003);b0(m,'oak',W-.10,.018,.32,0,.635,.12,CW,r=.003);b0(m,'oak',W-.044,.30,.016,0,.42,-.28,CW,r=.002);b0(m,'oak',W-.044,.020,.34,0,.12,-.10,CW,r=.003);[b0(m,'steel',.012,.030,.34,s*(W/2-.03),.650,.08,(.7,.7,.7),r=.001) for s in(-1,1)];return m
_k='1980s eighties retro';_s='Eighties'
add12(_s,'Seating',[('ei_sec','Mauve corner sofa in fat channels','sectional couch living '+_k,ei_sec,['#ffffff','#9fd0cf','#d8d2c8','#b8c4e0'])])
add12(_s,'Tables',[('ei_cof','Glass coffee table on brass arcs','low living '+_k,ei_cof),('ei_dsk','Computer desk with a sliding tray','office shelf casters '+_k,ei_dsk)])
add12(_s,'Storage',[('ei_eta','Tall shelves of brass and smoked glass','etagere display unit '+_k,ei_eta)])
add12(_s,'Electronics',[('ei_tv','Big tube television','screen set picture '+_k,ei_tv),('ei_vcr','Video tape machine blinking twelve','recorder player movie '+_k,ei_vcr),('ei_tap','Row of video tapes','movies cassettes '+_k,ei_tap),('ei_box','Portable stereo with two speakers','radio tape player music '+_k,ei_box),('ei_com','Beige home computer with green letters','monitor keyboard disk '+_k,ei_com),('ei_crd','Cordless telephone with an aerial','phone handset '+_k,ei_crd)])
add12(_s,'Beds',[('ei_bed','Brass bed with a zigzag comforter','queen double '+_k,ei_bed)])
add12(_s,'Lamps',[('ei_tor','Black standing lamp that lights the ceiling','floor torchiere uplight '+_k,ei_tor),('ei_neo','Neon palm tree lamp','sign glow tropical '+_k,ei_neo)])
add12(_s,'Lamps',[('ei_trk','Track with four spotlights','ceiling spots rail '+_k,ei_trk)],'c')
add12(_s,'Gym',[('ei_stp','Exercise step, mat and leg warmers','aerobics workout weights dance '+_k,ei_stp)])
add12(_s,'Rugs',[('ei_rug','Confetti rug of zigzags and dots','colorful shapes '+_k,ei_rug)])
add12(_s,'Soft things',[('ei_bld','Upright blinds for a glass door','vertical curtain window slats '+_k,ei_bld)],'w')
add12(_s,'Wall art',[('ei_pst','Print of a striped sun over a grid','poster sunset neon '+_k,ei_pst)],'w')
LAMP.update(ei_tor=(1.80,1.0),ei_neo=(.30,.5),ei_trk=(-.16,1.1));KM61={};KIT2+=KIT12[K61:]
