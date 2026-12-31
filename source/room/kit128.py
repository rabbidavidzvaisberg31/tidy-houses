"""For the one-room farmhouse in the highlands of Jordan: floor mattresses, grain bins of clay, straw trays, a stone roller for the roof. Plain things, our own designs."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K128=len(KIT12);_k='jordan levant village farmhouse '
CL=(.74,.55,.36);CD=(.58,.40,.25);ST=(.74,.68,.58);O=(.62,.42,.25);DK=(.10,.10,.105);SS=(.86,.87,.88);BR=(.92,.74,.42);STR=(.90,.70,.34);W=(.94,.94,.92);RD=(.62,.15,.12);GN=(.16,.36,.26);BL=(.16,.34,.52)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def seat(L_,ends=1):   # a long mattress on the floor against the wall, firm cushions behind it, a block to lean an arm on
    m=M();BW(m,'canvas',L_,.17,.70,(0,.088,.12),W,r=.05,seg=8,puff=.006);n=max(2,round(L_/.68));w=L_/n
    for i in range(n):BW(m,'canvas',w-.02,.44,.17,(-L_/2+w*(i+.5),.385,-.165),(.90,.90,.88),r=.05,seg=7,puff=.035)
    for z in(-.02,.10,.22,.34):b_(m,'linen',L_-.03,.006,.030,0,.1785,z,(.55,.16,.13) if z in(-.02,.34) else (.20,.20,.20),.002)
    if ends:
        for s in ((-1,1) if ends==2 else (0,)):BW(m,'canvas',.26,.27,.44,(s*(L_/2-.14) if s else w/2*(n%2==0),.31,.10),(.62,.20,.16),r=.05,seg=6,puff=.02)
    return m
def bedd():   # the bedding of the whole family, folded and stacked for the day under a cloth
    m=M();b_(m,'oak',1.12,.05,.56,0,.10,0,O,.01);[b_(m,'oak',.07,.08,.5,s*.48,.04,0,O,.008) for s in(-1,1)];y=.125;r=rnd(4)
    for i,(h,c) in enumerate(((.13,(.78,.72,.62)),(.13,(.50,.16,.14)),(.12,(.86,.84,.78)),(.12,(.22,.36,.40)),(.11,(.84,.62,.26)),(.10,(.88,.86,.82)))):
        for q in range(2):BW(m,'linen',1.04-.02*(i%3),h*.5,.50,(r.uniform(-.01,.01),y+h*.25+h*.5*q,0),tuple(v*(1-.05*q) for v in c),r=.024,seg=7,puff=.012)
        y+=h
    for s in(-1,0,1):BW(m,'linen',.34,.15,.40,(s*.345,y+.07,0),W if s else (.80,.42,.34),r=.06,seg=7,puff=.05)
    return m
def bins(n):   # chests of clay and straw for grain, filled from above, emptied through a hole at the foot
    m=M();w=.66
    for i in range(n):
        x=(i-(n-1)/2)*(w+.02);h=1.42+.06*(i%2);BW(m,'concr',w,h,.62,(x,h/2,0),CL,r=.07,seg=9,puff=.02);cy(m,'concr',.17,.05,(x,h+.02,0),CD,24);cy(m,'oak',.135,.03,(x,h+.055,0),O,20);cy(m,'oak',.02,.05,(x,h+.09,0),O,10)
        cy(m,'concr',.085,.035,(x,.30,.318),CD,20,rx=pi/2);cy(m,'canvas',.055,.05,(x,.30,.335),(.78,.70,.56),14,rx=pi/2)
        for j,yy in enumerate((h-.24,h-.36)):   # finger marks in the wet clay, and a row of pressed dots
            T(m,'concr',[(x-w*.40+w*.80*t/12,yy+.022*(1 if t%2 else -1),.322) for t in range(13)],.010,26,CD)
        for t in range(6):S(m,'concr',.018,(x-w*.32+w*.64*t/5,h-.50,.316),CD,n=8)
    return m
def tray(m,c,R_,cols,rx=0.):   # a round tray of coiled straw
    o=M();k=int(R_/.0125)
    Y=lambda r:.004+.045*(r/R_)**4;w=R_/k
    for i in range(k):   # each coil one low ridge
        a,b=w*i,w*(i+1);L(o,'rattan',[(b,Y(b)+.003),((a+b)/2+w*.28,Y((a+b)/2)+.0085),((a+b)/2-w*.28,Y((a+b)/2)+.0085),(a,Y(a)+.003)],(0,0,0),cols[i%len(cols)],44)
    cy(o,'rattan',.012,.006,(0,.006,0),cols[0],10);L(o,'rattan',[(0,.0),(R_*.5,.001),(R_*.8,.016),(R_,.044),(R_+.002,.052)],(0,0,0),cols[0],44);m.merge(o,c,0,1.,rx)
def trays():   # three straw trays hung flat against the wall
    m=M();A=(STR,STR,(.60,.16,.24),STR,(.18,.42,.34),STR,STR,(.60,.16,.24));tray(m,(-.30,.10,.0),.30,A,pi/2);tray(m,(.30,.22,.0),.23,A[2:]+A[:2],pi/2);tray(m,(.22,-.24,.0),.19,A[4:]+A[:4],pi/2);return m
def supper():   # a big straw tray on the floor with bread, oil, olives and tomatoes
    m=M();tray(m,(0,0,0),.42,(STR,STR,(.62,.18,.24),STR,STR,(.20,.42,.34)));r=rnd(3)
    for i in range(4):cy(m,'card',.125,.007,(-.16+.012*i,.025+.008*i,-.10+.01*(i%2)),(.90,.70,.44),24);[S(m,'card',.018,(-.16+r.uniform(-.08,.08),.030+.008*i,-.10+r.uniform(-.08,.08)),(.72,.48,.26),sy=.12,n=8) for _ in range(5)]
    def bowl_(x,z,R_,mat,C):L(m,'ceramic',[(0,.0),(R_*.5,.0),(R_*.9,.03),(R_,.05),(R_*.94,.05),(R_*.82,.032),(0,.018)],(x,.03,z),W,26);cy(m,mat,R_*.86,.004,(x,.068,z),C,22)
    bowl_(.12,-.20,.075,'gloss',(.62,.55,.10));bowl_(.24,-.03,.08,'matte',(.94,.92,.86));bowl_(.02,.05,.085,'matte',(.52,.44,.22));bowl_(.16,.16,.075,'matte',(.30,.33,.14))
    for i in range(16):a=i*2.4;q=.05*(i/16)**.5;S(m,'gloss',.012,(.16+q*cos(a),.105,.16+q*sin(a)),(.20,.24,.08) if i%3 else (.12,.07,.09),n=8)
    for x,z in((-.10,.18),(-.19,.13),(-.13,.25)):S(m,'gloss',.036,(x,.062,z),(.80,.14,.08),sy=.85,n=14)
    for x,z in((-.02,.29),(.05,.31)):rod(m,'gloss',(x-.06,.045,z),(x+.06,.045,z-.02),.016,(.34,.52,.20),12)
    return m
def teaset():   # a dented enamel pot of sweet tea on a round tray, small glasses round it
    m=M();cy(m,'steel',.19,.006,(0,.006,0),SS,40);ring(m,'steel',.188,.005,(0,.013,0),SS,40)
    P=(-.05,.012,0);L(m,'gloss',[(0,0),(.062,0),(.070,.02),(.064,.09),(.044,.125),(0,.128)],P,(.10,.28,.42),28);L(m,'gloss',[(.0,.126),(.044,.126),(.036,.142),(.008,.150),(0,.150)],P,(.10,.28,.42),24);S(m,'black',.010,(-.05,.172,0),DK,n=10)
    T(m,'gloss',[(.008,.045,0),(.040,.075,0),(.052,.115,0),(.064,.125,0)],.009,14,(.10,.28,.42));T(m,'black',[(-.112,.115,0),(-.150,.105,0),(-.152,.06,0),(-.114,.045,0)],.0065,16,DK)
    for i in range(5):
        a=-1.0+i*.55;x,z=.105*cos(a)+.02,.125*sin(a);L(m,'clear',[(0,0),(.019,0),(.020,.004),(.0165,.030),(.0225,.062),(.0205,.062),(.0148,.030),(0,.006)],(x,.010,z),(1,1,1),18);cy(m,'gloss',.0165,.036,(x,.016,z),(.44,.14,.04),16)
    for i in range(6):S(m,'leafc',.014,(-.10+.02*(i%3),.02,.10+.015*(i//3)),(.20,.46,.18),sy=.4,n=8)
    return m
def coffee():   # a pan on a long handle to roast the beans, a mortar, a pot with a beak: all for coffee
    m=M();cy(m,'black',.095,.012,(-.18,.02,.02),DK,28);ring(m,'black',.095,.007,(-.18,.036,.02),DK,30);rod(m,'black',(-.18,.03,.11),(-.18,.10,.46),.008,DK);g=rnd(2)
    for i in range(34):a=i*2.4;q=.08*(i/34)**.5;S(m,'matte',.009,(-.18+q*cos(a),.036,.02+q*sin(a)),(.20,.10,.05),sy=.7,n=6)
    L(m,'oak',[(0,0),(.075,0),(.080,.02),(.050,.06),(.062,.13),(.078,.21),(.066,.21),(.045,.12),(0,.08)],(.04,0,-.10),O,28);rod(m,'oak',(.05,.10,-.10),(.10,.38,-.07),.014,O,12)
    P=(.22,0,.06);L(m,'brass',[(0,0),(.058,0),(.070,.02),(.074,.05),(.036,.12),(.034,.15),(.052,.19),(0,.20)],P,BR,30);L(m,'brass',[(.0,.198),(.050,.198),(.030,.225),(.008,.25),(.006,.28),(0,.285)],P,BR,24);T(m,'brass',[(.262,.165,.06),(.30,.20,.06),(.335,.185,.06),(.348,.150,.06)],.013,16,BR);T(m,'brass',[(.185,.185,.06),(.12,.19,.06),(.112,.12,.06),(.150,.055,.06)],.008,18,BR)
    [cy(m,'ceramic',.022,.035,(.10+.055*i,.0175,.24),W,18) for i in range(3)];return m
def cook():   # two gas rings on a low stand, a blue cylinder beside it
    m=M();b_(m,'white',.62,.06,.36,-.15,.55,0,W,.012);[rod(m,'steel',(-.15+sx*.28,0,sz*.15),(-.15+sx*.28,.53,sz*.15),.012,SS) for sx in(-1,1) for sz in(-1,1)];b_(m,'white',.58,.02,.32,-.15,.16,0,W,.004)
    for x in(-.30,.0):cy(m,'black',.045,.016,(x,.588,0),DK,20);[rod(m,'black',(x-.10*cos(a),.606,-.10*sin(a)),(x+.10*cos(a),.606,.10*sin(a)),.005,DK) for a in(pi/4,-pi/4)];ring(m,'black',.10,.005,(x,.606,0),DK,28)
    [cy(m,'black',.018,.02,(x,.55,.188),DK,14,rx=pi/2) for x in(-.30,.0)]
    L(m,'alu',[(0,0),(.105,0),(.115,.02),(.115,.14),(.108,.14),(.104,.02),(0,.012)],(-.30,.612,0),SS,30);L(m,'alu',[(0,.0),(.117,.0),(.110,.012),(.02,.03),(0,.03)],(-.30,.752,0),SS,30);S(m,'black',.013,(-.30,.795,0),DK,n=10)
    c=(.34,0,-.02);L(m,'gloss',[(0,.02),(.10,.02),(.135,.05),(.14,.10),(.14,.40),(.125,.46),(.05,.51),(.03,.53),(0,.53)],c,BL,30);ring(m,'steel',.105,.008,(.34,.012,-.02),SS,24);ring(m,'steel',.09,.008,(.34,.60,-.02),SS,24);[rod(m,'steel',(.34+.09*cos(a),.49,-.02+.09*sin(a)),(.34+.09*cos(a),.60,-.02+.09*sin(a)),.007,SS) for a in(.6,2.5,4.2)];cy(m,'brass',.018,.05,(.34,.555,-.02),BR,12)
    T(m,'black',[(.34,.57,-.02),(.30,.66,-.14),(.20,.58,-.18),(.16,.55,-.10)],.008,20,DK);return m
def tank():   # a white water tank on a steel stand
    m=M();[rod(m,'steel',(sx*.40,0,sz*.40),(sx*.40,.42,sz*.40),.020,SS) for sx in(-1,1) for sz in(-1,1)]
    for s in(-1,1):rod(m,'steel',(-.42,.42,s*.40),(.42,.42,s*.40),.022,SS);rod(m,'steel',(s*.40,.42,-.42),(s*.40,.42,.42),.022,SS);rod(m,'steel',(-.40,.06,s*.40),(.40,.40,s*.40),.010,SS)
    b_(m,'steel',.86,.02,.86,0,.45,0,SS,.004);P=[(0,.46),(.40,.46),(.43,.49)]
    for i in range(6):y=.52+i*.14;P+=[(.43,y),(.43,y+.09),(.415,y+.10),(.415,y+.13)]
    P+=[(.43,1.37),(.36,1.47),(.20,1.52),(.20,1.56),(0,1.57)];L(m,'plas',P,(0,0,0),(.90,.91,.90),40);rod(m,'plas',(.40,.52,.0),(.56,.52,.0),.018,(.30,.32,.34));rod(m,'plas',(.55,.52,0),(.55,.0,0),.018,(.30,.32,.34));return m
def roller():   # a stone cylinder with an iron fork, pulled over the earth roof
    m=M();o=M();L(o,'stonef',[(0,-.36),(.145,-.36),(.155,-.345),(.158,0),(.155,.345),(.145,.36),(0,.36)],(0,0,0),ST,30);m.merge(o,(0,.158,0),0,1.,0,pi/2)
    for s in(-1,1):S(m,'black',.022,(s*.375,.158,0),DK,n=12);rod(m,'black',(s*.375,.158,0),(s*.14,.30,.62),.011,DK)
    rod(m,'oak',(-.24,.30,.62),(.24,.30,.62),.018,O,12);rod(m,'oak',(0,.30,.62),(0,.42,1.22),.018,O,12);rod(m,'oak',(-.20,.42,1.22),(.20,.42,1.22),.017,O,12);return m
def well():   # the stone mouth of a cistern cut into the rock, a lid of boards, a rubber bucket on a rope
    m=M();o=.44;L(m,'stonef',[(.24,0),(.46,0),(.47,.03),(.45,.42),(.43,.46),(.27,.46),(.24,.43),(.24,0)],(0,0,0),ST,12);cy(m,'black',.24,.01,(0,.02,0),(.02,.02,.025),20)
    for i in range(4):b_(m,'oak',.135,.03,.62,-.30+.14*i,.478,-.02,O if i%2 else (.55,.37,.22),.005)
    b_(m,'oak',.52,.03,.06,-.09,.505,-.18,O,.004);b_(m,'oak',.52,.03,.06,-.09,.505,.14,O,.004)
    L(m,'rubber',[(0,0),(.12,0),(.15,.20),(.142,.20),(.114,.01),(0,.01)],(.52,0,.34),(.07,.07,.07),22);T(m,'black',[(.375,.20,.34),(.42,.32,.34),(.52,.36,.34),(.62,.32,.34),(.665,.20,.34)],.005,18,DK)
    for i in range(5):T(m,'jute',[((.52)+(.13-.006*i)*cos(a),.012+.020*i,-.18+(.13-.006*i)*sin(a)) for a in np.linspace(0,2*pi,24)],.011,30,(.70,.56,.36))
    return m
def lamp():   # a glass lamp for lamp oil, with a tall chimney
    m=M();L(m,'clear',[(0,0),(.055,0),(.058,.01),(.022,.03),(.020,.05),(.062,.075),(.066,.10),(.045,.13),(.022,.135),(0,.135)],(0,0,0),(1,1,1),28);cy(m,'gloss',.052,.035,(0,.074,0),(.80,.62,.24),24)
    cy(m,'brass',.026,.025,(0,.135,0),BR,20);cy(m,'brass',.034,.006,(0,.160,0),BR,22);cy(m,'brass',.007,.03,(.030,.148,0),BR,8,rx=0)
    L(m,'clear',[(.028,.165),(.043,.20),(.040,.235),(.020,.30),(.019,.36),(.017,.36),(.018,.30),(.038,.235),(.041,.20),(.026,.165)],(0,0,0),(1,1,1),26);S(m,'glow',.011,(0,.205,0),(1,.72,.32),sy=1.9,n=12);return m
def chest():   # the wedding chest: painted boards, rows of brass nails
    m=M();b_(m,'white',1.10,.50,.52,0,.33,0,GN,.010);b_(m,'white',1.14,.05,.56,0,.605,0,GN,.010);[b_(m,'oak',.09,.08,.10,sx*.46,.04,sz*.18,O,.010) for sx in(-1,1) for sz in(-1,1)]
    for x in(-.36,.0,.36):
        b_(m,'white',.30,.38,.012,x,.33,.262,(.70,.20,.14) if x else (.84,.60,.22),.004)
        for i in range(16):a=2*pi*i/16;S(m,'brass',.009,(x+.10*cos(a),.33+.13*sin(a),.270),BR,sy=.7,n=8)
        S(m,'brass',.022,(x,.33,.268),BR,sy=.6,n=12)
    for i in range(27):[S(m,'brass',.008,(-.52+.04*i,y,.262),BR,n=6) for y in(.105,.555)]
    b_(m,'brass',.09,.12,.012,0,.56,.272,BR,.004);cy(m,'brass',.020,.03,(0,.52,.285),BR,14,rx=pi/2);return m
_n='Jordan highlands';_1=['#ffffff'];_F=['#ffffff','#b5483a','#3f6a52','#3d5f7a','#c9973f','#6a5a4c'];add12(_n,'Seating',[('jo_mat','Floor mattress to sit on','cushions majlis '+_k,lambda:seat(1.95),_F),('jo_mt2','Long floor mattress','cushions majlis armrest '+_k,lambda:seat(2.75,2),_F)])
add12(_n,'Beds',[('jo_bed','Bedding stacked for the day','quilts mattresses pile '+_k,bedd,_1)])
add12(_n,'Storage',[('jo_bin','Clay grain bin','silo corn wheat '+_k,lambda:bins(1),_1),('jo_bn3','Three clay grain bins','silo corn wheat wall '+_k,lambda:bins(3),_1),('jo_che','Chest with brass nails','trunk wedding '+_k,chest,_1)])
add12(_n,'Kitchen',[('jo_coo','Two gas rings and a cylinder','stove cooker hob '+_k,cook,_1)])
add12(_n,'Food',[('jo_sup','Supper on a straw tray','bread olives cheese '+_k,supper,_1)]);add12(_n,'Dishes',[('jo_tea','Blue pot of sweet tea','mint glasses '+_k,teaset,_1),('jo_cof','Things for making coffee','roasting pan mortar pot '+_k,coffee,_1)])
add12(_n,'Wall art',[('jo_try','Three straw trays','woven basket '+_k,trays,_1)],'w')
add12(_n,'Outdoors',[('jo_rol','Stone roller for the roof','tool '+_k,roller,_1),('jo_wel','Mouth of a cistern','well bucket water '+_k,well,_1),('jo_tnk','White water tank','roof '+_k,tank,_1)])
add12(_n,'Lamps',[('jo_lam','Glass oil lamp','kerosene chimney table light '+_k,lamp,_1)])
LAMP.update(jo_lam=(1,.6))
KIT2+=KIT12[K128:]
