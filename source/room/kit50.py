"""The workshop: hand tools, power tools, pegboards, benches and tool storage (runs in kit2's namespace, after kit49). Everyday tools without any maker's shape, colors or name."""
WS_=['#ffffff','#b9c2c6','#5d7468','#26374a','#a83f38','#d79a3c','#3b3d40'];TB_=['=#f1ead9','=#8d3b34','=#33506b','=#5d7468','=#d79a3c','=#3b3d40','=#b7674a']
STL=(.80,.81,.83);DKS=(.30,.31,.33);CHA=(.045,.047,.05);GRP=(.10,.10,.105);ASH=(1.32,1.38,1.42);BCH=(1.30,1.34,1.32);RDH=(.55,.07,.05);YLW=(.86,.56,.06);BLH=(.05,.16,.36);GRH=(.10,.27,.17);ORH=(.80,.25,.04)
def b0(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):BW(m,mat,w,h,d,(x,y,z),C,r=min(r,w*.45,h*.45,d*.45),**k)
def cX(m,mat,r,h,x,y,z,C=(1,1,1),r2=None,n=20):cy(m,mat,r,h,(x-h/2,y,z),C,r2,n=n,rz=-pi/2)   # a rod lying from side to side, its middle at x
def cZ(m,mat,r,h,x,y,z,C=(1,1,1),r2=None,n=20):cy(m,mat,r,h,(x,y,z),C,r2,n=n,rx=pi/2)   # a rod coming toward you from z
def cY(m,mat,r,h,x,y,z,C=(1,1,1),r2=None,n=20):cy(m,mat,r,h,(x,y,z),C,r2,n=n)
def circ(cx_,cy_,r,a0=0,a1=360,n=24):a=np.radians(np.linspace(a0,a1,n));return [(cx_+r*np.cos(t),cy_+r*np.sin(t)) for t in a]
def ccw(P):
    P=[tuple(p) for p in P];return P if sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P)))>0 else P[::-1]
def plt(m,mat,P,z,t,C=(1,1,1),r=.0008):upr(m,mat,ccw(P),z,t,C,r)   # a flat shape cut from sheet, standing up
def grip(m,mat,x0,y0,x1,y1,z,w,C,d=None,sq=2.4,**k):   # a handle that fits the hand
    limb(m,mat,[(x0,y0,z),(x0*.7+x1*.3,y0*.7+y1*.3,z),(x0*.3+x1*.7,y0*.3+y1*.7,z),(x1,y1,z)],[w*.86,w*.95,w*1.02,w*.92],[(d or w)*q for q in(.86,.95,1.02,.92)],C,up=(0,0,1),k=5,sq=sq,**k)
def dial(m,x,y,z,r=.02,C=CHA,mk=(.9,.9,.88)):cZ(m,'plas',r,.012,x,y,z,C,n=24);b0(m,'plas',.003,r*.9,.002,x,y+r*.4,z+.0125,mk,r=.0005)
def lie(f,yaw=0,**k):   # a hanging tool laid flat on the bench
    def g():
        o=f(**k);m=M();m.merge(o,rx=-pi/2);A=np.concatenate([P for l in m.p.values() for P,*_ in l]);lo,hi=A.min(0),A.max(0);q=M();q.merge(m,(-(lo[0]+hi[0])/2,-lo[1],-(lo[2]+hi[2])/2));z=M();z.merge(q,ry=yaw);return z
    return g
# ---- hand tools, hanging from their tops (y=0), their backs at z=0
def t_ham(C=ASH,head=STL):
    m=M();limb(m,'pine',[(0,-.03,.016),(0,-.12,.016),(0,-.22,.016),(0,-.325,.016)],[.020,.022,.030,.027],[.026,.024,.030,.027],C,up=(0,0,1),k=6);cX(m,'steel',.0135,.030,.050,-.012,.016,head);cX(m,'steel',.0105,.030,.028,-.012,.016,head);b0(m,'steel',.036,.030,.026,.0,-.012,.016,head,r=.006)
    for s in(-1,1):limb(m,'steel',[(-.012,-.008,.016+s*.006),(-.045,-.008,.016+s*.008),(-.078,-.026,.016+s*.010),(-.098,-.055,.016+s*.011)],[.020,.018,.012,.005],[.009,.009,.008,.006],head,up=(0,0,1),k=5)
    return m
def t_mal():m=M();b0(m,'pine',.150,.085,.066,0,-.045,.034,BCH,r=.006);[b0(m,'pine',.004,.075,.058,s*.0745,-.045,.034,(1.20,1.20,1.14),r=.002) for s in(-1,1)];grip(m,'pine',0,-.09,0,-.33,.034,.034,ASH,.024);b0(m,'pine',.038,.010,.026,0,.001,.034,ASH,r=.003);return m
def t_rub():m=M();cX(m,'rubber',.036,.105,0,-.038,.038,(.5,.5,.52),n=28);[cX(m,'rubber',.033,.004,s*.0545,-.038,.038,(.7,.7,.72),n=28) for s in(-1,1)];grip(m,'pine',0,-.07,0,-.34,.038,.028,ASH);return m
def t_hsw(C=(.80,.48,.26)):   # handsaw hanging by its handle
    m=M();P=[(-.052,-.105),(.052,-.115),(.030,-.62),(-.012,-.625)];plt(m,'steel',P,.010,.0016,STL)
    for i in range(46):t=i/46;x=.052-.022*t;y=-.115-.505*t;plt(m,'steel',[(x-.001,y),(x-.001,y-.0105),(x+.0055,y-.0052)],.0100,.0016,DKS,.0)
    H=limb(m,'pine',[(-.040,-.060,.0108),(-.034,-.018,.0108),(.002,-.006,.0108),(.040,-.024,.0108),(.046,-.072,.0108),(.030,-.122,.0108),(-.014,-.126,.0108)],[.024,.022,.021,.024,.026,.024,.024],.020,C,up=(0,0,1),k=6,sq=3,loop=True);[cZ(m,'brass',.0055,.004,x,y,.0205,n=12) for x,y in((-.018,-.124),(.022,-.118),(.004,-.130))];return m
def t_hks():m=M();limb(m,'steel',[(-.045,-.10,.012),(-.055,-.02,.012),(-.030,0,.012),(.018,-.004,.012)],.012,.008,DKS,up=(0,0,1),k=4);b0(m,'steel',.012,.31,.010,-.050,-.21,.012,DKS,r=.003);limb(m,'steel',[(-.050,-.36,.012),(-.030,-.385,.012),(.040,-.385,.012)],.012,.010,DKS,up=(0,0,1),k=4);b0(m,'steel',.013,.325,.0016,.040,-.215,.012,(.18,.24,.36),r=.0005);limb(m,'plas',[(.010,-.045,.012),(.055,-.050,.012),(.072,-.004,.012),(.064,.045,.012),(.020,.052,.012),(-.006,.010,.012)],.022,.026,RDH,up=(0,0,1),k=6,loop=True);return m
def t_cps():m=M();T(m,'steel',[(-.06,-.02,.012),(-.06,.0,.012),(.085,.0,.012),(.085,-.17,.012),(-.06,-.17,.012),(-.06,-.15,.012)],.0042,8,STL);b0(m,'steel',.004,.135,.0008,-.06,-.085,.012,DKS,r=.0002);grip(m,'pine',-.06,-.175,-.06,-.285,.013,.026,(.75,.30,.16));cY(m,'brass',.0085,.014,-.06,-.182,.013,n=14);return m
def t_lev(w=.60,C=YLW):   # spirit level, side to side
    m=M();h=.058;[b0(m,'enamel',w,.010,.024,0,y,.014,C,r=.002) for y in(-.005,-h+.005)];b0(m,'enamel',w,h-.02,.006,0,-h/2,.014,tuple(c*.92 for c in C),r=.001);[b0(m,'plas',.014,h,.027,s*w/2,-h/2,.014,CHA,r=.003) for s in(-1,1)]
    for x,v in((0,0),(-w*.38,1),(w*.38,1)):
        cZ(m,'plas',.0215,.026,x,-h/2,.001,CHA,n=26);(cX if not v else cY)(m,'neon',.0065,.034,*((x,-h/2,.0245) if not v else (x,-h/2-.017,.0245)),(.45,.62,.06),n=12);[(b0(m,'black',.0015,.014,.014,x+q*.007,-h/2,.0245,r=.0003) if not v else b0(m,'black',.014,.0015,.014,x,-h/2+q*.007,.0245,r=.0003)) for q in(-1,1)]
    return m
def t_fsq():m=M();b0(m,'steel',.038,.40,.0022,.019,-.20,.0031,STL,r=.0006);b0(m,'steel',.262,.038,.0022,.169,-.381,.0031,STL,r=.0006);[b0(m,'black',.012 if i%4==0 else .007,.0012,.0004,.006 if i%4==0 else .0035,-.02-i*.0115,.0045,r=.0001) for i in range(32)];[b0(m,'black',.0012,.012 if i%4==0 else .007,.0004,.045+i*.0115,-.394 if i%4==0 else -.3965,.0045,r=.0001) for i in range(22)];return m
def t_sqr():m=M();P=[(0,0),(0,-.178),(.178,-.178)];plt(m,'alu',P,.006,.0035,STL);b0(m,'alu',.186,.010,.022,.089,-.180,.0110,STL,r=.002);plt(m,'black',[(.034,-.070),(.034,-.142),(.100,-.142)],.0096,.0004,GRP,.0);[b0(m,'black',.006 if i%2 else .011,.0012,.0004,.006,-.02-i*.0125,.0098,r=.0001) for i in range(12)];return m
def t_wre(L_=.20,box_=True,C=STL):   # combination wrench
    m=M();r=L_*.072;w=r*1.15;limb(m,'steel',[(0,-r*2.0,.008),(0,-L_*.3,.008),(0,-L_*.7,.008),(0,-L_+r*1.6,.008)],[w*1.15,w*.86,w*.86,w*1.2],[.0055]*4,C,up=(0,0,1),k=4,sq=3);ring(m,'steel',r*1.02,r*.42,(0,-r*1.45,.008),C,n=26,rx=pi/2,q=8)
    P=circ(0,-L_+r*.6,r*1.55,-30,330 if 0 else -150+0,2) if 0 else None;c_=(0,-L_+r*.9);O_=[(c_[0]+r*1.55*np.cos(a),c_[1]+r*1.55*np.sin(a)) for a in np.radians(np.linspace(-52,232,26))];plt(m,'steel',O_+[(c_[0]-r*.62,c_[1]-r*1.05),(c_[0]-r*.62,c_[1]-r*.05),(c_[0],c_[1]+r*.30),(c_[0]+r*.62,c_[1]-r*.05),(c_[0]+r*.62,c_[1]-r*1.05)],.0045,.007,C,.0012);return m
def t_adj(L_=.25):
    m=M();limb(m,'steel',[(0,-.012,.010),(0,-L_*.35,.010),(0,-L_*.70,.010)],[.026,.022,.026],[.010]*3,STL,up=(0,0,1),k=5,sq=3);ring(m,'steel',.0095,.0032,(0,-.013,.010),STL,n=18,rx=pi/2,q=6);y=-L_*.70;plt(m,'steel',[(-.016,y+.01),(.016,y+.01),(.034,y-.020),(.034,y-.028),(-.026,y-.028),(-.030,y-.006)],.003,.014,STL,.002);plt(m,'steel',[(.012,y-.024),(.034,y-.024),(.036,y-.062),(.022,y-.067)],.0032,.0136,STL,.002);plt(m,'steel',[(-.030,y-.030),(.002,y-.030),(-.006,y-.062),(-.020,y-.068),(-.032,y-.050)],.004,.012,STL,.002);cX(m,'steel',.0075,.016,-.012,y-.014,.012,DKS,n=14);return m
def t_pli(k='s',C=RDH):   # pliers: slip joint, needle nose, cutters
    m=M();J=dict(s=(.060,.016),n=(.085,.010),c=(.036,.018))[k]
    for s in(-1,1):
        limb(m,'steel',[(s*.004,-.012-J[0]*.0,.010),(s*.010,-.0,.010),(s*.008,J[0]*.5-.0,.010),(s*(J[1]*.35),J[0],.010)] if 0 else [(s*.010,-J[0]+.0,.010),(s*(J[1]*.62),-J[0]*.55,.010),(s*J[1]*.36,0,.010)],[.018,J[1]*1.15,J[1]*.62],[.012,.011,.006],STL,up=(0,0,1),k=5,sq=3)
        limb(m,'steel',[(s*.008,-J[0],.010),(-s*.004,-J[0]-.018,.010),(-s*.016,-J[0]-.045,.010)],[.018,.017,.012],.010,STL,up=(0,0,1),k=4,sq=3);limb(m,'rubber',[(-s*.015,-J[0]-.040,.010),(-s*.026,-J[0]-.085,.010),(-s*.023,-J[0]-.130,.010),(-s*.018,-J[0]-.158,.010)],[.015,.018,.017,.015],[.015,.017,.016,.014],tuple(min(1,c*1.8) for c in C),up=(0,0,1),k=5)
    cZ(m,'steel',.0085,.014,0,-J[0]-.006,.004,DKS,n=16);return m
def t_sdr(C=RDH,L_=.11,r=.013,k='p'):   # screwdriver, handle up
    m=M();L(m,'gloss',[(0,-.095),(r*.62,-.093),(r*.70,-.086),(r*.66,-.078),(r*.98,-.066),(r*1.05,-.04),(r,-.012),(r*.72,-.002),(0,0)],(0,0,r*1.1),C,n=14,sm=3);cY(m,'steel',.0032 if r>.011 else .0024,L_,0,-.095-L_,r*1.1,STL,n=10);y=-.095-L_
    if k=='p':cY(m,'steel',.0008,.010,0,y-.008,r*1.1,DKS,r2=.0032,n=8)
    else:b0(m,'steel',.0065,.012,.0015,0,y-.004,r*1.1,DKS,r=.0004)
    return m
def t_chi(w=.018,C=(.80,.45,.20)):m=M();L(m,'pine',[(0,-.125),(.0085,-.124),(.0105,-.10),(.0135,-.06),(.0125,-.02),(.0145,-.008),(.010,0),(0,.001)],(0,0,.015),C,n=16,sm=3);cY(m,'brass',.0105,.012,0,-.135,.015,n=16);cY(m,'steel',.0058,.03,0,-.162,.015,STL,n=12);b0(m,'steel',w,.105,.0042,0,-.213,.013,STL,r=.0012);plt(m,'steel',[(-w/2,-.264),(w/2,-.264),(w/2,-.274),(-w/2,-.274)],.0112,.0018,STL,.0004);return m
def t_crw():m=M();limb(m,'steel',[(-.060,-.045,.012),(-.048,-.008,.012),(-.014,.0,.012),(.004,-.040,.012),(.004,-.20,.012),(.004,-.48,.012),(.018,-.56,.012)],[.026,.018,.016,.016,.016,.016,.026],[.005,.012,.016,.016,.016,.015,.004],(.05,.12,.22),up=(0,0,1),k=6,sq=3);return m
def t_tape(C=YLW):m=M();b0(m,'plas',.076,.070,.034,0,-.036,.018,C,r=.014);cZ(m,'rubber',.026,.0365,0,-.034,-.0003,(.45,.45,.47),n=26);b0(m,'rubber',.078,.020,.030,0,-.064,.018,(.45,.45,.47),r=.006);b0(m,'gloss',.045,.003,.022,.058,-.066,.018,(.92,.70,.05),r=.0008);b0(m,'steel',.003,.014,.022,.081,-.062,.018,STL,r=.0008);b0(m,'steel',.006,.045,.018,-.041,-.030,.018,DKS,r=.002);return m
def t_snp():m=M();[limb(m,'steel',[(s*.012,-.075,.010),(s*.010,-.04,.010),(s*.002,0,.010)],[.020,.016,.004],.007,STL,up=(0,0,1),k=5,sq=3) for s in(-1,1)];cZ(m,'steel',.009,.013,0,-.080,.004,DKS,n=16);[limb(m,'rubber',[(s*.006,-.085,.010),(s*.030,-.125,.010),(s*.034,-.180,.010),(s*.020,-.235,.010)],[.014,.017,.017,.015],.015,(.6,1.1,.45),up=(0,0,1),k=5) for s in(-1,1)];return m
def t_clp(L_=.60):   # bar clamp
    m=M();b0(m,'steel',.024,L_,.007,0,-L_/2,.016,STL,r=.0015);plt(m,'enamel',[(-.012,-.012),(.018,-.004),(.105,-.020),(.112,-.052),(.092,-.052),(.018,-.046),(-.012,-.050)],.004,.024,CHA,.004);b0(m,'rubber',.022,.010,.026,.100,-.056,.016,ORH,r=.003);y=-L_*.72;plt(m,'enamel',[(-.016,y-.034),(-.016,y+.014),(.020,y+.020),(.108,y+.026),(.112,y-.004),(.020,y-.040)],.003,.026,CHA,.004);cY(m,'steel',.0065,.115,.100,y-.075,.016,STL,n=12);cY(m,'steel',.013,.010,.100,y+.036,.016,DKS,n=16);grip(m,'pine',.100,y-.075,.100,y-.185,.016,.030,ASH);return m
def t_sq2():m=M();b0(m,'walnut',.022,.115,.018,0,-.075,.010,r=.003);b0(m,'steel',.150,.038,.0018,.080,-.030,.010,STL,r=.0005);[cZ(m,'brass',.004,.0195,0,y,.0,n=10) for y in(-.030,-.055,-.10)];return m
def t_put():m=M();plt(m,'steel',[(-.045,-.20),(.045,-.20),(.014,-.115),(-.014,-.115)],.009,.0012,STL);grip(m,'pine',0,-.12,0,0,.0095,.026,(.75,.30,.16),.018);return m
def t_brs():m=M();grip(m,'pine',0,-.10,0,-.005,.010,.020,ASH,.015);b0(m,'steel',.052,.030,.017,0,-.112,.010,STL,r=.004);b0(m,'paper',.048,.050,.013,0,-.150,.010,(.62,.46,.28),r=.004);return m
def t_sci():m=M();[limb(m,'steel',[(s*.006,-.085,.008),(s*.004,-.14,.008),(0,-.20,.008)],[.014,.010,.002],.003,STL,up=(0,0,1),k=4,sq=3) for s in(-1,1)];[limb(m,'plas',[(s*.010,-.078,.008),(s*.034,-.055,.008),(s*.036,-.020,.008),(s*.018,-.004,.008),(s*.006,-.030,.008)],.0095,.010,CHA,up=(0,0,1),k=5,loop=True) for s in(-1,1)];cZ(m,'steel',.005,.010,0,-.09,.003,DKS,n=12);return m
def lvsm(f,*a,**k):return lambda:f(*a,**k)
# ---- power tools for the hand, standing the way they rest
def drill(im=False):   # cordless drill (or the shorter impact driver) standing on its battery
    m=M();z0=0;b0(m,'plas',.076,.050,.110,0,.026,.0,CHA,r=.010);b0(m,'plas',.066,.010,.100,0,.056,.0,(.09,.09,.10),r=.004);b0(m,'gloss',.068,.022,.090,0,.071,.004,(1,1,1),r=.008)
    limb(m,'gloss',[(0,.078,-.004),(0,.12,-.008),(0,.162,-.004),(0,.185,.004)],[.040,.034,.036,.044],[.058,.046,.050,.066],(1,1,1),up=(1,0,0),k=6);limb(m,'rubber',[(0,.090,-.018),(0,.12,-.021),(0,.158,-.018)],[.037,.034,.036],[.036,.030,.034],(.45,.45,.47),up=(1,0,0),k=5);b0(m,'plas',.014,.034,.012,0,.158,.026,CHA,r=.005)
    a,b_=(-.070,.062) if not im else(-.052,.040);cZ(m,'gloss',.0315,b_-a,0,.212,a,n=30);[S(m,'gloss',.0312,(0,.212,a),sz=1) if 0 else cZ(m,'plas',.027,.010,0,.212,a-.008,CHA,n=26)];[b0(m,'black',.006,.004,.034,s*.0295,.205+.009*i,a+.030,r=.001) for s in(-1,1) for i in range(3)]
    if not im:cZ(m,'plas',.0265,.026,0,.212,b_,CHA,n=26);[cZ(m,'gloss',.0272,.003,0,.212,b_+.006+.008*i,(.8,.8,.8),n=26) for i in range(2)];cZ(m,'plas',.0215,.030,0,.212,b_+.026,(.07,.07,.08),n=22);cZ(m,'plas',.020,.014,0,.212,b_+.056,CHA,r2=.011,n=22);cZ(m,'steel',.0034,.060,0,.212,b_+.066,DKS,n=10)
    else:cZ(m,'steel',.022,.030,0,.212,b_,DKS,r2=.016,n=24);cZ(m,'steel',.010,.018,0,.212,b_+.030,STL,n=16);cZ(m,'steel',.0036,.032,0,.212,b_+.046,DKS,n=6)
    S(m,'glow',.0045,(0,.178,b_-.010),n=8);b0(m,'plas',.050,.006,.018,0,.245,a+.045,CHA,r=.003);return m
def circsaw():   # circular saw standing on its plate
    m=M();b0(m,'steel',.150,.004,.29,0,.014,0,STL,r=.0015);[b0(m,'steel',.004,.010,.29,s*.074,.018,0,STL,r=.001) for s in(-1,1)];o=M();plt(o,'steel',[(r*np.cos(a),r*np.sin(a)) for i in range(24) for r,a in((.0535,2*pi*i/24),(.0595,2*pi*(i+.35)/24))],-.001,.002,STL);m.merge(o,(.030,.062,0),ry=pi/2);A=np.radians(np.linspace(-8,188,22));o=M();plt(o,'gloss',[(.102*np.cos(a),.102*np.sin(a)) for a in A]+[(-.06,-.012),(.06,-.012)],-.020,.040,(1,1,1),.008);m.merge(o,(.026,.064,0),ry=pi/2);cX(m,'gloss',.042,.085,-.030,.082,.010,n=28);cX(m,'plas',.036,.012,-.076,.082,.010,CHA,n=26);[b0(m,'black',.003,.030,.004,-.083,.082,.010+.010*i,r=.001) for i in(-2,-1,0,1,2)]
    limb(m,'plas',[(0,.150,.055),(0,.186,.030),(0,.192,-.030),(0,.165,-.095),(0,.115,-.115)],[.030,.032,.032,.034,.036],[.028,.030,.032,.034,.034],CHA,up=(1,0,0),k=6);limb(m,'plas',[(-.010,.135,.075),(-.012,.165,.098),(-.012,.185,.112)],.026,.030,CHA,up=(1,0,0),k=4);cX(m,'steel',.016,.004,.049,.062,0,DKS,n=18);b0(m,'plas',.070,.050,.085,-.045,.120,-.105,CHA,r=.010);return m
def jigsaw():m=M();b0(m,'steel',.072,.004,.155,0,.010,.010,STL,r=.0015);b0(m,'gloss',.052,.080,.085,0,.055,.030,r=.014);cZ(m,'gloss',.031,.17,0,.095,-.105,n=28);limb(m,'plas',[(0,.11,.075),(0,.165,.055),(0,.178,-.02),(0,.160,-.085),(0,.105,-.105)],.031,.030,CHA,up=(1,0,0),k=6);b0(m,'steel',.0014,.075,.008,0,-.02,.052,DKS,r=.0004);b0(m,'steel',.010,.030,.014,0,.025,.055,STL,r=.002);b0(m,'clear',.040,.040,.004,0,.040,.082,(.9,.9,.95),r=.001);q=M();q.merge(m,(0,.058,0));return q
def sander():m=M();cY(m,'soil' if 0 else 'matte',.0625,.003,0,0,0,(.45,.20,.10),n=36);cY(m,'rubber',.0620,.012,0,.003,0,(.35,.35,.36),n=36);cY(m,'plas',.050,.012,0,.015,0,CHA,n=32);L(m,'gloss',[(0,.026),(.044,.027),(.046,.05),(.040,.085),(.041,.105),(0,.105)],sm=3,n=32);L(m,'rubber',[(0,.104),(.042,.104),(.044,.118),(.036,.134),(0,.140)],(0,0,0),(.45,.45,.47),sm=3,n=30);cZ(m,'plas',.015,.05,0,.046,-.090,CHA,n=18);limb(m,'cloth' if 0 else 'canvas',[(0,.046,-.088),(0,.060,-.125),(0,.066,-.165),(0,.060,-.19)],[.030,.056,.060,.030],[.030,.056,.060,.030],(.30,.31,.33),up=(1,0,0),k=5);return m
def router():m=M();cY(m,'clear',.078,.006,0,.034,0,(.85,.85,.9),n=40);cY(m,'alu',.076,.008,0,.040,0,STL,n=40);[cY(m,'steel',.006,.085,x,.048,0,STL,n=12) for x in(-.056,.056)];cY(m,'steel',.010,.040,0,.030,0,DKS,n=14);cY(m,'steel',.0065,.034,0,0,0,STL,n=8);b0(m,'alu',.150,.030,.050,0,.112,0,STL,r=.008);cY(m,'gloss',.044,.100,0,.098,0,n=32);cY(m,'plas',.040,.020,0,.196,0,CHA,r2=.034,n=30);[b0(m,'black',.004,.028,.004,.043*np.cos(a),.165,.043*np.sin(a),r=.001) for a in np.arange(12)*pi/6];[grip(m,'plas',s*.075,.110,s*.125,.122,0,.036,CHA) for s in(-1,1)];return m
def grinder():m=M();cX(m,'gloss',.032,.135,-.030,.042,0,n=28);cX(m,'rubber',.028,.100,-.145,.042,0,(.45,.45,.47),n=24);b0(m,'alu',.060,.058,.060,.068,.042,0,STL,r=.012);cZ(m,'steel',.012,.024,.068,.042,.028,DKS,n=16);cZ(m,'matte',.0575,.003,.068,.058,.050,(.10,.09,.09),n=36);cZ(m,'steel',.016,.006,.068,.058,.052,STL,n=18);A=np.radians(np.linspace(10,190,20));plt(m,'steel',[(.068+.064*np.cos(a),.058+.064*np.sin(a)) for a in A],.036,.020,DKS,.003);cY(m,'plas',.0145,.10,.068,.070,.0,CHA,n=18);b0(m,'plas',.050,.010,.012,-.040,.072,.012,CHA,r=.004);T(m,'rubber',[(-.19,.042,0),(-.23,.035,0),(-.26,.006,.03),(-.22,.004,.09),(-.12,.004,.10)],.004,7,(.4,.4,.4),k=6);return m
def nailer():m=M();b0(m,'gloss',.056,.120,.075,0,.215,.075,r=.018);cY(m,'plas',.030,.018,0,.272,.075,CHA,n=26);b0(m,'steel',.024,.075,.024,0,.120,.085,STL,r=.004);b0(m,'steel',.030,.030,.030,0,.150,.082,DKS,r=.005);limb(m,'gloss',[(0,.225,.055),(0,.222,.0),(0,.205,-.06),(0,.190,-.105)],[.036,.034,.034,.038],[.048,.044,.042,.046],(1,1,1),up=(1,0,0),k=5);limb(m,'rubber',[(0,.219,.0),(0,.206,-.05),(0,.196,-.085)],.0365,.040,(.45,.45,.47),up=(1,0,0),k=4);limb(m,'alu',[(0,.110,.075),(0,.075,-.02),(0,.040,-.115)],.026,.034,STL,up=(1,0,0),k=3,sq=4);b0(m,'alu',.022,.110,.020,0,.118,-.112,STL,r=.004);cZ(m,'brass',.008,.022,0,.188,-.130,n=12);b0(m,'plas',.010,.030,.012,0,.190,.030,CHA,r=.004);q=M();q.merge(m,(0,-.022,0));return q
def heatg():m=M();cZ(m,'gloss',.038,.13,0,.205,-.07,n=28);cZ(m,'plas',.036,.014,0,.205,-.084,CHA,n=26);[b0(m,'black',.044,.003,.002,0,.190+.010*i,-.0855,r=.001) for i in range(4)];cZ(m,'steel',.026,.030,0,.205,.060,STL,r2=.020,n=24);cZ(m,'steel',.020,.045,0,.205,.088,STL,r2=.0195,n=24);limb(m,'plas',[(0,.180,-.015),(0,.11,-.028),(0,.03,-.030)],[.040,.034,.044],[.052,.044,.060],CHA,up=(1,0,0),k=5);b0(m,'plas',.080,.016,.10,0,.010,-.028,CHA,r=.006);b0(m,'plas',.012,.026,.012,0,.150,.010,RDH,r=.004);return m
def rotary():m=M();cX(m,'gloss',.024,.105,-.02,.030,0,n=26);cX(m,'plas',.0245,.030,-.085,.030,0,CHA,n=26);cX(m,'plas',.022,.030,.045,.030,0,CHA,n=22);cy(m,'plas',.019,.028,(.060,.030,0),CHA,.010,n=20,rz=-pi/2);cX(m,'steel',.006,.016,.095,.030,0,STL,n=12);cX(m,'steel',.0016,.030,.115,.030,0,STL,n=8);cX(m,'matte',.010,.0014,.130,.030,0,(.35,.16,.08),n=20);b0(m,'plas',.026,.005,.014,-.010,.0545,0,CHA,r=.002);T(m,'rubber',[(-.10,.030,0),(-.13,.022,0),(-.145,.004,.03),(-.10,.004,.075),(.0,.004,.08)],.0032,7,(.4,.4,.4),k=6);b0(m,'plas',.03,.014,.05,-.045,.007,0,CHA,r=.004);b0(m,'plas',.03,.014,.05,.035,.007,0,CHA,r=.004);return m
def chargr():
    m=M();b0(m,'pine',.62,.018,.20,0,.009,0,ASH);b0(m,'plas',.150,.050,.130,-.20,.043,.01,CHA,r=.012);b0(m,'plas',.076,.050,.110,-.20,.092,.0,CHA,r=.010);b0(m,'gloss',.077,.010,.111,-.20,.100,.0,r=.004);S(m,'neon',.004,(-.145,.069,.055),(.2,1,.25),n=8);b0(m,'plas',.150,.050,.130,-.02,.043,.01,CHA,r=.012);S(m,'neon',.004,(.035,.069,.055),(1,.5,.1),n=8);b0(m,'plas',.076,.050,.110,-.02,.092,.0,CHA,r=.010);b0(m,'gloss',.077,.010,.111,-.02,.100,.0,r=.004)
    for i in range(2):b0(m,'plas',.076,.050,.110,.14+.095*i,.044,0,CHA,r=.010);b0(m,'gloss',.077,.010,.111,.14+.095*i,.052,0,r=.004);b0(m,'plas',.050,.010,.080,.14+.095*i,.073,0,(.09,.09,.10),r=.003)
    return m
# ---- boards on the wall
def pbd(m,w,h,mat='gloss',C=(1,1,1),frame='alu',hole=(.10,.10,.10),st=.0508):   # the board itself, middle at y=0
    b0(m,mat,w,h,.008,0,0,.022,C,r=.0015);z=.0262;F=(1,1,1) if frame=='alu' else ASH;t=.018
    for s in(-1,1):b0(m,frame,w+.02,t,.030,0,s*h/2,.016,F,r=.003);b0(m,frame,t,h+.02,.030,s*w/2,0,.016,F,r=.003,uvrot=True)
    nx,ny=int((w-.05)/st),int((h-.05)/st);V=[];Fc=[];a=np.linspace(0,2*pi,7)[:-1];n=0
    for i in range(nx+1):
        for j in range(ny+1):x,y=(i-nx/2)*st,(j-ny/2)*st;V+=[(x+.0034*np.cos(t_),y+.0034*np.sin(t_),z) for t_ in a];Fc+=[(n,n+k,n+k+1) for k in range(1,5)];n+=6
    V=np.array(V);m.add('matte',V,np.array(Fc),V[:,:2],hole,np.tile([0,0,1.],(len(V),1)));return m
def hk(m,x,y,z=.026,l=.05,C=STL,dbl=False):   # a wire hook
    for q in((-.012,.012) if dbl else(0,)):T(m,'steel',[(x+q,y+.018,z),(x+q,y+.004,z+.004),(x+q,y,z+.012),(x+q,y,z+l*.8),(x+q,y+.012,z+l)],.0026,6,C)
def pbin(m,x,y,w=.10,h=.075,d=.10,C=BLH,z=.027,fill=None,seed=0):   # an open bin leaning on the board
    b0(m,'plas',w,.004,d,x,y-h/2,z+d/2,C,r=.001);b0(m,'plas',w,h,.004,x,y,z+.003,C,r=.001);b0(m,'plas',w,h*.52,.004,x,y-h*.24,z+d,C,r=.001)
    for s in(-1,1):o=M();plt(o,'plas',[(0,-h/2),(d,-h/2),(d,h*.02),(d*.55,h/2),(0,h/2)],-.002,.004,C,.0008);m.merge(o,(x+s*(w/2-.002),y,z),ry=-pi/2)
    b0(m,'paper',w*.55,h*.22,.001,x,y-h*.20,z+d+.0025,(1,1,1),r=.0003)
    if fill:
        g=rnd(seed)
        for i in range(26):p=(x+g.uniform(-.4,.4)*w,y-h*.08+g.uniform(-.1,.12)*h,z+d*g.uniform(.12,.88));(cy(m,'steel' if fill!='b' else 'brass',.0028,.024,p,STL if fill!='b' else (1,1,1),n=6,rz=g.uniform(0,pi),rx=g.uniform(-.6,.6)) if fill!='n' else ring(m,'steel',.0062,.0026,p,STL,n=10,rx=g.uniform(-.7,.7),q=5))
def put(m,f,x,y,z=.034,rz=0,**k):m.merge(f(**k),(x,y,z),rz=rz)
def ws_pbe(w=1.22,h=.92):return pbd(M(),w,h)
def ws_pbn(w=1.22,h=.92):return pbd(M(),w,h,'pine',BCH,'pine')
def ws_pbt():   # everyday hand tools
    m=pbd(M(),1.83,.92);y=.36
    for i,(f,k) in enumerate(((t_ham,{}),(t_mal,{}),(t_rub,{}),(t_ham,dict(C=(1.0,.62,.36),head=DKS)))):x=-.80+.155*i;hk(m,x,y-.030 if i else y-.030,dbl=True,l=.055);put(m,f,x,y+.004,**k)
    for i,(C,l,k) in enumerate(((RDH,.15,'p'),(RDH,.12,'f'),(BLH,.10,'p'),(BLH,.10,'f'),(YLW,.075,'p'),(YLW,.075,'f'))):put(m,t_sdr,-.16+.050*i,.392,z=.046,C=C,L_=l,k=k)
    b0(m,'steel',.31,.004,.042,-.035,.335,.049,DKS,r=.001);[put(m,t_wre,.24+.043*i,.40,L_=.13+.018*i) for i in range(9)];b0(m,'steel',.40,.010,.012,.41,.388,.032,DKS,r=.002)
    for x in(.24+.043*i for i in range(9)):cZ(m,'steel',.003,.022,x,.386,.028,DKS,n=8)
    put(m,t_adj,.69,.40);put(m,t_adj,.76,.395,L_=.20);put(m,t_fsq,.565,-.005);hk(m,.58,-.030)
    for i,(k,C) in enumerate((('s',RDH),('n',BLH),('c',YLW))):put(m,t_pli,-.13+.092*i,.03,k=k,C=C);b0(m,'steel',.040,.005,.022,-.13+.092*i,-.050,.038,DKS,r=.002)
    put(m,t_snp,.155,.05);hk(m,.155,-.045,dbl=True);put(m,t_hsw,-.72,.03);hk(m,-.725,.015);put(m,t_hsw,-.56,.03,C=ASH);hk(m,-.565,.015);put(m,t_hks,-.385,.0);hk(m,-.385,-.016,dbl=True);put(m,t_lev,-.02,-.265);[hk(m,x,-.325,l=.04) for x in(-.22,.18)]
    put(m,t_crw,.36,.02);hk(m,.348,-.01);put(m,t_cps,.46,-.10 if 0 else -.02,rz=0);hk(m,.44,-.03);[pbin(m,-.10+.115*i,-.395,fill='snb'[i%3],seed=i,C=(BLH,RDH,GRH)[i%3]) for i in range(3)];put(m,t_tape,.76,.055);hk(m,.76,.0,l=.045);return m
def ws_pbw():   # wrenches and sockets
    m=pbd(M(),.92,.92,C=(1,1,1))
    for i in range(12):put(m,t_wre,-.40+.047*i,.40,L_=.12+.017*i);cZ(m,'steel',.003,.022,-.40+.047*i,.385,.028,DKS,n=8)
    [put(m,t_adj,.23+.085*i,.40,L_=.20+.035*i) for i in range(3)]
    for j,(n,r0) in enumerate(((11,.0085),(10,.011),(8,.0145))):
        y=-.02-.085*j;b0(m,'alu',.55,.016,.010,-.12,y,.034,DKS,r=.002);[(cZ(m,'steel',r0*(1+.055*i),.034,-.365+(.55/n)*i,y,.040,STL,n=18),cZ(m,'black',r0*(1+.055*i)*.66,.0006,-.365+(.55/n)*i,y,.0742,n=6)) for i in range(n)]
    for i in range(2):x=.24+.10*i;limb(m,'steel',[(x,-.06,.045),(x,-.18,.045),(x,-.30,.045)],[.022,.014,.022],[.016,.012,.018],STL,up=(0,0,1),k=5);cZ(m,'steel',.018,.022,x,-.05,.036,STL,n=20);cZ(m,'steel',.006,.012,x,-.05,.058,DKS,n=4)
    [T(m,'steel',[(-.38+.045*i,-.335,.036),(-.38+.045*i,-.42+.004*i,.036),(-.360+.045*i,-.424+.004*i,.036)] if 0 else [(-.38+.045*i,-.30,.036),(-.38+.045*i,-.40+.008*i,.036),(-.355+.045*i,-.404+.008*i,.036)],.0045-.0003*i,6,DKS) for i in range(9)];return m
def ws_pbb():   # rows of bins
    m=pbd(M(),1.22,.92);k=0
    for j,(n,w,h) in enumerate(((9,.12,.085),(7,.155,.105),(5,.22,.14))):
        for i in range(n):k+=1;pbin(m,(i-(n-1)/2)*(1.16/n),.33-.255*j-.02*j,w*.93,h,.10+.03*j,C=(BLH,RDH,YLW,GRH)[(i//3+j)%4 if j<2 else (i+1)%4],fill='snb'[k%3],seed=k)
    return m
def spool(m,x,y,z,r=.032,w=.045,C=RDH,ax='x'):
    f=cX if ax=='x' else cZ;q=(x,) if ax=='x' else(x,)
    if ax=='x':cX(m,'plas',r,.004,x-w/2,y,z,CHA,n=26);cX(m,'plas',r,.004,x+w/2,y,z,CHA,n=26);cX(m,'gloss',r*.80,w-.006,x,y,z,C,n=26)
    else:cZ(m,'plas',r,.004,x,y,z,CHA,n=26);cZ(m,'gloss',r*.80,w-.006,x,y,z+.004,C,n=26);cZ(m,'plas',r,.004,x,y,z+w-.004,CHA,n=26);cZ(m,'black',r*.28,.0006,x,y,z+w,n=14)
def ws_pbl():   # electronics board: wire, small pliers, leads
    m=pbd(M(),1.22,.62);CS=(RDH,(.02,.02,.02),BLH,GRH,YLW,(.85,.85,.85),ORH,(.30,.10,.40));cX(m,'steel',.004,.52,-.32,.20,.070,STL,n=10);[b0(m,'steel',.006,.05,.05,-.32+s*.26,.205,.05,DKS,r=.002) for s in(-1,1)];[spool(m,-.32-.215+.0615*i,.20,.070,C=CS[i]) for i in range(8)]
    for i,(k,C) in enumerate((('n',RDH),('c',RDH),('n',YLW),('c',BLH),('s',GRH))):put(m,t_pli,.02+.082*i,.24,k=k,C=C);b0(m,'steel',.040,.005,.022,.02+.082*i,.160,.038,DKS,r=.002)
    for i in range(7):put(m,t_sdr,.42+.026*i if 0 else -.54+.032*i,.055,z=.040,C=CS[i%6],L_=.055+.006*i,r=.0075,k='pf'[i%2])
    b0(m,'steel',.24,.004,.034,-.445,.010,.045,DKS,r=.001)
    for i,C in enumerate((RDH,(.02,.02,.02),BLH,YLW,GRH)):x=-.22+.035*i;[T(m,'rubber',[(x-.006,.055,.040),(x-.010,-.06,.044),(x-.004,-.17,.044),(x+.006,-.18,.044),(x+.012,-.07,.044),(x+.006,.055,.040)],.0022,5,tuple(min(1,c*2) for c in C),k=5)];hk(m,x,.050,l=.03)
    [pbin(m,.07+.105*i,-.045,.092,.065,.075,C=(BLH,YLW,RDH,GRH,BLH)[i],fill='nsb'[i%3],seed=20+i) for i in range(5)];put(m,t_sci,-.02,.075);hk(m,-.02,.03);b0(m,'plas',.52,.012,.09,.30,-.205,.070,CHA,r=.003);b0(m,'plas',.52,.024,.004,.30,-.193,.115,CHA,r=.001)
    for i in range(5):cY(m,'plas',.013,.075,.10+.045*i,-.199,.070,((.9,.9,.9),CHA,BLH,(.9,.9,.9),RDH)[i],r2=.011,n=16);cY(m,'plas',.0045,.022,.10+.045*i,-.124,.070,(.9,.6,.1),r2=.002,n=10)
    [spool(m,.36+.062*i,-.171,.055,r=.026,w=.032,C=((.72,.73,.75),(.62,.36,.18),(.72,.73,.75))[i],ax='z') for i in range(3)];return m
def ws_slt():   # slat wall
    m=M();w,h=1.22,1.22;b0(m,'gloss',w,h,.010,0,0,.006,(.42,.42,.42),r=.001);n=12
    for i in range(n):y=-h/2+(i+.5)*h/n;b0(m,'gloss',w,h/n-.014,.018,0,y,.016,r=.003);b0(m,'alu',w,.0025,.006,0,y+h/n/2-.0085,.012,STL,r=.0005)
    P=lambda i:-h/2+(i+1)*h/n-.007;z=.026
    y=P(9);b0(m,'alu',.62,.004,.17,-.27,y,z+.085,DKS,r=.001);b0(m,'alu',.62,.020,.004,-.27,y+.010,z+.170,DKS,r=.001);[m.merge(paintcan(C),(-.50+.15*i,y+.003,z+.085),k=.62) for i,C in enumerate((GRH,BLH,YLW,RDH))]
    y=P(9);[pbin(m,.17+.135*i,y-.01,.125,.095,.11,C=(BLH,RDH,YLW,GRH)[i],z=z,fill='snb'[i%3],seed=40+i) for i in range(4) if .17+.135*i<.60]
    y=P(6);[hk(m,-.52+.17*i,y,z=z,l=.09,dbl=True) for i in range(3)];m.merge(coil9(.085,.010,(.75,.24,.05)),(-.52,y-.075,z+.045));m.merge(coil9(.085,.012,(.05,.05,.05)),(-.35,y-.075,z+.045));put(m,t_lev,.24,y+.03,z=z,w=.60);[hk(m,x,y-.030,z=z,l=.05) for x in(.08,.40)];put(m,t_clp,-.16,y+.02,z=z+.01,L_=.50);put(m,t_clp,-.02,y-.07,z=z+.01,L_=.42)
    y=P(3);[put(m,f,.12+.13*i,y+.05,z=z+.004,**k) for i,(f,k) in enumerate(((t_ham,{}),(t_rub,{}),(t_adj,{}),(t_snp,{})))];[hk(m,.12+.13*i,y+.01,z=z,dbl=True) for i in range(4)];b0(m,'alu',.40,.004,.13,-.38,y-.13,z+.065,DKS,r=.001);[cY(m,'gloss',.028,.15,-.52+.072*i,y-.128,z+.065,(YLW,(.85,.85,.85),BLH,RDH,GRH)[i],n=22) for i in range(5)];[cY(m,'plas',.017,.028,-.52+.072*i,y+.022,z+.065,CHA,n=16) for i in range(5)];return m
def coil9(R=.09,r=.012,C=(.8,.3,.05),n=4):   # a cord or hose, coiled
    m=M();a=np.linspace(0,2*pi*n,34*n);g=rnd(3);q=R*(1+.05*np.sin(a*.37)+.03*np.cos(a*.83));T(m,'rubber' if max(C)<.2 else 'plas',np.c_[q*np.cos(a),q*np.sin(a)*1.12,.010+r*1.1*np.sin(a*.29)+r*.5*(a/a[-1])*2],r*.62,7,C if max(C)>.2 else (.4,.4,.4));return m
def paintcan(C=GRH):m=M();cY(m,'steel',.085,.19,0,0,0,STL,n=36);cY(m,'paper',.0858,.13,0,.03,0,(1,1,1),n=36);cY(m,'gloss',.0862,.06,0,.055,0,C,n=36);ring(m,'steel',.084,.004,(0,.190,0),STL,n=36);cY(m,'steel',.076,.004,0,.186,0,STL,n=32);T(m,'steel',[(-.086,.165,0),(-.075,.21,.045),(0,.225,.065),(.075,.21,.045),(.086,.165,0)],.0018,5,DKS,k=6);return m
def ws_frc():   # wooden cleats with hanging holders
    m=M();w,h=1.60,1.10;b0(m,'pine',w,h,.012,0,0,.006,(1.15,1.15,1.08),r=.001);ys=[.45,.22,-.01,-.24,-.47]
    for y in ys:o=M();plt(o,'pine',[(.012,-.040),(.030,-.040),(.030,.040),(.012,.022)],-w/2,w,BCH,.001);m.merge(o,(0,y,0),ry=pi/2 if 0 else -pi/2) if 0 else b0(m,'pine',w,.070,.018,0,y,.021,BCH,r=.003)
    z=.030
    def hold(x,y,w_,d,h_=.09):b0(m,'pine',w_,h_,.018,x,y+.01,z+.010,ASH,r=.003);b0(m,'pine',w_,.018,d,x,y-h_/2+.01,z+.018+d/2,ASH,r=.003);return y-h_/2+.019,z+.018+d/2
    y,zz=hold(-.55,ys[0]-.03,.44,.10);[put(m,t_chi,-.71+.052*i,y+.115,z=zz-.015,w=.008+.005*i) for i in range(7)]
    y,zz=hold(-.05,ys[0]-.03,.40,.10);[put(m,t_sdr,-.21+.045*i,y+.075,z=zz-.014,C=(RDH,BLH,YLW)[i%3],L_=.08+.008*i,k='pf'[i%2]) for i in range(8)]
    y,zz=hold(.50,ys[0]-.06,.46,.15);[m.merge(drill(i==1),(.36+.15*i,y,zz-.01),ry=.0) for i in range(3)]
    for i,(f,k) in enumerate(((t_ham,{}),(t_mal,{}),(t_sq2,{}),(t_brs,{}))):x=-.70+.16*i;put(m,f,x,ys[2]+.10,z=z+.012,**k);[cZ(m,'pine',.006,.06,x+s*.024,ys[2]+.055,z,ASH,n=10) for s in((-1,1) if i<2 else(0,))]
    put(m,t_hsw,.02,ys[2]+.10,z=z+.010);cZ(m,'pine',.008,.05,.012,ys[2]+.082,z,ASH,n=10);put(m,t_hsw,.18,ys[2]+.10,z=z+.010,C=ASH);cZ(m,'pine',.008,.05,.172,ys[2]+.082,z,ASH,n=10)
    y,zz=hold(.52,ys[2]-.03,.50,.13);m.merge(plane9(),(.44,y,zz),ry=pi/2 if 0 else 0);m.merge(gluebt(),(.63,y,zz));m.merge(gluebt((.55,.10,.05)),(.71,y,zz));put(m,t_lev,-.42,ys[4]+.10,z=z+.004,w=.66);y,zz=hold(.40,ys[4]+.005,.72,.12,.08);[m.merge(jarscr(i),(.12+.095*i,y,zz)) for i in range(7)];return m
def plane9():m=M();b0(m,'steel',.052,.012,.24,0,.006,0,(.38,.39,.41),r=.002);[b0(m,'steel',.004,.032,.15,s*.024,.026,.0,(.38,.39,.41),r=.002) for s in(-1,1)];o=M();b0(o,'steel',.044,.105,.004,0,.040,0,STL,r=.001);b0(o,'steel',.030,.075,.010,0,.038,.009,(1.05,.85,.5),r=.002);m.merge(o,(0,.018,-.008),rx=-.80);limb(m,'walnut',[(0,.016,-.070),(0,.050,-.078),(0,.085,-.088),(0,.100,-.075)],[.026,.022,.022,.018],[.034,.028,.030,.028],(1.2,.85,.6),up=(1,0,0),k=5);L(m,'walnut',[(0,0),(.013,0),(.009,.014),(.012,.028),(.019,.042),(.014,.056),(0,.059)],(0,.014,.080),(1.2,.85,.6),n=20,sm=3);cX(m,'brass',.011,.012,0,.050,-.045,n=18);return m
def gluebt(C=(.90,.62,.12)):m=M();L(m,'plas',[(0,0),(.030,0),(.031,.10),(.026,.128),(.012,.140),(0,.140)],(0,0,0),C,n=24,sm=2);cY(m,'paper',.0338,.062,0,.030,0,(1,1,1),n=26);cY(m,'plas',.0341,.018,0,.048,0,GRH,n=26);cY(m,'plas',.010,.036,0,.140,0,RDH,r2=.003,n=14);return m
def jarscr(s=0):m=M();L(m,'clear',[(0,0),(.034,0),(.036,.006),(.036,.075),(.031,.084),(.031,.092)],n=26);cY(m,('gloss','brass')[s%2],.033,.016,0,.086,0,(RDH,(1,1,1),GRH,(1,1,1))[s%4],n=26);g=rnd(s);cY(m,'steel' if s%3 else 'brass',.0325,.040,0,.004,0,(.55,.55,.57),n=18);[cy(m,'steel' if s%3 else 'brass',.0026,.024,(g.uniform(-.018,.018),.044+g.uniform(0,.008),g.uniform(-.018,.018)),STL,n=6,rz=g.uniform(.6,2.4),ry=g.uniform(0,6)) for i in range(16)];return m
def ws_shd():   # board with the outline of each tool
    m=M();w,h=1.0,.70;b0(m,'gloss',w,h,.016,0,0,.008,r=.004);TL=((t_ham,-.38,.28,{}),(t_wre,-.24,.28,dict(L_=.24)),(t_wre,-.17,.28,dict(L_=.20)),(t_wre,-.11,.28,dict(L_=.17)),(t_pli,.0,.28,dict(k='s')),(t_pli,.10,.28,dict(k='n',C=BLH)),(t_adj,.21,.28,{}),(t_sdr,.30,.28,dict(L_=.14)),(t_sdr,.36,.28,dict(L_=.12,k='f')),(t_sdr,.42,.28,dict(L_=.10,C=BLH)))
    for f,x,y,k in TL:
        o=f(**k);A=np.concatenate([P for l in o.p.values() for P,*_ in l]);lo,hi=A.min(0),A.max(0)
        import shapely.geometry as sg;from shapely.ops import unary_union
        u=[sg.Polygon(P[t][:,:2]) for l in o.p.values() for P,F,*_ in l for t in F];u=unary_union([p.buffer(.0005) for p in u if p.area>1e-9]).buffer(.007).simplify(.0008);u=max(u.geoms,key=lambda g_:g_.area) if u.geom_type!='Polygon' else u;plt(m,'matte',[(px+x,py+y) for px,py in list(u.exterior.coords)[:-1]],.0156,.0010,(.05,.055,.06),.0);m.merge(o,(x,y,.022));cZ(m,'steel',.0032,.030,x,y-.030 if f is not t_wre else y-.018,.014,DKS,n=8)
    o=t_lev(w=.60);m.merge(o,(-.12,-.13,.022));b0(m,'matte',.62,.074,.001,-.12,-.159,.0162,(.05,.055,.06),r=.0);[cZ(m,'steel',.0032,.030,x,-.194,.014,DKS,n=8) for x in(-.3,.06)];put(m,t_tape,.36,-.10,z=.020);cZ(m,'steel',.0032,.04,.33,-.175,.014,DKS,n=8);cZ(m,'steel',.0032,.04,.39,-.175,.014,DKS,n=8);return m
def ws_mgs():m=M();b0(m,'pine',.62,.055,.020,0,0,.010,ASH,r=.004);b0(m,'black',.58,.030,.002,0,0,.021,r=.001);[put(m,f,-.25+.083*i,yo,z=.022,**k) for i,(f,yo,k) in enumerate(((t_chi,.18,{}),(t_chi,.18,dict(w=.026)),(t_wre,.03,dict(L_=.18)),(t_wre,.03,dict(L_=.15)),(t_sdr,.13,{}),(t_sdr,.13,dict(C=BLH,k='f')),(t_put,.13,{})))];return m
def ws_clr():m=M();[b0(m,'pine',.90,.09,.022,0,y,.011,ASH,r=.004) for y in(.0,)];b0(m,'pine',.90,.022,.13,0,.034,.076,ASH,r=.004);[put(m,t_clp,-.40+.105*i,.062,z=.060,L_=(.72,.72,.60,.60,.48,.48,.36,.36)[i]) for i in range(8)];return m
def ws_lum():   # lumber on three arms
    m=M();w=2.2
    for x in(-.80,0,.80):b0(m,'enamel',.05,1.05,.030,x,0,.015,DKS,r=.003);[o_ for y in(-.42,-.06,.30) for o_ in(b0(m,'enamel',.032,.032,.30,x,y,.165,DKS,r=.004),b0(m,'plas',.034,.036,.012,x,y+.002,.318,ORH,r=.003))]
    g=rnd(5)
    for y,L0 in((-.404,((.14,.038,3,BCH),(.09,.09,1,(1.36,1.38,1.36)))),(-.044,((.14,.019,4,ASH),(.09,.038,2,(1.36,1.42,1.44)))),(.316,((.09,.019,3,(.55,.32,.18)),(.14,.019,2,(.9,.5,.28))))):
        z=.045
        for d_,h_,n,C in L0:
            for i in range(n):l=w*g.uniform(.80,1.0);b0(m,'pine',l,h_-.001,d_-.004,g.uniform(-.06,.06),y+h_*(i+.5),z+d_/2,tuple(c*g.uniform(.9,1.05) for c in C),r=.003)
            z+=d_+.008
    return m
def ws_drb(nx=8,ny=8):   # little drawers for little parts
    m=M();w,h,d=.56,.48,.16;b0(m,'gloss',w,h,.004,0,0,.004,r=.001);[b0(m,'gloss',.006,h,d,s*w/2,0,d/2,r=.001) for s in(-1,1)];[b0(m,'gloss',w,.006,d,0,s*h/2,d/2,r=.001) for s in(-1,1)];g=rnd(2)
    R=[(12,.046,'s')]*5+[(6,.075,'m')]*2+[(4,.09,'l')];y=h/2-.006
    for q,(n,hh,_) in enumerate(R):
        hh*=(h-.012)/sum(r[1] for r in R);cw=(w-.012)/n;y-=hh
        for i in range(n):
            x=-w/2+.006+cw*(i+.5);b0(m,'clear',cw-.005,hh-.005,.003,x,y+hh/2,d+.001,(.8,.86,.92),r=.001);b0(m,'clear',cw*.45,.004,.010,x,y+hh*.60,d+.006,(.8,.86,.92),r=.001);k=(q*5+i)%5;C=(STL,(1,.7,.35),DKS,(.75,.10,.07),(.10,.22,.50))[k];b0(m,'steel' if k<3 else 'plas',cw-.014,hh*(.35+.35*g.rand()),.10,x,y+hh*.28,d-.058,C,r=.003)
        b0(m,'gloss',w,.003,d,0,y,d/2,r=.0005)
    return m
def bench9(m,w,d,h,top=.05,tc=BCH,mat='pine',leg=.085,lc=ASH,lm='pine'):
    b0(m,mat,w,top,d,0,h-top/2,0,tc,r=.004);[b0(m,lm,leg,h-top,leg,x*(w/2-leg*.9),(h-top)/2,z*(d/2-leg*.9),lc,r=.004,uvrot=True) for x in(-1,1) for z in(-1,1)]
def ws_ben():   # woodworker's bench with two vises
    m=M();w,d,h=1.70,.68,.88;n=9
    for i in range(n):b0(m,'pine',w,.075,d/n-.0008,0,h-.0375,-d/2+d/n*(i+.5),tuple(c*(1-.06*((i*5)%4)/1.5) for c in BCH),r=.0015)
    [b0(m,'pine',.055,.082,d+.004,s*(w/2+.027),h-.041,0,(1.10,1.08,1.00),r=.004,uvrot=True) for s in(-1,1)];b0(m,'pine',w-.02,.11,.03,0,h-.125,d/2-.045,ASH,r=.003);b0(m,'pine',w-.02,.11,.03,0,h-.125,-d/2+.045,ASH,r=.003)
    for x in(-.62,.62):
        for z in(-.24,.24):b0(m,'pine',.09,h-.075,.09,x,(h-.075)/2,z,ASH,r=.004,uvrot=True)
        b0(m,'pine',.08,.10,.42,x,.17,0,ASH,r=.004)
    [b0(m,'pine',1.18,.10,.032,0,.20,z,ASH,r=.004) for z in(-.24,.24)];slats(m,1.16,.46,.262,6,'pine',BCH,t=.018)
    o=M();b0(o,'pine',.36,.18,.055,0,-.09,.035,(1.10,1.08,1.00),r=.006);cZ(o,'steel',.013,.13,0,-.095,.055,STL,n=14);cZ(o,'brass',.026,.022,0,-.095,.150,n=20);cX(o,'pine',.010,.26,.0,-.095,.176,ASH,n=12);[S(o,'pine',.016,(s*.13,-.095,.176),ASH,n=12) for s in(-1,1)];[cZ(o,'steel',.008,.10,x,-.095,.0,STL,n=10) for x in(-.12,.12)];m.merge(o,(-.55,h,d/2-.005));m.merge(o,(w/2+.055,h,.10),ry=pi/2)
    for i in range(9):cY(m,'black',.0095,.0008,-.74+.185*i,h+.0001,d/2-.09,n=14)
    [cY(m,'pine',.0092,.045,-.74+.185*i,h,d/2-.09,(1.0,.6,.35),n=12) for i in(1,4)];m.merge(plane9(),(.22,h,.05),ry=.9);[m.merge(lie(t_chi,w=.012+.008*i)(),(-.18+.045*i,h,-.12),ry=.15*i) for i in range(3)]
    for i in range(16):g=rnd(i);a=np.linspace(0,2*pi*g.uniform(1.1,1.9),14);T(m,'paper',np.c_[g.uniform(-.1,.55)+.012*np.cos(a),h+.012+.010*np.sin(a),g.uniform(-.1,.2)+a*.0025],.0028,4,(1.1,.92,.68))
    b0(m,'enamel',.40,.18,.22,-.30,.355,.0,GRH,r=.008);T(m,'steel',[(-.40,.45,0),(-.38,.49,0),(-.22,.49,0),(-.20,.45,0)],.006,8,STL,k=5);m.merge(paintcan(BLH),(.25,.265,-.05));m.merge(paintcan(YLW),(.44,.265,.02));return m
def drwf(m,x,y,z,w,h,mat='gloss',C=(1,1,1),hC=STL):b0(m,mat,w-.008,h-.008,.018,x,y,z,C,r=.003);b0(m,'alu',w*.80,.012,.016,x,y+h/2-.018,z+.014,hC,r=.004)
def cast9(m,x,z,r=.05,y=0,brake=False):cX(m,'rubber',r,.030,x,y+r,z,(.35,.35,.36),n=24);cX(m,'steel',r*.55,.033,x,y+r,z,STL,n=18);[b0(m,'steel',.004,r*1.25,.034,x+s*.021,y+r*1.35,z,DKS,r=.001) for s in(-1,1)];b0(m,'steel',.055,.006,.065,x,y+r*2.0+.006,z,DKS,r=.002)
def ws_brl():   # rolling steel bench with drawers and a wood top
    m=M();w,d=1.55,.52;y0=.13;h=.80;[cast9(m,x,z,.055) for x in(-w/2+.08,w/2-.08) for z in(-.18,.18)];b0(m,'gloss',w,h-.02,d,0,y0+h/2-.01,0,r=.008);b0(m,'black',w-.05,h-.06,.004,0,y0+h/2-.01,d/2,r=.001);b0(m,'pine',w+.03,.038,d+.03,0,y0+h,0,BCH,r=.004);cw=(w-.06)/3
    for i,R in enumerate(((.075,.075,.10,.14,.17,.18),(.075,.075,.10,.14,.17,.18),(.12,.12,.25,.25))):
        y=y0+h-.03;x=-w/2+.03+cw*(i+.5);k=(h-.06)/sum(R)
        for q in R:y-=q*k;drwf(m,x,y+q*k/2,d/2+.007,cw,q*k)
    T(m,'steel',[(w/2,.82,-.17),(w/2+.055,.82,-.17),(w/2+.055,.82,.17),(w/2,.82,.17)],.012,10,STL);return m
def ws_bfd():   # fold-down bench on the wall
    m=M();b0(m,'pine',1.22,.50,.022,0,.25,.011,ASH,r=.003) if 0 else None;b0(m,'pine',1.22,.09,.035,0,.0,.0175,ASH,r=.004);b0(m,'pine',1.22,.035,.55,0,.062,.29,BCH,r=.004);[(b0(m,'enamel',.030,.42,.030,x,-.20,.045,DKS,r=.003),b0(m,'enamel',.030,.030,.44,x,.030,.26,DKS,r=.003),limb(m,'enamel',[(x,-.36,.060),(x,-.16,.25),(x,.025,.44)],.024,.012,DKS,up=(1,0,0),k=2,sq=4)) for x in(-.48,.48)];put(m,t_tape,.0,.12,z=.1) if 0 else m.merge(lie(t_tape)(),(.35,.080,.30),ry=.5);m.merge(jarscr(1),(-.40,.080,.12));m.merge(jarscr(2),(-.30,.080,.13));m.merge(lie(t_ham)(),(-.02,.080,.30),ry=1.2);return m
def ws_saw2():   # two sawhorses and a board
    m=M()
    for x in(-.62,.62):
        b0(m,'pine',.09,.04,.80,x,.70,0,ASH,r=.004,uvrot=True)
        for s in(-1,1):
            for z in(-.30,.30):limb(m,'pine',[(x+s*.030,.695,z),(x+s*.20,.0,z+np.sign(z)*.05)],.085,.022,ASH,up=(0,0,1),k=0,sq=5)
            b0(m,'pine',.018,.08,.60,x+s*.125,.33,0,BCH,r=.003)
    [b0(m,'pine',1.95,.038,.135,0,.739,z,tuple(c*k for c in(1.36,1.42,1.44)),r=.003) for z,k in((-.21,1),(-.07,.93),(.07,1.02),(.21,.95))];m.merge(lie(t_sqr)(),(.25,.758,.02),ry=.3);b0(m,'gloss',.17,.007,.007,.02,.762,.12,YLW,r=.002);return m
def ws_chr(top=True):   # tall rolling tool chest
    m=M();w,d=.70,.46;[cast9(m,x,z,.060) for x in(-w/2+.07,w/2-.07) for z in(-.15,.15)];y0=.14;h=.80;b0(m,'gloss',w,h,d,0,y0+h/2,0,r=.010);b0(m,'black',w-.04,h-.05,.004,0,y0+h/2,d/2,r=.001);y=y0+h-.025;R=(.07,.07,.07,.10,.13,.31);k=(h-.05)/sum(R)
    for q in R:y-=q*k;drwf(m,0,y+q*k/2,d/2+.007,w-.05,q*k)
    y1=y0+h;b0(m,'rubber',w-.02,.004,d-.02,0,y1+.002,0,(.4,.4,.4),r=.001);H_=.36;b0(m,'gloss',w-.03,H_,d-.06,0,y1+.004+H_/2,-.02,r=.010);b0(m,'black',w-.07,H_-.05,.004,0,y1+.004+H_/2,d/2-.05,r=.001);y=y1+.004+H_-.10;R=(.05,.05,.05,.07);k=(H_-.125)/sum(R)
    for q in R:y-=q*k;drwf(m,0,y+q*k/2,d/2-.043,w-.08,q*k)
    b0(m,'gloss',w-.03,.075,d-.06,0,y1+H_-.034,-.02,(.92,.92,.92),r=.012);b0(m,'alu',.12,.022,.010,0,y1+H_-.06,d/2-.046,STL,r=.004);[cZ(m,'steel',.009,.008,x,y1+H_-.03,d/2-.052,STL,n=16) for x in(-.27,.27)];T(m,'steel',[(w/2,1.02-.12,-.14),(w/2+.05,.90,-.14),(w/2+.05,.90,.14),(w/2,.90,.14)],.011,10,STL);return m
def ws_cab():   # open wall cabinet of hand tools
    m=M();w,h,d=.80,.92,.22;W_='pine';C=(1.12,1.02,.90);b0(m,W_,w,h,.014,0,0,.007,C,r=.002);[b0(m,W_,.020,h,d,s*w/2,0,d/2,C,r=.003,uvrot=True) for s in(-1,1)];[b0(m,W_,w+.02,.020,d,0,s*h/2,d/2,C,r=.003) for s in(-1,1)];b0(m,W_,w-.02,.016,d-.03,0,-.22,d/2-.01,C,r=.002)
    for s in(-1,1):   # doors folded open flat to the wall, tools on their insides
        x=s*(w/2+.21);b0(m,W_,.40,h,.020,x,0,.012,C,r=.003,uvrot=True);[b0(m,W_,.40,.05,.045,x,q*(h/2-.025),.040,C,r=.003) for q in(-1,1)];[b0(m,W_,.05,h-.1,.045,x+q*.175,0,.040,C,r=.003,uvrot=True) for q in(-1,1)]
    [put(m,t_chi,-.70+.045*i if 0 else -w/2-.33+.048*i,.34,z=.030,w=.008+.005*i) for i in range(6)];b0(m,W_,.29,.014,.034,-w/2-.21,.225,.040,ASH,r=.002);[put(m,t_sdr,-w/2-.32+.045*i,.0,z=.030,C=(.75,.30,.12),L_=.09+.01*i,k='pf'[i%2]) for i in range(6)];b0(m,W_,.29,.014,.034,-w/2-.21,-.070,.040,ASH,r=.002)
    put(m,t_hsw,w/2+.14,.36,z=.028);put(m,t_hsw,w/2+.28,.36,z=.028,C=ASH);put(m,t_cps,w/2+.17,-.12 if 0 else -.31+.02,z=.024) if 0 else None;put(m,t_sq2,-.10,.40,z=.02);put(m,t_ham,-.30,.40,z=.02);put(m,t_mal,-.18,.40,z=.02) if 0 else None;put(m,t_pli,.09,.40,z=.02);put(m,t_pli,.18,.40,z=.02,k='n',C=BLH);put(m,t_wre,.27,.40,z=.02);put(m,t_wre,.33,.40,z=.02,L_=.17)
    m.merge(plane9(),(-.28,-.212,.12),ry=.0);m.merge(plane9(),(-.17,-.212,.12),ry=.0,k=.85);m.merge(gluebt(),(-.04,-.212,.10));[m.merge(jarscr(i),(.08+.085*i,-.212,.10)) for i in range(4)];b0(m,'gloss',.30,.14,.15,-.20,-.375,.10,BLH,r=.008);b0(m,'gloss',.30,.012,.15,.17,-.44,.10,RDH,r=.003);b0(m,'gloss',.28,.09,.14,.17,-.39,.10,RDH,r=.006);return m
def ws_bxs():   # three boxes that clip together, on wheels
    m=M();[cX(m,'rubber',.085,.045,s*.235,.085,-.13,(.4,.4,.4),n=28) for s in(-1,1)];[cX(m,'plas',.040,.048,s*.236,.085,-.13,CHA,n=20) for s in(-1,1)];b=lambda y,h,C:(b0(m,'plas',.52,h-.04,.34,0,y+(h-.04)/2,0,CHA,r=.020),b0(m,'gloss',.54,.045,.36,0,y+h-.022,0,C,r=.012),[b0(m,'gloss',.055,.070,.016,x,y+h-.055,.180,C,r=.005) for x in(-.17,.17)],[b0(m,'plas',.012,(h-.05)*.8,.010,x,y+(h-.05)/2,.171,(.08,.08,.085),r=.003) for x in(-.08,0,.08)]);b(.03,.34,(1,1,1));b(.372,.20,(1,1,1));b(.574,.15,(1,1,1));limb(m,'plas',[(-.07,.722,0),(-.06,.752,0),(.06,.752,0),(.07,.722,0)],.022,.030,CHA,up=(0,0,1),k=5);[cY(m,'alu',.010,.62,s*.17,.36,-.185,STL,n=12) for s in(-1,1)];cX(m,'plas',.015,.36,0,.985,-.185,CHA,n=16);return m
def ws_bag():m=M();b0(m,'canvas',.40,.20,.22,0,.105,0,(.55,.42,.28),r=.030);b0(m,'leather',.41,.030,.23,0,.018,0,(.30,.17,.09),r=.012);[(b0(m,'canvas',.085,.12,.022,x,.090,s*.116,(.48,.36,.23),r=.009),b0(m,'leather',.087,.014,.024,x,.150,s*.116,(.30,.17,.09),r=.004)) for x in(-.13,-.04,.05,.14) for s in(-1,1)];cX(m,'steel',.008,.40,0,.33,0,STL,n=12);cX(m,'leather',.014,.13,0,.33,0,(.30,.17,.09),n=16);[limb(m,'steel',[(s*.19,.19,0),(s*.20,.26,0),(s*.19,.33,0)],.014,.006,STL,up=(0,0,1),k=3) for s in(-1,1)];b0(m,'black',.36,.004,.18,0,.204,0,r=.001);[m.merge(t_sdr(C=c),(x,.315,.075-.0),rx=-.12) for x,c in((-.15,RDH),(-.11,BLH),(.12,YLW))];m.merge(t_pli(),(.0,.12,.06),rz=pi);m.merge(t_ham(),(-.045,.33,-.045));m.merge(t_wre(L_=.24),(.09,.34,-.04));return m
def ws_bit():m=M();b0(m,'gloss',.24,.014,.135,0,.007,.02,r=.004);o=M();b0(o,'gloss',.24,.13,.012,0,.065,0,r=.004);m.merge(o,(0,.010,-.052),rx=-.22);[ [cY(m,'steel',.0009+.00021*(j*8+i),.040+.0036*(j*8+i),-.098+.028*i,.014,-.020+.032*j,(.95,.72,.34) if j==0 else DKS,n=8),cY(m,'black',.0024+.00025*(j*8+i),.0005,-.098+.028*i,.0142,-.020+.032*j,n=10)] for i in range(8) for j in range(3)];return m
def ws_soc():m=M();b0(m,'plas',.36,.030,.20,0,.015,.02,CHA,r=.010);b0(m,'matte',.335,.002,.175,0,.030,.02,(.28,.05,.04),r=.0005);o=M();b0(o,'plas',.36,.20,.026,0,.10,0,CHA,r=.010);b0(o,'matte',.33,.17,.001,0,.10,.0135,(.05,.05,.055),r=.0002);m.merge(o,(0,.026,-.092),rx=-.30);[(cY(m,'steel',.0075+.0008*i,.016,-.145+.029*i,.028,.085,STL,n=16),cY(m,'black',.005+.0005*i,.0005,-.145+.029*i,.0442,.085,n=6)) for i in range(11)];[(cY(m,'steel',.0125+.0007*i,.020,-.14+.040*i,.028,.045,STL,n=18),cY(m,'black',.0085+.0005*i,.0005,-.14+.040*i,.0482,.045,n=6)) for i in range(8)];q=lie(lambda:ratch())();m.merge(q,(-.02,.031,-.005),ry=pi/2);[cX(m,'steel',.0055,.06+.03*i,-.09+.12*i,.037,-.045,STL,n=12) for i in range(2)];return m
def ratch():m=M();limb(m,'steel',[(0,-.03,.012),(0,-.10,.012),(0,-.21,.012)],[.022,.012,.021],[.014,.011,.018],STL,up=(0,0,1),k=5);cZ(m,'steel',.019,.018,0,-.018,.003,STL,n=22);cZ(m,'steel',.006,.010,0,-.018,.020,DKS,n=4);return m
def ws_sds():m=M();b0(m,'pine',.34,.035,.10,0,.0175,0,ASH,r=.004);b0(m,'pine',.34,.014,.06,0,.092,-.012,ASH,r=.003);[b0(m,'pine',.014,.085,.06,s*.163,.058,-.012,ASH,r=.003) for s in(-1,1)];[m.merge(t_sdr(C=(RDH,RDH,BLH,BLH,YLW,YLW,GRH,GRH)[i],L_=.115-.006*(i//2),r=.013-.0005*i,k='pf'[i%2]),(-.140+.040*i,.194,-.026)) for i in range(8)];return m
def ws_whs(n=10):m=M();b0(m,'plas',.42,.012,.26,0,.006,0,CHA,r=.005);[m.merge(t_wre(L_=.115+.013*i),(-.185+.037*i+.012*(i/9),.014+.0,-.115),rx=-pi/2,rz=0) for i in range(n)];b0(m,'plas',.40,.010,.022,0,.017,-.06,CHA,r=.003);b0(m,'plas',.40,.010,.022,0,.017,.0,CHA,r=.003);return m
def ws_chs():m=M();b0(m,'pine',.40,.040,.09,0,.020,0,(1.12,1.02,.90),r=.005);[m.merge(t_chi(w=.008+.0055*i),(-.155+.062*i,.150+.0,.0),rx=0) if 0 else (L(m,'pine',[(0,0),(.0085,.001),(.0105,.024),(.0135,.064),(.0125,.104),(.0145,.116),(.010,.124),(0,.125)],(-.155+.062*i,.062,0),(.80,.45,.20),n=16,sm=3),cY(m,'brass',.0105,.012,-.155+.062*i,.052,0,n=16),b0(m,'steel',.010+.004*i,.014,.005,-.155+.062*i,.046,0,STL,r=.001)) for i in range(6)];return m
def ws_caw():m=M();cX(m,'plas',.026,.215,.02,.045,0,(.92,.92,.90),n=24);cX(m,'paper',.0263,.12,.03,.045,0,(1,1,1),n=24);cX(m,'plas',.0265,.03,.03,.045,0,BLH,n=24);cy(m,'plas',.009,.075,(.128,.045,0),(.92,.92,.90),.003,n=14,rz=-pi/2);[b0(m,'enamel',.25,.006,.010,.01,.045+s*.030,0,RDH,r=.002) for s in(-1,1)];cX(m,'enamel',.030,.006,-.115,.045,0,RDH,n=24);cX(m,'enamel',.030,.006,.130,.045,0,RDH,n=24);cX(m,'steel',.0045,.24,-.21,.048,0,STL,n=6);T(m,'steel',[(-.33,.048,0),(-.345,.040,0),(-.345,.012,0)],.0045,6,STL);o=limb(m,'enamel',[(-.12,.040,.0),(-.150,.030,.055),(-.150,.012,.12)],.020,.014,RDH,up=(1,0,0),k=5);limb(m,'enamel',[(-.12,.036,.030),(-.098,.020,.075),(-.104,.012,.125)],.014,.008,DKS,up=(1,0,0),k=5);return m
def ws_gog():
    m=M();[limb(m,'plas',[(s*.078,.045,.050),(s*.083,.048,.0),(s*.080,.040,-.075)],[.014,.010,.012],.004,BLH,up=(0,1,0) if 0 else (1,0,0),k=5) for s in(-1,1)];
    for s in(-1,1):
        o=M();P=[(.034*np.sign(np.cos(a))*abs(np.cos(a))**.7,.026*np.sign(np.sin(a))*abs(np.sin(a))**.75) for a in np.linspace(0,2*pi,33)[:-1]];plt(o,'clear',P,0,.0022,(.88,.94,.97),.0006);T(o,'plas',[(x*1.03,y*1.03,.001) for x,y in P+P[:1]],.0021,6,BLH);m.merge(o,(s*.040,.036,.047),ry=s*.24)
    T(m,'plas',[(-.010,.044,.052),(0,.049,.054),(.010,.044,.052)],.0024,6,BLH,k=5);[S(m,'plas',.004,(s*.009,.030,.046),(.85,.9,.95),n=10,sy=1.6) for s in(-1,1)];return m
def ws_ear():m=M();[(o_ for o_ in ()) for _ in()];[(cX(m,'gloss',.040,.030,s*.080,.050,0,n=28),cX(m,'plas',.034,.006,s*.098,.050,0,CHA,n=24),cX(m,'rubber',.040,.018,s*.058,.050,0,(.4,.4,.4),n=26)) for s in(-1,1)];limb(m,'plas',[(-.082,.050,0),(-.088,.12,0),(-.055,.185,0),(0,.205,0),(.055,.185,0),(.088,.12,0),(.082,.050,0)],[.012,.016,.026,.030,.026,.016,.012],.006,CHA,up=(0,0,1) if 0 else (0,0,1),k=6);q=M();q.merge(m,(0,.0,0));return q
def ws_glo():m=M();[m.merge(glove9(s),(s*.045,.008,.01*s),ry=s*.25,rx=0) for s in(-1,1)];return m
def glove9(s=1):
    m=M();C=(.72,.50,.26);b0(m,'leather',.095,.026,.110,0,.013,0,C,r=.012);[limb(m,'leather',[(-.034+.023*i,.013,-.050),(-.036+.024*i,.016,-.090-.010*(i in(1,2))),(-.036+.024*i,.012,-.125-.012*(i in(1,2)))],[.024,.023,.019],[.022,.021,.017],C,up=(0,1,0) if 0 else (1,0,0),k=4) for i in range(4)];limb(m,'leather',[(s*.040,.013,.010),(s*.070,.014,-.020),(s*.074,.012,-.055)],[.028,.025,.020],[.022,.021,.017],C,up=(0,1,0),k=4);b0(m,'canvas',.108,.030,.070,0,.015,.085,(.85,.82,.74),r=.012);b0(m,'canvas',.109,.031,.012,0,.015,.105,RDH,r=.005);return m
def ws_hat():
    m=M();L(m,'gloss',[(.108,0),(.112,.004),(.110,.05),(.095,.095),(.060,.128),(0,.140)],(0,.008,0),n=40,sm=4,fl=False);ring(m,'gloss',.114,.004,(0,.008,0),n=40);slab(m,'gloss',[(-.090,.060)]+[(-.098*np.cos(a),.075+.088*np.sin(a)) for a in np.linspace(0,pi,19)]+[(.090,.060)],.004,.006,(1,1,1),.002);[limb(m,'gloss',[(x,.075,.092),(x,.125,.050),(x,.150-abs(x)*.3,0),(x,.125,-.050),(x,.075,-.092)],.014,.010,(1,1,1),up=(1,0,0),k=5) for x in(-.030,0,.030)];b0(m,'canvas',.20,.004,.02,0,.05,0,(.1,.1,.1),r=.001);return m
def ws_ext():m=M();L(m,'gloss',[(0,0),(.066,0),(.070,.010),(.070,.33),(.060,.37),(.028,.395),(0,.395)],(0,0,0),(.62,.03,.03),n=36,sm=0);cY(m,'paper',.0706,.13,0,.14,0,(1,1,1),n=36);cY(m,'plas',.0709,.03,0,.19,0,RDH,n=36);cY(m,'brass',.017,.04,0,.392,0,n=18);b0(m,'enamel',.022,.012,.13,0,.452,.02,CHA,r=.004);o=M();b0(o,'enamel',.022,.010,.13,0,0,.055,(.55,.04,.03),r=.004);m.merge(o,(0,.468,-.03),rx=-.22);cZ(m,'steel',.013,.010,0,.420,.016,STL,n=18);cZ(m,'neon',.0095,.0008,0,.420,.0262,(.35,.75,.35),n=16);ring(m,'steel',.012,.0018,(.030,.452,-.01),STL,n=18,rx=pi/2);T(m,'rubber',[(.010,.412,-.01),(.06,.415,-.01),(.095,.36,-.005),(.088,.24,.0),(.082,.12,.0)],.0085,9,(.4,.4,.4),k=7);cy(m,'plas',.013,.06,(.082,.065,0),CHA,.009,n=16);return m
def ws_fak():m=M();b0(m,'gloss',.30,.22,.085,0,0,.043,(1,1,1),r=.012);b0(m,'black',.302,.002,.087,0,.0,.043,r=.0005);[b0(m,'gloss',a,b,.003,0,.045,.087,(.08,.42,.20),r=.001) for a,b in((.085,.028),(.028,.085))];[b0(m,'alu',.024,.032,.008,x,-.0,.089,STL,r=.002) for x in(-.10,.10)];T(m,'plas',[(-.05,.110,.043),(-.045,.135,.043),(.045,.135,.043),(.05,.110,.043)],.007,8,CHA,k=5);return m
def ws_sap():
    m=M();g=rnd(4)
    for i,C in enumerate(((.42,.18,.08),(.50,.28,.12),(.38,.36,.33),(.45,.20,.09),(.24,.22,.20))):m.merge(M().merge(shp9(C)),(g.uniform(-.012,.012),.0015+.0022*i,g.uniform(-.01,.01)),ry=g.uniform(-.25,.25))
    b0(m,'plas',.115,.030,.065,.16,.018,.0,CHA,r=.010);b0(m,'matte',.112,.002,.066,.16,.002,.0,(.42,.18,.08),r=.0005);limb(m,'pine',[(.12,.045,0),(.16,.058,0),(.20,.045,0)],.034,.034,(.9,.5,.28),up=(0,0,1),k=5);return m
def shp9(C):m=M();b0(m,'matte',.14,.0012,.23,0,0,0,C,r=.0003);return m
def ws_stf():m=M();b0(m,'gloss',.075,.036,.16,0,.018,0,r=.012);b0(m,'rubber',.077,.026,.060,0,.018,.040,(.45,.45,.47),r=.010);b0(m,'gloss',.050,.001,.030,0,.0365,-.045,(.02,.03,.03),r=.0003);[b0(m,'neon',.006,.0014,.010,-.016+.008*i,.0367,-.045,((.2,.9,.3) if i<3 else (.9,.3,.1)),r=.0003) for i in range(5)];b0(m,'plas',.022,.003,.016,0,.0365,-.012,RDH,r=.001);return m
def ws_lgt():   # hanging shop light
    m=M();[T(m,'steel',[(x,0,0),(x,-.32,0)],.0016,5,STL) for x in(-.48,.48)];[cY(m,'steel',.010,.012,x,-.012,0,STL,n=12) for x in(-.48,.48)];o=M();plt(o,'enamel',[(-.085,-.045),(-.045,0),(.045,0),(.085,-.045),(.080,-.047),(.042,-.006),(-.042,-.006),(-.080,-.047)],-.61,1.22,(1,1,1),.0005);m.merge(o,(0,-.32,0),ry=pi/2);[cX(m,'glow',.013,1.17,0,-.345,z,n=14) for z in(-.034,.034)];[b0(m,'enamel',.010,.044,.12,s*.606,-.342,0,r=.002) for s in(-1,1)];T(m,'steel',[(.40,-.36,.0),(.40,-.50,0)],.0012,4,STL);S(m,'brass',.006,(.40,-.505,0),n=8);return m
def ws_rel():   # cord reel for the ceiling
    m=M();b0(m,'steel',.10,.006,.10,0,-.003,0,DKS,r=.002);[b0(m,'steel',.030,.10,.005,0,-.055,z,DKS,r=.002) for z in(-.055,.055)];cZ(m,'gloss',.135,.075,0,-.215,-.0375,n=44);cZ(m,'plas',.050,.084,0,-.215,-.042,CHA,n=28);b0(m,'plas',.05,.035,.05,.115,-.31,0,CHA,r=.010);T(m,'plas',[(.115,-.32,0),(.118,-.60,0),(.115,-.92,0)],.0048,7,ORH,k=5);cY(m,'plas',.020,.075,.115,-1.00,0,ORH,n=18);S(m,'rubber',.022,(.116,-.86,0),(.4,.4,.4),n=14);return m
def ws_mat():m=M();b0(m,'rubber',1.50,.016,.60,0,.008,0,(.42,.42,.44),r=.008);[b0(m,'rubber',1.40,.003,.010,0,.0170,-.26+.026*i,(.30,.30,.32),r=.001) for i in range(21)];b0(m,'plas',1.50,.0165,.030,0,.0083,.283,YLW,r=.004);b0(m,'plas',1.50,.0165,.030,0,.0083,-.283,YLW,r=.004);return m
def ws_crp():m=M();b0(m,'gloss',.42,.030,1.00,0,.085,0,r=.012);b0(m,'leather',.36,.040,.62,0,.110,.10,(.06,.06,.065),r=.018);o=M();b0(o,'leather',.34,.055,.20,0,.028,0,(.06,.06,.065),r=.022);m.merge(o,(0,.100,-.36),rx=.16);[cast9(m,x,z,.030) for x in(-.18,.18) for z in(-.44,0,.44)];return m
def ws_gls():m=M();[m.merge(gluebt(C),(x,0,z)) for x,z,C in((0,0,(.90,.62,.12)),)];return m

G5='Workshop';_h5='workshop garage tool tools '
def w5(rows,k='f'):
    for r in rows:KIT2.append((r[0],r[1],_h5+r[2],k,G5,r[3],r[4] if len(r)>4 else None))
w5([('ws_pbe','Empty steel pegboard','peg board wall holes hooks storage',ws_pbe,WS_),('ws_pbn','Empty wooden pegboard','peg board wall holes hooks storage',ws_pbn),('ws_pbt','Pegboard of hand tools','peg board wall hammer saw screwdriver storage',ws_pbt,WS_),('ws_pbw','Pegboard of wrenches and sockets','peg board wall mechanic storage',ws_pbw,WS_),('ws_pbb','Pegboard of parts bins','peg board wall screws nuts bolts storage',ws_pbb,WS_),('ws_pbl','Pegboard for electronics','peg board wall wire spools solder pliers storage',ws_pbl,WS_),
('ws_slt','Slat wall with hooks, shelves and bins','slatwall storage panel paint cans clamps',ws_slt,WS_),('ws_frc','Cleat wall with wooden holders','french cleat storage chisels drills planes',ws_frc),('ws_shd','Tool board with painted outlines','shadow board storage outline',ws_shd,WS_),('ws_mgs','Magnetic tool strip','magnet bar storage',ws_mgs),('ws_clr','Rack of bar clamps','clamp rack storage woodworking',ws_clr),('ws_lum','Lumber rack','wood boards storage arms',ws_lum),('ws_drb','Little drawers for little parts','screws nuts bolts organizer bins storage',ws_drb,WS_),('ws_cab','Tool cabinet with open doors','wall cabinet chisels saws planes storage',ws_cab),('ws_bfd','Fold-down workbench','wall bench folding small',ws_bfd),('ws_fak','First aid kit','safety box bandages',ws_fak)],'w')
w5([('ws_ben','Woodworking bench with two vises','workbench table maple vise',ws_ben),('ws_brl','Rolling steel workbench with drawers','workbench tool chest cabinet storage',ws_brl,TB_),('ws_saw2','Two sawhorses with boards','saw horses table trestle',ws_saw2),('ws_chr','Tall rolling tool chest','drawers cabinet mechanic storage',ws_chr,TB_),('ws_bxs','Stacking tool boxes on wheels','toolbox storage carry',ws_bxs,TB_),('ws_bag','Open tool bag','tote canvas carry storage',ws_bag),
('ws_drl','Cordless drill','power drill driver battery screws holes',drill,TB_),('ws_imp','Impact driver','power drill driver battery screws',lvsm(drill,True),TB_),('ws_crc','Circular saw','power saw cutting boards',circsaw,TB_),('ws_jig','Jigsaw','power saw curves',jigsaw,TB_),('ws_orb','Round sander','orbital power sandpaper smooth',sander,TB_),('ws_rou','Router','power edges grooves woodworking',router,TB_),('ws_ang','Angle grinder','power metal cutting grinding',grinder,TB_),('ws_nai','Nail gun','nailer air brad power',nailer,TB_),('ws_hgu','Heat gun','power paint stripping shrink',heatg,TB_),('ws_rot','Rotary tool','power carving engraving hobby small',rotary,TB_),('ws_chg','Battery charging station','charger batteries power',chargr,TB_),
('ws_ham','Claw hammer','nails',lie(t_ham,.5)),('ws_mal','Wooden mallet','woodworking chisel',lie(t_mal,.5)),('ws_rub','Rubber mallet','hammer',lie(t_rub,.5)),('ws_hsw','Handsaw','wood cutting',lie(t_hsw,1.3)),('ws_hks','Hacksaw','metal cutting saw pipe',lie(t_hks,1.3)),('ws_cps','Coping saw','curves thin wood cutting',lie(t_cps,.6)),('ws_tap','Tape measure','measuring ruler',lie(t_tape)),('ws_lev','Bubble level','spirit straight measuring',lie(t_lev,.15)),('ws_sqr','Triangle square','speed rafter measuring angle carpenter',lie(t_sqr,.3)),('ws_fsq','Framing square','carpenter measuring angle steel ruler',lie(t_fsq,.3)),('ws_adj','Adjustable wrench','spanner nuts bolts',lie(t_adj,.8)),('ws_pli','Pliers','grip pinch',lie(t_pli,.5)),('ws_nnp','Needle-nose pliers','electronics jewelry wire',lie(t_pli,.5,k='n',C=BLH)),('ws_cut','Wire cutters','snips electronics pliers',lie(t_pli,.5,k='c',C=YLW)),('ws_snp','Tin snips','metal shears cutting',lie(t_snp,.5)),('ws_crw','Pry bar','crowbar nails wrecking',lie(t_crw,1.2)),('ws_clp','Bar clamp','gluing holding woodworking',lie(t_clp,1.3)),('ws_put','Putty knife','scraper spackle paint',lie(t_put,.5)),('ws_pla','Hand plane','woodworking shavings smooth',plane9),
('ws_sds','Rack of screwdrivers','phillips flat set',ws_sds),('ws_whs','Set of wrenches','combination spanner mechanic nuts bolts',ws_whs),('ws_soc','Socket set in a case','ratchet mechanic nuts bolts',ws_soc),('ws_bit','Drill bits in a case','drilling holes set',ws_bit),('ws_chs','Block of chisels','woodworking carving set',ws_chs),('ws_jar','Jar of screws','nails nuts bolts storage',lvsm(jarscr,1)),('ws_glu','Wood glue','bottle adhesive woodworking',gluebt),('ws_pnt','Can of paint','bucket gallon',lvsm(paintcan,(1,1,1)),['=#5d7468','=#33506b','=#d79a3c','=#8d3b34','=#f1ead9','=#8fb8c4']),('ws_cau','Caulk gun','sealant bathroom window tube',ws_caw),('ws_sap','Sandpaper and a sanding block','smooth grit',ws_sap),('ws_stf','Stud finder','wall sensor hanging pictures',ws_stf,TB_),
('ws_gog','Safety glasses','goggles eye protection',ws_gog),('ws_ear','Ear protectors','earmuffs hearing noise safety',ws_ear,TB_),('ws_glv','Work gloves','leather hand safety',ws_glo),('ws_hat','Hard hat','helmet safety construction',ws_hat,['=#d79a3c','=#f1ead9','=#b7674a','=#33506b','=#8d3b34']),('ws_ext','Fire extinguisher','safety kitchen garage',ws_ext),('ws_mat','Cushioned floor mat','rubber standing anti fatigue',ws_mat),('ws_crp','Mechanic\u2019s creeper','car garage lie under wheels',ws_crp,TB_)])
w5([('ws_lgt','Hanging shop light','lamp tube ceiling',ws_lgt),('ws_rel','Cord reel for the ceiling','extension cord power outlet',ws_rel,TB_)],'c')
LAMP.update(ws_lgt=(1,2.4))
KM50={i:'gloss' for i in 'ws_pbe ws_pbt ws_pbw ws_pbb ws_pbl ws_slt ws_shd ws_drb ws_brl ws_chr ws_bxs ws_drl ws_imp ws_crc ws_jig ws_orb ws_rou ws_ang ws_nai ws_hgu ws_rot ws_chg ws_pnt ws_stf ws_ear ws_hat ws_crp ws_rel'.split()}
