"""For homes that float and homes that roll: boat engines and helms, saloon sofas, sun pads; camper booths, tiny kitchens, cots, awnings, camp stoves (kit2's namespace, after kit65). Our own designs, no makes."""
K66=len(KIT12);ST6,DK6,WH6=(.72,.73,.75),(.055,.058,.062),(.88,.88,.86);IV6,NV6,TN6=(.84,.80,.70),(.045,.085,.17),(.52,.36,.20);BS6=(.85,.70,.38)
def _cush(m,x,y,z,w,h,d,C,mat='leather',**k):BW(m,mat,w,h,d,(x,y,z),C,r=k.pop('r',.05),puff=k.pop('puff',.018),seg=.12,**k)
def bo_eng():   # a marine diesel on its bed: block, valve covers, belt, pipes, a big round filter
    m=M();G=(.12,.30,.24);[b0(m,'oak',.10,.16,1.45,s*.34,.08,0,(.5,.36,.24),r=.006) for s in(-1,1)];b0(m,'gloss',.52,.50,1.02,0,.46,.02,G,r=.03);b0(m,'gloss',.40,.12,.90,0,.26,.02,DK6,r=.03)
    for i in range(3):b0(m,'gloss',.30,.13,.29,-.04,.775,-.30+.32*i,G,r=.03);cY(m,'steel',.022,.05,-.04,.83,-.30+.32*i,ST6,n=12);T(m,'steel',[(.13,.82,-.30+.32*i),(.24,.84,-.30+.32*i),(.29,.66,-.30+.32*i)],.011,7,ST6,k=3)
    cX(m,'gloss',.075,.10,-.31,.70,0,DK6,n=16);T(m,'gloss',[(-.30,.70,-.42),(-.31,.70,.40),(-.31,.60,.56),(-.31,.30,.66),(-.31,.0,.70)],.055,12,(.55,.30,.16),k=4)
    cZ(m,'steel',.17,.05,0,.44,.55,ST6,n=28);cZ(m,'black',.10,.03,0,.44,.60,DK6,n=22);cZ(m,'steel',.08,.05,.20,.72,.55,ST6,n=20)
    T(m,'black',[(-.17,.44,.575),(.12,.74,.575),(.25,.77,.575),(.285,.70,.575),(.16,.40,.575),(0,.27,.575),(-.13,.32,.575),(-.17,.44,.575)],.012,6,DK6,k=4);cZ(m,'steel',.15,.34,0,.42,-.86,ST6,n=24);cZ(m,'steel',.045,.24,0,.40,-1.08,ST6,n=16)
    cY(m,'gloss',.055,.20,.33,.36,.20,(.86,.86,.84),n=18);cY(m,'gloss',.055,.20,.33,.36,.00,(.86,.86,.84),n=18);b0(m,'gloss',.12,.20,.26,.34,.60,-.34,DK6,r=.01);T(m,'brass',[(.30,.46,.20),(.30,.52,.10),(.30,.46,0)],.009,7,BS6,k=3);return m
def _wheel(m,x,y,z,R,C=TN6,mat='oak',n=6,tilt=0.,kn=True):
    o=M();ring(o,mat,R,.018,(0,0,0),C,n=36,q=8);cY(o,'brass',.045,.05,0,-.025,0,BS6,n=20)
    for i in range(n):
        a=2*pi*i/n;P=[(np.cos(a)*r,0,np.sin(a)*r) for r in(.04,R*(1.32 if kn else 1.))];T(o,mat,P,.012,7,C)
    m.merge(o,(x,y,z),rx=pi/2-tilt)
def bo_hel():   # the helm: a console with a wheel, a compass under glass, two throttles, dark screens with a chart
    m=M();W=1.25;Q=[(-.30,0),(.22,0),(.22,.78),(.06,1.06),(-.30,1.06)];o=M();upr(o,'gloss',Q,-W/2,W,WH6);m.merge(o,(0,0,0),ry=pi/2 if 0 else -pi/2) if 0 else None
    b0(m,'gloss',W,.82,.50,0,.41,-.04,WH6,r=.04);o=M();b0(o,'cherry',W,.045,.50,0,0,0,(.8,.8,.8),r=.012)
    for i,x in enumerate((-.38,.38)):b0(o,'black',.40,.012,.27,x,.026,-.05,DK6,r=.004);b0(o,'neon',.36,.004,.23,x,.032,-.05,(.05,.20,.34),r=.001);[T(o,'neon',[(x-.15+.03*j,.0355,-.05+.09*np.sin(j*.9+k+i*2)*(.6+.2*k)) for j in range(11)],.0022,4,((.30,.75,.55),(.75,.65,.30))[k],k=3) for k in range(2)]
    m.merge(o,(0,.93,.0),rx=.50);b0(m,'gloss',W,.20,.08,0,.93,-.22,WH6,r=.03)
    S(m,'black',.085,(0,1.08,-.16),DK6,sy=.6,n=20);S(m,'clear',.082,(0,1.115,-.16),(.9,.97,1.),sy=.75,n=20);cY(m,'steel',.095,.018,0,1.07,-.16,ST6,n=26)
    _wheel(m,0,.80,.30,.235,tilt=.45);cX(m,'steel',.03,.03,0,.80,.2,ST6);T(m,'steel',[(0,.80,.20),(0,.80,.30)],.022,10,ST6)
    b0(m,'gloss',.17,.06,.16,.46,.86,.19,DK6,r=.02)
    for s in(-1,1):T(m,'steel',[(.46+s*.035,.88,.19),(.46+s*.035,1.0,.23+.03*s)],.009,8,ST6);cX(m,'gloss',.018,.05,.46+s*.045,1.0,.23+.03*s,((.6,.06,.05),DK6)[s>0],n=12)
    for i in range(6):cZ(m,'steel',.009,.03,-.55+.05*i,.72,.20,ST6,n=8)
    b0(m,'gloss',.50,.44,.012,-.02,.34,.214,(.80,.80,.78),r=.01);return m
def bo_chr():   # captain's chair on a post
    m=M();C=WH6;cY(m,'steel',.22,.03,0,0,0,ST6,n=28);cY(m,'steel',.045,.56,0,.02,0,ST6,n=18);b0(m,'steel',.40,.03,.36,0,.585,0,ST6,r=.01);_cush(m,0,.665,.02,.54,.13,.52,C);o=M();_cush(o,0,.36,0,.52,.70,.12,C);_cush(o,0,.63,.045,.36,.17,.07,NV6);m.merge(o,(0,.70,-.23),rx=-.13)
    for s in(-1,1):T(m,'steel',[(s*.28,.62,-.18),(s*.30,.88,-.18),(s*.30,.90,.18)],.014,8,ST6,k=3);_cush(m,s*.30,.915,.02,.075,.05,.36,NV6,r=.02)
    T(m,'steel',[(-.17,.02,.10),(-.17,.24,.24),(.17,.24,.24),(.17,.02,.10)],.013,8,ST6,k=4);return m
def bo_sof():   # a U-shaped saloon sofa round a varnished table
    m=M();C=(.86,.83,.76);W,D_=2.9,1.7
    b0(m,'cherry',W,.10,.70,0,.05,-D_/2+.35,(.8,.8,.8),r=.01);[b0(m,'cherry',.70,.10,D_-.70,s*(W/2-.35),.05,.35,(.8,.8,.8),r=.01) for s in(-1,1)]
    for i in(-1,0,1):_cush(m,i*.96,.25,-D_/2+.40,.95,.32,.62,C);_cush(m,i*.96,.58,-D_/2+.12,.95,.42,.20,C)
    for s in(-1,1):_cush(m,s*(W/2-.31),.25,.35+.0,.62,.32,D_-.72,C);_cush(m,s*(W/2-.10),.58,.18,.20,.42,D_-.40,C);_cush(m,s*(W/2-.52),.55,-D_/2+.30,.40,.36,.13,NV6,'linen',r=.06)
    cY(m,'steel',.17,.025,0,0,.26,ST6,n=26);cY(m,'steel',.045,.66,0,.02,.26,ST6,n=18);o=[(-.55,-.33),(.55,-.33),(.62,-.26),(.62,.26),(.55,.33),(-.55,.33),(-.62,.26),(-.62,-.26)];q=M();upr(q,'cherry',o,-.018,.036,(.95,.95,.95),r=.008);m.merge(q,(0,.70,.26),rx=pi/2);return m
def bo_sun():   # a wide sun pad with a raised end and two rolled towels
    m=M();W,D_=1.75,2.05;b0(m,'gloss',W,.22,D_,0,.11,0,WH6,r=.05);[_cush(m,s*W/4,.29,.24,W/2-.03,.14,D_-.55,(.90,.88,.82)) for s in(-1,1)]
    for s in(-1,1):o=M();_cush(o,0,.07,-.24,W/2-.03,.14,.52,(.90,.88,.82));m.merge(o,(s*W/4,.24,-D_/2+.52),rx=.48);cX(m,'towel' if 0 else 'cotton',.062,.40,s*W/4,.42,D_/2-.22,((.05,.30,.36),(.80,.36,.16))[s>0],n=18)
    [T(m,'steel',[(s*(W/2+.01),.12,-.30),(s*(W/2+.05),.12,-.28),(s*(W/2+.05),.12,.28),(s*(W/2+.01),.12,.30)],.012,8,ST6,k=2) for s in(-1,1)];return m
def bo_fnd():   # three fenders hung in a rack, with ropes
    m=M();cX(m,'steel',.014,1.05,0,.72,.0,ST6,n=10);cX(m,'steel',.014,1.05,0,.30,.13,ST6,n=10);[T(m,'steel',[(s*.52,0,0),(s*.52,.72,0)],.016,9,ST6) or T(m,'steel',[(s*.52,.30,0),(s*.52,.30,.13)],.012,8,ST6) or b0(m,'steel',.05,.02,.34,s*.52,.01,.05,ST6) for s in(-1,1)]
    for i,x in enumerate((-.34,0,.34)):L(m,'gloss',[(0,.05),(.05,.06),(.115,.13),(.12,.22),(.12,.50),(.115,.58),(.05,.66),(.03,.72),(0,.72)],(x,0,.12),(NV6,WH6,NV6)[i],n=22);T(m,'jute',[(x,.71,.12),(x+.03,.80,.08),(x,.73,.0),(x-.03,.66,.03)],.008,6,(.9,.88,.8),k=4)
    return m
def bo_tnd():   # an inflatable tender with a small outboard motor
    m=M();C=(.70,.71,.70);P=[(-.62,.30,-1.35),(-.64,.30,-.5),(-.62,.31,.45),(-.42,.38,1.12),(0,.45,1.42),(.42,.38,1.12),(.62,.31,.45),(.64,.30,-.5),(.62,.30,-1.35)];T(m,'canvas',P,.20,16,C,k=5);T(m,'canvas',[(p[0]*1.31,p[1]+.02,p[2]*(1.13 if p[2]>1 else 1.0)) for p in P],.022,7,NV6,k=5)
    [S(m,'canvas',.20,(s*.62,.30,-1.36),C,n=16) for s in(-1,1)];b0(m,'gloss',.98,.03,2.1,0,.20,-.25,(.45,.46,.47),r=.01);b0(m,'oak',.95,.035,.26,0,.40,-.20,(1,1,1),r=.01);b0(m,'gloss',.95,.40,.05,0,.34,-1.18,(.5,.5,.5),r=.01)
    b0(m,'gloss',.24,.26,.34,0,.78,-1.36,DK6,r=.07);b0(m,'gloss',.13,.42,.15,0,.46,-1.36,DK6,r=.03);b0(m,'gloss',.05,.26,.12,0,.18,-1.36,DK6,r=.02);[pb9(m,'steel',.05,.12,.012,.05*np.cos(a),.12+.06*np.sin(a),-1.46,ST6) for a in(.5,2.6,4.7)];T(m,'black',[(0,.74,-1.20),(.03,.78,-.80)],.016,8,DK6)
    for s in(-1,1):T(m,'oak',[(s*.40,.34,-.95),(s*.44,.44,.55)],.018,8,(1,1,1));b0(m,'oak',.13,.02,.36,s*.445,.455,.70,(1,1,1),r=.008)
    return m
def bo_jet():   # a small water scooter on a two-wheeled cart
    m=M();n=15;Z=np.linspace(-1.25,1.35,n);A=[]
    for z in Z:
        u=(z+1.25)/2.6;w=.48*(1-max(0,(u-.55)/.45)**2.2)*(.92+.08*np.sin(u*3));h=.42+.20*np.sin(min(1,u*1.25)*pi)*.9+.10*max(0,u-.7);k=.30+.26*max(0,(u-.6)/.4)**1.5
        A.append([(-w,k+.14,z),(-w*.92,h+.05,z),(-w*.45,h+.22,z),(0,h+.27,z),(w*.45,h+.22,z),(w*.92,h+.05,z),(w,k+.14,z),(w*.75,k,z),(0,k-.12,z),(-w*.75,k,z),(-w,k+.14,z)])
    sheet7(m,'gloss',np.array(A),(.86,.86,.84),.02);[T(m,'black',[(s*a[0][0]*1.0,a[0][1],a[0][2]) for a in A],.030,8,DK6,k=2) for s in(-1,1)]
    BW(m,'leather',.36,.20,1.15,(0,.93,-.55),NV6,r=.07,puff=.02,seg=.12);b0(m,'gloss',.34,.20,.36,0,.95,.32,(.05,.36,.40),r=.08);T(m,'black',[(-.38,1.18,.10),(-.14,1.13,.24),(.14,1.13,.24),(.38,1.18,.10)],.020,9,DK6,k=3);b0(m,'black',.20,.10,.03,0,1.09,.44,DK6,r=.01)
    for s in(-1,1):cX(m,'black',.21,.10,s*.52,.21,-.35,DK6,n=26);cX(m,'steel',.10,.105,s*.52,.21,-.35,ST6,n=20);b0(m,'steel',.05,.05,2.2,s*.26,.27,.05,ST6,r=.006)
    cX(m,'steel',.02,1.0,0,.21,-.35,ST6,n=10);T(m,'steel',[(0,.27,1.1),(0,.27,1.75),(0,.34,1.85)],.022,9,ST6,k=2);b0(m,'steel',.06,.25,.05,0,.125,1.15,ST6);return m
def bo_bed():   # a low yacht bed: rounded base with a glowing foot, a tall padded headboard
    m=M();W=1.9;b0(m,'cherry',W-.16,.12,1.92,0,.06,.02,(.55,.5,.5),r=.05);b0(m,'neon',W-.15,.012,1.93,0,.10,.02,(1.,.78,.48),r=.004);b0(m,'cherry',W,.17,2.08,0,.215,.04,(.95,.95,.95),r=.07);BW(m,'cotton',W-.12,.24,1.98,(0,.42,.03),(.93,.93,.91),r=.07,puff=.015,seg=.2);BW(m,'linen',W-.06,.08,1.30,(0,.545,.40),NV6,r=.035,puff=.012,seg=.16);BW(m,'linen',W-.04,.05,.26,(0,.565,-.20),(.90,.89,.86),r=.022,puff=.008,seg=.14)
    for i in range(5):BW(m,'leather',W/5+.055,.86,.10,((i-2)*(W+.28)/5,.72,-1.03),(.82,.77,.68),r=.045,puff=.018,seg=.12)
    for s in(-1,1):BW(m,'cotton',.72,.17,.44,(s*.43,.64,-.72),(.95,.95,.93),r=.07,puff=.035,seg=.1);BW(m,'linen',.46,.14,.32,(s*.36,.70,-.46),((.62,.52,.36),NV6)[s>0],r=.06,puff=.03,seg=.09)
    return m
def bo_bar():   # a curved bar with a varnished top, a rail for the feet and three stools
    m=M();n=17;R,t0=1.35,.72;f=lambda a,r,y:(np.sin(a)*r,y,np.cos(a)*r-R+.30);a_=np.linspace(-t0,t0,n)
    sheet7(m,'gloss',np.array([[f(a,R,y) for a in a_] for y in(1.02,.10)]),WH6,.03);sheet7(m,'cherry',np.array([[f(a,r,1.055) for a in a_] for r in(R-.42,R+.07)]),(1,1,1),.045);[T(m,'steel',[f(a,R+.075,1.055) for a in a_],.010,7,ST6),T(m,'brass',[f(a,R+.12,.20) for a in a_],.018,9,BS6),T(m,'neon',[f(a,R+.02,.985) for a in a_],.007,5,(1.,.75,.42))]
    [T(m,'cherry',[f(a,R+.012,.12),f(a,R+.012,.98)],.012,6,(.8,.8,.8)) for a in a_[::2]];[T(m,'brass',[f(a,R,.20),f(a,R+.12,.20)],.011,7,BS6) for a in a_[1::5]]
    for a in(-.48,0,.48):x,_,z=f(a,R+.52,0);cY(m,'steel',.20,.022,x,0,z,ST6,n=24);cY(m,'steel',.026,.70,x,.02,z,ST6,n=12);ring(m,'steel',.15,.010,(x,.28,z),ST6,n=22,q=6);L(m,'leather',[(0,.70),(.17,.70),(.195,.73),(.195,.77),(.16,.80),(0,.805)],(x,0,z),NV6,n=24)
    return m
def bo_map():   # chart table: a lift-up top with a sea chart, dividers, parallel rulers, a brass lamp
    m=M();W,D_=1.05,.72;b0(m,'cherry',W,.70,D_,0,.40,0,(.95,.95,.95),r=.012);b0(m,'black',W-.08,.06,D_-.06,0,.03,0,DK6);o=M();b0(o,'cherry',W+.04,.035,D_+.04,0,0,0,(1,1,1),r=.012);b0(o,'paper',.82,.004,.54,-.02,.020,0,(.92,.88,.76),r=.001)
    for k in range(5):T(o,'gloss',[(-.40+.08*i,.0235,-.20+.09*k*.9+.035*np.sin(i*.8+k*1.3)) for i in range(10)],.0016,4,((.10,.28,.42),(.10,.28,.42),(.45,.32,.12),(.10,.28,.42),(.10,.28,.42))[k],k=3)
    ring(o,'gloss',.055,.0016,(.27,.0235,.15),(.5,.08,.06),n=24,q=4);[T(o,'brass',[(-.05,.035,.04),(-.05+s*.045,.025,-.09)],.0035,6,BS6) for s in(-1,1)];S(o,'brass',.008,(-.05,.036,.045),BS6,n=8);[b0(o,'oak',.34,.008,.035,.10,.028,-.13+.045*j,(.9,.7,.5),r=.003) for j in(0,1)];m.merge(o,(0,.785,.0),rx=.10)
    for i in range(3):b0(m,'cherry',W-.06,.15,.014,0,.17+.19*i,D_/2+.004,(.82,.82,.82),r=.006);b0(m,'brass',.09,.012,.02,0,.20+.19*i,D_/2+.018,BS6,r=.004)
    cY(m,'brass',.05,.02,.40,.80,-.29,BS6,n=18);T(m,'brass',[(.40,.81,-.29),(.40,1.10,-.29),(.32,1.20,-.22)],.008,8,BS6,k=4);o=M();L(o,'brass',[(.02,.05),(.05,.03),(.075,-.05),(.070,-.05),(.045,.02),(.0,.04)],(0,0,0),BS6,n=18);S(o,'glow',.026,(0,-.02,0),n=10);m.merge(o,(.31,1.18,-.21),rx=-.3,rz=-.2);return m
def bo_vst():   # four life jackets on a row of pegs
    m=M();b0(m,'oak',1.30,.10,.022,0,.28,.012,(1,1,1),r=.006)
    for i in range(4):
        x=-.48+.32*i;C=(.92,.30,.04) if i%3 else (.80,.62,.05);cZ(m,'oak',.012,.09,x,.28,.02,(1,1,1),n=10)
        for s in(-1,1):BW(m,'canvas',.115,.50,.10,(x+s*.068,-.06,.075),C,r=.04,puff=.015,seg=.09)
        BW(m,'canvas',.25,.10,.09,(x,.205,.06),C,r=.04,puff=.012,seg=.08);[b0(m,'cord' if 0 else 'black',.265,.022,.115,x,y,.075,DK6,r=.004) for y in(-.02,-.17)];[b0(m,'gloss',.03,.03,.012,x,y,.137,DK6,r=.004) for y in(-.02,-.17)]
        [b0(m,'gloss',.09,.025,.004,x+s*.068,.09,.127,(.86,.88,.88),r=.001) for s in(-1,1)]
    return m
# ---- on wheels and in the woods
def cp_din():   # camper booth: two benches and a table that drops down to make a bed
    m=M();C=(.10,.30,.33)
    for s in(-1,1):b0(m,'oak',1.10,.34,.46,0,.17,s*.62,(.95,.88,.8),r=.008);[b0(m,'oak',.50,.22,.012,q*.265,.17,s*(.62-.236) ,(.85,.78,.7),r=.006) for q in(-1,1)];_cush(m,0,.41,s*.61,1.10,.13,.48,C,'linen');_cush(m,0,.70,s*.80,1.10,.50,.12,C,'linen');_cush(m,-.32,.60,s*.70,.36,.30,.11,(.84,.52,.14),'linen',r=.045)
    b0(m,'lamin',.98,.03,.60,-.03,.72,0,(.93,.90,.84),r=.012);b0(m,'alu',.99,.022,.61,-.03,.712,0,ST6,r=.01);cY(m,'steel',.03,.70,.24,0,0,ST6,n=14);cY(m,'steel',.12,.02,.24,0,0,ST6,n=22);return m
def cp_gal():   # a whole kitchen in one meter and a half: two burners under a glass lid, a round sink, a small refrigerator, drawers
    m=M();W,D_=1.55,.54;b0(m,'gloss',W,.80,D_,0,.45,0,(.80,.84,.80),r=.008);b0(m,'black',W-.04,.05,D_-.06,0,.025,-.01,DK6);b0(m,'butcher',W+.02,.035,D_+.02,0,.867,0,(1,1,1),r=.008)
    b0(m,'gloss',.50,.68,.014,-.50,.44,D_/2+.004,DK6,r=.012);b0(m,'steel',.014,.40,.02,-.30,.48,D_/2+.02,ST6,r=.005);[b0(m,'gloss',.46,.17,.014,.03,.21+.20*i,D_/2+.004,(.86,.89,.86),r=.008) or b0(m,'black',.13,.03,.006,.03,.25+.20*i,D_/2+.012,DK6,r=.01) for i in range(3)];b0(m,'gloss',.46,.62,.014,.52,.42,D_/2+.004,(.86,.89,.86),r=.008);b0(m,'black',.03,.13,.006,.36,.60,D_/2+.012,DK6,r=.01)
    b0(m,'steel',.50,.012,.38,-.42,.888,0,ST6,r=.01)
    for s in(-1,1):cY(m,'black',.05,.012,-.42+s*.12,.893,0,DK6,n=18);[T(m,'black',[(-.42+s*.12+np.cos(a)*.085,.917,np.sin(a)*.085),(-.42+s*.12+np.cos(a)*.02,.917,np.sin(a)*.02)],.004,5,DK6) for a in np.arange(0,2*pi,pi/2)];ring(m,'black',.085,.004,(-.42+s*.12,.913,0),DK6,n=20,q=5);cY(m,'gloss',.016,.02,-.42+s*.12,.89,.155,DK6,n=12)
    o=M();b0(o,'clear',.50,.38,.008,0,.19,0,(.75,.85,.88),r=.003);m.merge(o,(-.42,.895,-.21),rx=-.12)
    cY(m,'black',.155,.004,.30,.884,.02,(.10,.10,.11),n=30);ring(m,'steel',.165,.010,(.30,.888,.02),ST6,n=32,q=7);T(m,'steel',[(.30,.885,-.19),(.30,1.10,-.19),(.30,1.14,-.10),(.30,1.09,-.02)],.011,9,ST6,k=4);cY(m,'steel',.014,.05,.40,.885,-.19,ST6,n=10);return m
def cp_cab():   # two swivel driver's seats with armrests
    m=M()
    for s in(-1,1):
        x=s*.42;cY(m,'black',.20,.10,x,0,0,DK6,n=22);cY(m,'gloss',.09,.20,x,.08,0,DK6,n=16);_cush(m,x,.40,.03,.56,.18,.56,(.30,.29,.28));_cush(m,x,.43,.04,.30,.16,.50,(.62,.58,.52));o=M();_cush(o,0,.36,0,.54,.72,.15,(.30,.29,.28));_cush(o,0,.36,.03,.28,.64,.13,(.62,.58,.52));_cush(o,0,.84,.01,.28,.20,.11,(.30,.29,.28));[T(o,'steel',[(q*.06,.70,0),(q*.06,.80,0)],.008,7,ST6) for q in(-1,1)];m.merge(o,(x,.46,-.25),rx=-.16)
        [_cush(m,x+q*.31,.66,-.02,.07,.06,.36,(.30,.29,.28),r=.025) for q in(-1,1)]
    return m
def cp_dsh():   # the front of a camper: dashboard, steering wheel, dials, a small fan and a shelf for maps
    m=M();W=1.85;b0(m,'gloss',W,.34,.40,0,.74,-.06,(.16,.16,.17),r=.08);b0(m,'gloss',W-.10,.50,.24,0,.40,-.12,(.24,.24,.25),r=.03);b0(m,'gloss',.56,.13,.22,-.46,.93,-.05,(.13,.13,.14),r=.05)
    for x,r in((-.57,.062),(-.36,.062),(-.465,.034)):cZ(m,'black',r,.012,x,.94,.052,DK6,n=22);ring_=M();ring(ring_,'steel',r,.004,(0,0,0),ST6,n=24,q=5);m.merge(ring_,(x,.94,.066),rx=pi/2);T(m,'neon',[(x,.94,.068),(x+r*.6,.94+r*.5,.068)],.0025,4,(1.,.45,.15))
    b0(m,'black',.34,.20,.02,.12,.86,.145,DK6,r=.01);b0(m,'neon',.30,.16,.004,.12,.86,.157,(.06,.16,.24),r=.001);T(m,'neon',[(.0,.80,.1605),(.08,.85,.1605),(.14,.84,.1605),(.24,.92,.1605)],.004,4,(.25,.6,1.),k=3);[b0(m,'black',.16,.05,.02,x,.70,.142,DK6,r=.008) for x in(-.12,.36,.80)]
    o=M();ring(o,'black',.205,.016,(0,0,0),DK6,n=36,q=8);S(o,'black',.055,(0,.0,0),DK6,sy=.5,n=14);[T(o,'black',[(0,0,0),(np.cos(a)*.2,0,np.sin(a)*.2)],.012,7,DK6) for a in(0,pi,pi/2)];m.merge(o,(-.46,.88,.30),rx=pi/2-.45);T(m,'black',[(-.46,.80,.10),(-.46,.88,.29)],.026,9,DK6);return m
def cp_bed():   # platform bed over deep drawers, with a quilt
    m=M();W,D_=1.42,1.98;b0(m,'oak',W,.52,D_,0,.26,0,(1,.95,.88),r=.01)
    for i in range(3):b0(m,'oak',.014,.38,D_/3-.05,W/2+.004,.27,(i-1)*D_/3,(.86,.80,.72),r=.006);b0(m,'black',.012,.022,.16,W/2+.014,.40,(i-1)*D_/3,DK6,r=.005)
    for i in range(2):b0(m,'oak',W/2-.05,.38,.014,(i-.5)*W/2,.27,D_/2+.004,(.86,.80,.72),r=.006);b0(m,'black',.16,.022,.012,(i-.5)*W/2,.40,D_/2+.014,DK6,r=.005)
    BW(m,'cotton',W-.03,.17,D_-.04,(0,.605,0),(.92,.91,.88),r=.05,puff=.012,seg=.2);QC=((.62,.16,.10),(.84,.58,.20),(.12,.30,.34),(.86,.80,.66));nx,nz=6,6
    BW(m,'linen',W+.01,.055,1.36,(0,.70,.31),(.86,.80,.66),r=.025,puff=.006,seg=.2)
    for i in range(nx):
        for j in range(nz):b0(m,'linen',W/nx-.012,.008,1.32/nz-.012,-W/2+(i+.5)*W/nx,.729,-.35+(j+.5)*1.32/nz,QC[(i*2+j*3+(i*j)%3)%4],r=.003)
    [BW(m,'cotton',.60,.14,.40,(s*.34,.755,-.74),((.93,.92,.90),(.12,.30,.34))[s>0],r=.06,puff=.03,seg=.1) for s in(-1,1)];return m
def cp_awn():   # striped awning on two poles, with ropes and pegs; stands against a wall behind it
    m=M();W,D_=3.0,2.2;y0,y1=2.35,2.02;n=12
    for i in range(n):
        x0=-W/2+W*i/n;P=np.array([[(x,y0+(y1-y0)*v-.05*np.sin(v*pi),D_*v) for x in(x0,x0+W/n)] for v in np.linspace(0,1,7)]);sheet7(m,'canvas',P,((.86,.84,.78),(.78,.36,.14))[i%2],.006);b0(m,'canvas',W/n,.17,.008,x0+W/n/2,y1-.085,D_,((.86,.84,.78),(.78,.36,.14))[i%2],r=.002)
    cX(m,'alu',.045,W+.06,0,y0+.01,.02,ST6,n=16)
    for s in(-1,1):T(m,'alu',[(s*(W/2-.02),0,D_-.02),(s*(W/2-.02),y1,D_-.02)],.018,9,ST6);T(m,'jute',[(s*(W/2-.02),y1,D_),(s*(W/2+.30),.03,D_+.75)],.005,5,(.9,.88,.8));T(m,'steel',[(s*(W/2+.29),-.0,D_+.73),(s*(W/2+.31),.09,D_+.79)],.008,6,ST6)
    return m
def cp_rol():   # low camp table with a top of slats that rolls up
    m=M();W,D_=1.05,.62;[b0(m,'oak',W,.018,.072,0,.44,-D_/2+.04+i*.077,(1,.92,.80),r=.004) for i in range(8)]
    for s in(-1,1):
        for q in(-1,1):T(m,'alu',[(s*(W/2-.08),0,q*(D_/2-.05)),(s*(W/2-.08),.425,-q*(D_/2-.08))],.012,8,ST6)
        b0(m,'alu',.03,.018,D_-.04,s*(W/2-.08),.425,0,ST6,r=.004)
    [cX(m,'alu',.010,W-.16,0,.02,q*(D_/2-.06),ST6,n=8) for q in(-1,1)];return m
def cp_stv():   # two-burner camp stove with its lid up as a windscreen, a coffee pot on it
    m=M();G=(.10,.26,.16);b0(m,'gloss',.58,.09,.34,0,.065,0,G,r=.012);b0(m,'steel',.54,.008,.30,0,.112,0,ST6,r=.003);o=M();b0(o,'gloss',.58,.32,.02,0,.16,0,G,r=.01);m.merge(o,(0,.11,-.165),rx=-.10);[pb9(m,'gloss',.012,.20,.22,s*.285,.21,-.05,G) for s in(-1,1)]
    for s in(-1,1):cY(m,'black',.04,.012,s*.14,.116,0,DK6,n=16);cZ(m,'black',.018,.03,s*.14,.065,.17,DK6,n=12)
    [b0(m,'steel',.54,.006,.006,0,.140,-.12+.06*i,ST6,r=.002) for i in range(5)];[b0(m,'steel',.006,.006,.26,-.26+.13*i,.137,0,ST6,r=.002) for i in range(5)]
    L(m,'enamel',[(0,.143),(.078,.143),(.082,.16),(.058,.29),(.054,.30),(0,.31)],(-.14,0,0),(.10,.22,.42),n=22);S(m,'enamel',.012,(-.14,.318,0),DK6,n=10);T(m,'enamel',[(-.075,.20,0),(-.04,.25,0),(-.035,.275,0)],.010,8,(.10,.22,.42),k=3);T(m,'enamel',[(-.20,.28,0),(-.255,.27,0),(-.255,.19,0),(-.215,.17,0)],.007,7,DK6,k=4);cY(m,'gloss',.055,.19,.40,.0,-.05,(.62,.10,.06),n=20);cY(m,'steel',.02,.04,.40,.19,-.05,ST6,n=10);T(m,'black',[(.40,.22,-.05),(.38,.24,.0),(.29,.08,.06)],.008,6,DK6,k=4);return m
def cp_cot():   # canvas safari bed on crossed oak legs, wool blanket at the foot
    m=M();W,D_=.86,1.98;[b0(m,'oak',.045,.05,D_,s*W/2,.46,0,(.62,.46,.32),r=.012) for s in(-1,1)];P=np.array([[(x,.47-.045*np.cos(x/W*pi),z) for x in np.linspace(-W/2,W/2,7)] for z in np.linspace(-D_/2+.03,D_/2-.03,9)]);sheet7(m,'canvas',P,(.62,.58,.42),.008)
    for z in(-.72,0,.72):[T(m,'oak',[(s*W/2*.98,.44,z+.02*s),(-s*W/2*.86,0,z+.02*s)],.018,8,(.62,.46,.32)) for s in(-1,1)];cX(m,'brass',.010,.09,0,.20,z,BS6,n=8)
    BW(m,'cotton',.62,.13,.38,(0,.535,-.74),(.93,.91,.86),r=.055,puff=.03,seg=.1);BW(m,'cotton',.80,.09,1.30,(0,.50,.16),(.90,.88,.82),r=.035,puff=.012,seg=.16);BW(m,'wool',.84,.05,.62,(0,.565,.60),(.58,.12,.09),r=.022,puff=.008,seg=.14);[b0(m,'wool',.845,.053,.035,0,.565,z,DK6,r=.01) for z in(.42,.78)];return m
def cp_sbg():   # a sleeping bag laid open on a mat, and one rolled up in its sack
    m=M();b0(m,'gloss',.62,.05,1.90,0,.025,0,(.12,.16,.20),r=.02);n=14;Z=np.linspace(-.86,.90,n)
    for i,z in enumerate(Z[:-1]):w=.36*(1-.32*max(0,(i/n-.45)/.55));BW(m,'canvas',2*w,.12,.145,(0,.105,z+.065),(.86,.40,.08) if i>1 else (.24,.26,.28),r=.05,puff=.012,seg=.09)
    BW(m,'cotton',.40,.09,.26,(0,.185,-.72),(.80,.82,.82),r=.04,puff=.02,seg=.08);T(m,'black',[(.02,.172,-.55),(.10,.175,-.1),(.18,.165,.35)],.006,5,DK6,k=3);cX(m,'canvas',.13,.40,.62,.13,.55,(.10,.32,.36),n=22);cX(m,'black',.133,.02,.52,.13,.55,DK6,n=22);cX(m,'black',.133,.02,.72,.13,.55,DK6,n=22);T(m,'black',[(.52,.262,.55),(.62,.31,.55),(.72,.262,.55)],.009,6,DK6,k=3);return m
def cp_trk():   # a tall camp trunk standing open: drawers on one side, hangers on the other
    m=M();W,H_,D_=.58,1.08,.42;C=(.22,.30,.20)
    for s in(-1,1):
        o=M();b0(o,'canvas',W,H_,.03,0,H_/2,-D_/2+.015,C,r=.008);[b0(o,'canvas',.03,H_,D_,q*(W/2-.015),H_/2,0,C,r=.008) for q in(-1,1)];[b0(o,'canvas',W,.03,D_,0,y,0,C,r=.008) for y in(.015,H_-.015)];[b0(o,'brass',.05,.05,.05,q*(W/2-.02),y,D_/2-.02,BS6,r=.012) for q in(-1,1) for y in(.025,H_-.025)];b0(o,'linen',W-.05,H_-.05,.006,0,H_/2,-D_/2+.034,(.84,.76,.60),r=.001)
        if s<0:[b0(o,'oak',W-.07,.185,D_-.05,0,.135+.198*i,-.01,(.8,.62,.45),r=.006) or b0(o,'leather',.10,.022,.02,0,.135+.198*i,D_/2-.025,(.45,.26,.14),r=.006) for i in range(5)]
        else:
            cX(o,'brass',.010,W-.06,0,H_-.12,0,BS6,n=10);[BW(o,'cotton',.055,.66,.34,(-.19+.095*i,.60,0),((.82,.78,.66),(.14,.24,.36),(.62,.52,.34),(.52,.14,.10),(.88,.86,.80))[i],r=.022,puff=.006,seg=.09) for i in range(5)];b0(o,'leather',.40,.13,.26,0,.095,.02,(.30,.18,.10),r=.03)
        m.merge(o,(s*(W/2*.90+.02),0,0),ry=-s*.42)
    return m
def cp_wsh():   # folding wash stand: canvas basin on crossed legs, a mirror, a pitcher and a towel
    m=M();[T(m,'oak',[(s*.24,0,q*.18),(-s*.24,.78,q*.18)],.016,8,(.62,.46,.32)) for s in(-1,1) for q in(-1,1)];[b0(m,'oak',.03,.03,.42,s*.24,.78,0,(.62,.46,.32),r=.008) for s in(-1,1)];L(m,'enamel',[(0,.66),(.13,.665),(.205,.79),(.215,.80),(.20,.795),(.125,.68),(0,.675)],(0,0,0),(.90,.90,.86),n=28);ring(m,'enamel',.212,.007,(0,.80,0),(.06,.14,.34),n=30,q=6)
    [T(m,'oak',[(s*.20,.78,-.19),(s*.20,1.42,-.19)],.012,8,(.62,.46,.32)) for s in(-1,1)];b0(m,'oak',.36,.44,.02,0,1.22,-.19,(.62,.46,.32),r=.008);b0(m,'mirror',.30,.38,.004,0,1.22,-.177,(1,1,1),r=.001);cX(m,'oak',.010,.46,0,.62,.20,(.62,.46,.32),n=8);sheet7(m,'cotton',np.array([[(x,y,.215+.006*np.sin(x*40)) for x in np.linspace(-.13,.13,6)] for y in(.63,.25)]),(.84,.80,.68),.006)
    b0(m,'oak',.40,.016,.30,0,.30,0,(.62,.46,.32),r=.006);L(m,'enamel',[(0,.31),(.065,.31),(.09,.38),(.075,.46),(.055,.52),(.062,.56),(0,.555)],(.02,0,0),(.90,.90,.86),n=22);T(m,'enamel',[(-.04,.53,0),(-.12,.52,0),(-.11,.41,0),(-.065,.39,0)],.008,7,(.06,.14,.34),k=4);return m
def cp_pow():   # a power box for camping, with a folding sun panel leaning beside it
    m=M();b0(m,'gloss',.36,.26,.25,-.45,.15,0,(.18,.19,.20),r=.03);[b0(m,'gloss',.05,.10,.20,-.45+s*.165,.32,0,(.82,.42,.06),r=.02) for s in(-1,1)];b0(m,'black',.14,.07,.004,-.45,.215,.127,DK6,r=.003);b0(m,'neon',.10,.03,.003,-.45,.215,.130,(.25,.9,.6),r=.001);[b0(m,'black',.04,.04,.006,-.57+.06*i,.10,.127,DK6,r=.004) for i in range(5)]
    for i in range(3):
        o=M();b0(o,'gloss',.42,.62,.012,0,.31,0,(.14,.15,.16),r=.006);[b0(o,'gloss',.092,.092,.004,-.147+.098*a,.065+.098*b,.008,(.04,.07,.17),r=.002) for a in range(4) for b in range(6)];m.merge(o,(.12+.40*i,.0,-.02+.07*(i%2)),rx=-.42,ry=(.18,-.18,.18)[i])
    T(m,'black',[(-.33,.10,.13),(-.22,.01,.22),(.0,.01,.20),(.08,.10,.02)],.006,6,DK6,k=5);return m
def cp_jug():   # two water cans and a wash tap
    m=M()
    for i,(x,C) in enumerate(((-.21,(.10,.28,.52)),(.21,(.78,.76,.68)))):b0(m,'gloss',.34,.40,.17,x,.20,0,C,r=.035);T(m,'gloss',[(x-.12,.39,0),(x-.10,.455,0),(x+.02,.455,0),(x+.04,.39,0)],.016,8,C,k=3);cY(m,'gloss',.032,.05,x+.12,.39,0,DK6,n=16);[b0(m,'gloss',.012,.38,.178,x+s*.0+q*.10,.20,0,C,r=.004) for s in(0,) for q in(-1,1)]
    cZ(m,'gloss',.018,.06,.21,.055,.085,DK6,n=12);b0(m,'gloss',.05,.012,.015,.21,.085,.13,(.6,.08,.05),r=.004);return m
def cp_tri():   # iron tripod over a ring of stones, a black kettle on a chain, embers
    m=M();R=np.random.RandomState(5)
    for i in range(11):a=2*pi*i/11;S(m,'gloss',.115+.03*R.rand(),(np.cos(a)*.46,.055,np.sin(a)*.46),(.34+.12*R.rand(),.33+.1*R.rand(),.31),sy=.72,n=10)
    cY(m,'soil',.40,.03,0,0,0,(1.2,1.1,1.),n=24);[T(m,'bark',[(np.cos(a)*.30,.06,np.sin(a)*.30),(-np.cos(a)*.06,.20,-np.sin(a)*.06)],.034,8,(.55,.45,.4)) for a in(.2,1.5,2.7,3.9,5.2)];[S(m,'neon',.024+.02*R.rand(),(R.uniform(-.16,.16),.055,R.uniform(-.16,.16)),(1.,.32,.05),n=7) for i in range(12)]
    for i in range(3):a=2*pi*i/3+.5;T(m,'black',[(np.cos(a)*.66,0,np.sin(a)*.66),(0,1.36,0),(-np.cos(a)*.05,1.46,-np.sin(a)*.05)],.012,7,DK6)
    for k in range(13):o=M();ring(o,'black',.014,.0035,(0,0,0),DK6,n=8,q=4);m.merge(o,(0,1.33-.045*k,0),rx=pi/2,ry=(k%2)*pi/2)
    T(m,'black',[(-.17,.52,0),(-.13,.72,0),(0,.775,0),(.13,.72,0),(.17,.52,0)],.007,6,DK6,k=4);L(m,'black',[(0,.27),(.13,.28),(.19,.36),(.195,.44),(.17,.52),(.185,.535),(.0,.565)],(0,0,0),DK6,n=26);S(m,'black',.02,(0,.575,0),DK6,n=10);return m
def cp_str():   # warm bulbs on a cord between two poles
    m=M();W=3.0;P=[(-W/2+W*u,2.05-.42*(1-(2*u-1)**2),0) for u in np.linspace(0,1,15)];T(m,'black',P,.006,5,DK6,k=2)
    for s in(-1,1):T(m,'oak',[(s*W/2,0,0),(s*W/2,2.12,0)],.022,9,(.62,.46,.32));cY(m,'oak',.16,.05,s*W/2,0,0,(.45,.34,.24),n=20)
    for i in range(1,14):x,y,_=P[i];cY(m,'black',.012,.035,x,y-.045,0,DK6,n=8);S(m,'glow',.026,(x,y-.068,0),(1.,.80,.50),sy=1.25,n=9)
    return m
def cp_hmk():   # a hammock of striped cloth on a wooden arc
    m=M();P=[(np.sin(a)*1.62,1.72-1.62*np.cos(a)*1.0+.0,0) for a in np.linspace(-1.12,1.12,17)];P=[(x,y,z) for x,y,z in P];limb(m,'oak',P,.09,.07,(.72,.50,.32));[b0(m,'oak',.10,.07,1.15,s*.62,.035,0,(.72,.50,.32),r=.012) for s in(-1,1)]
    x1,y1=P[0][0]+.03,P[0][1];nx,nz=22,7;f=lambda u,v:(x1*.72*(1-2*u)*-1 if 0 else -.98+1.96*u,.50+.62*(2*u-1)**2*.75-.06*np.cos(v*pi)*(1-(2*u-1)**2),v*.62*(1-.45*(2*u-1)**4))
    for j in range(8):
        v0,v1=-.5+j/8,-.5+(j+1)/8;sheet7(m,'canvas',np.array([[f(u,v) for v in(v0,v1)] for u in np.linspace(0,1,17)]),((.80,.30,.12),(.88,.82,.68),(.10,.36,.38),(.88,.82,.68))[j%4],.006)
    for s in(-1,1):
        for j in range(7):a=f(0 if s<0 else 1,-.5+j/6);T(m,'jute',[a,(s*1.34,1.10,0)],.004,4,(.9,.88,.8))
        T(m,'jute',[(s*1.34,1.10,0),(s*abs(x1),y1-.02,0)],.009,6,(.9,.88,.8))
    return m
_b='boat ship marine yacht houseboat dock';_c='camper motorhome van camping trip road'
_s='Houseboat'
add12(_s,'Heating and cooling',[('bo_eng','Boat engine','diesel motor mechanical '+_b,bo_eng)])
add12(_s,'Workshop',[('bo_hel','Helm with a wheel and a compass','steering console captain '+_b,bo_hel)])
add12(_s,'Seating',[('bo_chr','Captain’s chair on a post','helm swivel '+_b,bo_chr),('bo_sof','U-shaped sofa round a table','dinette saloon leather '+_b,bo_sof),('bo_bar','Curved bar with three stools','drinks lounge '+_b,bo_bar)])
add12(_s,'Beds',[('bo_bed','Low bed with a glowing foot','padded headboard double '+_b,bo_bed)])
add12(_s,'Garden',[('bo_sun','Sun pad for two','lounger deck outdoor '+_b,bo_sun)])
add12(_s,'Tables',[('bo_map','Chart table','navigation map desk lamp dividers '+_b,bo_map)])
add12(_s,'Outdoors',[('bo_fnd','Three fenders in a rack','bumper rope '+_b,bo_fnd)])
add12(_s,'Outdoor sports',[('bo_tnd','Inflatable boat with a motor','dinghy tender rubber '+_b,bo_tnd),('bo_jet','Water scooter on a cart','watercraft ride '+_b,bo_jet)])
add12(_s,'Outdoors',[('bo_vst','Four life jackets on pegs','safety vest swim hooks '+_b,bo_vst)],'w')
_s='Camping'
add12(_s,'Tables',[('cp_din','Booth that turns into a bed','dinette benches '+_c,cp_din),('cp_rol','Low table with a roll-up top','folding slat outdoor '+_c,cp_rol)])
add12(_s,'Kitchen',[('cp_gal','Tiny kitchen with two burners','galley sink refrigerator '+_c,cp_gal),('cp_stv','Camp stove with a coffee pot','two burner gas '+_c,cp_stv)])
add12(_s,'Seating',[('cp_cab','Two driver’s seats that turn','swivel captain cab '+_c,cp_cab)])
add12(_s,'Outdoors',[('cp_dsh','Dashboard with a steering wheel','cab drive front '+_c,cp_dsh),('cp_awn','Striped awning on two poles','shade porch '+_c,cp_awn),('cp_pow','Power box and folding sun panel','battery solar electric '+_c,cp_pow),('cp_jug','Two water cans','jerry jug tap '+_c,cp_jug)])
add12(_s,'Beds',[('cp_bed','Bed on deep drawers, patchwork quilt','platform storage '+_c,cp_bed),('cp_cot','Canvas camp bed','cot safari tent '+_c,cp_cot),('cp_sbg','Sleeping bag on a mat','tent floor bed '+_c,cp_sbg)])
add12(_s,'Storage',[('cp_trk','Trunk that stands open as a closet','wardrobe safari travel drawers '+_c,cp_trk)])
add12(_s,'Bathroom',[('cp_wsh','Folding wash stand','basin pitcher mirror towel safari '+_c,cp_wsh)])
add12(_s,'Garden',[('cp_tri','Kettle on a tripod over embers','campfire cooking pot '+_c,cp_tri),('cp_hmk','Striped hammock on a wooden arc','nap lounge outdoor '+_c,cp_hmk)])
add12(_s,'Outdoor lights',[('cp_str','Warm bulbs between two poles','string lights party '+_c,cp_str)])
LAMP.update(bo_map=(1.16,.4),cp_str=(1.75,.8));KM66={};KIT2+=KIT12[K66:]
