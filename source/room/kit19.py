"""More made for the Craftsman (runs in kit2's namespace, after kit18): plain oak, hand-hammered copper, art glass, green tile"""
FD=tuple(np.array(FUM)*.93);GRT=(.20,.33,.22);HMC=(.70,.36,.18);CRE=(1.03,1.0,.88)
def cpin(m,x,y,z):pin(m,x,y,z,1.2,C=COP)
def cbrkt(m,x,y,z,s,k=.12,t=.03):   # the little corbel under every overhanging top
    slab(m,'oak',[(0,0),(k*.55,0),(k*.55,-.02),(.03,-k),(0,-k)],-t/2,t/2,FUM) if False else beam(m,'oak',(x,y-k,z),(x+s*k*.6,y-.012,z),t,.028,FUM)
def gtile(m,w,d,y,n,k,seed=3,C=GRT,z0=0,x0=0,h=.012,mat='gloss'):   # rows of handmade tile lying flat
    g=rnd(seed);[X(m,mat,w/n-.005,h,d/k-.005,(x0-w/2+(i+.5)*w/n,y,z0-d/2+(j+.5)*d/k),tuple(np.array(C)*(.75+.5*g.rand())),.002) for i in range(n) for j in range(k)]
def vtile(m,w,h,c,n,k,seed=3,C=GRT,mat='gloss'):   # the same, standing up, facing +z
    g=rnd(seed);[X(m,mat,w/n-.004,h/k-.004,.010,(c[0]-w/2+(i+.5)*w/n,c[1]-h/2+(j+.5)*h/k,c[2]),tuple(np.array(C)*(.75+.5*g.rand())),.002) for i in range(n) for j in range(k)]
def crange():   # enamel gas range on legs, oven at the side
    m=M();G=(.42,.60,.46);C=CRE;w,d=1.06,.58
    for x in(-1,1):
        for z in(-1,1):T(m,'enamel',[(x*.47,.62 if x<0 else .30,z*.23),(x*.485,.28,z*.245),(x*.47,.12,z*.235),(x*.485,.012,z*.25)],.022,10,C,k=6)
    BW(m,'enamel',.62,.17,d,(-.22,.72,0),C,r=.012);BW(m,'enamel',.44,.74,d,(.31,.67,0),C,r=.014);BW(m,'black',.60,.016,d-.03,(-.22,.812,0),(1.6,1.6,1.6),r=.004);BW(m,'enamel',.62,.022,d+.01,(-.22,.28,0),G,r=.006)
    for x in(-.38,-.07):
        for z in(-.13,.14):ring(m,'black',.085,.006,(x,.826,z),(2,2,2),n=26);[B(m,'black',.17,.010,.010,(x,.832,z),(2,2,2),ry=a) for a in(0,pi/2)];cy(m,'black',.030,.012,(x,.818,z),(2.6,2.6,2.6),n=18)
    BW(m,'enamel',.34,.36,.022,(.31,.76,d/2+.008),C,r=.010);BW(m,'enamel',.34,.24,.022,(.31,.44,d/2+.008),C,r=.010);BW(m,'enamel',.24,.24,.006,(.31,.76,d/2+.020),G,r=.004);[T(m,'alu',[(.23,y,d/2+.02),(.23,y,d/2+.05),(.39,y,d/2+.05),(.39,y,d/2+.02)],.007,8) for y in(.915,.535)];cy(m,'alu',.032,.006,(.31,.76,d/2+.026),n=26,rx=pi/2);cy(m,'enamel',.027,.004,(.31,.76,d/2+.030),n=26,rx=pi/2)
    for i in range(5):cy(m,'gloss',.018,.022,(-.46+.12*i,.735,d/2+.012),(.05,.05,.05),n=16,rx=pi/2);B(m,'enamel',.004,.024,.004,(-.46+.12*i,.735,d/2+.025))
    BW(m,'enamel',w,.30,.026,(0,1.10,-d/2+.02),C,r=.008);BW(m,'enamel',w,.022,.17,(0,1.25,-d/2+.09),C,r=.007);BW(m,'enamel',w-.10,.03,.006,(0,1.02,-d/2+.036),G,r=.002);[cbrkt(m,x,1.24,-d/2+.05,0) for x in()];T(m,'alu',[(-.52,.79,d/2+.01),(-.52,.79,d/2+.05),(.07,.79,d/2+.05),(.07,.79,d/2+.01)],.008,8);return m
def hoosier():   # kitchen cabinet with a porcelain shelf, flour bin and roll door
    m=M();C=FUM;w,d=1.05,.60;[pst(m,x*(w/2-.03),z*(d/2-.03),.86,.055) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.06,.66,d-.05,(0,.50,0),C);BW(m,'enamel',w+.03,.028,d+.06,(0,.875,.02),CRE,r=.010);f=d/2-.018
    door(m,.52,.60,(-.215,.49,f),C,knob=1);[drwr(m,.38,h,(.265,y,f),C,n=1,pull=cpin) for y,h in((.72,.14),(.55,.17),(.32,.27))]
    D=.30;z=-d/2+D/2;carc(m,w-.02,.92,D,C,y=1.03);BW(m,'enamel',w-.05,.16,.012,(0,.965,-d/2+.012),CRE,r=.002);[BW(m,'oak',.026,.17,D-.10*j,(s*(w/2-.024),.965,z-.05*j),C,r=.004) for s in(-1,1) for j in(0,)]
    m2=M();carc(m2,w-.02,.92,D,C);f2=z+D/2+.006;BW(m,'oak',w-.05,.90,.01,(0,1.49,-d/2+.012),FD);[BW(m,'oak',.024,.92,D,(s*(w/2-.022),1.49,z),C) for s in(-1,1)];[BW(m,'oak',w-.05,.022,D,(0,y,z),C) for y in(1.04,1.32,1.94)]
    BW(m,'oak',.022,.60,D,(-.14,1.63,z),C);door(m,.36,.59,(-.335,1.63,f2),C,knob=1);[door(m,.315,.59,(x,1.63,f2),C,glass=True,knob=k) for x,k in((.032,1),(.355,-1))]
    [BW(m,'oak',w-.06,.022,.014,(0,1.305-.024*i,f2-.01),C,r=.006) for i in range(4)];BW(m,'oak',w+.04,.03,D+.05,(0,1.965,z+.01),C,r=.006)
    g=rnd(4);[(cy(m,'ceramic',.042,.11,(-.05+.10*i,1.051,z-.02),[(1,.98,.9),(.75,.85,.78),(.95,.85,.6)][i%3],n=22),cy(m,'oak',.036,.018,(-.05+.10*i,1.161,z-.02),C,n=18)) for i in range(5)];L(m,'steel',[(0,0),(.05,0),(.10,.12),(.10,.17),(0,.17)],(-.33,1.12,z),(.9,.92,.95),n=26);[cy(m,'ceramic',.055,.012,(.03+.33*(i%2),1.70+.014*(i//2),z),(1,.98,.92),n=22) for i in range(8)];[cy(m,'clear',.032,.10,(-.04+.075*i,1.352,z),n=14) for i in range(5)];return m
def nook():   # breakfast nook: a table between two benches
    m=M();C=FUM
    for s in(-1,1):
        x=s*.80;BW(m,'oak',.42,.035,1.16,(x-s*.03,.45,0),C,r=.008,uvrot=True)
        for z in(-.58,.58):slab2=[(x+s*.21,0),(x+s*.21,1.02)];BW(m,'oak',.42,.44,.032,(x-s*.02,.22,z),C,r=.004);BW(m,'oak',.10,1.05,.032,(x+s*.19,.525,z),C,r=.012)
        BW(m,'oak',.028,.10,1.13,(x+s*.20,.98,0),C,r=.006);BW(m,'oak',.028,.08,1.13,(x+s*.20,.56,0),C);spind(m,-.54,.54,.60,.93,x+s*.20,13,ax='z',w=.045);BW(m,'oak',.022,.12,1.13,(x-s*.17,.37,0),C);cush(m,.36,.05,1.08,(x-s*.03,.49,0),'linen')
    BW(m,'oak',.72,.036,1.18,(0,.745,0),C,r=.008,uvrot=True);[BW(m,'oak',.36,.70,.036,(0,.37,z),C,r=.004) for z in(-.38,.38)];[BW(m,'oak',.50,.06,.06,(0,.03,z),C) for z in(-.38,.38)];BW(m,'oak',.05,.09,.86,(0,.30,0),C);[BW(m,'oak',.03,.05,.03,(0,.30,z),FD) for z in(-.435,.435)];return m
def dropd():   # drop-front desk, open
    m=M();C=FUM;w,d=.82,.40;[BW(m,'oak',.030,1.12,d,(s*(w/2-.015),.56,0),C,r=.004) for s in(-1,1)];BW(m,'oak',w-.05,1.06,.012,(0,.55,-d/2+.01),FD);BW(m,'oak',w+.05,.030,.27,(0,1.13,-.065),C,r=.006);[BW(m,'oak',w-.05,.022,d-.02,(0,y,0),C) for y in(.12,.40,.72)]
    BW(m,'oak',w-.06,.022,.40,(0,.735,d/2+.19),C,r=.004,uvrot=True);BW(m,'leather',w-.16,.003,.30,(0,.748,d/2+.19),(.16,.26,.18),r=.001);[T(m,'brass',[(s*(w/2-.03),1.02,.10),(s*(w/2-.03),.75,d/2+.30)],.003,6,COP) for s in(-1,1)]
    drwr(m,w-.07,.13,(0,.64,d/2-.012),C,pull=cpin);[BW(m,'oak',.012,.24,.22,(x,.87,-.08),C) for x in(-.20,.20)];BW(m,'oak',w-.06,.012,.22,(0,.99,-.08),C);[BW(m,'oak',.19,.010,.22,(s*.295,.86,-.08),C) for s in(-1,1)];g=rnd(2)
    [B(m,'paper',.005+.008*g.rand(),.12+.06*g.rand(),.14,(-.16+.028*i,.82,-.09),[(1,.97,.88),(.80,.88,.9),(.95,.86,.7)][i%3],rz=.06) for i in range(11)];[m.merge(K.booksrow(6,sd),(x,y,.0),k=.85) for x,y,sd in((-.12,.133,3),(.16,.133,8),(-.1,.413,6))];cy(m,'gloss',.022,.03,(.28,.749,.32),(.03,.04,.08),n=16);[BW(m,'oak',.02,.06,.07,(s*(w/2+.008),.25,0),FD) for s in(-1,1)];return m
def cvan():   # dressing table with one wide mirror
    m=M();C=FUM;w,d=1.10,.50;[pst(m,x*(w/2-.03),z*(d/2-.03),.74,.05) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w+.04,.028,d+.03,(0,.75,0),C,r=.005,uvrot=True);BW(m,'oak',w-.06,.14,d-.05,(0,.66,0),C);[drwr(m,.32,.11,(x,.66,d/2-.014),C,n=1,pull=cpin) for x in(-.345,0,.345)];BW(m,'oak',w-.1,.022,.22,(0,.15,-.05),C)
    [beam(m,'oak',(s*.40,.76,-.17),(s*.40,1.42,-.21),.040,.032,C) for s in(-1,1)];o=M();[BW(o,'oak',.72,.055,.026,(0,y,0),C,r=.004) for y in(-.27,.27)];[BW(o,'oak',.055,.60,.026,(s*.35,0,0),C,r=.004) for s in(-1,1)];B(o,'mirror',.66,.50,.006,(0,0,.002));BW(o,'oak',.70,.58,.008,(0,0,-.012),FD);m.merge(o,(0,1.12,-.18),rx=-.05);[S(m,'brass',.016,(s*.40,1.12,-.155),COP,n=10) for s in(-1,1)];return m
def ccof():   # long low table with a shelf
    m=M();w,d=1.15,.55;C=FUM;BW(m,'oak',w,.034,d,(0,.43,0),C,r=.006,uvrot=True);[pst(m,x*(w/2-.07),z*(d/2-.06),.415,.06) for x in(-1,1) for z in(-1,1)];[BW(m,'oak',w-.18,.07,.022,(0,.375,z*(d/2-.06)),C) for z in(-1,1)];[BW(m,'oak',.03,.06,d-.14,(s*(w/2-.07),y,0),C) for s in(-1,1) for y in(.38,.12)];[spind(m,-d/2+.10,d/2-.10,.15,.35,s*(w/2-.07),4,ax='z',w=.03) for s in(-1,1)];BW(m,'oak',w-.10,.022,d-.18,(0,.16,0),C,uvrot=True);[BW(m,'oak',.02,.05,.10,(s*(w/2-.032),.16,0),FD) for s in(-1,1)]
    g=rnd(5);[B(m,'paper',.23,.008,.30,(.22,.177+.009*i,0),[(.75,.55,.35),(.35,.45,.38),(.9,.85,.7),(.5,.25,.2)][i%4],ry=g.uniform(-.15,.15)) for i in range(5)];return m
def cchina():   # china cabinet: art-glass doors above, drawers below
    m=M();C=FUM;w,d,h=1.10,.42,1.78;[BW(m,'oak',.034,h,d,(s*(w/2-.017),h/2,0),C,r=.004) for s in(-1,1)];BW(m,'oak',w-.05,h-.08,.012,(0,h/2,-d/2+.01),FD);[BW(m,'oak',w-.06,.022,d-.03,(0,y,0),C) for y in(.08,.70,1.04,1.38,h-.03)];BW(m,'oak',w+.09,.034,d+.07,(0,h+.005,0),C,r=.006);[cbrkt(m,s*(w/2),h-.01,z,s,.10) for s in(-1,1) for z in(-.12,.12)]
    f=d/2-.006;[drwr(m,w/2-.05,.17,(s*(w/4-.012),.60,f),C,n=1,pull=cpin) for s in(-1,1)];[door(m,w/2-.05,.40,(s*(w/4-.012),.30,f),C) for s in(-1,1)];[pin(m,s*.055,.32,f+.016,C=COP) for s in(-1,1)]
    for s in(-1,1):x=s*(w/4-.012);door(m,w/2-.05,1.02,(x,1.22,f),C,glass=True);W=w/2-.05-.11;[B(m,'shade',W/4-.004,.13,.006,(x-W/2+(i+.5)*W/4,1.61,f),ART[i%4]) for i in range(4)];[B(m,'black',.005,.14,.010,(x-W/2+i*W/4,1.61,f)) for i in range(1,4)];B(m,'black',W,.005,.010,(x,1.54,f));pin(m,s*.055,1.20,f+.016,C=COP)
    for y,k in((.711,0),(1.051,1),(1.391,2)):
        for i in range(5):
            x=-.40+.20*i
            if (i+k)%2:[cy(m,'ceramic',.075-.004*j,.010,(x,y+.011*j,0),(.62,.72,.58) if k else (1,.97,.88),n=26) for j in range(5)]
            else:L(m,'ceramic',[(0,0),(.03,0),(.045,.03),(.05,.07),(.045,.07),(.038,.03),(0,.02)],(x,y,.02),(.45,.58,.45) if k!=1 else (.98,.94,.84),n=22)
    return m
def cward():   # oak wardrobe with strap hinges
    m=M();C=FUM;w,d,h=1.15,.58,1.95;X(m,'oak',w-.03,h-.12,d-.03,(0,h/2+.02,-.01),C);[BW(m,'oak',.06,h,.06,(x*(w/2-.03),h/2,z*(d/2-.03)),C,r=.004) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w+.10,.036,d+.07,(0,h+.01,0),C,r=.006);[cbrkt(m,s*(w/2),h-.01,z,s,.11) for s in(-1,1) for z in(-.2,.2)];f=d/2-.014
    drwr(m,w-.14,.24,(0,.24,f),C,pull=cpin);[door(m,.50,1.44,(s*.253,1.13,f),C,st=.075) for s in(-1,1)];[strap(m,s*.49,y,f+.016,.20,-s,COP) for s in(-1,1) for y in(.62,1.64)];[(BW(m,'brass',.034,.12,.005,(s*.04,1.10,f+.015),COP),ring(m,'brass',.020,.004,(s*.04,1.08,f+.026),COP,n=16,rx=pi/2)) for s in(-1,1)];return m
def cchest():   # cedar-lined blanket chest with copper corners
    m=M();C=FUM;w,d,h=1.10,.50,.48;[pst(m,x*(w/2-.03),z*(d/2-.03),h,.062) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.05,h-.10,d-.06,(0,h/2+.03,0),C);BW(m,'oak',w+.03,.034,d+.03,(0,h+.017,0),C,r=.007,uvrot=True);[BW(m,'oak',.28,.25,.010,(x,.27,d/2-.024),FD) for x in(-.33,0,.33)];[BW(m,'oak',.035,.34,.014,(x,.27,d/2-.020),C) for x in(-.165,.165)]
    [strap(m,x,h+.035,.0,.001,1,COP) for x in()];[(BW(m,'brass',.030,.16,.006,(x,h-.03,d/2+.001),HMC,r=.002),S(m,'brass',.017,(x,h-.11,d/2+.004),HMC,n=10)) for x in(-.33,.33)];BW(m,'brass',.07,.08,.008,(0,h-.05,d/2-.012),HMC,r=.003);cush(m,w-.08,.06,d-.05,(0,h+.064,0),'leather',C=(.36,.17,.09));return m
def cmag():   # slatted magazine stand
    m=M();C=FUM;h=1.02;[BW(m,'oak',.022,h,.30,(s*.20,h/2,0),C,r=.010) for s in(-1,1)];[BW(m,'oak',.38,.018,.28,(0,y,0),C) for y in(.08,.36,.64,.92)];spind(m,-.17,.17,.08,.92,-.135,5,w=.030);[B(m,'black',.004,.05,.09,(s*.2115,h-.10,0)) for s in(-1,1)];g=rnd(6)
    for y in(.09,.37,.65):
        for i in range(9):B(m,'paper',.21,.26,.004+.004*g.rand(),(-.03+.05*g.rand(),y+.13,-.10+.022*i),[(.72,.35,.22),(.25,.38,.34),(.90,.82,.62),(.32,.30,.42),(.85,.6,.3)][g.randint(5)],rx=-.05)
    return m
def cumbr():   # umbrella stand
    m=M();C=FUM;[pst(m,x*.13,z*.13,.70,.034) for x in(-1,1) for z in(-1,1)]
    for y in(.12,.66):[BW(m,'oak',.24,.045,.018,(0,y,z*.13),C) for z in(-1,1)];[BW(m,'oak',.018,.045,.24,(x*.13,y,0),C) for x in(-1,1)]
    for k in range(4):o=M();spind(o,-.10,.10,.14,.64,.13,4,w=.02);m.merge(o,ry=k*pi/2)
    BW(m,'brass',.25,.03,.25,(0,.09,0),HMC,r=.006)
    for x,z,c,t in((-.05,.04,(.05,.06,.07),.10),(.05,-.03,(.30,.10,.10),-.07)):o=M();cy(o,'oak',.006,.88,(0,0,0),(.5,.3,.2),n=8);L(o,'cotton',[(0,.10),(.010,.11),(.028,.50),(.020,.68),(.008,.70),(0,.70)],C=c,n=14);T(o,'oak',[(0,.86,0),(0,.93,0),(.03,.965,0),(.06,.94,0),(.062,.90,0)],.010,8,(.5,.3,.2),k=5);m.merge(o,(x,.11,z),rz=t,rx=t*.5)
    return m
def cfoots():m=M();[pst(m,x*.21,z*.15,.36,.044) for x in(-1,1) for z in(-1,1)];[BW(m,'oak',.40,.07,.022,(0,.32,z*.15),FUM) for z in(-1,1)];[BW(m,'oak',.022,.07,.28,(x*.21,.32,0),FUM) for x in(-1,1)];[spind(m,-.12,.12,.10,.29,x*.21,4,ax='z',w=.024) for x in(-1,1)];[BW(m,'oak',.022,.03,.28,(x*.21,.09,0),FUM) for x in(-1,1)];BW(m,'oak',.42,.03,.05,(0,.09,0),FUM);cush(m,.47,.09,.35,(0,.385,0),'leather');nails(m,[(x,.36,.177) for x in np.linspace(-.20,.20,9)],COP);return m
def cwinds():   # window seat with drawers and pillows
    m=M();C=FUM;w,d=1.55,.55;BW(m,'oak',w,.40,d,(0,.22,0),C,r=.004);BW(m,'oak',w+.02,.04,d+.02,(0,.02,0),FD);BW(m,'oak',w+.03,.026,d+.03,(0,.43,0),C,r=.006);[drwr(m,.48,.27,(x,.225,d/2+.004),C,pull=cpin) for x in(-.505,0,.505)];cush(m,w-.01,.10,d-.01,(0,.492,0),'linen')
    for x,c,t in((-.58,(.40,.50,.36),.25),(-.30,(.85,.62,.35),.1),(.58,(.62,.32,.20),-.25)):o=M();BW(o,'linen',.40,.40,.12,(0,.20,0),c,r=.055,seg=.04,puff=.035);m.merge(o,(x,.545,-.13),rx=-.25,ry=t)
    return m
def cswing():   # porch swing on chains: hangs from the ceiling
    m=M();C=FUM;w=1.35;y=-2.25;[BW(m,'oak',w,.022,.075,(0,y,-.20+.088*i),C,r=.005,uvrot=True) for i in range(6)];[BW(m,'oak',.05,.06,.56,(x,y-.04,.02),C) for x in(-w/2+.10,0,w/2-.10)]
    b=M();[BW(b,'oak',.05,.02,.022,(0,0,0),C)];[BW(b,'oak',w,h,.022,(0,yy,0),C,r=.004) for yy,h in((.06,.06),(.50,.08))];spind(b,-w/2+.05,w/2-.05,.09,.46,0,15,w=.05);m.merge(b,(0,y+.02,-.24),rx=-.20)
    for s in(-1,1):BW(m,'oak',.075,.024,.56,(s*(w/2-.01),y+.26,.02),C,r=.006);BW(m,'oak',.045,.26,.045,(s*(w/2-.02),y+.13,.24),C);BW(m,'oak',.045,.26,.045,(s*(w/2-.02),y+.13,-.20),C)
    for s in(-1,1):
        x=s*(w/2+.02);a=(x,-.35,0)
        for q in((x,y+.02,.27),(x,y+.30,-.30)):
            n=30;P=[tuple(np.array(a)*(1-t)+np.array(q)*t) for t in np.linspace(0,1,n)];[T(m,'black',[P[i],P[i+1]],.0035 if i%2 else .0055,6,(1.8,1.8,1.9)) for i in range(n-1)]
        T(m,'black',[(x,-.35,0),(x,-.02,0)],.006,8,(1.8,1.8,1.9));cy(m,'black',.03,.014,(x,-.014,0),(1.8,1.8,1.9),n=16)
    cush(m,w-.10,.07,.48,(0,y+.046,.02),'linen');return m
def coakmr():   # wide oak mirror with copper corners
    m=M();w,h=.95,.66;C=FUM;[BW(m,'oak',w+.10,.085,.030,(0,s*(h/2-.04),.016),C,r=.005,uvrot=True) for s in(-1,1)];[BW(m,'oak',.085,h,.026,(s*(w/2-.04),0,.014),C,r=.005) for s in(-1,1)];B(m,'mirror',w-.15,h-.15,.004,(0,0,.010));[(BW(m,'brass',.05,.05,.004,(x*(w/2-.04),y*(h/2-.04),.0325),HMC,r=.002),S(m,'brass',.008,(x*(w/2-.04),y*(h/2-.04),.036),HMC,n=8)) for x in(-1,1) for y in(-1,1)]
    for x in(-.24,0,.24):T(m,'black',[(x,-h/2+.03,.03),(x,-h/2+.0,.075),(x,-h/2+.035,.095)],.005,8,k=5);S(m,'black',.008,(x,-h/2+.038,.096),n=8)
    return m
def sq(m,mat,x0,y0,x1,y1,z,C):m.add(mat,np.array([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]),np.array([[0,1,2],[0,2,3]]),np.array([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]),C,np.tile((0,0,1.),(4,1)))
def ctilef():   # landscape in matte tile, framed in oak
    m=M();w,h=.62,.34;C=FUM;[BW(m,'oak',w+.12,.06,.028,(0,s*(h/2+.03),.015),C,r=.005) for s in(-1,1)];[BW(m,'oak',.06,h+.12,.028,(s*(w/2+.03),0,.015),C,r=.005) for s in(-1,1)];SKY=(.80,.72,.50);HIL=(.36,.44,.48);TRE=(.14,.24,.16);GRO=(.42,.50,.28);n,k=60,32
    def poly(p,z,C):   # a flat colour field with a soft outline
        p=[(x*w-w/2,y*h-h/2) for x,y in p];c=np.mean(p,0);V=np.array([(*c,z)]+[(*q,z) for q in p]);k=len(p);F=np.array([[0,i,i%k+1] for i in range(1,k+1)]);F=F if sum(np.cross(V[f[1]]-V[0],V[f[2]]-V[0])[2] for f in F)>0 else F[:,::-1];m.add('plas',V,F,V[:,:2],C,np.tile((0,0,1.),(k+1,1)))
    U=np.linspace(0,1,33);z=.0125;poly([(0,.4),(1,.4),(1,1),(0,1)],z,SKY);[poly([(u,.72+.03*a+.03*np.sin(u*9+a*2)) for u in U]+[(u,.76+.03*a+.03*np.sin(u*9+a*2)+.02*np.sin(u*pi)) for u in U[::-1]],z+.0002,(.92,.84,.62)) for a in(0,3)]
    for a,(f,C) in enumerate(((lambda u:.56+.10*np.sin(u*5+1)+.03*np.sin(u*13),HIL),(lambda u:.42+.05*np.sin(u*6+3),(.30,.40,.32)),(lambda u:.32+.03*np.sin(u*7),GRO))):[poly([(q,0) for q in(u0,u1)]+[(u,f(u)) for u in np.linspace(u1,u0,5)],z+.0004+.0002*a,C) for u0,u1 in zip(U[:-1:2],U[2::2])]
    poly([(.36+.30*t,.12+.05*np.sin(t*pi)+.02*np.sin(t*9)) for t in np.linspace(0,1,14)]+[(.66-.34*t,.08-.04*np.sin(t*pi)) for t in np.linspace(0,1,14)],z+.0010,(.55,.62,.62))
    for x0,ww,b,t in((.16,.062,.22,.93),(.29,.045,.25,.78),(.79,.066,.20,.96),(.91,.050,.24,.82)):
        poly([(x0-.008,b-.06),(x0+.008,b-.06),(x0+.008,b+.1),(x0-.008,b+.1)],z+.0011,(.26,.17,.10));q=np.linspace(0,1,17);o=[ww*np.sin(np.clip(.12+a*.9,0,1)*pi)**.8*(1+.13*np.sin(a*19+x0*30)) for a in q];[poly([(x0-o[i],b+(t-b)*q[i]),(x0+o[i],b+(t-b)*q[i]),(x0+o[i+1],b+(t-b)*q[i+1]),(x0-o[i+1],b+(t-b)*q[i+1])],z+.0013,TRE if i%4 else (.18,.29,.19)) for i in range(16)]
    [B(m,'black',.002,h,.004,(-w/2+w*i/4,0,.0135),(5,5,4)) for i in(1,2,3)];B(m,'black',w,.002,.004,(0,0,.0135),(5,5,4));return m
def chammer(m,pr,c=(0,0,0),C=HMC,n=48):   # hammered copper: a turned shape with small dents
    o=M();L(o,'brass',pr,c,C,n=n,sm=4)
    for v in o.p['brass']:
        P=v[0];r=np.hypot(P[:,0]-c[0],P[:,2]-c[2]);a=np.arctan2(P[:,2]-c[2],P[:,0]-c[0]);k=1+.012*np.sin(a*17+P[:,1]*90)*np.sin(P[:,1]*170+a*3)*(r>.02);P[:,0]=c[0]+(P[:,0]-c[0])*k;P[:,2]=c[2]+(P[:,2]-c[2])*k
    m.merge(o);return m
def cbowl():m=M();chammer(m,[(0,0),(.07,0),(.075,.012),(.13,.05),(.165,.10),(.170,.105),(.160,.103),(.122,.056),(.06,.022),(0,.018)]);[T(m,'brass',[(s*.165,.10,-.03),(s*.20,.115,-.02),(s*.20,.115,.02),(s*.165,.10,.03)],.006,8,HMC,k=5) for s in(-1,1)];return m
def ccand():
    m=M()
    for x,h in((-.07,.26),(.07,.32)):chammer(m,[(0,0),(.055,0),(.058,.008),(.020,.022),(.010,.05),(.010,h-.03),(.022,h-.015),(.026,h),(0,h)],(x,0,0),n=28);cy(m,'card',.011,.16,(x,h,0),(1.12,1.05,.85),n=12)
    return m
def cbkend():m=M();[(BW(m,'brass',.005,.15,.13,(s*.172,.075,0),HMC,r=.002),BW(m,'brass',.10,.004,.13,(s*.125,.002,0),HMC),[S(m,'brass',.012,(s*.176,.075+.03*np.cos(a),.03*np.sin(a)),HMC,sx=.4,n=8) for a in np.arange(6)*pi/3]) for s in(-1,1)];m.merge(K.booksrow(10,11),(0,.004,0),k=.85);return m
def cfirt():   # andirons and fire tools
    m=M();K_=(1.7,1.7,1.8)
    for s in(-1,1):T(m,'black',[(s*.18-.07,.012,.10),(s*.18-.03,.09,.10),(s*.18,.11,.10),(s*.18+.03,.09,.10),(s*.18+.07,.012,.10)],.011,8,K_,k=5);BW(m,'black',.022,.34,.022,(s*.18,.27,.10),K_);S(m,'brass',.030,(s*.18,.46,.10),HMC,n=14);beam(m,'black',(s*.18,.11,.10),(s*.18,.10,-.24),.02,.02,K_);T(m,'black',[(s*.18,.10,-.24),(s*.18,.012,-.25)],.010,8,K_)
    [cy(m,'matte',.045,.44,(-.22,.165+.0*i,-.02-.10*i),(.30,.20,.13),n=14,rz=-pi/2) for i in range(2)];cy(m,'matte',.042,.42,(-.21,.245,-.07),(.34,.23,.15),n=14,rz=-pi/2);cy(m,'black',.09,.016,(.46,0,0),K_,n=26);cy(m,'black',.009,.66,(.46,.01,0),K_,n=10);S(m,'brass',.026,(.46,.69,0),HMC,n=12);[T(m,'black',[(.46+.05*np.cos(a),.58,.05*np.sin(a)),(.46+.065*np.cos(a),.05,.065*np.sin(a))],.0055,7,K_) for a in(0,2.1,4.2)];ring(m,'black',.05,.005,(.46,.58,0),K_,n=20);BW(m,'black',.09,.11,.006,(.525,.08,0),K_);cy(m,'jute',.028,.12,(.43,.03,.057),(.55,.42,.28),n=14);return m
def cradio():   # cathedral-top wooden radio
    m=M();C=ROSE;w,d=.32,.22;n=24;P=[(-w/2,0)]+[(w/2*np.cos(a),.20+.20*np.sin(a)**.8) for a in np.linspace(pi,0,n)]+[(w/2,0)]
    for z,s in((-d/2,-1),(d/2,1)):V=np.array([(0,.17,z)]+[(x,y,z) for x,y in P]);k=len(P);F=np.array([[0,i%k+1,i] if s>0 else [0,i,i%k+1] for i in range(1,k+1)]);nn=np.cross(V[F[4,1]]-V[0],V[F[4,2]]-V[0]);F=F if nn[2]*s>0 else F[:,::-1];m.add('walnut',V,F,V[:,:2],(.95,.62,.42),np.tile((0,0,float(s)),(len(V),1)))
    [beam(m,'walnut',(P[i][0],P[i][1],0),(P[i+1][0],P[i+1][1],0),.008,d+.012,C) if False else BW(m,'walnut',np.hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1])+.004,.008,d+.014,((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2,0),C,r=.001,rz=np.arctan2(P[i+1][1]-P[i][1],P[i+1][0]-P[i][0])) for i in range(len(P)-1)]
    BW(m,'walnut',w+.03,.022,d+.03,(0,.011,0),C,r=.006);cy(m,'linen',.085,.004,(0,.27,d/2+.001),(.62,.48,.30),n=36,rx=pi/2);[B(m,'walnut',.010,.17*np.sqrt(max(0,1-(q/.09)**2)),.008,(q,.27,d/2+.005),C) for q in(-.055,0,.055)];ring(m,'walnut',.088,.007,(0,.27,d/2+.004),C,n=36,rx=pi/2);B(m,'glow',.075,.035,.003,(0,.135,d/2+.002),(1,.78,.42));[ring(m,'brass',.022,.003,(0,.135,d/2+.004),COP,n=4,rx=pi/2)] if False else 0;[cy(m,'walnut',.014,.016,(x,.07,d/2+.001),(.3,.16,.1),n=16,rx=pi/2) for x in(-.08,0,.08)];return m
def pilz(x,y,s=.46):   # how thick a pillow is at a point, so stitching lies on it
    e=lambda t:max(0,1-abs(t)**2.2);return .085*(e(x*2/s)*e(y*2/s))**.42+.007
def cpil():   # linen pillow with a stitched ginkgo leaf
    m=M();m.merge(K.pillow('linen',.46,seed=2));G=(.34,.46,.26)
    for s in(-1,1):
        q=M();a=np.linspace(pi*.12,pi*.88,15);R=.13*(1-.22*np.exp(-((a-pi/2)/.10)**2));up=lambda x,y,d=0:(x,y,pilz(x,y)+d);rr=np.linspace(0,1,7);P=np.array([up(R[i]*k*np.cos(a[i]),R[i]*k*np.sin(a[i])-.02) for k in rr for i in range(15)]);F=np.array([f for k in range(6) for i in range(14) for f in((k*15+i,k*15+i+15,k*15+i+16),(k*15+i,k*15+i+16,k*15+i+1))]);N=smooth(P,F);F,N=(F,N) if N[:,2].mean()>0 else (F[:,::-1],-N);q.add('cotton',P,F,P[:,:2],G,N)
        [T(q,'cotton',[up(k*R[i]*np.cos(a[i]),k*R[i]*np.sin(a[i])-.02,.001) for k in(.05,.35,.65,.95)],.0016,5,(.55,.62,.38)) for i in range(1,15,2)];T(q,'cotton',[up(0,-.02),up(.01,-.07),up(-.01,-.12)],.004,6,G,k=5);o=M();o.merge(q,ry=0 if s>0 else pi);m.merge(o,(0,.218,0),rx=-.18)
    return m
def ccurt():   # linen curtains with a stencilled band, on an oak rod
    m=M();w,h=1.5,2.1;T(m,'oak',[(-w/2-.08,h/2,.07),(w/2+.08,h/2,.07)],.014,12,FUM);[(BW(m,'oak',.045,.045,.045,(s*(w/2+.10),h/2,.07),FUM,r=.006),BW(m,'oak',.03,.05,.07,(s*(w/2-.0),h/2-.005,.035),FUM)) for s in(-1,1)]
    for s in(-1,1):
        W=.50;
        def strip(v0,v1,mat,C,off=0):
            uu,vv,FF=grid(60,6);q=v0+(v1-v0)*vv;zz=.07+off+.026*np.sin(uu*2*pi*7);P=np.stack([s*(w/2-W/2)+(uu-.5)*W,-h/2+q*h,zz],1);N=smooth(P,FF);m.add(mat,np.concatenate([P,P]),np.concatenate([FF,FF[:,::-1]+len(P)]),np.concatenate([P[:,:2],P[:,:2]]),C,np.concatenate([N,-N]))
        strip(0,.98,'linen',(1,1,1));[(strip(a,b,'cotton',c,.0025),strip(a,b,'cotton',c,-.0025)) for a,b,c in((.145,.155,(.42,.50,.30)),(.245,.255,(.42,.50,.30)))]
        for i in range(7):
            x=s*(w/2-W/2)+((i+.25)/7-.5)*W;[B(m,'cotton',.020,.020,.003,(x,-h/2+h*.20+dy,.0995),c) for dy,c in((-.035,(.70,.34,.18)),(.0,(.42,.50,.30)),(.035,(.70,.34,.18)))]
    return m
def cblocks():   # a wooden train and blocks
    m=M();C=[(.72,.22,.16),(.30,.46,.34),(.92,.68,.28),(.28,.40,.52)];x=-.26
    for i in range(4):
        BW(m,'oak',.12,.022,.075,(x,.035,0),(1.1,.85,.6),r=.004);[cy(m,'oak',.020,.012,(x+a,.020,z*.040-.006),(.75,.5,.32),n=16,rx=pi/2) for a in(-.035,.035) for z in(-1,1)]
        if i==0:cy(m,'matte',.026,.075,(x+.055,.075,0),C[0],n=20,rz=pi/2);BW(m,'matte',.045,.075,.065,(x-.035,.083,0),C[1],r=.004);cy(m,'matte',.009,.035,(x+.035,.095,0),C[2],n=12);BW(m,'matte',.055,.010,.075,(x-.035,.125,0),C[0],r=.003)
        elif i<3:[BW(m,'matte',.032,.032,.032,(x-.036+.036*j,.063,(-.017,.017)[k]),C[(i+j+k)%4],r=.003) for j in range(3) for k in(0,1)]
        else:cy(m,'matte',.026,.10,(x+.05,.073,0),C[3],n=20,rz=pi/2)
        if i<3:T(m,'black',[(x+(-.06 if i else .06)*0+.06,.035,0),(x+.09,.035,0)],.004,6)
        x+=.15
    m2=M();return m
def cmedc():   # oak medicine cabinet with a mirror
    m=M();C=FUM;w,h,d=.50,.66,.15;X(m,'oak',w,h,d,(0,0,d/2),C);BW(m,'oak',w+.06,.026,d+.04,(0,h/2+.012,d/2+.01),C,r=.005);BW(m,'oak',w+.03,.022,d+.02,(0,-h/2-.01,d/2+.01),C,r=.005);[BW(m,'oak',.055,h-.02,.02,(s*(w/2-.0275),0,d+.008),C) for s in(-1,1)];[BW(m,'oak',w-.11,.055,.02,(0,s*(h/2-.0375),d+.008),C) for s in(-1,1)];B(m,'mirror',w-.10,h-.12,.004,(0,0,d+.006));pin(m,w/2-.03,-.05,d+.020,.6,C=COP);T(m,'brass',[(-.20,-h/2-.05,.02),(-.20,-h/2-.05,.07),(.20,-h/2-.05,.07),(.20,-h/2-.05,.02)],.007,8,COP);return m
def cbvan():   # bath stand with a hammered copper basin
    m=M();C=FUM;w,d=.86,.54;[pst(m,x*(w/2-.03),z*(d/2-.03),.82,.058) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.05,.50,d-.06,(0,.55,0),C);[door(m,.36,.44,(s*.19,.56,d/2-.022),C) for s in(-1,1)];[pin(m,s*.04,.58,d/2-.004,C=COP) for s in(-1,1)];BW(m,'oak',w-.06,.022,d-.08,(0,.14,0),C);BW(m,'stone',w+.04,.030,d+.04,(0,.835,0),(.62,.66,.60),r=.006);gtile(m,w+.02,.012,.90,8,1,z0=0,h=.001) if False else vtile(m,w,.10,(0,.90,-d/2+.008),9,1)
    chammer(m,[(0,.850),(.10,.850),(.17,.90),(.20,.965),(.205,.97),(.193,.968),(.16,.905),(.09,.866),(0,.862)],(0,0,.03));T(m,'brass',[(0,.85,-.19),(0,1.08,-.19),(0,1.14,-.15),(0,1.13,-.07),(0,1.09,-.05)],.012,12,HMC,k=6);[(cy(m,'brass',.013,.045,(s*.10,.85,-.19),HMC,n=14),B(m,'brass',.055,.008,.012,(s*.10,.90,-.19),HMC)) for s in(-1,1)]
    [cush(m,.30,.055,.22,(-.18,.18+.058*i,0),'terry') for i in range(3)];return m
def cdogw():   # a blossoming branch in a green matte vase
    m=M();C=(.24,.36,.20);L(m,'plas',[(0,0),(.05,0),(.085,.05),(.09,.11),(.06,.19),(.035,.23),(.045,.255),(.038,.255),(.028,.23),(0,.2)],C=C,n=40,sm=4);g=rnd(12);BR=(.20,.13,.09)
    for a,l,b in((.3,.55,.35),(2.2,.62,.28),(4.0,.48,.45),(5.2,.40,.5)):
        p=[np.array((0,.22,0))];dr=np.array((np.cos(a)*b,1,np.sin(a)*b));dr/=np.linalg.norm(dr)
        for i in range(5):p.append(p[-1]+dr*l/5+g.normal(0,.012,3))
        T(m,'matte',[tuple(q) for q in p],.005,6,BR,k=3)
        for q in p[2:]:
            for _ in range(3):
                e=q+g.normal(0,.055,3)+np.array((0,.03,0));T(m,'matte',[tuple(q),tuple(e)],.0022,5,BR);o=M();t0=g.rand()*6
                for k in range(4):t=t0+k*pi/2;S(o,'petal',.016,(.017*np.cos(t),.003,.017*np.sin(t)),(1.0,.95,.90) if g.rand()>.25 else (.95,.72,.72),sy=.22,n=8)
                S(o,'petal',.006,(0,.006,0),(.62,.62,.22),n=7);m.merge(o,tuple(e),rx=g.uniform(-.7,.7),rz=g.uniform(-.7,.7))
    return m
def cteap():   # brown pottery teapot and cups on an oak tray
    m=M();C=(.40,.24,.14);BW(m,'oak',.46,.014,.30,(0,.010,0),FUM,r=.004,uvrot=True);[BW(m,'oak',.46,.028,.012,(0,.020,s*.147),FUM) for s in(-1,1)];[BW(m,'oak',.012,.05,.30,(s*.226,.03,0),FUM,r=.004) for s in(-1,1)];o=(-.09,.017,0)
    L(m,'gloss',[(0,0),(.05,0),(.075,.03),(.08,.065),(.062,.10),(.035,.112),(0,.115)],o,C,n=36,sm=4);S(m,'gloss',.012,(-.09,.142,0),C,n=12);T(m,'gloss',[(-.02,.065,0),(.015,.09,0),(.03,.125,0)],.012,10,C,k=5);T(m,'gloss',[(-.155,.11,0),(-.205,.12,0),(-.21,.07,0),(-.165,.05,0)],.008,9,C,k=6)
    for x,z in((.09,-.07),(.15,.05),(.05,.08)):L(m,'gloss',[(0,0),(.022,0),(.034,.02),(.037,.05),(.033,.05),(.029,.022),(0,.012)],(x,.017,z),(.30,.42,.32),n=24)
    return m
CPL=['#e4d6b8','#8f9a7a','#b9774a','#6e3b22','#3c4a44']
add12('Craftsman','Kitchen',[('crang','Enamel gas range on legs','stove oven cooker antique kitchen green cream',crange),('hoosr','Hoosier kitchen cabinet','baking pantry hutch flour bin oak',hoosier,OILC)])
add12('Craftsman','Tables',[('nookc','Breakfast nook','built in table benches kitchen dining booth oak',nook,OILC),('cdesk','Drop-front desk','secretary writing office study oak bookshelf',dropd,OILC),('cvanm','Mission dressing table','vanity mirror makeup bedroom oak',cvan,OILC),('ccoft','Mission coffee table','living low oak magazines',ccof,OILC)])
add12('Craftsman','Storage',[('cchin','Art-glass china cabinet','hutch dishes dining oak display',cchina,OILC),('cward','Mission wardrobe','armoire closet clothes bedroom oak copper',cward,OILC),('cches','Blanket chest with leather cushion','trunk bench bedroom hall oak cedar',cchest,OILC),('cmags','Magazine stand','rack bookshelf oak slats living',cmag,OILC),('cumbs','Oak umbrella stand','entry hall umbrellas',cumbr,OILC)])
add12('Craftsman','Seating',[('cfots','Mission footstool','ottoman leather oak living',cfoots,SAD),('cwins','Window seat with drawers','bench bay window storage oak cushions living',cwinds,FA)])
add12('Craftsman','Seating',[('cswin','Oak porch swing','porch bench hanging chains patio outdoor',cswing,OILC)],'c')
add12('Craftsman','Wall art',[('coakm','Wide oak mirror with hooks','entry hall looking glass copper',coakmr),('ctilf','Framed landscape tile','art pottery trees picture',ctilef)],'w')
add12('Craftsman','Little things',[('cbowl','Hammered copper bowl','metal decor dining',cbowl),('ccsti','Copper candlesticks','candles mantel dining',ccand),('cbkin','Copper bookends','books shelf office',cbkend),('cfirt','Andirons, logs and fire tools','fireplace hearth iron',cfirt),('cradi','Cathedral radio','wireless antique tabletop music',cradio)])
add12('Craftsman','Soft things',[('cpilg','Ginkgo leaf pillow','cushion throw linen embroidered sofa',cpil,CPL)])
add12('Craftsman','Soft things',[('ccurt','Stencilled linen curtains','drapes window oak rod living',ccurt,CPL)],'w')
add12('Craftsman','Kids',[('ctrai','Wooden toy train','toys play blocks engine cars',cblocks)])
add12('Craftsman','Bathroom',[('cbvan','Bath stand with copper basin','vanity sink washbasin oak',cbvan,OILC)])
add12('Craftsman','Bathroom',[('cmedc','Oak medicine cabinet','mirror towel bar wall',cmedc,OILC)],'w')
add12('Craftsman','Plants',[('cdogw','Dogwood branches in a green vase','flowers blossom spring',cdogw)])
add12('Craftsman','Dishes',[('cteap','Brown teapot on an oak tray','tea cups pottery kitchen',cteap)])
