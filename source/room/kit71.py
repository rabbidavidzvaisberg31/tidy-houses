"""For boats and for homes on wheels: engines, tanks, pumps and batteries; the furniture of a very modern yacht; the fittings of an ocean sailboat (kit2's namespace, after kit69). Our own designs, no makes."""
K71=len(KIT12);ST7,PS7,DK7,WH7=(.72,.73,.75),(.90,.91,.93),(.05,.053,.058),(.88,.88,.87);GR7,LG7=(.30,.31,.33),(.62,.63,.65);RD7,BL7,YL7,GN7=(.70,.07,.05),(.08,.24,.55),(.92,.68,.08),(.08,.42,.18);OW7=(.86,.85,.82);AMB,ICE=(1.,.80,.52),(.72,.90,1.)
def _hs(m,P,r=.018,C=DK7,mat='black',k=5):T(m,mat,P,r,9,C,k=k)   # a hose
def _cl(m,x,y,z,r,ax='y'):(cY if ax=='y' else cX if ax=='x' else cZ)(m,'steel',r,.012,x,y,z,ST7,n=18)   # a hose clip
def _tg(m,x,y,z,w,h,C=WH7,n=3):   # a label facing forward
    pb9(m,'card',w,h,.0015,x,y,z,C);[pb9(m,'card',w*(.78-.14*(i%3)),h*.07,.001,x-w*.03*(i%3),y+h*(.30-.22*i),z+.0012,DK7) for i in range(n)]
def _dl(m,x,y,z,r=.032,C=WH7,a=.7):   # a round gauge facing forward
    cZ(m,'steel',r,.022,x,y,z,ST7,n=22);cZ(m,'card',r*.86,.002,x,y,z+.0215,C,n=22);o=M();pb9(o,'card',.004,r*.7,.001,0,r*.3,0,RD7);m.merge(o,(x,y,z+.0245),rz=a)
def _vl(m,x,y,z,C=RD7,s=1):cZ(m,'steel',.017*s,.05*s,x,y,z-.025*s,ST7,n=12);b8(m,'gloss',.085*s,.016*s,.012*s,x+.030*s,y,z+.032*s,C,r=.004)   # a lever valve
def _bolt(m,x,y,z,r=.007):cZ(m,'steel',r,.006,x,y,z,ST7,n=6)
# ---------- engine rooms
def my_dsl():   # a modern marine diesel: silver block on rubber feet, a smooth cover on top, a dark belt guard, the gearbox and the start of the shaft behind
    m=M();C=(.66,.68,.70)
    for s in(-1,1):b8(m,'gloss',.10,.13,1.50,s*.34,.065,-.05,WH7,r=.01);[(b8(m,'black',.12,.07,.14,s*.33,.165,z,DK7,r=.02),b8(m,'steel',.16,.02,.12,s*.29,.21,z,ST7)) for z in(-.52,.42)]
    b8(m,'enamel',.46,.30,1.02,0,.37,.02,C,r=.02);b8(m,'enamel',.36,.14,.94,0,.17,.02,(.40,.41,.43),r=.02);b8(m,'enamel',.40,.20,1.00,0,.61,.02,C,r=.02)
    o=M();n=9;P=np.array([[(-.24+.48*u,.10*np.sin(pi*(.14+.72*u))+.03,-.52+1.04*v) for u in np.linspace(0,1,n)] for v in(0,1)]);sheet7(o,'gloss',P,DK7,.012);[sheet7(o,'gloss',np.array([[(p[0],p[1],p[2]) for p in P[k]],[(p[0],0,p[2]) for p in P[k]]]),DK7,.01) for k in(0,1)];m.merge(o,(0,.70,.02))
    [b8(m,'steel',.02,.012,.84,s*.10,.825,.02,PS7,r=.004) for s in(-1,1)]
    for i in range(6):T(m,'steel',[(.20,.66,-.40+.17*i),(.30,.64,-.40+.17*i),(.31,.52,-.40+.17*i)],.022,9,ST7,k=3);cX(m,'steel',.028,.05,-.23,.50,-.40+.17*i,ST7,n=12)
    cX(m,'steel',.05,.05,.31,.48,.02,ST7);T(m,'steel',[(.31,.52,-.46),(.31,.50,.0),(.31,.52,.50)],.045,12,(.60,.55,.50),k=3)   # exhaust
    cZ(m,'steel',.115,.20,.27,.74,-.34,PS7,n=26);cZ(m,'steel',.07,.10,.27,.74,-.14,ST7,n=20);cZ(m,'gloss',.09,.14,.27,.74,-.56,DK7,n=22)   # turbo, air filter
    cZ(m,'steel',.075,.62,-.30,.66,-.30,PS7,n=22);[_cl(m,-.30,.66,z,.080,'z') for z in(-.26,.26)]   # cooler
    b8(m,'gloss',.44,.50,.07,0,.46,.565,DK7,r=.02);[cZ(m,'steel',r,.014,x,y,.60,ST7,n=24) for x,y,r in((0,.36,.11),(.12,.60,.055),(-.12,.62,.05))]
    for i in range(3):cY(m,'gloss',.048,.17,-.33,.34,.20+.115*i,(WH7,WH7,BL7)[i],n=18);cY(m,'black',.040,.03,-.33,.50,.20+.115*i,DK7,n=16)
    cZ(m,'enamel',.20,.12,0,.40,-.62,C,n=28);b8(m,'enamel',.30,.36,.30,0,.36,-.76,C,r=.02);cZ(m,'steel',.10,.05,0,.28,-.95,ST7,n=20);cZ(m,'steel',.034,.30,0,.28,-1.20,PS7,n=14);cZ(m,'black',.06,.09,0,.28,-1.10,DK7,n=16)
    _hs(m,[(-.20,.30,-.5),(-.42,.22,-.4),(-.42,.12,.1),(-.40,.02,.4)],.022);_hs(m,[(.20,.30,.4),(.42,.26,.30),(.42,.12,.0),(.42,.02,-.3)],.016,RD7,'gloss')
    b8(m,'gloss',.16,.12,.05,0,.72,.60,GR7,r=.01);pb9(m,'neon',.10,.06,.002,0,.72,.626,(.10,.34,.42));_tg(m,-.12,.44,.602,.08,.05);return m
def my_gen():   # a generator in its sound-deadening case
    m=M();b8(m,'gloss',.62,.62,1.02,0,.41,0,WH7,r=.03);b8(m,'black',.56,.05,.94,0,.075,0,DK7);[b8(m,'black',.09,.05,.12,s*.24,.025,z,DK7,r=.01) for s in(-1,1) for z in(-.38,.38)]
    [b8(m,'gloss',.012,.50,.46,s*.313,.42,q*.245,(.80,.80,.79),r=.004) for s in(-1,1) for q in(-1,1)];[b8(m,'steel',.02,.05,.018,s*.322,.60,q*.245,ST7) for s in(-1,1) for q in(-1,1)]
    b8(m,'gloss',.50,.40,.012,0,.44,.514,(.80,.80,.79),r=.004);b8(m,'black',.24,.15,.012,-.08,.54,.522,DK7,r=.008);pb9(m,'neon',.12,.07,.002,-.11,.55,.5295,(.12,.45,.38));[cZ(m,'gloss',.011,.006,.0,.575-.035*i,.528,(GN7,YL7,RD7)[i],n=10) for i in range(3)]
    [pb9(m,'black',.22,.008,.004,.0,.30+.022*i,.522,DK7) for i in range(6)];_tg(m,.17,.58,.521,.08,.06,YL7)
    _hs(m,[(-.20,.20,-.51),(-.20,.18,-.62),(-.24,.03,-.66)],.026);_hs(m,[(.0,.24,-.51),(.0,.22,-.60),(.04,.03,-.66)],.018,BL7,'gloss');_hs(m,[(.20,.26,-.51),(.20,.26,-.60),(.25,.03,-.64)],.012,RD7,'gloss');return m
def my_ful():   # a fuel tank of welded aluminum
    m=M();W,H_,D_=1.10,.62,.62;b8(m,'alu',W,H_,D_,0,.09+H_/2,0,(.80,.81,.83),r=.012);[b8(m,'black',.08,.09,D_+.02,s*.38,.045,0,DK7,r=.01) for s in(-1,1)]
    for x in(-.18,.18):b8(m,'alu',.012,H_-.03,.006,x,.09+H_/2,D_/2+.002,(.66,.67,.69));b8(m,'alu',.012,.006,D_-.03,x,.09+H_+.002,0,(.66,.67,.69))
    for s in(-1,1):b8(m,'steel',.035,.012,D_+.03,s*.38,.09+H_+.006,0,ST7);b8(m,'steel',.035,H_+.02,.010,s*.38,.09+H_/2,D_/2+.008,ST7)
    y=.09+H_;cY(m,'alu',.09,.012,0,y,0,(.72,.73,.75),n=24);[cY(m,'steel',.007,.012,np.cos(a)*.07,y+.010,np.sin(a)*.07,ST7,n=6) for a in np.arange(0,6.2,1.05)];cY(m,'black',.035,.05,0,y+.01,0,DK7,n=18);T(m,'gloss',[(0,y+.05,0),(.08,y+.09,-.05),(.26,y+.02,-.24)],.004,5,RD7,k=3)
    cY(m,'steel',.030,.07,-.30,y,.05,ST7,n=16);_hs(m,[(-.30,y+.06,.05),(-.30,y+.22,.02),(-.34,y+.26,-.18),(-.36,y+.26,-.33)],.027);_cl(m,-.30,y+.08,.05,.031)
    cY(m,'brass',.012,.05,.28,y,.10,BRS,n=12);T(m,'steel',[(.28,y+.05,.10),(.28,y+.09,.16),(.28,y+.02,.33),(.28,.30,.34),(.38,.24,.37)],.008,8,RD7,k=4);cY(m,'gloss',.045,.13,.42,.20,.38,WH7,n=18);cY(m,'clear',.040,.06,.42,.14,.38,(.95,.75,.35),n=16);b8(m,'steel',.10,.03,.09,.42,.335,.36,ST7);_vl(m,.28,.42,.355,RD7,.8)
    _tg(m,-.02,.48,D_/2+.003,.16,.10,YL7);return m
def my_wat():   # a fresh water tank you can see the level in, with its pump and a small pressure tank on top
    m=M();W,H_,D_=1.0,.60,.60;C=(.62,.78,.90);b8(m,'plas',W,H_,D_,0,.07+H_/2,0,C,r=.022);[b8(m,'plas',.05,H_-.08,.016,-W/2+.14+.18*i,.07+H_/2,D_/2+.003,(.56,.72,.86),r=.008) for i in range(5)];b8(m,'gloss',W+.05,.07,D_+.05,0,.035,0,WH7,r=.01)
    [b8(m,'black',.04,.012,D_+.02,s*.30,.07+H_+.005,0,DK7) for s in(-1,1)];[b8(m,'black',.04,H_+.01,.008,s*.30,.07+H_/2,D_/2+.010,DK7) for s in(-1,1)];y=.07+H_
    cY(m,'gloss',.085,.03,-.18,y,-.05,WH7,n=24);cY(m,'gloss',.06,.02,-.18,y+.03,-.05,BL7,n=20)
    b8(m,'steel',.40,.012,.24,.20,y+.012,.05,ST7);cX(m,'gloss',.048,.20,.14,y+.08,.05,DK7,n=20);b8(m,'gloss',.09,.10,.10,.29,y+.075,.05,(.15,.16,.18),r=.01);cX(m,'gloss',.075,.17,.18,y+.20,-.14,BL7,n=24);S(m,'gloss',.075,(.265,y+.20,-.14),BL7,sy=1,n=18);S(m,'gloss',.075,(.095,y+.20,-.14),BL7,n=18);b8(m,'steel',.05,.13,.08,.18,y+.07,-.14,ST7)
    T(m,'gloss',[(.34,y+.08,.05),(.42,y+.08,.03),(.42,y+.16,-.10),(.36,y+.20,-.14),(.33,y+.20,-.14)],.011,8,RD7,k=4);T(m,'gloss',[(.29,y+.08,.10),(.29,y+.05,.24),(.29,y-.10,.325),(.29,.16,.325),(.29,.13,.30)],.012,8,BL7,k=4);_dl(m,.22,y+.17,.02,.026);_vl(m,.29,.36,.335,BL7,.8);_tg(m,-.03,.36,D_/2+.010,.15,.09,WH7);return m
def my_gry():   # gray water and black water: two tanks and the little treatment plant between their pipes
    m=M();y0=.06;b8(m,'gloss',1.62,.06,.62,0,.03,0,WH7,r=.01)
    for x,C,t in((-.52,(.50,.52,.54),0),(.52,(.085,.088,.095),1)):
        b8(m,'plas',.52,.52,.54,x,y0+.26,0,C,r=.022);[b8(m,'plas',.40,.03,.012,x,y0+.12+.12*i,.272,C,r=.006) for i in range(3)];cY(m,'gloss',.075,.03,x-.10,y0+.52,.08,WH7,n=22);cY(m,'gloss',.05,.018,x-.10,y0+.55,.08,(GR7,RD7)[t],n=18);_tg(m,x,y0+.41,.273,.16,.08,(WH7,YL7)[t])
        cY(m,'plas',.036,.10,x+.12,y0+.50,-.10,WH7,n=16)
    b8(m,'gloss',.40,.66,.40,0,y0+.33,-.04,WH7,r=.03);b8(m,'gloss',.34,.40,.012,0,y0+.30,.164,(.78,.79,.79),r=.004);b8(m,'black',.22,.12,.012,0,y0+.57,.164,DK7,r=.006);pb9(m,'neon',.12,.05,.002,-.02,y0+.575,.172,(.10,.42,.30));[cZ(m,'gloss',.009,.005,.075,y0+.595-.03*i,.170,(GN7,GN7,YL7)[i],n=8) for i in range(3)];cZ(m,'clear',.045,.012,-.08,y0+.36,.168,(.7,.85,.9),n=20);ring(m,'steel',.048,.006,(-.08,y0+.36,.176),ST7,n=20,rx=pi/2,q=5)
    T(m,'plas',[(-.40,y0+.60,-.10),(-.40,y0+.66,-.10),(-.10,y0+.70,-.10),(-.10,y0+.64,-.10)],.032,12,WH7,k=4);T(m,'plas',[(.64,y0+.58,-.10),(.62,y0+.70,-.10),(.12,y0+.72,-.10),(.10,y0+.64,-.10)],.032,12,(.20,.21,.22),k=4);[_cl(m,x,y0+.655,-.10,.036) for x in(-.10,.10)]
    T(m,'plas',[(0,y0+.12,-.24),(0,y0+.12,-.30),(.0,.10,-.33)],.026,10,WH7,k=2);T(m,'plas',[(.52,.14,.27),(.52,.12,.32),(.30,.10,.34),(.0,.10,.30),(0,.14,.16)],.024,10,(.20,.21,.22),k=5);return m
def my_mkr():   # a water maker: a pump pushes seawater through two long membranes, and drinking water comes out
    m=M();[b8(m,'steel',.03,.86,.03,s*.46,.43,z,ST7) for s in(-1,1) for z in(-.12,.12)];[b8(m,'steel',.95,.025,.025,0,y,z,ST7) for y in(.03,.40,.84) for z in(-.12,.12)]
    for y,z in((.56,.05),(.72,.05)):cX(m,'gloss',.055,.80,0,y,z,WH7,n=24);[cX(m,'steel',.060,.05,s*.40,y,z,PS7,n=22) for s in(-1,1)];[_cl(m,s*.25,y,z,.058,'x') for s in(-1,1)]
    T(m,'steel',[(.44,.56,.05),(.52,.58,.05),(.52,.70,.05),(.44,.72,.05)],.012,8,PS7,k=4)
    b8(m,'steel',.92,.012,.26,0,.055,0,ST7);cX(m,'gloss',.085,.26,-.24,.16,0,BL7,n=24);cX(m,'gloss',.05,.05,-.08,.16,0,DK7,n=18);b8(m,'steel',.15,.13,.14,.03,.15,0,PS7,r=.01);[cY(m,'steel',.013,.05,-.02+.05*i,.21,.03,ST7,n=8) for i in range(3)]
    T(m,'steel',[(.10,.15,.0),(.24,.15,.03),(.24,.34,.05),(-.52,.40,.05),(-.52,.56,.05),(-.44,.56,.05)],.012,8,PS7,k=4);[cY(m,'gloss',.055,.21,.28+.13*i,.11,-.02,(BL7,WH7)[i],n=20) for i in(0,1)];[cY(m,'gloss',.062,.04,.28+.13*i,.32,-.02,DK7,n=20) for i in(0,1)]
    b8(m,'gloss',.44,.22,.05,-.16,.40,.12,DK7,r=.01);_dl(m,-.29,.42,.146,.038);_dl(m,-.18,.42,.146,.038);cZ(m,'gloss',.02,.02,-.06,.44,.146,GN7,n=12);cY(m,'clear',.016,.14,.01,.33,.16,(.7,.85,.95),n=12);cY(m,'neon',.007,.05,.01,.34,.16,(.2,.5,.9),n=8);T(m,'gloss',[(.0,.49,.15),(.10,.52,.14),(.30,.47,.13),(.42,.30,.12),(.46,.05,.18)],.008,7,BL7,k=5);return m
def _inv(m,x,y,z,C=BL7,w=.30,h=.40):   # an inverter and charger: a finned box
    b8(m,'gloss',w,h,.15,x,y,z,C,r=.012);[pb9(m,'alu',.008,h-.05,.03,x-w/2+.03+(w-.06)*i/9,y,z+.085,LG7) for i in range(10)];b8(m,'gloss',w*.8,h*.24,.02,x,y+h*.24,z+.096,WH7,r=.004);pb9(m,'neon',w*.34,h*.10,.002,x-w*.12,y+h*.25,z+.108,(.12,.40,.55));[cZ(m,'gloss',.007,.004,x+w*.15+.026*i,y+h*.25,z+.106,(GN7,YL7,RD7)[i],n=8) for i in range(3)]
def my_bat():   # a bank of batteries in a tray, the inverter above it
    m=M();b8(m,'gloss',1.20,.06,.40,0,.03,.02,WH7,r=.01)
    for i in range(4):
        x=-.435+.29*i;b8(m,'gloss',.26,.25,.32,x,.19,.02,(.10,.15,.24),r=.012);b8(m,'gloss',.255,.03,.315,x,.318,.02,DK7,r=.006);[cY(m,'steel',.014,.025,x+s*.08,.332,.10,ST7,n=10) for s in(-1,1)];[b8(m,'gloss',.05,.02,.04,x+s*.08,.350,.10,(RD7,DK7)[s>0],r=.006) for s in(-1,1)];_tg(m,x,.21,.182,.13,.09,WH7)
        if i<3:T(m,'gloss',[(x+.08,.355,.10),(x+.145,.39,.10),(x+.21,.355,.10)],.010,7,(RD7,DK7)[i%2],k=3)
    b8(m,'gloss',1.20,1.02,.02,0,.55,-.17,WH7,r=.006);_inv(m,-.34,.82,-.08);b8(m,'gloss',.26,.24,.07,.10,.90,-.125,DK7,r=.01);pb9(m,'neon',.18,.10,.002,.10,.93,-.0885,(.10,.36,.30));cZ(m,'gloss',.045,.05,.44,.90,-.16,RD7,n=20);b8(m,'gloss',.022,.075,.022,.44,.90,-.10,RD7,r=.006);[b8(m,'gloss',.16,.05,.04,.42,.62+.075*k,-.14,(WH7,GR7)[k%2],r=.006) for k in range(2)]
    T(m,'gloss',[(-.515,.36,.10),(-.56,.46,.02),(-.48,.54,-.12),(-.44,.63,-.09)],.012,7,RD7,k=4);T(m,'gloss',[(.515,.36,.10),(.56,.46,.0),(.10,.50,-.13),(-.26,.52,-.13),(-.26,.63,-.09)],.012,7,DK7,k=4);T(m,'gloss',[(-.19,.86,-.10),(-.08,.90,-.12),(-.03,.90,-.12)],.008,6,DK7,k=3);T(m,'gloss',[(.23,.90,-.12),(.32,.88,-.13),(.40,.90,-.13)],.010,6,RD7,k=3);return m
def my_blg():   # a bilge pump under a lift-up grating: the pump, its float switch and the hose
    m=M();W=.70;D_=.50;[b8(m,'gloss',W,.14,.02,0,.07,s*D_/2,WH7) for s in(-1,1)];[b8(m,'gloss',.02,.14,D_,s*W/2,.07,0,WH7) for s in(-1,1)];pb9(m,'gloss',W-.02,.012,D_-.02,0,.010,0,(.55,.60,.62));pb9(m,'water',W-.04,.004,D_-.04,0,.030,0,(.5,.65,.7))
    cY(m,'gloss',.075,.05,-.14,.016,0,DK7,n=22);cY(m,'gloss',.062,.13,-.14,.066,0,BL7,n=22);S(m,'gloss',.062,(-.14,.196,0),BL7,sy=.4,n=18);cX(m,'gloss',.018,.08,-.05,.05,0,DK7,n=12);_hs(m,[(-.02,.05,0),(.06,.06,0),(.12,.16,-.10),(.13,.30,-.20),(.13,.44,-.235),(.13,.47,-.275)],.022)
    o=M();b8(o,'gloss',.05,.045,.15,0,0,.06,RD7,r=.012);m.merge(o,(.20,.07,.04),rx=-.2);b8(m,'gloss',.07,.05,.05,.20,.05,.02,DK7,r=.01);T(m,'gloss',[(-.14,.215,0),(-.08,.26,-.10),(.02,.30,-.20),(.05,.45,-.235),(.05,.47,-.275)],.006,6,DK7,k=4);T(m,'gloss',[(.20,.07,.0),(.18,.16,-.10),(.10,.30,-.21),(.08,.45,-.235),(.08,.47,-.275)],.005,6,GR7,k=4)
    for i in range(6):b8(m,'oak',.045,.02,D_-.03,W/2+.05+.058*i-.02,.152+.0,0,(1.1,.86,.62),r=.004)
    [b8(m,'oak',.34,.018,.03,W/2+.17,.135,z,(1.1,.86,.62)) for z in(-.16,.16)];return m
def my_sea():   # seawater comes in here: a valve at the hull and two strainers with clear bowls   (on the wall)
    m=M();b8(m,'gloss',.72,.52,.014,0,0,.007,WH7)
    for s in(-1,1):
        x=s*.17;cY(m,'clear',.062,.17,x,-.10,.11,(.82,.92,.95),n=22);cY(m,'steel',.045,.15,x,-.095,.11,(.55,.56,.58),n=18);cY(m,'brass',.072,.035,x,.07,.11,BRS,n=24);cY(m,'brass',.072,.03,x,-.13,.11,BRS,n=24);[T(m,'steel',[(x+np.cos(a)*.068,-.13,.11+np.sin(a)*.068),(x+np.cos(a)*.068,.115,.11+np.sin(a)*.068)],.005,6,ST7) for a in(.5,2.6,4.7)];cY(m,'brass',.02,.03,x,.105,.11,BRS,n=12);b8(m,'brass',.09,.012,.018,x,.14,.11,BRS,r=.005)
        _vl(m,x,-.18,.12,(BL7,RD7)[s>0]);T(m,'brass',[(x,-.12,.11),(x,-.21,.11),(x,-.24,.08),(x,-.245,.0)],.018,12,BRS);_cl(m,x,-.235,.11,.024)
        _hs(m,[(x+s*.06,.085,.11),(x+s*.14,.09,.11),(x+s*.15,.17,.10),(x+s*.15,.26,.09)],.022,DK7,'black',5)
    T(m,'brass',[(-.17,-.245,.11),(0,-.25,.11),(.17,-.245,.11)],.020,10,BRS);T(m,'brass',[(0,-.25,.11),(0,-.25,.01)],.026,12,BRS);return m
def my_fir():   # a fixed fire extinguisher that goes off by itself when it gets too hot   (on the wall)
    m=M();b8(m,'steel',.10,.62,.012,0,0,.006,ST7);cY(m,'gloss',.115,.40,0,-.24,.135,RD7,n=28);S(m,'gloss',.115,(0,.16,.135),RD7,sy=.55,n=24);S(m,'gloss',.115,(0,-.24,.135),RD7,sy=.35,n=24);[(ring(m,'steel',.119,.008,(0,y,.135),ST7,n=28,q=5),b8(m,'steel',.06,.03,.05,0,y,.03,ST7)) for y in(-.14,.08)]
    cY(m,'brass',.024,.06,0,.215,.135,BRS,n=14);_dl(m,0,.245,.158,.024);T(m,'steel',[(0,.27,.135),(0,.33,.135),(.08,.36,.14),(.17,.36,.15)],.009,8,ST7,k=3);L(m,'brass',[(.012,.0),(.030,-.03),(.034,-.034),(0,-.02)],(.18,.365,.15),BRS,n=14);S(m,'neon',.009,(.18,.335,.15),(.9,.12,.05),n=8);_tg(m,0,-.02,.2512,.13,.15,WH7,4);return m
def _sw(m,x,y,z,on=1,C=GN7):b8(m,'gloss',.030,.018,.010,x,y,z,DK7,r=.003);pb9(m,'neon' if on else 'gloss',.008,.008,.001,x+.028,y,z,C if on else GR7)
def my_pan():   # the switch panel for the boat's twelve-volt lights and pumps   (on the wall)
    m=M();b8(m,'gloss',.62,.46,.05,0,0,.025,(.09,.095,.105),r=.008);b8(m,'steel',.64,.48,.012,0,0,.006,ST7)
    for k in range(3):
        for i in range(8):x=-.20+.17*k;y=.10-.040*i;_sw(m,x-.02,y,.056,(i*3+k)%4!=0,GN7 if k<2 else (1.,.55,.12));pb9(m,'card',.042,.006,.001,x-.066,y,.0508,WH7)
    for x in(-.22,-.12):_dl(m,x,.165,.048,.035)
    b8(m,'black',.24,.075,.008,.12,.165,.052,DK7);pb9(m,'neon',.21,.055,.002,.12,.165,.0575,(.06,.20,.34));T(m,'neon',[(.03+.02*i,.160+.012*np.sin(i*1.1),.0595) for i in range(10)],.0016,4,(.4,.8,.6),k=2);return m
def my_air():   # a small marine air conditioner that also heats, cooled by seawater
    m=M();b8(m,'steel',.62,.05,.40,0,.025,0,ST7,r=.008);cY(m,'gloss',.095,.24,-.19,.05,.02,DK7,n=26);S(m,'gloss',.095,(-.19,.29,.02),DK7,sy=.5,n=20)
    for k in range(5):ring(m,'steel',.115,.010,(-.19,.08+.045*k,.02),(.72,.42,.28),n=26,q=5)
    b8(m,'alu',.24,.30,.08,.09,.20,.10,(.70,.71,.73),r=.006);[pb9(m,'alu',.22,.004,.012,.09,.07+.024*i,.142,(.55,.56,.58)) for i in range(11)]
    cX(m,'gloss',.115,.16,.12,.21,-.07,(.16,.17,.18),n=26);cX(m,'alu',.075,.12,.27,.21,-.07,(.80,.81,.82),n=22);[ring(m,'alu',.080,.005,(0,0,0),(.7,.71,.72),n=20,q=4) if 0 else cX(m,'alu',.081,.008,.235+.022*i,.21,-.07,(.65,.66,.68),n=20) for i in range(5)]
    b8(m,'gloss',.14,.10,.07,-.02,.10,-.14,GR7,r=.01);T(m,'brass',[(-.19,.34,.02),(-.10,.37,.03),(.02,.36,.08),(.04,.33,.10)],.007,7,(.72,.42,.28),k=4);_hs(m,[(-.30,.09,.04),(-.40,.09,.04),(-.42,.0,.10)],.016);_hs(m,[(-.30,.24,.04),(-.40,.23,.03),(-.44,.0,-.05)],.016,BL7,'gloss');return m
# ---------- homes on wheels
def rv_lpg():   # two gas bottles on a rack with the regulator that changes over by itself
    m=M();b8(m,'black',.72,.035,.36,0,.0175,0,DK7,r=.01);cY(m,'steel',.008,.56,0,.03,0,ST7,n=8);b8(m,'steel',.40,.02,.035,0,.565,0,ST7)
    for s in(-1,1):
        x=s*.175;L(m,'gloss',[(0,.04),(.12,.045),(.152,.09),(.152,.36),(.12,.44),(.05,.47),(0,.47)],(x,0,0),WH7,n=28);ring(m,'gloss',.125,.012,(x,.055,0),WH7,n=26,q=5);[b8(m,'gloss',.07,.13,.008,x+np.cos(a)*.10,.50,np.sin(a)*.10,WH7,r=.003,**{}) if 0 else T(m,'gloss',[(x+np.cos(a)*.10,.43,np.sin(a)*.10),(x+np.cos(a)*.10,.56,np.sin(a)*.10)],.010,6,WH7) for a in(.6,2.5,3.8,5.6)];ring(m,'gloss',.10,.011,(x,.565,0),WH7,n=26,q=5)
        cY(m,'brass',.018,.05,x,.465,0,BRS,n=12);cY(m,'gloss',.028,.018,x,.515,0,RD7,n=10);T(m,'black',[(x,.49,.02),(x*.8,.55,.10),(x*.35,.58,.10),(0,.60,.06)],.008,7,DK7,k=4)
    b8(m,'gloss',.10,.07,.07,0,.615,.05,(.40,.42,.36),r=.01);cZ(m,'gloss',.018,.02,0,.625,.085,GN7,n=12);b8(m,'gloss',.05,.014,.012,.0,.585,.095,DK7);_tg(m,-.175,.24,.1525,.11,.08,YL7);_tg(m,.175,.24,.1525,.11,.08,YL7);return m
def rv_tnk():   # what hangs under the floor: a tank for fresh water, one for gray, one for black, with their pull valves
    m=M();[b8(m,'black',2.10,.05,.04,0,.315,z,DK7) for z in(-.34,.34)];[b8(m,'black',.04,.05,.72,x,.315,0,DK7) for x in(-1.03,-.34,.34,1.03)]
    for x,C in((-.685,(.70,.84,.94)),(0,(.52,.54,.56)),(.685,(.07,.073,.08))):b8(m,'plas',.62,.23,.62,x,.175,0,C,r=.022);[b8(m,'plas',.05,.236,.50,x+d,.175,0,C,r=.01) for d in(-.16,.16)];[b8(m,'steel',.03,.012,.70,x+d,.055,0,ST7) for d in(-.24,.24)]
    cX(m,'plas',.040,.80,.34,.10,.37,(.06,.06,.065),n=18);[T(m,'plas',[(x,.11,.30),(x,.10,.37)],.036,12,(.06,.06,.065)) for x in(.0,.685)]
    for x in(.14,.52):b8(m,'plas',.03,.11,.10,x,.11,.37,(.10,.10,.11),r=.006);T(m,'steel',[(x,.15,.37),(x,.15,.46)],.005,6,ST7);b8(m,'gloss',.07,.03,.012,x,.15,.465,(GR7,RD7)[x>.3],r=.005)
    T(m,'plas',[(.74,.10,.37),(.86,.09,.40),(.90,.07,.48)],.042,14,(.06,.06,.065),k=3);cZ(m,'plas',.055,.03,.90,.068,.47,RD7,n=20);T(m,'gloss',[(-.685,.09,.31),(-.685,.08,.40),(-.90,.08,.42),(-.95,.20,.40)],.010,7,BL7,k=4);return m
def rv_bat():   # two house batteries, the charger and inverter, all in one rack
    m=M();b8(m,'gloss',.60,.42,.012,0,.64,-.160,(.20,.21,.22));[b8(m,'black',.025,.86,.025,sx*.31,.43,sz*.16,DK7) for sx in(-1,1) for sz in(-1,1)];[b8(m,'gloss',.64,.02,.35,0,y,0,(.20,.21,.22)) for y in(.03,.40)]
    for s in(-1,1):b8(m,'gloss',.26,.25,.27,s*.145,.17,0,(.86,.87,.87),r=.012);b8(m,'gloss',.262,.045,.272,s*.145,.27,0,(.08,.30,.46),r=.008);[(cY(m,'steel',.011,.02,s*.145+q*.08,.293,.06,ST7,n=8),b8(m,'gloss',.045,.016,.04,s*.145+q*.08,.315,.06,(RD7,DK7)[q>0],r=.005)) for q in(-1,1)];_tg(m,s*.145,.15,.1365,.12,.07,(.75,.82,.86))
    T(m,'gloss',[(-.065,.325,.06),(0,.36,.07),(.065,.325,.06)],.009,7,DK7,k=3);_inv(m,-.12,.63,-.02,(.10,.32,.50),.26,.38);b8(m,'gloss',.18,.22,.06,.17,.70,-.06,DK7,r=.01);pb9(m,'neon',.12,.06,.002,.17,.74,-.029,(.15,.45,.35));cZ(m,'gloss',.03,.03,.17,.50,-.05,RD7,n=16);b8(m,'gloss',.016,.05,.016,.17,.50,-.01,RD7)
    T(m,'gloss',[(-.225,.325,.06),(-.29,.40,.08),(-.20,.46,.03)],.009,7,RD7,k=3);T(m,'gloss',[(.225,.325,.06),(.29,.40,.08),(.20,.48,-.03)],.009,7,RD7,k=3);return m
def rv_wh():   # a small gas water heater whose front shows on the outside of the motorhome
    m=M();b8(m,'gloss',.40,.40,.42,0,.22,-.04,(.72,.74,.76),r=.02);b8(m,'steel',.36,.02,.36,0,.01,-.04,DK7);b8(m,'gloss',.44,.44,.022,0,.22,.18,WH7,r=.008);b8(m,'gloss',.38,.38,.010,0,.22,.194,(.82,.82,.80),r=.004)
    [pb9(m,'black',.26,.010,.004,0,.10+.022*i,.200,DK7) for i in range(5)];b8(m,'steel',.15,.10,.022,.08,.33,.204,PS7,r=.006);[pb9(m,'black',.12,.007,.004,.08,.30+.018*i,.216,DK7) for i in range(4)];b8(m,'steel',.03,.05,.012,-.15,.25,.204,ST7);_tg(m,-.09,.34,.200,.08,.05,YL7)
    for x,C in((-.10,BL7),(.10,RD7)):T(m,'gloss',[(x,.12 if x<0 else .33,-.25),(x,.12 if x<0 else .33,-.31),(x,.03,-.33)],.010,7,C,k=2)
    return m
def rv_pmp():   # the little pump that wakes up when a tap is opened, with its filter and pressure tank
    m=M();b8(m,'gloss',.46,.016,.24,0,.008,0,WH7);cX(m,'gloss',.040,.17,-.05,.075,.03,DK7,n=20);b8(m,'gloss',.09,.09,.09,.08,.075,.03,GR7,r=.01);b8(m,'gloss',.05,.03,.05,.08,.135,.03,RD7,r=.006);[b8(m,'black',.03,.03,.10,x,.028,.03,DK7) for x in(-.11,.02)]
    cY(m,'clear',.034,.06,.19,.045,.03,(.85,.92,.95),n=18);cY(m,'gloss',.038,.025,.19,.10,.03,BL7,n=18);S(m,'gloss',.065,(-.10,.10,-.07),BL7,sy=1.1,n=20);cY(m,'steel',.02,.03,-.10,.016,-.07,ST7,n=12)
    T(m,'gloss',[(.225,.11,.03),(.28,.11,.03),(.30,.0,.03)],.010,7,BL7,k=3);T(m,'gloss',[(.08,.12,-.015),(.06,.13,-.06),(-.03,.10,-.07)],.009,7,RD7,k=3);T(m,'gloss',[(-.13,.10,.03),(-.18,.12,.05),(-.22,.0,.08)],.004,5,RD7,k=3);return m
def rv_fur():   # a motorhome furnace: a flat box that blows warm air into round ducts
    m=M();W,H_,D_=.62,.28,.50;b8(m,'steel',W,H_,D_,0,.04+H_/2,0,(.70,.71,.73),r=.008);[b8(m,'black',.05,.04,D_-.04,s*.24,.02,0,DK7) for s in(-1,1)];b8(m,'gloss',W-.04,H_-.05,.012,0,.04+H_/2,D_/2+.004,(.80,.80,.78),r=.004)
    [pb9(m,'black',.22,.008,.004,-.14,.10+.020*i,D_/2+.011,DK7) for i in range(9)];b8(m,'black',.14,.09,.03,.17,.20,D_/2+.018,DK7,r=.008);cZ(m,'gloss',.010,.006,.17,.215,D_/2+.033,GN7,n=8);_tg(m,.17,.11,D_/2+.0115,.12,.05,YL7)
    for s in(-1,1):P=[(s*W/2,.18,-.05),(s*(W/2+.10),.18,-.05),(s*(W/2+.16),.18,-.10),(s*(W/2+.17),.18,-.38)];T(m,'alu',P,.055,14,(.76,.77,.79),k=4);[ring(m,'alu',.057,.004,(0,0,0),(.62,.63,.65),n=18,q=4) if 0 else cX(m,'alu',.0585,.008,s*(W/2+.012+.022*i),.18,-.05,(.60,.61,.63),n=18) for i in range(5)]
    [cZ(m,'steel',.030,.05,x,.22,-D_/2-.05,PS7,n=16) for x in(-.08,.06)];T(m,'brass',[(.24,.10,-.25),(.24,.10,-.32),(.24,.02,-.34)],.007,7,BRS,k=2);return m

# ---------- a very modern yacht: one family of ivory cushions, mirror steel, black marble and hidden light
IVO,IV2,SMK,TPE=(.90,.88,.84),(.80,.78,.74),(.10,.105,.115),(.52,.48,.44);MS=(.96,.97,.98)
def sw7(m,mat,prof,path,C,closed=False,k=.9):   # an outline (out, up) drawn along a line on the floor (x, z); out is to the right of the way we go
    p=np.array(path,float);q=np.array(prof,float);n=len(p);t=(np.roll(p,-1,0)-np.roll(p,1,0)) if closed else np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;o=np.c_[-t[:,1],t[:,0]]
    if closed:p=np.r_[p,p[:1]];o=np.r_[o,o[:1]];n+=1
    a=len(q);Q=np.r_[q,q[:1]];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];h=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    P=np.array([[(p[i,0]+o[i,0]*u,y,p[i,1]+o[i,1]*u) for u,y in Q] for i in range(n)]);I=np.arange(n*(a+1)).reshape(n,a+1);F=[]
    for i in range(n-1):
        for j in range(a):F+=[[I[i,j],I[i,j+1],I[i+1,j+1]],[I[i,j],I[i+1,j+1],I[i+1,j]]]
    F=np.array(F);ar=.5*sum(Q[j,0]*Q[j+1,1]-Q[j+1,0]*Q[j,1] for j in range(a));F=F if ar<0 else F[:,::-1];V=P.reshape(-1,3);U=np.array([[(l[i]*k,h[j]*k) for j in range(a+1)] for i in range(n)]).reshape(-1,2)
    # normals: crease where the outline turns sharply
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;W=V[F].reshape(-1,3);key=np.unique(np.round(W,4),axis=0,return_inverse=True)[1].ravel();ow=np.repeat(fn,3,0);N=np.zeros_like(W);from collections import defaultdict as _dd;g=_dd(list);[g[x].append(i) for i,x in enumerate(key)]
    for v in g.values():
        A=ow[v];D=A@A.T>.72;N[v]=D@A
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;m.add(mat,W,np.arange(len(W)).reshape(-1,3),U[F].reshape(-1,2),C,N)
    if not closed:
        import shapely.geometry as sg,shapely.ops as so
        for i,s in((0,-1),(n-1,1)):
            tr=[x for x in so.triangulate(sg.Polygon(q)) if sg.Polygon(q).buffer(1e-6).contains(x.centroid)];
            for x in tr:
                c=np.array(x.exterior.coords)[:3];V3=np.array([(p[i,0]+o[i,0]*u,y,p[i,1]+o[i,1]*u) for u,y in c]);d=np.array([o[i,1],0,-o[i,0]])*s;f=np.cross(V3[1]-V3[0],V3[2]-V3[0]);m.add(mat,V3,np.array([[0,1,2]] if f@d>0 else [[0,2,1]]),c*k,C,np.tile(d,(3,1)))
    return m
def rrp(w,h,r,n=4,x=0,y=0):   # an outline with round corners, its bottom at y
    P=[]
    for cx_,cy_,a in((w/2-r,h-r,0),(-w/2+r,h-r,90),(-w/2+r,r,180),(w/2-r,r,270)):P+=[(x+cx_+r*np.cos(np.radians(a+90*i/n)),y+cy_+r*np.sin(np.radians(a+90*i/n))) for i in range(n+1)]
    return P
def arc7(R,a,n=22,cz=0):t=np.radians(np.linspace(-a,a,n));return [(R*np.sin(q),cz-R*np.cos(q)) for q in t]
def _sofa(R,a,back=.72,n=26):   # a sofa along an arc that opens toward you
    m=M();cz=R;sg_=lambda r,pl,A=a:[(x*r/R,cz+(z-cz)*r/R) for x,z in arc7(R,A,n,cz)]
    sw7(m,'mirror',[(0,.03),(0,.13),(-.60,.13),(-.60,.03)],sg_(R-.80,0,a*.94),MS);sw7(m,'neon',[(0,.012),(0,.03),(-.56,.03),(-.56,.012)],sg_(R-.78,0,a*.92),AMB)
    N=max(3,int(round(2*np.radians(a)*R/.95)));g=.6
    for i in range(N):
        A0=-a+2*a*i/N+g*.35;A1=-a+2*a*(i+1)/N-g*.35;t=np.radians(np.linspace(A0,A1,8));P=lambda r:[(r*np.sin(q),cz-r*np.cos(q)) for q in t]
        sw7(m,'linen',rrp(.92,.30,.085,4,0,.13),P(R-.50),IVO)   # seat
        sw7(m,'linen',[(.06+u-(y-.36)*.22,y) for u,y in rrp(.22,back-.36,.09,4,0,.36)],P(R-.13),IVO)
    return m
def ys_sof():
    m=_sofa(2.35,42);
    for a,C in((-33,TPE),(21,(.16,.17,.19)),(33,(.66,.64,.60))):o=M();_cush(o,0,0,0,.44,.38,.14,C,'velvet');q=np.radians(a);m.merge(o,(1.93*np.sin(q),.61,2.35-1.93*np.cos(q)),ry=-q,rx=-.30)
    return m
def ys_sf2():return _sofa(1.55,38,.70,18)
def ys_arm():   # a low swivel armchair: one curved shell around a round seat, on a mirror disk
    m=M();t=np.radians(np.linspace(-205,25,30));R=.40
    P=[(R*np.cos(a),R*np.sin(a)) for a in t];h=[.40+.30*max(0,np.sin((i/(len(t)-1))*pi))**.7 for i in range(len(t))]
    G=[];r=.055
    for i,(x,z) in enumerate(P):
        d=np.array((x,z))/R;pr=[(-.06,.16),(-.06,h[i]-.05),(-.035,h[i]),(0+.02,h[i]+.012),(.055,h[i]-.02),(.06,h[i]-.06),(.035,.16),(-.06,.16)];G.append([(d[0]*(R+u),y,d[1]*(R+u)) for u,y in pr])
    G=np.array(G);a,b=G.shape[:2];I=np.arange(a*b).reshape(a,b);F=[]
    for i in range(a-1):
        for j in range(b-1):F+=[[I[i,j],I[i,j+1],I[i+1,j+1]],[I[i,j],I[i+1,j+1],I[i+1,j]]]
    V=G.reshape(-1,3);F=np.array(F);f=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]]);F=F if f@(V[F[0,0]]*[-1,0,-1])>0 else F[:,::-1];m.add('velvet',V,F,np.c_[np.arctan2(V[:,2],V[:,0])*.5,V[:,1]],IVO)
    for i in(0,a-1):
        E=G[i][:-1];s=1 if i else -1;d=np.array([-np.sin(t[i]),0,np.cos(t[i])])*s;F2=np.array([[0,k,k+1] for k in range(1,len(E)-1)]);f=np.cross(E[1]-E[0],E[3]-E[0]);m.add('velvet',E,F2 if f@d>0 else F2[:,::-1],E[:,:2],IVO,np.tile(d,(len(E),1)))
    L(m,'velvet',[(0,.15),(.33,.15),(.37,.18),(.385,.30),(.365,.40),(.30,.435),(0,.445)],(0,0,0),IV2,n=34);cY(m,'mirror',.05,.13,0,.02,0,MS);L(m,'mirror',[(0,.0),(.30,.0),(.31,.008),(.29,.018),(.06,.035),(0,.035)],(0,0,0),MS,n=40);return m
def _oval(a,b,n=56,p=2.5):t=np.linspace(0,2*pi,n,endpoint=False);return np.c_[a*np.sign(np.cos(t))*abs(np.cos(t))**(2/p),b*np.sign(np.sin(t))*abs(np.sin(t))**(2/p)]
def _top(m,mat,a,b,y,t,C=(1,1,1),p=2.5,c=(0,0),n=56):o=M();slab(o,mat,_oval(a,b,n,p),0,t,C,.006);m.merge(o,(c[0],y,c[1]))
def ys_cof():   # two low tables that slide over each other
    m=M();_top(m,'nero',.62,.42,.30,.035);
    sw7(m,'mirror',[(0,.0),(0,.30),(-.012,.30),(-.012,.0)],[tuple(q) for q in _oval(.40,.24)],MS,closed=True);_top(m,'marbt',.36,.36,.40,.03,p=2,c=(.56,.20),n=44);L(m,'mirror',[(0,0),(.20,0),(.205,.01),(.06,.05),(.045,.20),(.06,.36),(.16,.40),(0,.40)],(.60,0,.24),MS,n=36,sm=0)
    _top(m,'steel',.15,.10,.335,.008,PS7,c=(-.30,.02),n=30);S(m,'mirror',.055,(-.33,.395,.02),MS,n=20);S(m,'mirror',.035,(-.24,.377,.05),MS,n=16);return m
def ys_sid():   # a side table like a twist of mirror steel
    m=M();n=26;k=40;V=[];
    for j in range(n+1):
        y=j/n;r=.10+.10*abs(2*y-1)**1.8;a=y*1.7;q=_oval(r,r*.55,k,2);V.append(np.c_[q[:,0]*np.cos(a)-q[:,1]*np.sin(a),np.full(k,.015+y*.47),q[:,0]*np.sin(a)+q[:,1]*np.cos(a)])
    V=np.concatenate(V);F=[]
    for j in range(n):
        for i in range(k):a,b=j*k+i,j*k+(i+1)%k;F+=[[a,b+k,b],[a,a+k,b+k]]
    F=np.array(F);f=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]]);F=F if f@(V[F[0,0]]*[1,0,1])>0 else F[:,::-1];m.add('mirror',V,F,V[:,:2],MS);L(m,'steel',[(0,0),(.20,0),(.205,.008),(.19,.016),(0,.016)],(0,0,0),PS7,n=36);_top(m,'nero',.25,.25,.485,.022,p=2,n=44);return m
def ys_con():   # a long sideboard that floats over a line of light
    m=M();W=2.2;b8(m,'black',W-.3,.10,.30,0,.05,-.02,DK7);pb9(m,'neon',W-.34,.012,.30,0,.106,.0,AMB,under=True);b8(m,'gloss',W,.46,.44,0,.36,0,(.90,.90,.89),r=.012);[b8(m,'gloss',W/4-.008,.42,.012,-W/2+W/8+i*W/4,.36,.224,(.90,.90,.89) if i in(0,3) else SMK,r=.004) for i in range(4)];[pb9(m,'mirror',.006,.42,.016,-W/2+W/4*i,.36,.224,MS) for i in(1,2,3)];b8(m,'nero',W+.02,.022,.46,0,.602,0,r=.004)
    T(m,'mirror',[(-.75,.615,.0),(-.82,.80,.02),(-.62,1.0,.0),(-.48,.82,-.02),(-.66,.70,0),(-.72,.90,.02)],.020,12,MS,k=6);_top(m,'steel',.22,.12,.613,.012,PS7,c=(.62,.02),n=36);[S(m,'mirror',r,(x,.625+r,.02),MS,n=18) for x,r in((.52,.06),(.66,.045),(.75,.032))];return m
def ys_bar():   # a bar whose front glows between steel fins
    m=M();P=[(x,z) for x,z in arc7(3.0,24,30,2.70)][::-1];Q=[(x,-z) for x,z in P][::-1];Q=[(x,z-.05) for x,z in Q]
    R=3.0;C=(0,-2.70+.30);t=np.radians(np.linspace(-24,24,34));A=lambda r,k=1:[(C[0]+r*np.sin(q*k),C[1]+r*np.cos(q*k)) for q in t]
    sw7(m,'black',[(0,.0),(0,.10),(.36,.10),(.36,.0)],A(R-.10)[::-1],DK7);sw7(m,'neon',[(0,.13),(0,.94),(.012,.94),(.012,.13)],A(R-.03)[::-1],(1.,.74,.42));sw7(m,'gloss',[(0,.10),(0,.98),(.44,.98),(.44,.10)],A(R-.05)[::-1],SMK)
    for q in np.linspace(-24,24,41):
        a=np.radians(q);o=M();pb9(o,'mirror',.010,.86,.05,0,.535,0,MS);m.merge(o,(C[0]+(R)*np.sin(a),0,C[1]+(R)*np.cos(a)),ry=a)
    sw7(m,'nero',[(.07,1.0),(.07,1.045),(-.56,1.045),(-.56,1.0)],[(C[0]+(R)*np.sin(q*1.03),C[1]+(R)*np.cos(q*1.03)) for q in t],(1,1,1));sw7(m,'mirror',[(.075,.985),(.075,1.0),(-.5,1.0),(-.5,.985)],A(R),MS);sw7(m,'mirror',[(.10,.098),(.10,.115),(-.02,.115),(-.02,.098)],A(R),MS)
    for x,h,r,Cc in((-.70,.24,.036,(.75,.85,.88)),(-.58,.20,.030,(.95,.72,.34)),(-.46,.27,.028,(.55,.72,.62))):z=C[1]+(R-.38)*np.cos(x/R);L(m,'clear',[(0,0),(r,0),(r,h*.6),(r*.35,h*.78),(r*.35,h),(0,h)],(x,1.045,z),Cc,n=18)
    for i in range(3):z=C[1]+(R-.30)*np.cos((.40+.13*i)/R);L(m,'clear',[(0,0),(.030,.002),(.004,.010),(.004,.075),(.030,.095),(.036,.16),(.034,.16),(.028,.10),(0,.082)],(.40+.13*i,1.045,z),n=16)
    return m
def ys_stl():   # bar stool: a small curved seat on one polished post
    m=M();L(m,'mirror',[(0,0),(.20,0),(.205,.008),(.18,.016),(.03,.03),(.022,.06),(.022,.66),(0,.66)],(0,0,0),MS,n=34);ring(m,'mirror',.15,.010,(0,.30,0),MS,n=34);[T(m,'mirror',[(0,.30,0),(s*.15,.30,0)],.007,8,MS) for s in(-1,1)]
    _cush(m,0,.70,.0,.40,.09,.38,IVO,'leather',r=.04,puff=.01);t=np.radians(np.linspace(200,340,16));sw7(m,'leather',[(u,y) for u,y in rrp(.05,.22,.022,3,0,.72)],[(.20*np.cos(a),.19*np.sin(a)+.02) for a in t],IVO);return m
def _tbl(a,b,h,top):
    m=M();_top(m,top,a,b,h-.035,.035,p=3.0,n=72)
    for s in(-1,1):
        o=M();Q=[(-.34,0),(.34,0),(.12,h-.05),(-.12,h-.05)];upr(o,'mirror',Q,-.03,.06,MS,r=.004);m.merge(o,(s*a*.52,0,0),ry=s*.55);b8(m,'steel',.40,.016,.30,s*a*.52,h-.043,0,PS7)
    b8(m,'mirror',a*1.05,.05,.02,0,h-.10,0,MS,r=.004);return m
def ys_din():
    m=_tbl(1.45,.56,.75,'nero');T(m,'mirror',[(-.42,.765,.0),(-.2,.80,.03),(0,.77,-.02),(.2,.80,.02),(.42,.765,0)],.022,12,MS,k=5);[(cY(m,'mirror',.022,.012,x,.75,0,MS,n=18),cY(m,'paper',.011,.16,x,.762,0,(.95,.94,.90),n=12)) for x in(-.55,.55)];return m
def ys_dch():   # dining chair: ivory shell on a mirror sled
    m=M();_cush(m,0,.455,.02,.48,.09,.46,IVO,'leather',r=.04,puff=.012);t=np.radians(np.linspace(186,354,20));sw7(m,'leather',[(u+(y-.45)*.12,y) for u,y in rrp(.055,.36,.026,3,0,.45)],[(.235*np.cos(a),.215*np.sin(a)) for a in t],IVO)
    for s in(-1,1):T(m,'mirror',[(s*.19,.41,.20),(s*.215,.02,.24),(s*.215,.012,.20),(s*.215,.012,-.20),(s*.215,.02,-.24),(s*.19,.41,-.18)],.011,10,MS)
    T(m,'mirror',[(-.215,.012,-.20),(.215,.012,-.20)],.010,8,MS);return m
def ys_bed():   # a floating bed with a wide headboard that glows around its edge
    m=M();W,D_=1.90,2.06;b8(m,'black',W-.5,.14,D_-.5,0,.07,.0,DK7);pb9(m,'neon',W-.42,.012,D_-.42,0,.146,.0,AMB,under=True);b8(m,'gloss',W+.10,.10,D_+.06,0,.205,.03,(.88,.87,.85),r=.012);b8(m,'mirror',W+.108,.014,D_+.068,0,.205,.03,MS)
    BW(m,'linen',W-.04,.22,D_-.06,(0,.36,.0),(.95,.94,.92),r=.07,puff=.012,seg=.16);BW(m,'linen',W+.02,.12,D_*.66,(0,.475,.30),IVO,r=.055,puff=.02,seg=.14,wr=.004);BW(m,'velvet',W+.04,.045,.52,(0,.545,.66),TPE,r=.02,puff=.008,seg=.14,wr=.003)
    b8(m,'gloss',3.10,1.10,.035,0,.60,-1.055,SMK,r=.006);pb9(m,'neon',2.98,.02,.02,0,1.158,-1.035,AMB,under=True);[pb9(m,'neon',.02,1.0,.02,s*1.557,.60,-1.055,AMB) for s in(-1,1)]
    for i in range(5):BW(m,'leather',.53,.62,.09,(-1.10+.55*i,.80,-.995),IVO,r=.035,puff=.014,seg=.14)
    for s in(-1,1):o=M();BW(o,'linen',.72,.44,.16,(0,0,0),(.95,.94,.92),r=.06,puff=.03,seg=.12);m.merge(o,(s*.46,.62,-.78),rx=-.42);o=M();BW(o,'velvet',.48,.40,.14,(0,0,0),(.66,.64,.60),r=.055,puff=.03,seg=.12);m.merge(o,(s*.46,.64,-.60),rx=-.38)
    return m
def ys_nst():   # nightstand hung at bed height
    m=M();b8(m,'gloss',.50,.24,.42,0,.40,0,(.90,.89,.87),r=.014);b8(m,'mirror',.504,.010,.424,0,.40,0,MS);b8(m,'nero',.52,.016,.44,0,.528,0,r=.003);b8(m,'black',.24,.28,.24,0,.14,-.06,DK7);pb9(m,'neon',.38,.010,.30,0,.276,0,AMB,under=True);L(m,'mirror',[(0,0),(.06,0),(.06,.008),(.012,.02),(.010,.26),(0,.26)],(-.10,.536,-.05),MS,n=26);S(m,'glow',.058,(-.10,.84,-.05),(1.,.93,.82),n=20);_top(m,'steel',.07,.05,.536,.006,PS7,c=(.12,.06),n=24);return m
def ys_war():   # glass wardrobe with light inside
    m=M();W,H_,D_=2.0,2.10,.60;b8(m,'black',W-.06,.07,D_-.08,0,.035,-.02,DK7);b8(m,'gloss',W,.03,D_,0,.085,0,SMK);b8(m,'gloss',W,.03,D_,0,H_-.015,0,SMK);b8(m,'gloss',W,H_-.10,.02,0,.05+H_/2-.0,-D_/2+.01,(.42,.39,.36));[b8(m,'gloss',.022,H_-.08,D_,x,.04+H_/2,0,SMK) for x in(-W/2+.011,0,W/2-.011)]
    [pb9(m,'neon',W/2-.06,.010,.012,s*W/4,H_-.036,.20,AMB,under=True) for s in(-1,1)];[pb9(m,'neon',.010,H_-.16,.010,x,.05+H_/2,D_/2-.05,AMB) for x in(-W/2+.03,W/2-.03)]
    cX(m,'mirror',.012,W/2-.05,-W/4,1.86,0,MS);b8(m,'gloss',W/2-.04,.022,D_-.06,-W/4,.48,0,SMK);[b8(m,'gloss',W/2-.04,.022,D_-.06,W/4,y,0,SMK) for y in(.52,1.0,1.42,1.80)];[b8(m,'gloss',W/2-.06,.19,.02,W/4,.20+.205*i-.0,D_/2-.07,(.50,.47,.43),r=.004) for i in range(2)];[b8(m,'gloss',W/2-.06,.17,.02,-W/4,.20+.185*i,D_/2-.07,(.50,.47,.43),r=.004) for i in range(2)]
    for i,Cc in enumerate([(.93,.92,.90),(.16,.18,.24),(.70,.66,.60),(.90,.90,.90),(.28,.29,.31),(.52,.60,.68),(.86,.80,.72)]):
        x=-W/2+.13+.125*i;l=.92-.16*(i%3);BW(m,'linen',.045,l,.40,(x,1.76-l/2,0),Cc,r=.02,puff=.012,seg=.2);T(m,'steel',[(x,1.76,-.16),(x,1.80,0),(x,1.76,.16)],.005,6,PS7,k=2);T(m,'steel',[(x,1.80,0),(x,1.872,0)],.003,5,PS7)
    for j,y in enumerate((.531,1.011,1.431)):
        for i in range(3):
            x=.18+.30*i
            if (i+j)%3==0:b8(m,'leather',.22,.17,.12,x,y+.085,.02,(TPE,(.20,.20,.22),(.75,.70,.62))[j],r=.02);T(m,'leather',[(x-.06,y+.17,.02),(x-.04,y+.24,.02),(x+.04,y+.24,.02),(x+.06,y+.17,.02)],.006,6,DK7,k=4)
            else:[BW(m,'linen',.24,.045,.28,(x,y+.024+.047*k,0),((.92,.91,.88),(.60,.64,.68),(.30,.32,.36))[(i+k)%3],r=.018,puff=.004,seg=.3) for k in range(3)]
    for s in(-1,1):
        for q in(-1,1):b8(m,'clear',W/4-.012,H_-.14,.008,s*W/4+q*W/8,.04+H_/2,D_/2+.0,(.62,.62,.64));b8(m,'mirror',.012,.50,.022,s*W/4+q*.022,1.05,D_/2+.014,MS,r=.003)
        [b8(m,'mirror',W/2-.02,.012,.014,s*W/4,y,D_/2,MS) for y in(.112,H_-.045)]
    return m
def ys_van():   # washstand of black marble with a mirror that lights itself
    m=M();W=1.40;b8(m,'nero',W,.14,.50,0,.80,0,r=.006);b8(m,'gloss',W-.10,.24,.46,0,.61,-.01,(.90,.89,.87),r=.012);b8(m,'mirror',W-.096,.008,.464,0,.61,-.01,MS);pb9(m,'neon',W-.24,.010,.34,0,.484,-.02,AMB,under=True);b8(m,'black',W-.5,.48,.10,0,.24,-.19,DK7)
    for s in(-1,1):
        o=M();L(o,'ceramic',[(0,0),(.12,0),(.175,.03),(.20,.11),(.195,.12),(.185,.115),(.165,.055),(.10,.014),(0,.012)],(0,0,0),(.97,.97,.96),n=36);m.merge(o,(s*.35,.87,.02));cY(m,'steel',.016,.004,s*.35,.883,.02,PS7,n=16);T(m,'mirror',[(s*.35,.87,-.20),(s*.35,1.09,-.20),(s*.35,1.115,-.17),(s*.35,1.10,-.03)],.010,10,MS,k=4);cY(m,'mirror',.014,.05,s*.35+.09,.87,-.20,MS,n=14)
    b8(m,'mirror',W-.06,.84,.012,0,1.62,-.232,(1,1,1),r=.003);pb9(m,'neon',W-.03,.87,.006,0,1.62,-.243,(1.,.93,.84));cY(m,'mirror',.030,.13,0,.87,-.10,MS,n=20);_top(m,'steel',.09,.05,.87,.006,PS7,c=(0,.10),n=26);return m
def ys_tub():   # a bathtub like a hull
    m=M();n=52;H_=.56;V=[];lev=[(.0,.66,.26),(.03,.70,.29),(.25,.79,.35),(.50,.86,.40),(.555,.87,.41),(.565,.858,.398),(.552,.83,.375),(.30,.74,.31),(.14,.64,.24),(.115,.50,.16),(.11,.0,.0)]
    for y,a,b in lev:q=_oval(a,b,n,2.6);V.append(np.c_[q[:,0],y+(.09 if y>.48 else 0.)*(q[:,0]/.87)**2,q[:,1]])
    V=np.concatenate(V);F=[]
    for j in range(len(lev)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b+n,b],[a,a+n,b+n]]
    F=np.array(F);f=np.cross(V[F[2*n,1]]-V[F[2*n,0]],V[F[2*n,2]]-V[F[2*n,0]]);F=F if f@(V[F[2*n,0]]*[1,0,1])>0 else F[:,::-1];m.add('gloss',V,F,V[:,[0,2]],(.95,.95,.94));sw7(m,'mirror',[(.004,.0),(.004,.035),(-.01,.035),(-.01,.0)],[tuple(q) for q in _oval(.70,.29,44,2.6)],MS,closed=True)
    T(m,'mirror',[(0,.0,-.52),(0,.92,-.52),(0,.95,-.49),(0,.94,-.30)],.014,12,MS,k=4);cY(m,'mirror',.05,.012,0,0,-.52,MS);cY(m,'mirror',.018,.05,.0,.70,-.52,MS,n=14);b8(m,'mirror',.08,.012,.014,.04,.735,-.52,MS);return m
def ys_toi():
    m=M();b8(m,'gloss',.56,1.10,.10,0,.55,-.29,SMK,r=.006);b8(m,'mirror',.565,.012,.104,0,1.10,-.29,MS);b8(m,'steel',.22,.13,.008,0,.92,-.236,PS7,r=.004);[b8(m,'mirror',.09,.09,.008,s*.05,.92,-.230,MS,r=.003) for s in(-1,1)]
    o=M();n=40;V=[];lev=[(.0,.11,.20,-.02),(.03,.13,.23,0),(.16,.175,.265,.0),(.235,.185,.275,.0)]
    for y,a,b,z in lev:q=_oval(a,b,n,2.8);V.append(np.c_[q[:,0],np.full(n,y),q[:,1]+z])
    V=np.concatenate(V);F=[]
    for j in range(3):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b+n,b],[a,a+n,b+n]]
    F=np.array(F);f=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]]);F=F if f@(V[F[0,0]]*[1,0,1])>0 else F[:,::-1];o.add('gloss',V,F,V[:,:2],(.96,.96,.95));slab(o,'gloss',_oval(.187,.277,n,2.8),.24,.030,(.96,.96,.95),.008);slab(o,'gloss',_oval(.12,.20,n,2.8),-.001,.003,(.9,.9,.9),.001);m.merge(o,(0,.14,.04));return m
def ys_hel():   # the helm: three big screens in one dark sweep of glass
    m=M();W=3.0;Q=[(-.24,.0),(.10,.0),(.18,.10),(.18,.62),(.40,.80),(.40,.86),(.10,.90),(-.10,1.24),(-.24,1.24)];o=M();upr(o,'gloss',Q,-W/2,W,(.87,.87,.86),r=.01);m.merge(o,ry=-pi/2)
    m2=M()
    o=M()
    for i in range(3):x=-.98+.98*i;b8(o,'gloss',.94,.37,.016,x,0,.006,DK7,r=.004);pb9(o,'neon',.88,.34,.002,x,0,.0155,((.03,.09,.14),(.05,.13,.18),(.03,.08,.12))[i])
    for i in range(3):   # a chart, the radar, the engines
        x=-.98+.98*i;z=.0175
        if i==0:T(o,'neon',[(x-.40,-.06,z),(x-.25,.02,z),(x-.18,.10,z),(x-.02,.06,z),(x+.10,.13,z),(x+.40,.10,z)],.003,4,(.75,.62,.30),k=3);T(o,'neon',[(x-.32,-.13,z),(x-.05,-.06,z),(x+.16,-.10,z),(x+.34,.02,z)],.003,4,(.9,.25,.2));[S(o,'neon',.007,(x+q,p,z),(.9,.25,.2),n=6) for q,p in((-.05,-.06),(.16,-.10))]
        if i==1:[ring(o,'neon',r,.0018,(x-.12,0,z),(.2,.7,.4),n=30,rx=pi/2,q=4) for r in(.05,.10,.15)];T(o,'neon',[(x-.12,0,z),(x-.02,.11,z)],.003,4,(.4,1.,.5));[pb9(o,'neon',.16,.012,.001,x+.26,.10-.05*k,z,(.6,.8,.9)) for k in range(5)]
        if i==2:[(ring(o,'neon',.075,.004,(x-.24+.24*k,.03,z),(.3,.7,.9),n=26,rx=pi/2,q=4),T(o,'neon',[(x-.24+.24*k,.03,z),(x-.24+.24*k+.05*np.cos(k+.6),.03+.05*np.sin(k+.6),z)],.003,4,(1.,.5,.3))) for k in range(3)];[pb9(o,'neon',.64*(.5+.12*k),.010,.001,x-.32+.32*(.5+.12*k),-.085-.025*k,z,(.4,.8,.6)) for k in range(3)]
    m.merge(o,(0,1.075,.010),rx=-.532)
    b8(m,'leather',W+.02,.045,.06,0,.80,.40,SMK,r=.02);b8(m,'mirror',W+.01,.010,.012,0,.70,.292,MS);pb9(m,'neon',W-.2,.008,.02,0,.06,.150,ICE,under=True)
    o=M();ring(o,'black',.17,.016,(0,0,0),DK7,n=36);[T(o,'mirror',[(0,-.02,0),(.16*np.cos(q),0,.16*np.sin(q))],.009,8,MS) for q in(.5,2.64,4.71)];cY(o,'mirror',.035,.03,0,-.03,0,MS);m.merge(o,(0,.80,.50),rx=pi/2-.35);T(m,'steel',[(0,.72,.30),(0,.79,.48)],.022,12,ST7)
    for s in(-1,1):b8(m,'mirror',.05,.10,.05,.62+s*.05,.885,.33,MS,r=.012);S(m,'gloss',.022,(.62+s*.05,.95,.34),DK7,n=12)
    [cY(m,'neon',.008,.006,-.62+.04*i,.872-.0,.36,ICE,n=8) for i in range(6)];return m
def ys_chr():   # captain's chair
    m=M();L(m,'mirror',[(0,0),(.27,0),(.275,.01),(.24,.022),(.05,.05),(.045,.46),(.10,.50),(0,.50)],(0,0,0),MS,n=36);ring(m,'mirror',.20,.012,(0,.24,.06),MS,n=30);_cush(m,0,.57,.03,.56,.13,.54,IVO,'leather',r=.05);o=M();_cush(o,0,.32,0,.52,.62,.12,IVO,'leather',r=.05);_cush(o,0,.72,.02,.30,.17,.10,IVO,'leather',r=.045);b8(o,'gloss',.54,.66,.03,0,.32,-.07,SMK,r=.014);m.merge(o,(0,.60,-.25),rx=-.14)
    for s in(-1,1):T(m,'mirror',[(s*.27,.52,-.18),(s*.31,.66,-.10),(s*.31,.78,.0),(s*.31,.79,.20)],.012,10,MS,k=4);b8(m,'leather',.075,.05,.32,s*.31,.81,.06,SMK,r=.02)
    return m
def ys_sun():   # a wide sun lounger, low as the deck
    m=M();b8(m,'mirror',1.36,.03,1.70,0,.10,.0,MS);b8(m,'black',1.1,.09,1.4,0,.045,0,DK7);pb9(m,'neon',1.16,.008,1.50,0,.083,0,AMB,under=True)
    for s in(-1,1):
        x=s*.345;BW(m,'canvas',.66,.13,1.10,(x,.18,.29),IVO,r=.05,puff=.012,seg=.14);o=M();BW(o,'canvas',.66,.13,.72,(0,0,-.34),IVO,r=.05,puff=.012,seg=.14);m.merge(o,(x,.19,-.24),rx=.42);o=M();cX(o,'canvas',.075,.46,0,0,0,(.62,.62,.62));m.merge(o,(x,.53,-.74))
    BW(m,'terry',.36,.05,.26,(.345,.268,.62),(.95,.95,.93),r=.02,puff=.004,seg=.2);return m
def ys_osf():   # a deck sofa in three long pieces, L-shaped
    m=M();
    def run(x,z,w,d):b8(m,'mirror',w-.10,.05,d-.10,x,.095,z,MS);b8(m,'black',w-.3,.07,d-.3,x,.035,z,DK7);b8(m,'gloss',w,.06,d,x,.15,z,(.80,.81,.82),r=.02)
    run(0,-.02,2.7,.96);run(-.87,.90,.96,.90)
    for i in range(3):BW(m,'canvas',.88,.20,.86,(-.89+.89*i,.27,.0),IVO,r=.06,puff=.015,seg=.16);o=M();BW(o,'canvas',.86,.38,.18,(0,.19,0),IVO,r=.07,puff=.02,seg=.16);m.merge(o,(-.89+.89*i,.36,-.38),rx=-.18)
    BW(m,'canvas',.88,.20,.92,(-.89,.27,.88),IVO,r=.06,puff=.015,seg=.16)
    for x,z,r,Cc in((-1.10,-.10,.5,(.17,.19,.23)),(1.02,-.12,-.35,(.62,.64,.67))):o=M();_cush(o,0,0,0,.44,.40,.14,Cc,'canvas');m.merge(o,(x,.56,z),ry=r,rx=-.3)
    return m
def ys_spa():   # a round-cornered spa pool with a glass side
    m=M();a,b,H_=1.20,.98,.62;q=[tuple(v) for v in _oval(a,b,60,3.6)];sw7(m,'gloss',[(0,.0),(0,H_),(-.16,H_),(-.16,.0)],[p for p in q],(.90,.90,.90),closed=True);sw7(m,'mirror',[(.012,H_-.02),(.012,H_+.008),(-.17,H_+.008),(-.17,H_-.02)],q,MS,closed=True);sw7(m,'neon',[(.008,.05),(.008,.065),(-.01,.065),(-.01,.05)],q,ICE,closed=True)
    i=[tuple(v) for v in _oval(a-.15,b-.15,56,3.6)];_top(m,'gloss',a-.14,b-.14,.06,.03,(.55,.72,.78),p=3.6);sw7(m,'gloss',[(0,.09),(0,.30),(-.26,.30),(-.26,.09)],i,(.70,.84,.88),closed=True);_top(m,'water',a-.155,b-.155,H_-.07,.004,(.70,.92,1.),p=3.6);[S(m,'neon',.02,(x*.86,.44,z*.86),ICE,n=8) for x,z in i[::7]]
    for s in(-1,1):o=M();_cush(o,0,0,0,.34,.12,.10,IVO,'leather',r=.045);m.merge(o,(s*.42,H_+.03,-b+.20),rx=-.3)
    b8(m,'gloss',.90,.20,.32,0,.10,b+.17,(.80,.81,.82),r=.02);b8(m,'gloss',.90,.40,.05,0,.20,b+.025,(.80,.81,.82),r=.01);pb9(m,'neon',.84,.008,.02,0,.196,b+.332,ICE,under=True);return m
def ys_led():   # a line of light to run along a wall
    m=M();b8(m,'alu',2.0,.030,.018,0,0,.009,(.85,.86,.87),r=.004);pb9(m,'neon',1.98,.016,.006,0,0,.020,(1.,.88,.70),under=True);return m
def ys_hal():   # two crossing rings of light on steel wires
    m=M();cY(m,'mirror',.09,.022,0,-.022,0,MS,n=30)
    for R,y,r in((.46,-.62,.16),(.30,-.44,-.30)):
        o=M();sw7(o,'mirror',[(0,0),(0,.045),(-.018,.045),(-.018,0)],[(R*np.cos(t),R*np.sin(t)) for t in np.linspace(0,2*pi,60,endpoint=False)],MS,closed=True);sw7(o,'neon',[(-.018,.004),(-.018,.041),(-.024,.041),(-.024,.004)],[(R*np.cos(t),R*np.sin(t)) for t in np.linspace(0,2*pi,60,endpoint=False)],(1.,.90,.74),closed=True);m.merge(o,(0,y,0),rz=r)
        for t in(.4,2.5,4.6):T(m,'steel',[(.05*np.cos(t),-.02,.05*np.sin(t)),(R*np.cos(t)*np.cos(r),y+.04+R*np.cos(t)*np.sin(r),R*np.sin(t))],.0018,4,PS7)
    return m
def ys_riv():   # a river of glass rods for over the dining table
    m=M();n=34;b8(m,'mirror',2.10,.03,.34,0,-.015,0,MS,r=.008)
    for i in range(n):
        u=i/(n-1);x=-.98+1.96*u
        for k in range(2):z=(-.07,.08)[k]+.05*np.sin(u*9+k);l=.30+.16*np.sin(u*7.5+k*1.3);h=.10+.05*np.cos(u*6);T(m,'steel',[(x,-.03,z),(x,-.03-h,z)],.0014,4,PS7);cY(m,'clear',.011,l,x,-.03-h-l,z,(.96,.98,1.),n=8);cY(m,'neon',.007,.018,x,-.03-h-.015,z,(1.,.90,.74),n=6)
    return m
def ys_flo():   # a floor light: one ribbon of mirror steel, lit along the inside
    m=M();L(m,'nero',[(0,0),(.17,0),(.175,.02),(.16,.03),(0,.03)],(0,0,0),n=34);t=np.linspace(0,1,40);X=.34*np.sin(t*pi*1.35)*t**.5-.02;Y=.03+1.75*np.sin(t*pi*.62)**1.0;Y=.03+1.72*(1-(1-t)**1.7);w=.05
    P=[(x,y) for x,y in zip(X,Y)];d=np.gradient(np.array(P),axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nn=np.c_[-d[:,1],d[:,0]]
    for mt,o0,o1,W,Cc in(('mirror',0,.012,w,MS),('neon',-.005,0,w*.45,(1.,.88,.70))):
        A=np.array(P)+nn*o0;B_=np.array(P)+nn*o1;Q=[tuple(a) for a in A]+[tuple(b) for b in B_[::-1]];V=[];F=[]
        for s in(-1,1):V+=[(x,y,s*W) for x,y in A]+[(x,y,s*W) for x,y in B_]
        N=len(A);g=lambda s,k,i:(s*2+k)*N+i
        for i in range(N-1):
            for a,b,c,e in((g(0,0,i),g(0,0,i+1),g(1,0,i+1),g(1,0,i)),(g(0,1,i),g(1,1,i),g(1,1,i+1),g(0,1,i+1)),(g(0,0,i),g(0,1,i),g(0,1,i+1),g(0,0,i+1)),(g(1,0,i),g(1,0,i+1),g(1,1,i+1),g(1,1,i))):F+=[[a,b,c],[a,c,e]]
        V=np.array(V);F=np.array(F);W3=V[F].reshape(-1,3);f=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]]);want=-np.array([nn[0,0],nn[0,1],0]);F=F if f@want>0 else F[:,::-1];W3=V[F].reshape(-1,3);n1=np.cross(W3[1::3]-W3[0::3],W3[2::3]-W3[0::3]);n1/=np.linalg.norm(n1,axis=1,keepdims=True)+1e-9;m.add(mt,W3,np.arange(len(W3)).reshape(-1,3),W3[:,:2],Cc,np.repeat(n1,3,0))
    return m
def ys_scn():   # wall light: a blade of steel with light behind it   (on the wall)
    m=M();o=M();b8(o,'mirror',.07,.62,.014,0,0,.055,MS,r=.003);m.merge(o,(0,0,0),rz=.12);o=M();b8(o,'mirror',.045,.40,.012,.085,-.06,.035,MS,r=.003);m.merge(o,(0,0,0),rz=.12);o=M();pb9(o,'neon',.045,.56,.004,0,0,.040,(1.,.88,.70));pb9(o,'neon',.028,.34,.004,.085,-.06,.022,(1.,.88,.70));m.merge(o,rz=.12);b8(m,'steel',.06,.14,.036,0,0,.018,ST7);return m
def ys_scu():   # a tall mirror-polished sculpture like a wave closing on itself
    m=M();b8(m,'nero',.46,.90,.46,0,.45,0,r=.006);n=90;t=np.linspace(0,2*pi,n,endpoint=False);P=np.c_[.20*np.sin(t)+.13*np.sin(2*t),1.30+.33*np.cos(t)-.05*np.cos(3*t),.12*np.cos(2*t)+.05*np.sin(t)];d=np.roll(P,-1,0)-np.roll(P,1,0);d/=np.linalg.norm(d,axis=1,keepdims=True);V=[];k=16;c=P.mean(0)
    u=np.array([0,0,1.])
    for i in range(n):
        a=u-d[i]*(u@d[i]);a/=np.linalg.norm(a);u=a;b=np.cross(d[i],a);r=.036+.045*(.5+.5*np.cos(t[i]+2.6));tw=t[i]*1.0;V+=[P[i]+(a*np.cos(q+tw)*r*1.35+b*np.sin(q+tw)*r*.62) for q in np.linspace(0,2*pi,k,endpoint=False)]
    V=np.array(V);F=[]
    e=n
    for i in range(n):
        sh=0
        if i==n-1:   # close the seam with the best turn
            A=V[i*k:(i+1)*k];sh=min(range(k),key=lambda s:np.linalg.norm(A-np.roll(V[:k],-s,0)))
        for j in range(k):a=i*k+j;b=i*k+(j+1)%k;c1=((i+1)%n)*k+(j+sh)%k;d1=((i+1)%n)*k+(j+1+sh)%k;F+=[[a,b,d1],[a,d1,c1]]
    m.add('mirror',V,np.array(F),V[:,:2],MS);cY(m,'mirror',.05,.06,0,.90,.02,MS,n=22);return m
def ys_orb():   # three mirror balls
    m=M();[S(m,'mirror',r,(x,r,z),MS,n=30) for x,z,r in((0,0,.22),(.33,.10,.13),(.10,.30,.085))];return m
def ys_isl():   # kitchen island: marble folded over both ends, a cooktop you hardly see
    m=M();W,D_=2.10,.92;b8(m,'nero',W,.045,D_,0,.8975,0,r=.004);[b8(m,'nero',.045,.875,D_,s*(W/2-.0225),.4375,0,r=.004) for s in(-1,1)];b8(m,'gloss',W-.10,.72,D_-.20,0,.46,-.03,(.88,.87,.85),r=.004);b8(m,'black',W-.2,.10,D_-.30,0,.05,-.03,DK7);[b8(m,'gloss',(W-.12)/4-.006,.70,.014,-(W-.12)/2+(W-.12)/8*(2*i+1),.46,s*(D_/2-.10)-.03,(.88,.87,.85),r=.003) for i in range(4) for s in(-1,1)];[pb9(m,'mirror',W-.10,.012,.016,0,.825,s*(D_/2-.098)-.03,MS) for s in(-1,1)];pb9(m,'neon',W-.12,.010,.02,0,.868,D_/2-.09,AMB,under=True)
    b8(m,'gloss',.80,.006,.50,-.45,.922,.02,(.015,.016,.018),r=.002);[ring(m,'gloss',r,.0018,(-.45+x,.9255,.02+z),(.35,.36,.38),n=32,q=4) for x,z,r in((-.20,.0,.10),(.18,-.10,.08),(.18,.12,.07))]
    [S(m,'gloss',.038,(.60+.07*(i%3)-.03*(i//3),.985+.055*(i//3),.02+.05*(i%2)),((.86,.70,.10),(.45,.62,.12),(.86,.70,.10))[i%3],n=14) for i in range(5)];L(m,'mirror',[(0,0),(.08,0),(.17,.05),(.19,.09),(.18,.09),(.07,.012),(0,.012)],(.64,.92,.04),MS,n=36);return m
def ys_wal():   # a flush kitchen wall: refrigerator, ovens and wine behind smoked glass
    m=M();W,H_,D_=2.60,2.10,.62;b8(m,'black',W-.04,.08,D_-.08,0,.04,-.02,DK7);b8(m,'gloss',W,H_-.08,D_-.02,0,.04+H_/2,-.01,(.40,.39,.37),r=.004);w=W/4;z=D_/2
    for i in(0,1):b8(m,'steel',w-.008,1.36,.016,-W/2+w*(i+.5),1.40,z-.012,ST7,r=.003);b8(m,'steel',w-.008,.60,.016,-W/2+w*(i+.5),.40,z-.012,ST7,r=.003);b8(m,'mirror',.016,1.0,.024,-W/2+w+(-.04 if i==0 else .04),1.40,z+.008,MS,r=.004)
    x=-W/2+w*2.5;b8(m,'gloss',w-.008,.56,.016,x,1.34,z-.012,(.02,.021,.023),r=.003);b8(m,'gloss',w-.008,.44,.016,x,.83,z-.012,(.02,.021,.023),r=.003);[b8(m,'mirror',w-.12,.014,.024,x,y,z+.012,MS,r=.004) for y in(1.555,.995)];pb9(m,'neon',.12,.022,.002,x,1.59,z-.002,ICE);[b8(m,'gloss',w-.008,h,.016,x,y,z-.012,(.86,.85,.83),r=.003) for y,h in((1.86,.44),(.35,.50))]
    x=-W/2+w*3.5;b8(m,'gloss',w-.05,1.90,.40,x,1.08,-.02,DK7) if 0 else None;pb9(m,'neon',w-.10,1.84,.002,x,1.08,z-.030+.012,(.34,.22,.12))
    for r in range(8):
        y=.26+.225*r;pb9(m,'steel',w-.08,.008,.012,x,y-.045,z-.012,PS7)
        for k in range(5):cZ(m,'gloss',.036,.004,x-.21+.105*k,y,z-.016,((.10,.03,.04),(.05,.12,.06),(.14,.10,.04))[(k*3+r)%3],n=14);cZ(m,'steel',.013,.006,x-.21+.105*k,y,z-.012,(PS7,(.75,.60,.35))[(k+r)%2],n=10)
    b8(m,'clear',w-.008,1.98,.006,x,1.08,z+.001,(.55,.55,.57));b8(m,'mirror',.016,1.0,.024,x-w/2+.05,1.30,z+.014,MS,r=.004);return m
def ys_snk():   # a run of counter with a black sink
    m=M();W,D_=2.20,.62;b8(m,'black',W-.06,.10,D_-.10,0,.05,-.03,DK7);b8(m,'gloss',W-.01,.775,D_-.05,0,.4875,-.02,(.88,.87,.85),r=.004);[b8(m,'gloss',W/4-.006,.72,.014,-W/2+W/8*(2*i+1),.46,D_/2-.040,(.88,.87,.85),r=.003) for i in range(4)];pb9(m,'mirror',W-.02,.012,.016,0,.835,D_/2-.044,MS);b8(m,'nero',W,.042,D_,0,.896,0,r=.004);b8(m,'gloss',.72,.004,.42,.25,.9185,.02,(.03,.032,.036),r=.002);b8(m,'steel',.62,.003,.34,.25,.9215,.02,(.30,.31,.33),r=.001);cY(m,'mirror',.022,.003,.25,.923,.02,MS,n=16)
    T(m,'mirror',[(.25,.917,-.22),(.25,1.26,-.22),(.25,1.32,-.15),(.25,1.30,-.02),(.25,1.20,.01)],.013,12,MS,k=5);cY(m,'mirror',.020,.05,.25,.917,-.22,MS,n=16);b8(m,'mirror',.07,.010,.012,.30,.955,-.22,MS)
    b8(m,'steel',.22,.30,.24,-.75,1.067,-.10,PS7,r=.014);b8(m,'gloss',.18,.10,.012,-.75,1.15,.024,DK7);pb9(m,'neon',.06,.03,.002,-.75,1.155,.031,ICE);b8(m,'gloss',.19,.012,.12,-.75,.928,.07,DK7);cY(m,'ceramic',.032,.06,-.75,.934,.07,(.97,.97,.96),n=18);T(m,'steel',[(-.77,1.09,.03),(-.77,1.07,.07),(-.77,1.03,.07)],.007,8,PS7);T(m,'steel',[(-.73,1.09,.03),(-.73,1.07,.07),(-.73,1.03,.07)],.007,8,PS7);return m
def ys_dsk():   # a desk like a wing
    m=M();o=M();slab(o,'gloss',np.array([(-.85,-.30),(.60,-.36),(.88,-.10),(.86,.30),(-.70,.34),(-.88,.10)]),0,.045,(.90,.89,.87),.008);m.merge(o,(0,.70,0));o=M();upr(o,'mirror',[(-.30,0),(.18,0),(.30,.70),(.02,.70)],-.02,.04,MS,r=.003);m.merge(o,(-.55,0,0),ry=pi/2);b8(m,'gloss',.42,.50,.50,.52,.45,.0,SMK,r=.008);b8(m,'black',.34,.20,.40,.52,.10,.0,DK7);[b8(m,'mirror',.40,.006,.012,.52,.36+.17*i,.252,MS) for i in range(3)]
    b8(m,'steel',.34,.010,.24,-.05,.750,.05,ST7,r=.004);o=M();b8(o,'steel',.34,.23,.008,0,.115,0,ST7,r=.003);pb9(o,'neon',.32,.205,.001,0,.118,.0045,(.10,.20,.30));m.merge(o,(-.05,.755,-.075),rx=-.30);[pb9(m,'black',.028,.003,.018,-.19+.035*i,.7555,.02+.028*j,DK7) for i in range(9) for j in range(4)];return m
def ys_plt():   # a mirror cube with a clump of blades
    m=M();b8(m,'mirror',.42,.46,.42,0,.23,0,MS,r=.006);b8(m,'soil',.38,.01,.38,0,.462,0,(.5,.4,.32));rg=np.random.RandomState(3)
    for i in range(34):
        a=i*2.4;r=.02+.13*np.sqrt(i/34);h=.55+.35*rg.rand();l=.10+.26*rg.rand();c,s_=np.cos(a),np.sin(a);P=[]
        for u in np.linspace(0,1,6):w=.017*(1-u**2)+.002;q=np.array([(r+l*u**2)*c,.46+h*(u-.18*u**3),(r+l*u**2)*s_]);P.append([q+np.array([-s_,0,c])*w,q-np.array([-s_,0,c])*w])
        sheet7(m,'leafm',P,(.22+.10*rg.rand(),.42+.12*rg.rand(),.18),.003)
    return m
# ---------- fittings of an ocean sailboat: pale oak, oat cushions, stainless steel, and an edge on everything so nothing slides off
OK7,OK8,OAT,NVY=(1.12,.98,.80),(.86,.70,.52),(.80,.75,.67),(.10,.16,.26)
def _fid(m,w,d,x,y,z,h=.035,sides='nsew'):   # the little rail round a top at sea
    if 's' in sides:b8(m,'oak',w,h,.018,x,y+h/2,z+d/2-.009,OK8,r=.005)
    if 'n' in sides:b8(m,'oak',w,h,.018,x,y+h/2,z-d/2+.009,OK8,r=.005)
    if 'e' in sides:b8(m,'oak',.018,h,d,x+w/2-.009,y+h/2,z,OK8,r=.005)
    if 'w' in sides:b8(m,'oak',.018,h,d,x-w/2+.009,y+h/2,z,OK8,r=.005)
def oc_set():   # a saloon settee you can sleep on; the cloth in front ties up to keep the sleeper in
    m=M();W=1.96;b8(m,'oak',W,.32,.60,0,.16,.0,OK7,r=.008);[b8(m,'oak',W/3-.03,.22,.012,-W/3+W/3*i,.17,.303,OK8,r=.004) for i in range(3)];[cZ(m,'black',.016,.004,-W/3+W/3*i,.23,.309,DK7,n=14) for i in range(3)]
    for i in(-1,1):BW(m,'linen',W/2-.01,.13,.60,(i*W/4,.385,.0),OAT,r=.045,puff=.012,seg=.15);o=M();BW(o,'linen',W/2-.01,.40,.11,(0,.20,0),OAT,r=.045,puff=.014,seg=.15);m.merge(o,(i*W/4,.43,-.25),rx=-.16)
    b8(m,'canvas',W-.16,.045,.05,0,.33,.325,NVY,r=.02);[T(m,'cord',[(x,.33,.33),(x,.27,.335)],.004,5,WH7) for x in(-.7,0,.7)];o=M();_cush(o,0,0,0,.40,.36,.13,NVY,'canvas');m.merge(o,(-.74,.62,-.08),rx=-.28,ry=.25);return m
def oc_tab():   # a folding saloon table: two leaves on a strong middle with a locker for bottles
    m=M();W=1.10;b8(m,'oak',W-.10,.56,.16,0,.34,0,OK7,r=.01);b8(m,'oak',W-.02,.06,.24,0,.03,0,OK8,r=.01);b8(m,'oak',W,.028,.26,0,.700,0,OK7,r=.006);[b8(m,'oak',W,.026,.36,0,.700,s*.312,OK7,r=.006) for s in(1,)];_fid(m,W,.36,0,.713,.312,.022,'s');_fid(m,W,.26,0,.714,0,.022,'n')
    b8(m,'oak',W,.36,.024,0,.515,-.150,OK7,r=.006);[cX(m,'steel',.008,.08,x,.695,z,ST7,n=8) for x in(-.35,.35) for z in(.131,-.131)];[(b8(m,'oak',.03,.03,.30,x,.665,.22,OK8),T(m,'steel',[(x,.655,.34),(x,.42,.085)],.007,7,ST7)) for x in(-.36,.36)]
    b8(m,'oak',W*.5,.012,.10,0,.716,0,OK8,r=.003);cX(m,'steel',.012,W*.8,0,.12,.115,ST7,n=12);[b8(m,'steel',.02,.03,.05,x,.12,.095,ST7) for x in(-.42,.42)];return m
def oc_nav():   # the chart table: a sloping lid, a chart, dividers, the instruments and radio above
    m=M();W=.98;b8(m,'oak',W,.60,.10,0,.30,-.22,OK7);[b8(m,'oak',.035,.70,.56,s*(W/2-.018),.35,.0,OK7,r=.008) for s in(-1,1)];o=M();b8(o,'oak',W,.09,.60,0,0,0,OK7,r=.012);pb9(o,'card',W-.18,.003,.44,0,.047,.0,(.93,.92,.84));pb9(o,'card',.30,.0015,.42,-.24,.0495,.0,(.90,.80,.55));T(o,'card',[(-.09,.0515,-.20),(-.13,.0515,-.08),(-.06,.0515,.04),(-.10,.0515,.20)],.0022,4,(.40,.36,.26),k=4)
    [T(o,'card',[(-.05+.09*i,.0515,-.19),(-.02+.09*i,.0515,0),(-.07+.10*i,.0515,.19)],.0012,4,(.45,.62,.74),k=3) for i in range(4)];T(o,'card',[(-.04,.052,.15),(.30,.052,-.14)],.0018,4,RD7);_fid(o,W,.60,0,.045,0,.02,'s')
    b8(o,'clear',.30,.004,.09,.16,.055,.10,(.9,.95,.95));T(o,'steel',[(.20,.056,-.08),(.24,.062,-.14),(.29,.056,-.09)],.004,6,PS7);cX(o,'oak',.004,.15,.0,.058,-.12,YL7,n=6);m.merge(o,(0,.735,0),rx=.10)
    b8(m,'oak',W,.56,.12,0,1.10,-.27,OK7,r=.008);b8(m,'gloss',.34,.22,.02,-.27,1.20,-.205,DK7,r=.006);pb9(m,'neon',.30,.18,.002,-.27,1.20,-.194,(.05,.16,.26));T(m,'neon',[(-.40,1.16,-.1925),(-.32,1.21,-.1925),(-.24,1.18,-.1925),(-.14,1.25,-.1925)],.0025,4,(.8,.7,.3),k=3);[(b8(m,'gloss',.11,.11,.018,-.01+.13*i,1.255,-.205,DK7,r=.01),cZ(m,'card',.042,.002,-.01+.13*i,1.255,-.196,WH7,n=24)) for i in range(3)]
    for i in range(3):o=M();pb9(o,'card',.003,.034,.001,0,.014,0,RD7);m.merge(o,(-.01+.13*i,1.255,-.1925),rz=(-.8,.5,1.6)[i])
    b8(m,'gloss',.26,.10,.03,.09,1.10,-.20,DK7,r=.008);pb9(m,'neon',.10,.045,.002,.05,1.105,-.184,(.55,.32,.08));cZ(m,'gloss',.014,.014,.17,1.10,-.185,GR7,n=14);T(m,'black',[(.27,1.13,-.19),(.29,1.02,-.16),(.27,.94,-.16),(.24,1.0,-.18)],.005,6,DK7,k=5);b8(m,'gloss',.06,.10,.035,.36,1.12,-.19,DK7,r=.012);[ _sw(m,-.40+.07*i,1.02,-.202,i%2,GN7) for i in range(6)]
    T(m,'steel',[(.40,1.38,-.24),(.40,1.52,-.22),(.32,1.54,-.10)],.006,7,DK7,k=5);S(m,'neon',.016,(.32,1.535,-.09),(1.,.35,.25),n=10);return m
def oc_sea():   # the chart table's seat, on one leg
    m=M();cY(m,'steel',.16,.012,0,0,0,ST7,n=28);cY(m,'steel',.035,.38,0,.01,0,PS7,n=18);BW(m,'linen',.46,.09,.40,(0,.435,0),NVY,r=.035,puff=.012,seg=.12);o=M();BW(o,'linen',.42,.24,.06,(0,.12,0),NVY,r=.028,puff=.01,seg=.12);m.merge(o,(0,.52,-.19),rx=-.12);T(m,'steel',[(0,.40,-.12),(0,.46,-.23),(0,.62,-.235)],.012,8,ST7);return m
def oc_stv():   # a stove hung on pins so that the pots stay level when the boat leans
    m=M();W=.56;[b8(m,'steel',.02,.62,.50,s*.33,.45,0,ST7,r=.004) for s in(-1,1)];b8(m,'steel',.70,.10,.50,0,.05,0,(.55,.56,.58));o=M();b8(o,'steel',W,.50,.46,0,-.16,0,ST7,r=.012);b8(o,'gloss',W-.08,.28,.012,0,-.22,.235,(.03,.03,.035),r=.006);cX(o,'steel',.010,W-.12,0,-.055,.265,PS7,n=12);[b8(o,'steel',.02,.012,.04,s*(W/2-.08),-.055,.247,PS7) for s in(-1,1)];[cZ(o,'black',.017,.022,-.18+.12*i,.045,.235,DK7,n=14) for i in range(4)]
    b8(o,'black',W-.04,.012,.42,0,.095,0,DK7);[(cY(o,'steel',.040,.012,x,.10,z,GR7,n=18),[T(o,'black',[(x+.02*np.cos(a),.125,z+.02*np.sin(a)),(x+.09*np.cos(a),.125,z+.09*np.sin(a))],.004,5,DK7) for a in np.arange(.78,6.3,1.57)]) for x,z in((-.14,.09),(.14,.09),(0,-.11))]
    [T(o,'steel',[(-W/2,.10,z),(-W/2,.165,z),(W/2,.165,z),(W/2,.10,z)],.006,8,PS7) for z in(-.22,.22)];[T(o,'steel',[(x,.165,-.22),(x,.165,.22)],.006,8,PS7) for x in(-W/2,W/2)];cY(o,'steel',.095,.13,-.14,.13,.09,PS7,n=28);cY(o,'steel',.098,.010,-.14,.26,.09,ST7,n=28);S(o,'black',.015,(-.14,.285,.09),DK7,n=10);T(o,'black',[(-.05,.24,.11),(.06,.245,.14)],.011,8,DK7)
    m.merge(o,(0,.72,0),rx=.07);[cX(m,'steel',.022,.05,s*.315,.74,0,PS7,n=16) for s in(-1,1)];cX(m,'steel',.012,.70,0,.80,.30,PS7,n=12);[T(m,'steel',[(s*.33,.74,.24),(s*.34,.80,.30)],.010,8,PS7) for s in(-1,1)];return m
def oc_gal():   # a galley counter: two deep sinks near the middle of the boat, a cold box that opens from above
    m=M();W,D_=1.50,.60;b8(m,'oak',W,.10,D_-.08,0,.05,-.04,OK8);b8(m,'oak',W,.76,D_-.02,0,.47,-.01,OK7,r=.006);b8(m,'quartz',W,.030,D_,0,.875,0,(.93,.93,.92),r=.006);_fid(m,W,D_,0,.89,0,.045,'se')
    for i,(x,w) in enumerate(((-.56,.34),(-.18,.34),(.38,.68))):b8(m,'oak',w-.02,.62,.014,x,.46,D_/2-.010,OK8,r=.005);cZ(m,'steel',.018,.006,x+w/2-.06,.68,D_/2+.0,PS7,n=16)
    for x in(-.56,-.24):b8(m,'steel',.28,.004,.36,x,.892,-.02,PS7,r=.001);b8(m,'steel',.24,.003,.32,x,.8955,-.02,(.36,.37,.39),r=.001);cY(m,'steel',.02,.003,x,.897,-.02,PS7,n=14)
    T(m,'steel',[(-.40,.89,-.24),(-.40,1.10,-.24),(-.40,1.15,-.19),(-.40,1.13,-.08)],.011,10,PS7,k=4);cY(m,'steel',.013,.10,-.62,.89,-.25,ST7,n=12);T(m,'steel',[(-.62,.98,-.25),(-.62,.985,-.17)],.008,8,ST7);b8(m,'quartz',.42,.022,.38,.36,.902,-.02,(.86,.87,.87),r=.006);ring(m,'steel',.03,.004,(.36,.915,.10),PS7,n=18,q=5)
    T(m,'steel',[(.63,.89,.24),(.63,1.02,.24),(.63,1.02,-.20),(.63,.89,-.20)],.010,8,PS7,k=0);[(b8(m,'black',.05,.02,.09,x,.10,D_/2-.02,DK7)) for x in(-.50,-.36)];return m
def oc_shf():   # galley shelves with a bar in front of the plates and mugs   (on the wall)
    m=M();W=1.2;b8(m,'oak',W,.52,.014,0,0,.007,OK7);[b8(m,'oak',.018,.52,.20,s*(W/2-.009),0,.10,OK7,r=.005) for s in(-1,1)];b8(m,'oak',.018,.52,.20,.0,0,.10,OK7);[b8(m,'oak',W-.02,.018,.20,0,y,.10,OK7) for y in(-.25,.0)];[cX(m,'steel',.007,W-.03,0,y+.075,.193,PS7,n=10) for y in(-.25,0)]
    [cZ(m,'ceramic',.085,.012,-.51+.022*i,.105,.03,(.95,.95,.93),n=4) if 0 else None for i in range(0)]
    for i in range(6):o=M();L(o,'ceramic',[(0,0),(.05,0),(.095,.014),(.094,.018),(.05,.005),(0,.005)],(0,0,0),((.95,.95,.93),(.45,.58,.68))[i%2],n=26);m.merge(o,(-.52+.035*i,.108,.105),rz=-pi/2+.1)
    for i in range(3):cY(m,'enamel',.038,.085,-.24+.09*i,.009,.10,((.93,.93,.90),NVY,(.72,.20,.14))[i],n=20)
    for i in range(5):cY(m,'clear',.040,.15,-.52+.105*i,-.241,.10,(.92,.95,.96),n=18);cY(m,'grain' if i%2 else 'soil',.036,.10,-.52+.105*i,-.239,.10,((.95,.85,.6),(.9,.75,.5))[i%2],n=14);cY(m,'steel',.041,.02,-.52+.105*i,-.091,.10,ST7,n=18)
    for i in range(7):b8(m,'card',.022+.006*(i%3),.18+.02*(i%2),.13,.07+.034*i,-.241+.09+.01*(i%2),.09,((.16,.28,.42),(.72,.24,.16),(.88,.84,.72),(.20,.40,.34))[i%4],r=.002)
    for i in range(3):cY(m,'gloss',.034,.17-.02*i,.36+.085*i,-.241,.10,((.80,.66,.20),(.62,.20,.14),(.86,.86,.82))[i],n=16);cY(m,'black',.02,.03,.36+.085*i,-.071-.02*i,.10,DK7,n=12)
    [L(m,'ceramic',[(0,0),(.05,0),(.075,.05),(.072,.05),(.045,.006),(0,.006)],(.13+.17*i,.009,.10),(.90,.91,.90),n=24) for i in range(3)];return m
def oc_ber():   # the V-berth in the bow
    m=M();O=lambda e=0:[(-.98+e,-1.0+e),(.98-e,-1.0+e),(.98-e,-.55),(.36-e*.6,1.02-e),(-.36+e*.6,1.02-e),(-.98+e,-.55)]
    slab(m,'oak',O(),0,.50,OK7,.010);slab(m,'linen',O(.03),.50,.15,(.90,.88,.83),.03);slab(m,'linen',[(-.95,-.42),(.95,-.42),(.91,-.38),(.35,.98),(-.35,.98),(-.91,-.38)],.63,.05,NVY,.02)
    [b8(m,'oak',.50,.26,.014,x,.26,-1.004,OK8,r=.004) for x in(-.55,.55)];[cZ(m,'steel',.016,.006,x,.33,-1.017,PS7,n=14) for x in(-.55,.55)]
    for s in(-1,1):o=M();BW(o,'linen',.62,.14,.40,(0,0,0),(.94,.93,.90),r=.055,puff=.03,seg=.12);m.merge(o,(s*.42,.73,-.72),rx=.12);o=M();BW(o,'canvas',.40,.12,.30,(0,0,0),((.72,.24,.16),OAT)[s>0],r=.05,puff=.025,seg=.12);m.merge(o,(s*.42,.80,-.55),rx=.35)
    return m
def oc_dbl():   # an aft cabin bed with drawers and a raised edge
    m=M();W,D_=1.40,2.00;b8(m,'oak',W,.46,D_,0,.23,0,OK7,r=.01);[b8(m,'oak',.60,.20,.014,s*.33,.24,D_/2+.004,OK8,r=.004) for s in(-1,1)];[cZ(m,'steel',.016,.006,s*.33,.29,D_/2+.011,PS7,n=14) for s in(-1,1)];b8(m,'oak',W,.12,.03,0,.52,D_/2-.015,OK8,r=.01);BW(m,'linen',W-.04,.15,D_-.06,(0,.54,-.02),(.92,.90,.86),r=.05,puff=.01,seg=.18);BW(m,'linen',W-.02,.07,1.25,(0,.635,.30),(.62,.68,.70),r=.03,puff=.012,seg=.16,wr=.003)
    [BW(m,'linen',.58,.13,.40,(s*.33,.67,-.72),(.95,.94,.91),r=.055,puff=.03,seg=.12) for s in(-1,1)];b8(m,'oak',W,.40,.03,0,.66,-D_/2+.015,OK7,r=.01);return m
def oc_bun():   # two sea berths one above the other, with cloths that hold you in
    m=M();W,D_=1.96,.70
    for x in(-W/2+.02,W/2-.02):b8(m,'oak',.04,1.62,D_,x,.81,0,OK7,r=.01)
    for y in(.34,1.10):b8(m,'oak',W-.08,.07,D_,0,y,0,OK7,r=.008);BW(m,'linen',W-.10,.11,D_-.06,(0,y+.09,0),OAT,r=.04,puff=.01,seg=.18);BW(m,'linen',.46,.10,.34,(-.68,y+.19,0),(.95,.94,.91),r=.045,puff=.025,seg=.12);sheet7(m,'canvas',[[(x,y+.05+q,D_/2-.005+.012*np.sin(q*8+x*3)) for q in np.linspace(0,.30,5)] for x in np.linspace(-.38,.86,9)],NVY,.008);[T(m,'cord',[(x,y+.34,D_/2),(x+(-.03 if x<0 else .03),y+.58 if y<1 else y+.50,D_/2-.02)],.004,5,WH7) for x in(-.36,.84)];BW(m,'wool',.80,.05,D_-.08,(.40,y+.165,0),((.72,.24,.16),(.30,.42,.48))[y>1],r=.02,puff=.008,seg=.16)
    b8(m,'oak',W-.08,.26,.03,0,.17,D_/2-.03,OK7);[b8(m,'oak',.03,.02,.20,W/2-.12,.62+.24*i,D_/2-.02,OK8) for i in range(0)];[T(m,'steel',[(-W/2+.04,y,D_/2+.02),(-W/2+.34,y,D_/2+.02)],.012,8,PS7) for y in(.62,.90)];[T(m,'steel',[(x,.40,D_/2+.02),(x,1.12,D_/2+.02)],.010,8,PS7) for x in(-W/2+.06,-W/2+.32)];return m
def oc_hed():   # a marine toilet with a hand pump beside it
    m=M();b8(m,'gloss',.56,.16,.52,0,.08,-.02,(.90,.90,.89),r=.02);L(m,'ceramic',[(0,0),(.11,0),(.10,.05),(.15,.16),(.185,.22),(.185,.235),(.13,.235),(.10,.14),(0,.10)],(-.04,.16,.04),(.97,.97,.96),n=34);o=M();slab(o,'gloss',_oval(.185,.21,40,2.2),0,.022,(.95,.95,.94),.008);m.merge(o,(-.04,.396,.05));cY(m,'ceramic',.07,.09,-.04,.16,-.17,(.97,.97,.96),n=20)
    cY(m,'gloss',.045,.26,.19,.16,.04,WH7,n=20);cY(m,'steel',.008,.12,.19,.42,.04,ST7,n=8);cX(m,'black',.017,.11,.19,.545,.04,DK7,n=12);b8(m,'gloss',.09,.05,.07,.19,.19,.04,GR7,r=.01);T(m,'plas',[(.19,.22,-.01),(.19,.22,-.12),(.06,.24,-.20),(-.02,.22,-.18)],.022,10,WH7,k=4);T(m,'plas',[(.22,.20,.04),(.255,.22,-.02),(.24,.40,-.24),(.24,.50,-.26)],.016,8,(.20,.21,.22),k=4);b8(m,'gloss',.04,.014,.016,.19,.23,.085,RD7);return m
def oc_bas():   # a small washbasin with a mirror locker above
    m=M();b8(m,'oak',.62,.70,.40,0,.45,-.01,OK7,r=.008);b8(m,'oak',.56,.08,.34,0,.05,-.02,OK8);[b8(m,'oak',.285,.58,.012,s*.148,.44,.195,OK8,r=.004) for s in(-1,1)];[cZ(m,'steel',.013,.005,s*.04,.62,.202,PS7,n=12) for s in(-1,1)];b8(m,'quartz',.64,.028,.43,0,.814,0,(.95,.95,.94),r=.006);o=M();slab(o,'ceramic',_oval(.19,.135,40,2.4),0,.006,(.97,.97,.96),.002);slab(o,'gloss',_oval(.17,.115,40,2.4),.004,.004,(.72,.75,.77),.001);m.merge(o,(0,.828,.03));cY(m,'steel',.015,.003,0,.836,.03,PS7,n=14);T(m,'steel',[(0,.828,-.15),(0,.95,-.15),(0,.985,-.11),(0,.97,-.03)],.010,9,PS7,k=4)
    b8(m,'oak',.62,.56,.12,0,1.44,-.15,OK7,r=.008);b8(m,'mirror',.56,.50,.006,0,1.44,-.087,(1,1,1),r=.002);cX(m,'neon',.010,.50,0,1.745,-.11,(1.,.90,.74),n=8);b8(m,'steel',.54,.02,.03,0,1.765,-.12,ST7);cX(m,'steel',.008,.40,0,.735,.235,PS7,n=10);[T(m,'steel',[(s*.20,.735,.20),(s*.20,.735,.235)],.008,7,PS7) for s in(-1,1)];return m
def oc_loc():   # a hanging locker with louvres, so the clothes stay dry
    m=M();W,H_,D_=.62,1.78,.50;b8(m,'oak',W,H_,D_,0,H_/2,0,OK7,r=.012);b8(m,'oak',W-.08,H_-.14,.016,0,H_/2+.01,D_/2+.004,OK8,r=.005);
    for a,b in((.16,.78),(.94,1.64)):
        pb9(m,'black',W-.22,b-a,.002,0,(a+b)/2,D_/2+.0125,DK7);n=int((b-a)/.034)
        for i in range(n):o=M();b8(o,'oak',W-.21,.030,.008,0,0,0,OK7,r=.002);m.merge(o,(0,a+.017+.034*i,D_/2+.018),rx=-.6)
    cZ(m,'steel',.020,.008,W/2-.09,.86,D_/2+.013,PS7,n=16);ring(m,'steel',.013,.003,(W/2-.09,.86,D_/2+.024),PS7,n=14,rx=pi/2,q=5);_fid(m,W,D_,0,H_,0,.03,'sew');return m
def oc_win():   # a two-speed winch with its handle
    m=M();L(m,'steel',[(0,0),(.115,0),(.115,.015),(.088,.03),(.075,.07),(.080,.13),(.105,.155),(.108,.17),(.096,.18),(.096,.19),(.108,.20),(.105,.215),(.06,.222),(0,.222)],(0,0,0),PS7,n=36);[ring(m,'steel',.079,.003,(0,.075+.012*i,0),ST7,n=30,q=4) for i in range(5)];cY(m,'black',.022,.004,0,.222,0,DK7,n=8)
    b8(m,'steel',.24,.020,.030,.11,.238,0,PS7,r=.006);cY(m,'gloss',.018,.10,.225,.248,0,DK7,n=16);[T(m,'cord',[((.088+.0)*np.cos(a),.066+.045*a/14,.088*np.sin(a)) for a in np.linspace(0,14,44)]+[(.15,.108,.16)],.006,6,(.20,.36,.60))];return m
def oc_whl():   # a steering pedestal: compass, instruments and a big thin wheel
    m=M();o=M();upr(o,'gloss',[(-.13,0),(.13,0),(.10,.62),(.15,.84),(.02,.98),(-.12,.98),(-.09,.60)],-.10,.20,(.90,.90,.89),r=.012);m.merge(o,ry=-pi/2);cY(m,'steel',.17,.012,0,0,0,ST7,n=30)
    S(m,'clear',.065,(0,1.0,-.04),(.85,.92,.95),sy=.8,n=22);cY(m,'black',.070,.035,0,.955,-.04,DK7,n=26);cY(m,'card',.050,.004,0,.995,-.04,WH7,n=24);b8(m,'card',.006,.002,.09,0,1.001,-.04,RD7,r=.0008)
    o=M();b8(o,'gloss',.34,.20,.03,0,0,0,DK7,r=.012);pb9(o,'neon',.20,.15,.002,-.045,0,.0165,(.05,.16,.24));T(o,'neon',[(-.12,-.04,.018),(-.06,.02,.018),(.02,.0,.018),(.04,.05,.018)],.002,4,(.9,.8,.4),k=3);[pb9(o,'neon',.07,.035,.002,.115,.05-.05*i,.0165,(.10,.30,.22)) for i in range(3)];m.merge(o,(0,.905,.155),rx=-.62)
    ring(m,'steel',.46,.014,(0,.78,.27),PS7,n=60,rx=pi/2,q=9);cZ(m,'steel',.045,.10,0,.78,.20,PS7,n=22);[T(m,'steel',[(0,.78,.27),(.46*np.cos(a),.78+.46*np.sin(a),.27)],.007,8,PS7) for a in np.linspace(pi/2,pi/2+2*pi,6)[:-1]]
    T(m,'steel',[(-.19,.0,.02),(-.19,1.06,.0),(-.14,1.12,.0),(.14,1.12,.0),(.19,1.06,.0),(.19,.0,.02)],.014,10,PS7,k=4);b8(m,'steel',.03,.13,.02,.125,.74,.02,PS7);S(m,'gloss',.02,(.125,.82,.03),RD7,n=10);return m
def oc_lam():   # a lamp on a gimbal: it hangs straight while the boat leans   (on the wall)
    m=M();cZ(m,'steel',.045,.014,0,0,0,PS7,n=26);T(m,'steel',[(0,0,.01),(0,.01,.06),(0,-.01,.085)],.007,8,PS7,k=3);ring(m,'steel',.066,.005,(0,-.01,.15),PS7,n=30,q=6);cY(m,'steel',.040,.05,0,-.085,.15,ST7,n=24);L(m,'glow',[(.036,-.035),(.040,.02),(.030,.085),(.012,.10),(0,.10)],(0,0,.15),(1.,.88,.68),n=24);[cX(m,'steel',.004,.028,s*.053,-.01,.15,PS7,n=6) for s in(-1,1)];cY(m,'steel',.022,.03,0,-.112,.15,ST7,n=16);return m
def oc_raf():   # a life raft packed in its case
    m=M();[b8(m,'steel',.70,.02,.04,0,.05,z,ST7) for z in(-.17,.17)];[b8(m,'steel',.03,.06,.46,x,.03,0,ST7) for x in(-.30,.30)];b8(m,'gloss',.74,.17,.50,0,.145,0,WH7,r=.03);b8(m,'gloss',.74,.17,.50,0,.325,0,WH7,r=.03);b8(m,'black',.75,.014,.51,0,.235,0,DK7);[b8(m,'black',.035,.40,.004,x,.22,s*.252,DK7) for x in(-.20,.20) for s in(-1,1)];[b8(m,'black',.035,.004,.50,x,.412,0,DK7) for x in(-.20,.20)];_tg(m,0,.32,.2515,.20,.11,(.95,.45,.10));return m
def oc_wnd():   # an anchor with its chain and the electric windlass that pulls it up
    m=M();b8(m,'steel',.24,.03,.34,0,.015,-.42,ST7);cX(m,'steel',.07,.10,-.02,.11,-.42,PS7,n=26);cX(m,'steel',.085,.02,.045,.11,-.42,PS7,n=26);cX(m,'steel',.05,.10,.10,.11,-.42,ST7,n=22);b8(m,'gloss',.10,.10,.14,-.10,.08,-.42,DK7,r=.02)
    for i in range(14):o=M();ring(o,'steel',.016,.0045,(0,0,0),ST7,n=10,q=5);m.merge(o,(-.02,.17-.0022*i*(1.2+.1*i),-.36+.040*i),rz=(i%2)*pi/2)
    b8(m,'steel',.10,.04,.60,-.02,.05,.10,ST7,r=.006);cX(m,'black',.03,.08,-.02,.09,.38,DK7,n=16);o=M();upr(o,'steel',[(-.30,.06),(.18,.10),(.26,.02),(.22,-.02),(-.30,.02)],-.012,.024,PS7,r=.003);m.merge(o,(-.02,.10,.28),ry=-pi/2)
    P=[[(-.02+s*w,.09+yy,.44+zz) for zz,yy in((.0,.03),(.10,.0),(.17,-.07))] for s,w in((-1,.13),(0,.0),(1,.13))];P[1]=[(-.02,.06+yy,.46+zz) for zz,yy in((.0,.02),(.12,-.01),(.22,-.05))];sheet7(m,'steel',P,PS7,.010);T(m,'steel',[(-.15,.12,.44),(-.17,.26,.34),(-.02,.33,.30),(.13,.26,.34),(.11,.12,.44)],.010,8,PS7,k=5);return m
def oc_jak():   # foul-weather jackets and trousers on hooks   (on the wall)
    m=M();b8(m,'oak',.92,.07,.018,0,.0,.009,OK7,r=.006)
    for i,(x,Cc) in enumerate(((-.31,(.86,.20,.10)),(.0,(.95,.72,.10)),(.31,NVY))):
        T(m,'steel',[(x,-.005,.018),(x,-.02,.05),(x,.02,.065)],.006,7,PS7,k=3);BW(m,'canvas',.27,.62,.10,(x,-.36,.075),Cc,r=.045,puff=.016,seg=.11,wr=.006);[BW(m,'canvas',.075,.56,.08,(x+s*.145,-.36,.08),Cc,r=.035,puff=.008,seg=.14,wr=.004) for s in(-1,1)];S(m,'canvas',.075,(x,-.06,.075),Cc,sy=.8,n=14);b8(m,'canvas',.018,.56,.008,x,-.38,.140,(.85,.86,.86));[b8(m,'steel',.055,.018,.006,x+s*.145,-.58,.124,(.9,.92,.93)) for s in(-1,1)]
    return m
def oc_ins():   # wind, speed and depth on three round faces and a chart screen   (on the wall)
    m=M();b8(m,'gloss',.86,.22,.03,0,0,.015,DK7,r=.012)
    for i in range(3):x=-.33+.155*i;cZ(m,'steel',.066,.008,x,0,.030,PS7,n=30);cZ(m,'card',.060,.002,x,0,.0375,WH7 if i<2 else (.06,.08,.10),n=28);[pb9(m,'card',.003,.010,.001,x+.050*np.sin(a),.050*np.cos(a),.0405,DK7 if i<2 else WH7) for a in np.arange(0,6.2,.785)]
    for i,a in((0,.7),(1,-1.2)):o=M();pb9(o,'card',.005,.045,.001,0,.018,0,RD7);m.merge(o,(-.33+.155*i,0,.042),rz=a)
    pb9(m,'neon',.05,.022,.001,-.02,0,.0415,(.3,.8,.7));pb9(m,'neon',.30,.16,.002,.25,0,.031,(.05,.16,.26));T(m,'neon',[(.12,-.03,.0325),(.20,.03,.0325),(.28,.0,.0325),(.39,.05,.0325)],.003,4,(.8,.7,.35),k=3);T(m,'neon',[(.14,-.06,.0325),(.25,-.05,.0325),(.36,.0,.0325)],.0025,4,(.95,.3,.2));return m
def oc_bok():   # a shelf for the ship's library, with a bar so the books stay put   (on the wall)
    m=M();W=1.0;b8(m,'oak',W,.020,.18,0,-.14,.09,OK7,r=.005);b8(m,'oak',W,.30,.014,0,0,.007,OK7);[b8(m,'oak',.02,.30,.18,s*(W/2-.01),0,.09,OK7,r=.006) for s in(-1,1)];cX(m,'steel',.007,W-.03,0,-.03,.172,PS7,n=10);x=-W/2+.03;g=rnd(5);i=0
    while x<.30:w=.020+.020*g.random();h=.17+.07*g.random();b8(m,'card',w,h,.13,x+w/2,-.13+h/2,.085,((.14,.26,.40),(.70,.22,.15),(.86,.82,.70),(.18,.40,.34),(.82,.60,.20),(.30,.30,.34))[i%6],r=.002);pb9(m,'card',w*.7,.012,.001,x+w/2,-.13+h*.75,.1505,(.92,.88,.74));x+=w+.003;i+=1
    S(m,'ceramic',.05,(.39,-.08,.09),(.42,.58,.66),n=16);cY(m,'ceramic',.03,.012,.39,-.132,.09,(.42,.58,.66));return m
def oc_wat():   # nothing but a jerry can rack: water in blue, diesel in yellow, lashed to the deck
    m=M();[b8(m,'oak',.86,.05,.03,0,.18,z,OK8) for z in(-.11,.11)]
    for i,Cc in enumerate((BL7,BL7,YL7)):x=-.27+.27*i;b8(m,'plas',.23,.36,.17,x,.18,0,Cc,r=.022);T(m,'plas',[(x-.08,.35,0),(x-.06,.42,0),(x+.05,.42,0),(x+.06,.35,0)],.014,8,Cc,k=4);cY(m,'black',.022,.03,x+.085,.355,0,DK7,n=14);[b8(m,'plas',.17,.02,.006,x,.12+.09*k,.085,tuple(np.array(Cc)*.8)) for k in range(3)]
    return m
_b='boat ship marine engine room machine mechanical bilge below deck houseboat yacht sailboat';_y='yacht boat ship modern sleek luxury mirror steel';_v='motorhome camper van trailer tiny house rv home on wheels mechanical';_o='sailboat sailing boat ship ocean sea'
add12('Houseboat','Heating and cooling',[('my_dsl','Marine diesel engine','motor propeller shaft gearbox '+_b,my_dsl),('my_gen','Marine generator in a quiet case','electricity power '+_b,my_gen),('my_air','Marine air conditioner and heater','heat pump cooling warm '+_b,my_air),('my_mkr','Water maker','desalination seawater drinking '+_b,my_mkr)])
add12('Houseboat','Heating and cooling',[('my_ful','Fuel tank with filter','diesel '+_b,my_ful),('my_wat','Fresh water tank with pump','drinking '+_b,my_wat),('my_gry','Waste water tanks with treatment plant','sewage gray black holding sanitation toilet '+_b,my_gry),('my_blg','Bilge pump under a lifted grating','float switch '+_b,my_blg)])
add12('Houseboat','Heating and cooling',[('my_bat','Boat batteries with charger and inverter','power electricity '+_b,my_bat)])
add12('Houseboat','Heating and cooling',[('my_sea','Seawater valves and strainers','filter cooling '+_b,my_sea),('my_fir','Fire extinguisher that starts by itself','safety '+_b,my_fir),('my_pan','Twelve-volt switch panel','fuses lights breaker '+_b,my_pan)],'w')
add12('Camping','Heating and cooling',[('rv_lpg','Two propane bottles with regulator','gas cooking heat '+_v,rv_lpg),('rv_tnk','Tanks for under the floor','fresh gray black waste water sewage '+_v,rv_tnk),('rv_bat','House batteries with inverter','power electricity solar '+_v,rv_bat),('rv_wh','Small motorhome water heater','hot gas '+_v,rv_wh),('rv_pmp','Water pump with pressure tank','tap '+_v,rv_pmp),('rv_fur','Motorhome furnace','heater warm air ducts '+_v,rv_fur)])
add12('Yacht','Seating',[('ys_sof','Long curved sofa, ivory','couch sectional '+_y,ys_sof),('ys_sf2','Small curved sofa, ivory','couch loveseat '+_y,ys_sf2),('ys_arm','Round swivel armchair','lounge chair '+_y,ys_arm),('ys_dch','Ivory dining chair on polished runners',_y,ys_dch),('ys_stl','Bar stool on one polished post','counter '+_y,ys_stl),('ys_chr','Captain’s chair in ivory leather','helm wheelhouse '+_y,ys_chr)])
add12('Yacht','Tables',[('ys_cof','Two sliding coffee tables, black and white marble',_y,ys_cof),('ys_sid','Twisted steel side table','end table '+_y,ys_sid),('ys_din','Black marble dining table for eight',_y,ys_din),('ys_bar','Curved bar with a glowing front','drinks counter '+_y,ys_bar),('ys_dsk','Desk shaped like a wing','office laptop computer '+_y,ys_dsk),('ys_nst','Floating nightstand with lamp','bedside table '+_y,ys_nst)])
add12('Yacht','Storage',[('ys_con','Floating sideboard over a line of light','console credenza '+_y,ys_con),('ys_war','Glass wardrobe, lit inside','closet clothes '+_y,ys_war)])
add12('Yacht','Beds',[('ys_bed','Floating bed with a glowing headboard','king double '+_y,ys_bed)])
add12('Yacht','Bathroom',[('ys_van','Marble washstand with a lit mirror','sink basin vanity '+_y,ys_van),('ys_tub','Bathtub shaped like a hull','bath '+_y,ys_tub),('ys_toi','Toilet with a hidden tank','wall hung '+_y,ys_toi)])
add12('Yacht','Kitchen',[('ys_isl','Marble kitchen island with cooktop','stove induction counter '+_y,ys_isl),('ys_wal','Kitchen wall: refrigerator, ovens and wine','fridge oven tall cabinet '+_y,ys_wal),('ys_snk','Marble counter with a dark sink and coffee maker','faucet '+_y,ys_snk)])
add12('Yacht','Outdoors',[('ys_sun','Double sun lounger over a line of light','sunbed deck '+_y,ys_sun),('ys_osf','Corner sofa for the deck','outdoor couch '+_y,ys_osf),('ys_spa','Spa pool with lit steps','hot tub whirlpool '+_y,ys_spa),('ys_hel','Helm with three big screens','wheel steering bridge radar chart '+_y,ys_hel)])
add12('Yacht','Lamps',[('ys_flo','Floor lamp like a bent ribbon of steel','light '+_y,ys_flo)])
add12('Yacht','Lamps',[('ys_led','Strip of light for the wall','led line '+_y,ys_led),('ys_scn','Wall lamp of two steel blades','sconce light '+_y,ys_scn)],'w')
add12('Yacht','Lamps',[('ys_hal','Two crossing rings of light','chandelier pendant halo '+_y,ys_hal),('ys_riv','River of glass rods','chandelier dining light '+_y,ys_riv)],'c')
add12('Yacht','Art',[('ys_scu','Mirror-polished sculpture on a stand','art knot wave '+_y,ys_scu),('ys_orb','Three mirror balls','art spheres '+_y,ys_orb)])
add12('Yacht','Plants',[('ys_plt','Mirror cube planter','plant blades agave '+_y,ys_plt)])
add12('Ocean sailboat','Seating',[('oc_set','Saloon settee with lee cloth','sofa berth bench '+_o,oc_set),('oc_sea','Chart table seat','chair '+_o,oc_sea)])
def ysdor(n=0,op=False,glass=False):   # a smooth door with a long steel pull; or all glass in a frame as thin as a finger
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_;t=.040
    def lf(o,s):
        c=s*w/2;g=w-.004
        if glass:
            for e in(-1,1):b8(o,'gloss',.034,H,t,c+e*(g/2-.017),H/2,0,(1,1,1),r=.003)
            for y in(.017,H-.017):b8(o,'gloss',g-.066,.034,t,c,y,0,(1,1,1),r=.003)
            pbx(o,'clear',g-.066,H-.066,.010,(c,H/2,0),(1,1,1))
        else:
            b8(o,'gloss',g,H,t,c,H/2,0,(1,1,1),r=.003)
            for z in(-1,1):[pb9(o,'steel',g-.002,.008,.0012,c,y,z*(t/2+.0002),PS7) for y in(.55,1.55)]
        hx=c+s*(w/2-(.017 if glass else .07))
        for z in(-1,1):cY(o,'mirror',.012,1.10,hx,.50,z*(t/2+.040),PS7,n=16);[cZ(o,'mirror',.007,.040,hx,y,z*(t/2+.020)-.020,PS7,n=10) for y in(.62,1.48)]
        if not glass:[b8(o,'steel',.012,.10,t+.006,s*.006,y,0,ST7,r=.002) for y in(.25,1.85)]
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M()
        if n==2 and op:s=1 if i<2 else -1;x=s*(-W/2+(.0,.062)[i%2])
        lf(o,s);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
YD7=['#eceae6','#c3c7cb','#5c6268','#22262b','#e6dfd2','#3b4a5c']
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):
        e_=x_+('_o' if o_ else '');F_=not(j_ or o_)
        KIT12.append(('drysw'+e_,'Smooth door with a long steel pull' if F_ else '','flush modern yacht boat doorway door' if F_ else '','d','Doors',OO(ysdor,j_,bool(o_)),YD7));KIT12.append(('drysg'+e_,'All-glass door in a thin frame' if F_ else '','modern yacht boat patio doorway door' if F_ else '','d','Doors',OO(ysdor,j_,bool(o_),True),YD7[::-1]))
add12('Ocean sailboat','Tables',[('oc_tab','Folding saloon table','drop leaf dining '+_o,oc_tab),('oc_nav','Chart table with instruments','navigation desk radio map '+_o,oc_nav)])
add12('Ocean sailboat','Beds',[('oc_ber','Bed for the bow','v-berth cabin '+_o,oc_ber),('oc_dbl','Cabin bed with drawers','double '+_o,oc_dbl),('oc_bun','Two sea bunks with lee cloths','bunk bed '+_o,oc_bun)])
add12('Ocean sailboat','Kitchen',[('oc_stv','Swinging galley stove','gimbal cooker oven '+_o,oc_stv),('oc_gal','Galley counter with two deep sinks','cold box '+_o,oc_gal)])
add12('Ocean sailboat','Kitchen',[('oc_shf','Galley shelves with bars','plates mugs jars '+_o,oc_shf)],'w')
add12('Ocean sailboat','Bathroom',[('oc_hed','Boat toilet with a hand pump','head '+_o,oc_hed),('oc_bas','Small washbasin with mirror locker','sink '+_o,oc_bas)])
add12('Ocean sailboat','Storage',[('oc_loc','Hanging locker with louvers','closet wardrobe '+_o,oc_loc)])
add12('Ocean sailboat','Storage',[('oc_bok','Ship’s library shelf','books '+_o,oc_bok),('oc_jak','Rain jackets on hooks','foul weather coats '+_o,oc_jak)],'w')
add12('Ocean sailboat','Outdoors',[('oc_whl','Steering wheel with compass','helm pedestal '+_o,oc_whl),('oc_win','Winch with handle','rope sheet '+_o,oc_win),('oc_raf','Life raft in its case','safety rescue '+_o,oc_raf),('oc_wnd','Anchor with chain and windlass',_o,oc_wnd),('oc_wat','Cans of water and fuel on deck','jerry can '+_o,oc_wat)])
add12('Ocean sailboat','Outdoors',[('oc_ins','Wind, speed and depth dials','instruments chart plotter '+_o,oc_ins)],'w')
add12('Ocean sailboat','Lamps',[('oc_lam','Swinging cabin lamp','gimbal light sconce '+_o,oc_lam)],'w')
LAMP.update(ys_nst=(.84,.5),ys_flo=(1.35,1.),ys_led=(-.02,.6),ys_scn=(0,.7),ys_hal=(-.55,1.4),ys_riv=(-.50,1.3),oc_lam=(.0,.6),oc_bas=(1.74,.4),ys_van=(1.6,.6),ys_war=(1.6,.4),ys_bed=(1.1,.4),ys_bar=(.6,.4))
KM71={'ys_sof':'linen','ys_sf2':'linen','ys_arm':'velvet','ys_dch':'leather','ys_stl':'leather','ys_chr':'leather','ys_bed':'leather','ys_osf':'canvas','ys_sun':'canvas','oc_set':'linen','oc_sea':'linen','oc_dbl':'linen','oc_ber':'linen','ys_scu':'mirror','ys_con':'gloss','ys_nst':'gloss','ys_isl':'gloss','ys_wal':'gloss','ys_snk':'gloss'};KM71.update({d_+x_+o_:'gloss' for d_ in('drysw','drysg') for x_ in('','w','q') for o_ in('','_o')});KIT2+=KIT12[K71:]
