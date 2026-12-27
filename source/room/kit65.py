"""For the underground house: windows that are screens, a sky that is a lamp, and the machines and shelves that let people live below a lawn (kit2's namespace, after kit64). Our own designs."""
K65=len(KIT12);STL,DK,WHT5=(.72,.73,.75),(.055,.058,.062),(.86,.86,.84);LFG=((.16,.42,.08),(.24,.52,.12),(.34,.09,.14))
def _scr(p,W=2.0,H_=1.14):
    def f():
        m=M();quad(m,'pic_'+p,W,H_,(0,0,.030),uv=1);b0(m,'black',W+.02,H_+.02,.022,0,0,.014,DK,r=.004)
        for s in(-1,1):b0(m,'gloss',W+.18,.09,.075,0,s*(H_/2+.045),.038,WHT5,r=.008);b0(m,'gloss',.09,H_,.075,s*(W/2+.045),0,.038,WHT5,r=.008);b0(m,'gloss',.03,H_,.035,s*W/6,0,.045,WHT5,r=.004)
        b0(m,'gloss',W+.30,.035,.16,0,-H_/2-.105,.08,WHT5,r=.008);return m
    return f
def bk_sky():   # a ceiling panel that looks like open sky
    m=M();W,D_=1.7,.95;o=M();quad(o,'pic_vsky',W,D_,(0,0,0),uv=1);m.merge(o,(0,-.052,0),rx=pi/2)
    for s in(-1,1):b0(m,'gloss',W+.14,.075,.07,0,-.038,s*(D_/2+.035),WHT5,r=.008);b0(m,'gloss',.07,.075,D_,s*(W/2+.035),-.038,0,WHT5,r=.008)
    b0(m,'gloss',W,.02,D_,0,-.012,0,WHT5,r=.003);return m
def _leaf(m,x,y,z,C,R,s=1.):
    for i in range(7):
        a=i*2.4;t=.35+.65*(i%3)/2;l=.075*s*(1.15-.2*t);P=[]
        for u in(0,.5,1.):r=l*u;P.append([(x+np.cos(a+q)*r*(1 if q==0 else 1),y+l*(.25+.9*(1-t))*u+(-.012*s if abs(q)<.01 else 0),z+np.sin(a+q)*r) for q in(-.55,0,.55)])
        P=np.array(P);sheet7(m,'gloss',P,np.array(C)*(.8+.35*R.rand()),.003)
def bk_gro():   # shelves of lettuce and herbs growing in water under pink light
    m=M();R=np.random.RandomState(4);W,D_=1.3,.52
    for x in(-W/2,W/2):
        for z in(-D_/2,D_/2):b0(m,'steel',.035,2.0,.035,x,1.0,z,STL,r=.004)
    for k in range(4):
        y=.16+.48*k;b0(m,'gloss',W,.075,D_-.02,0,y,0,WHT5,r=.012);b0(m,'black',W-.05,.004,D_-.07,0,y+.0385,0,(.05,.09,.08),r=.002)
        if k<4:[b0(m,'neon',W-.10,.014,.022,0,y+.44,z,(1.,.36,.78),r=.004) for z in(-.12,.12)];b0(m,'gloss',W,.020,D_-.12,0,y+.458,0,WHT5,r=.004)
        for i in range(7):
            for j in range(2):_leaf(m,-W/2+.13+i*(W-.26)/6,y+.045,-.12+.24*j,LFG[(k+i//3)%3],R,1.05 if (k+j)%2 else .82)
    cY(m,'gloss',.028,1.85,W/2+.05,.10,-.12,WHT5,n=12);[cX(m,'gloss',.016,.08,W/2+.02,.16+.48*k,-.12,WHT5,n=8) for k in range(4)];return m
def bk_air():   # the machine that cleans the air: round filters behind windows, a fan housing, ducts, a crank for when the power is out
    m=M();b0(m,'gloss',1.10,1.62,.55,0,.85,0,(.30,.42,.40),r=.02);b0(m,'black',1.04,.05,.50,0,.025,0,DK,r=.004)
    for x in(-.27,.27):
        q=M();cY(q,'steel',.225,.03,0,0,0,STL,n=30);cY(q,'black',.185,.006,0,.028,0,DK,n=28);[cY(q,'gloss',.17-.034*k,.008+.0012*k,0,.030,0,(.90,.88,.80) if k%2==0 else (.62,.60,.54),n=24) for k in range(5)];m.merge(q,(x,1.20,.272),rx=pi/2)
    b0(m,'gloss',.50,.34,.02,-.22,.52,.280,(.82,.83,.80),r=.008);[b0(m,'black',.44,.010,.012,-.22,.40+.045*k,.292,DK,r=.002) for k in range(6)]
    q=M();cY(q,'steel',.07,.05,0,0,0,STL,n=20);m.merge(q,(.30,.52,.275),rx=pi/2);T(m,'steel',[(.30,.52,.34),(.30,.68,.35),(.30,.69,.35)],.014,8,STL,k=1);cZ(m,'gloss',.022,.10,.30,.68,.35,(.55,.06,.05),n=12)
    for i,c in enumerate(((.2,1.,.4),(.2,1.,.4),(1.,.75,.2))):cZ(m,'neon',.012,.012,.15+.06*i,.80,.275,c,n=10)
    q=M();cY(q,'steel',.055,.02,0,0,0,STL,n=20);cY(q,'gloss',.046,.004,0,.019,0,WHT5,n=18);b0(q,'gloss',.004,.003,.036,.01,.024,-.008,(.6,.05,.04),r=.001);m.merge(q,(.42,.86,.275),rx=pi/2)
    for x in(-.28,.28):cY(m,'alu',.13,.52,x,1.64,-.02,STL,n=22);[ring(m,'alu',.134,.008,(x,1.72+.13*k,-.02),STL,n=22,q=6) for k in range(4)]
    return m
def bk_wat():   # three tall tanks of drinking water, joined by pipes, with a gauge
    m=M();b0(m,'black',1.86,.06,.66,0,.03,0,DK,r=.006)
    for i in(-1,0,1):
        x=i*.60;L(m,'gloss',[(0,.06),(.24,.06),(.272,.10),(.272,1.44),(.22,1.56),(.09,1.62),(0,1.62)],(x,0,0),(.09,.27,.46),n=30);[ring(m,'gloss',.274,.010,(x,y,0),(.07,.22,.40),n=30,q=6) for y in(.42,.80,1.18)];cY(m,'steel',.045,.07,x,1.61,0,STL,n=14);T(m,'steel',[(x,.20,.26),(x,.20,.36)],.018,8,STL)
        b0(m,'clear',.03,.95,.012,x+.10,.78,.262,(.9,.97,1.),r=.004);b0(m,'neon',.016,(.70,.55,.82)[i+1],.006,x+.10,.31+(.70,.55,.82)[i+1]/2,.268,(.35,.75,1.),r=.002)
    cX(m,'steel',.022,1.30,0,.20,.36,STL,n=10);cX(m,'steel',.022,1.22,0,1.70,0,STL,n=10);T(m,'steel',[(.64,.20,.36),(.80,.20,.36),(.84,.24,.36),(.84,.56,.36)],.022,9,STL,k=3);q=M();cY(q,'steel',.055,.02,0,0,0,STL,n=18);cY(q,'gloss',.046,.004,0,.019,0,WHT5,n=16);m.merge(q,(.84,.60,.35),rx=pi/2);T(m,'steel',[(.84,.40,.36),(.84,.40,.42),(.84,.33,.43)],.014,8,STL,k=3);b0(m,'gloss',.012,.012,.09,.84,.425,.40,(.6,.05,.04),r=.003);return m
def bk_bat():   # batteries that store the sun's power: a cabinet with a calm green light
    m=M()
    for i in(-1,1):b0(m,'gloss',.62,1.30,.20,i*.335,0,.11,WHT5,r=.03);b0(m,'gloss',.58,.006,.204,i*.335,-.34,.11,(.6,.6,.6),r=.001);b0(m,'neon',.34,.012,.006,i*.335,.50,.212,(.25,1.,.45),r=.002)
    b0(m,'gloss',.50,.36,.16,0,.90,.09,(.22,.24,.26),r=.02);b0(m,'black',.24,.13,.006,0,.94,.172,DK,r=.004);[b0(m,'neon',.022,h,.004,-.08+.032*k,.895+h/2,.176,(.25,1.,.45),r=.001) for k,h in enumerate((.03,.05,.045,.07,.085,.06))]
    [T(m,'steel',[(s*.16,.72,.06),(s*.16,.65,.06)],.016,8,STL) for s in(-1,1)];return m
def bk_fod():   # a tall steel shelf with food for a year: cans, jars, sacks, bottles; no labels
    m=M();R=np.random.RandomState(9);W,D_=1.25,.45
    for x in(-W/2,W/2):
        for z in(-D_/2,D_/2):b0(m,'steel',.035,2.1,.035,x,1.05,z,STL,r=.004)
    for k in range(5):b0(m,'steel',W+.03,.028,D_+.03,0,.10+.46*k,0,STL,r=.004)
    C=((.55,.09,.06),(.12,.34,.18),(.75,.52,.10),(.14,.24,.44),(.60,.30,.10))
    for i in range(9):
        for j in range(3):
            for v in range(2 if (i+j)%4 else 1):x,z,y=-W/2+.10+i*.131,-.14+.13*j,1.036+.118*v;cY(m,'steel',.042,.112,x,y,z,STL,n=9);cY(m,'gloss',.0428,.082,x,y+.015,z,C[i//2%5],n=9)
    for i in range(8):
        for j in range(2):x,z=-W/2+.11+i*.147,-.10+.18*j;c=((.55,.10,.05),(.60,.36,.07),(.20,.28,.07),(.70,.62,.46))[i//2%4];cY(m,'gloss',.048,.115,x,1.502,z,c,n=10);L(m,'clear',[(.052,0),(.054,.12),(.040,.155)],(x,1.496,z),(.95,.98,1.),n=10);cY(m,'brass',.043,.016,x,1.648,z,(.85,.72,.42),n=10)
    for i in range(3):BW(m,'canvas',.36,.27,.36,(-.42+.42*i,.262,0),((.80,.70,.52),(.86,.80,.68),(.74,.62,.44))[i],r=.09,puff=.03,seg=.12);T(m,'jute',[(-.42+.42*i-.05,.40,.02),(-.42+.42*i,.43,0),(-.42+.42*i+.05,.40,.02)],.008,6,(.6,.45,.25),k=3)
    for i in range(6):
        for j in range(2):x,z=-W/2+.13+i*.198,-.10+.20*j;L(m,'clear',[(0,0),(.072,0),(.074,.21),(.028,.28),(.026,.31)],(x,.578,z),(.72,.88,1.),n=11);cY(m,'gloss',.028,.022,x,.885,z,(.12,.32,.60),n=12)
    [b0(m,'gloss',.17,.20,.34,-.50+.20*i,1.956+.10,0,C[(i*2+1)%5],r=.02) for i in range(6)];return m
def bk_pod():   # two sleeping pods, one above the other, each with its own light, shelf and curtain
    m=M();W,D_=2.12,1.10;b0(m,'gloss',W+.10,.10,D_,0,.05,0,DK,r=.01)
    for k in(0,1):
        y=.10+1.08*k;b0(m,'gloss',W+.10,.06,D_,0,y+.03,0,WHT5,r=.01);b0(m,'gloss',W+.10,.98,.05,0,y+.55,-D_/2+.025,WHT5,r=.01);[b0(m,'gloss',.05,.98,D_-.05,s*(W/2+.025),y+.55,.025,WHT5,r=.01) for s in(-1,1)]
        BW(m,'cotton',W-.06,.15,D_-.12,(0,y+.145,-.005),(.88,.87,.84),r=.05,puff=.01,seg=.30);BW(m,'cotton',.34,.11,.62,(-W/2+.24,y+.27,-.02),(.92,.92,.90),r=.05,puff=.03,seg=.13);BW(m,'wool',1.25,.07,D_-.10,(.40,y+.235,.0),((.12,.30,.36),(.62,.30,.10))[k],r=.03,puff=.012,seg=.22)
        b0(m,'neon',W-.10,.018,.018,0,y+.985,-D_/2+.075,(1.,.80,.55),r=.004);b0(m,'oak',.55,.022,.13,-.35,y+.62,-D_/2+.115,(1,1,1),r=.004);b0(m,'gloss',W+.10,.07,.05,0,y+1.045,D_/2-.025,WHT5,r=.01);b0(m,'gloss',W+.10,.17,.045,0,y+.11,D_/2-.02,WHT5,r=.012)
        n=13;Z=[D_/2-.055+.018*np.sin(i*1.9) for i in range(n)];P=np.array([[(W/2-.42+.40*i/(n-1),yy,Z[i]) for i in range(n)] for yy in(y+1.0,y+.20)]);sheet7(m,'linen',P,((.14,.34,.38),(.66,.34,.14))[k],.006)
    b0(m,'gloss',W+.10,.05,D_,0,2.285,0,WHT5,r=.01)
    for q in(0,1):cY(m,'steel',.016,2.0,W/2-.50-.36*q,.10,D_/2+.045,STL,n=10)
    [cX(m,'steel',.014,.36,W/2-.68,.32+.26*i,D_/2+.045,STL,n=9) for i in range(7)];[b0(m,'steel',.03,.03,.06,W/2-.50-.36*q,y,D_/2+.02,STL,r=.004) for q in(0,1) for y in(.16,1.20,2.05)];return m
def bk_aqu():   # an aquarium on a white cabinet: rocks, water plants, small bright fish
    m=M();R=np.random.RandomState(3);W=1.7;b0(m,'gloss',W,.72,.50,0,.38,0,WHT5,r=.012);[b0(m,'gloss',W/3-.012,.64,.012,(i-1)*W/3,.38,.254,(.90,.90,.88),r=.004) for i in range(3)];b0(m,'black',W+.02,.035,.52,0,.755,0,DK,r=.005);b0(m,'black',W+.02,.05,.52,0,1.475,0,DK,r=.006)
    y0=.775;b0(m,'gloss',W-.02,.68,.006,0,y0+.34,-.244,(.03,.16,.27),r=.001);b0(m,'soil',W-.03,.05,.48,0,y0+.025,0,(10.,8.4,6.2),r=.01);b0(m,'neon',W-.12,.012,.05,0,1.444,-.04,(.80,.95,1.),r=.003)
    for i in range(9):S(m,'gloss',.05+.055*R.rand(),(-.72+.18*i+.05*R.rand(),y0+.055,-.12+.14*R.rand()),(.30+.1*R.rand(),.29,.27),sy=.75,n=9)
    for i in range(26):
        x,z=R.uniform(-.80,.80),R.uniform(-.21,.10);h=R.uniform(.20,.52);T(m,'gloss',[(x,y0+.04,z),(x+.02*np.sin(i),y0+h*.5,z+.01),(x+.04*np.sin(i*1.7),y0+h,z)],.007,5,((.10,.42,.12),(.24,.52,.14),(.44,.13,.14))[i%3],k=3)
    for i in range(17):
        x,yy,z=R.uniform(-.74,.74),y0+R.uniform(.16,.60),R.uniform(-.14,.19);s=1 if R.rand()>.5 else -1;c=((1.,.42,.05),(.12,.45,1.),(1.,.82,.10),(.95,.20,.28))[i%4];l=R.uniform(.75,1.3);o=M();S(o,'gloss',.030,(0,0,0),c,sx=1.35,sy=.85,n=10);m.merge(o,(x,yy,z),k=l);pb9(m,'gloss',.026*l,.040*l,.004,x-s*.048*l,yy,z,c);[S(m,'black',.0045*l,(x+s*.028*l,yy+.006*l,z+e*.020*l),DK,n=5) for e in(-1,1)]
    for z in(-.252,.252):b0(m,'clear',W,.68,.008,0,y0+.345,z,(.86,.96,1.),r=.002)
    [b0(m,'clear',.008,.68,.50,s*(W/2-.004),y0+.345,0,(.86,.96,1.),r=.002) for s in(-1,1)];return m
def bk_per():   # periscope: look out over the lawn without going upstairs
    m=M();cY(m,'brass',.055,1.05,0,-1.05,0,(.85,.70,.38),n=22);cY(m,'steel',.09,.05,0,-.05,0,STL,n=24);[ring(m,'brass',.058,.007,(0,y,0),(.7,.55,.28),n=22,q=6) for y in(-.25,-.60,-.95)];cY(m,'gloss',.085,.26,0,-1.30,0,DK,n=24);b0(m,'gloss',.17,.11,.10,0,-1.17,.09,DK,r=.02);[cZ(m,'black',.026,.05,s*.035,-1.17,.13,DK,n=14) or cZ(m,'clear',.020,.006,s*.035,-1.17,.178,(.6,.8,1.),n=12) for s in(-1,1)]
    for s in(-1,1):T(m,'brass',[(s*.07,-1.24,0),(s*.25,-1.24,0)],.012,8,(.85,.70,.38));q=M();cY(q,'gloss',.018,.13,0,-.065,0,DK,n=12);m.merge(q,(s*.25,-1.24,0),rx=pi/2)
    return m
def bk_rec():   # two reclining movie seats with an armrest for drinks between them
    m=M();C=(.32,.045,.055)
    for s in(-1,1):
        x=s*.40;BW(m,'velvet',.60,.20,.62,(x,.34,.06),C,r=.06,puff=.02,seg=.10);o=M();BW(o,'velvet',.60,.74,.17,(0,.37,0),C,r=.07,puff=.02,seg=.10);BW(o,'velvet',.46,.20,.11,(0,.62,.07),C,r=.05,puff=.02,seg=.08);m.merge(o,(x,.42,-.24),rx=-.34);o=M();BW(o,'velvet',.56,.12,.46,(0,0,.23),C,r=.05,puff=.015,seg=.10);m.merge(o,(x,.32,.36),rx=.30);BW(m,'velvet',.19,.56,.86,(s*.79,.32,-.02),C,r=.05,puff=.01,seg=.10)
    BW(m,'velvet',.19,.56,.86,(0,.32,-.02),C,r=.05,puff=.01,seg=.10);[cY(m,'black',.043,.006,0,.602,z,DK,n=16) or ring(m,'steel',.045,.005,(0,.608,z),STL,n=18,q=6) for z in(.12,.27)];b0(m,'gloss',1.66,.06,.80,0,.05,-.02,DK,r=.01);b0(m,'neon',1.5,.010,.010,0,.085,.375,(.45,.60,1.),r=.002);return m
_k='bunker underground shelter';_s='Underground'
add12(_s,'Electronics',[('bk_sc1','Screen window with a view of the sea','fake window tv view '+_k,_scr('vsea')),('bk_sc2','Screen window with a view of a forest','fake window tv view '+_k,_scr('vfor')),('bk_sc3','Screen window with a view of a meadow','fake window tv view '+_k,_scr('vhil')),('bk_sc4','Screen window with a view of a garden','fake window tv view '+_k,_scr('vgar'))],'w')
add12(_s,'Lamps',[('bk_sky','Ceiling light that looks like the sky','skylight panel '+_k,bk_sky)],'c')
add12(_s,'Garden',[('bk_gro','Lettuce growing under pink light','hydroponic vegetables herbs indoor farm '+_k,bk_gro)])
add12(_s,'Heating and cooling',[('bk_air','Air cleaning machine with a crank','filter ventilation mechanical '+_k,bk_air),('bk_wat','Three tanks of drinking water','cistern plumbing mechanical '+_k,bk_wat)])
add12(_s,'Heating and cooling',[('bk_bat','Batteries for solar power','electric storage inverter wall '+_k,bk_bat)],'w')
add12(_s,'Storage',[('bk_fod','Steel shelf of food for a year','pantry cans jars supplies '+_k,bk_fod)])
add12(_s,'Beds',[('bk_pod','Two sleeping pods with a ladder','bunk bed capsule kids '+_k,bk_pod)])
add12(_s,'Little things',[('bk_aqu','Big aquarium with bright fish','fish tank pet '+_k,bk_aqu)])
add12(_s,'Electronics',[('bk_per','Periscope','submarine lookout spy '+_k,bk_per)],'c')
add12(_s,'Seating',[('bk_rec','Two reclining movie seats','cinema theater armchair '+_k,bk_rec)])
LAMP.update(bk_sky=(-.10,1.5),bk_gro=(1.3,.5),bk_aqu=(1.40,.45));KM65={};KIT2+=KIT12[K65:]
