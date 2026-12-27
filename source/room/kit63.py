"""For the longhouse: benches, a hearth, corn, bark and clay, and the garden of three crops (kit2's namespace, after kit62). Everyday things only, in plain common forms; our own designs."""
K63=len(KIT12);BRK,PLE,CRN,HSK=(.20,.13,.08),(.46,.32,.19),(.86,.60,.12),(.74,.62,.36)
def cob(m,P,q,c=CRN,l=.17,r=.021):   # an ear of corn from P along the direction q, its husk pulled back at the top
    q=np.array(q,float);q/=np.linalg.norm(q);P=np.array(P,float);T(m,'gloss',[tuple(P+q*l*t) for t in(0,.25,.55,.85,1.0)],lambda t:r*(1,.98,.92,.66,.30)[min(4,int(t*4+.5))],9,c) if 0 else [T(m,'gloss',[tuple(P+q*l*a),tuple(P+q*l*b)],r*k,9,c) for a,b,k in((0,.55,1.0),(.52,.82,.86),(.80,.96,.58))]
def lg_bnk():   # sleeping bench with mats and furs below, a storage shelf above
    m=M();W,D=2.5,1.25
    for x in(-W/2+.05,W/2-.05):
        for z in(-D/2+.05,D/2-.05):cY(m,'bark',.045,2.12,x,0,z,(.8,.7,.6),n=9)
        for y in(.36,1.92):T(m,'bark',[(x,y,-D/2),(x,y,D/2)],.036,8,(.8,.7,.6))
    for y in(.40,1.96):
        n=11
        for i in range(n):cX(m,'bark',.036,W,0,y,-D/2+.07+(D-.14)*i/(n-1),(.95,.82,.68) if i%2 else (.8,.68,.55),n=7)
    b0(m,'sisal' if 0 else 'wool',W-.16,.030,D-.10,0,.455,0,HSK,r=.012);[pb9(m,'wool',W-.20,.002,.018,0,.472,-D/2+.12+.115*i,(.55,.42,.20)) for i in range(10)]
    BW(m,'wool',1.0,.07,D-.22,(-.62,.505,0),(.30,.19,.11),r=.03,puff=.02,seg=.1);BW(m,'wool',.95,.06,D-.30,(.70,.50,.02),(.56,.46,.34),r=.028,puff=.02,seg=.1);BW(m,'wool',.36,.15,.62,(-1.0,.58,0),(.62,.50,.34),r=.07,puff=.03,seg=.09)
    for x,r,h,c in((-.92,.17,.30,BRK),(-.45,.13,.22,PLE),(.05,.18,.34,(.26,.17,.10)),(.92,.15,.26,PLE)):L(m,'burl' if 0 else 'gloss',[(0,0),(r,0),(r*1.04,h),(r*.98,h),(r*.95,.02),(0,.02)],(x,1.995,-.12),c,n=18);ring(m,'cord',r*1.04,.010,(x,1.995+h-.01,-.12),PLE,n=20,q=6)
    [cX(m,'bark',.045,.52,.48,2.04+.08*(i%2),.22+.07*i,(.8,.7,.6),n=8) for i in range(4)];return m
def lg_fir():   # hearth: ring of stones, burning logs, a clay pot resting on three stones
    m=M()
    for i in range(13):a=i*2*pi/13;r=.115+.018*(i%3);S(m,'concr',r,(.60*np.cos(a),r*.55,.60*np.sin(a)),((.42,.40,.38),(.34,.32,.31),(.50,.46,.42))[i%3],sy=.72,sx=1.15,n=9)
    cY(m,'concr',.54,.030,0,0,0,(.16,.145,.135),n=28)
    for a,x,z in((.3,.12,.10),(1.5,-.05,.16),(2.6,.02,-.02),(3.7,.18,-.08)):d=.30;T(m,'bark',[(x-d*np.cos(a),.07,z-d*np.sin(a)),(x+d*np.cos(a),.14,z+d*np.sin(a))],.045,8,(.42,.34,.28))
    for x,z,h,r in((.08,.10,.34,.085),(-.04,.16,.25,.07),(.17,.02,.27,.07),(.10,.20,.20,.05)):L(m,'neon',[(0,0),(r*.7,.03),(r,.10),(r*.62,h*.62),(0,h)],(x,.11,z),(1.,.42,.07),n=10);L(m,'neon',[(0,0),(r*.45,.03),(r*.5,.08),(0,h*.55)],(x+.012,.11,z+.055),(1.,.78,.25),n=8)
    for a in(0,2.1,4.2):S(m,'concr',.075,(-.26+.10*np.cos(a),.06,-.16+.10*np.sin(a)),(.30,.28,.27),n=9)
    pot63(m,(-.26,.10,-.16),.165);return m
def pot63(m,c,r,col=(.38,.24,.16)):   # round-bottomed clay pot with a collar marked by slanting lines
    x,y,z=c;L(m,'concr',[(0,0),(r*.45,.03*r/.165),(r*.88,r*.42),(r,r*.90),(r*.84,r*1.42),(r*.66,r*1.62),(r*.70,r*1.68),(r*.82,r*1.72),(r*.86,r*2.08),(r*.78,r*2.10),(r*.70,r*1.74),(r*.58,r*1.6),(0,r*1.45)],(x,y,z),col,n=30)
    for i in range(22):a=i*2*pi/22;q=1 if (i//3)%2 else -1;T(m,'black',[(x+r*.845*np.cos(a-.05*q),y+r*1.76,z+r*.845*np.sin(a-.05*q)),(x+r*.862*np.cos(a+.05*q),y+r*2.03,z+r*.862*np.sin(a+.05*q))],r*.016,5,tuple(v*.45 for v in col))
def lg_pot():
    m=M();ring(m,'cord',.10,.030,(0,.030,0),HSK,n=24,q=8);pot63(m,(0,.012,0),.19);return m
def braid63(m,x,y0,z,n,c=CRN,s=1):   # ears braided together by their husks, hanging down from y0
    T(m,'cord',[(x,y0,z),(x,y0-.10,z)],.006,6,PLE)
    for i in range(n):
        y=y0-.10-.062*i;[S(m,'wool',.022,(x+.012*e,y,z+.008*(i%2)),HSK,sy=1.5,n=8) for e in(-1,1)]
        for a in(0.35,2.79) if i%2 else (1.35,-.35 if 0 else 2.0,.0):cc=c if (i*3+int(a*10))%7 else ((.42,.10,.06),(.20,.09,.12))[i%2];cob(m,(x+.020*np.cos(a),y,z+.020*abs(np.sin(a))),(np.cos(a)*.62,-.80,abs(np.sin(a))*.45),cc,.155)
    T(m,'wool',[(x,y0-.10-.062*n,z),(x+.01,y0-.22-.062*n,z)],.012,7,HSK)
def lg_crn():m=M();[braid63(m,x,0,0,n,c) for x,n,c in((-.26,13,CRN),(0,15,(.88,.80,.58)),(.26,12,(.80,.46,.10)))];cX(m,'bark',.022,.80,0,-.0,0,(.8,.7,.6),n=8);return m
def lg_mor():   # hollowed log and a pestle with two heads
    m=M();L(m,'bark',[(0,0),(.215,0),(.225,.10),(.205,.30),(.215,.62),(.200,.64)],(0,0,0),(.85,.72,.58),n=22);L(m,'pine',[(.200,.64),(.165,.64),(.13,.50),(.05,.42),(0,.41)][::-1],(0,0,0),(.62,.46,.30),n=22);cY(m,'gloss',.11,.02,0,.455,0,(.88,.78,.52),n=18)
    o=M();L(o,'pine',[(0,0),(.050,.01),(.058,.10),(.052,.34),(.022,.42),(.022,.78),(.052,.86),(.058,1.10),(.050,1.19),(0,1.20)],(0,0,0),(.66,.48,.30),n=14);m.merge(o,(.045,.47,.02),rz=-.16,rx=.05);return m
def lg_brl():   # big barrel of elm bark for shelled corn
    m=M();r,h=.31,.78;L(m,'bark',[(0,0),(r,0),(r*1.02,h*.5),(r,h),(r*.95,h),(r*.95,h-.10),(0,h-.10)],(0,0,0),(.75,.62,.50),n=28);[ring(m,'pine',r*1.03,.014,(0,y,0),(.60,.42,.25),n=30,q=6) for y in(.05,h*.5,h-.03)]
    for i in range(18):a=i*pi/9;T(m,'cord',[((r+.022)*np.cos(a),h-.055,(r+.022)*np.sin(a)),((r+.024)*np.cos(a+.10),h-.0,(r+.024)*np.sin(a+.10))],.004,5,HSK)
    S(m,'gloss',r*.90,(0,h-.12,0),CRN,sy=.22,n=20);R=np.random.RandomState(4)
    for _ in range(90):a,q=R.rand()*2*pi,np.sqrt(R.rand())*r*.84;S(m,'gloss',.012,(q*np.cos(a),h-.12+r*.90*.22*np.sqrt(max(0,1-(q/(r*.9))**2)),q*np.sin(a)),(CRN,(.90,.72,.30),(.80,.48,.10))[int(R.rand()*3)],n=6)
    return m
def lg_bsk():   # splint basket with a lid, woven of flat strips
    m=M();n=20;W,H=.40,.27
    for k in range(7):
        y=.02+k*(H-.02)/7;c=((.70,.52,.30),(.70,.52,.30),(.50,.20,.10))[k%3];b0(m,'pine',W,.034,W*.72,0,y+.017,0,c,r=.05)
        for i in range(10):
            if (i+k)%2:x=-W/2+.05+.0333*i;[pb9(m,'pine',.030,.032,.004,x,y+.017,s*(W*.36+.002),(.80,.63,.40)) for s in(-1,1)]
        for i in range(7):
            if (i+k)%2:z=-W*.36+.045+.033*i;[pb9(m,'pine',.004,.032,.030,s*(W/2+.002),y+.017,z,(.80,.63,.40)) for s in(-1,1)]
    b0(m,'pine',W+.03,.055,W*.72+.03,0,H+.03,0,(.70,.52,.30),r=.05);b0(m,'pine',W-.02,.012,W*.72-.02,0,H+.062,0,(.80,.63,.40),r=.05)
    for i in range(6):pb9(m,'pine',.030,.003,W*.62,-.15+.06*i,H+.0695,0,(.50,.20,.10) if i%2 else (.62,.45,.25))
    T(m,'pine',[(-.07,H+.065,0),(-.05,H+.115,0),(.05,H+.115,0),(.07,H+.065,0)],.007,7,(.60,.42,.25),k=3);return m
def squ63(m,c,r,col,kind=0,ry=0):
    o=M()
    if kind==0:   # round and ribbed
        for i in range(10):a=i*pi/5;S(o,'gloss',r*.62,(r*.46*np.cos(a),r*.62,r*.46*np.sin(a)),col if i%2 else tuple(v*.88 for v in col),sy=1.0,n=9)
        T(o,'bark',[(0,r*1.1,0),(.01,r*1.45,.012)],r*.09,6,(.45,.42,.25))
    elif kind==1:   # crookneck
        S(o,'gloss',r*.75,(0,r*.7,0),col,n=14);T(o,'gloss',[(0,r*1.0,0),(r*.15,r*1.75,0),(r*.75,r*2.2,0),(r*1.2,r*1.95,0)],r*.27,10,col,k=4)
    else:   # acorn shaped, dark green
        for i in range(8):a=i*pi/4;S(o,'gloss',r*.5,(r*.36*np.cos(a),r*.66,r*.36*np.sin(a)),col,sy=1.35,n=9)
    m.merge(o,c,ry=ry)
def lg_squ():   # squashes, a gourd and a bowl of beans
    m=M();squ63(m,(-.17,0,.0),.135,(.80,.32,.05));squ63(m,(.13,0,-.09),.11,(.88,.66,.15),1,.5);squ63(m,(.06,0,.13),.085,(.09,.17,.07),2);squ63(m,(-.02,0,-.17),.10,(.72,.60,.34));L(m,'pine',[(0,0),(.05,0),(.10,.05),(.112,.075),(.104,.075),(.09,.05),(0,.030)],(.29,0,.12),(.42,.27,.15),n=20)
    R=np.random.RandomState(2)
    for _ in range(60):a,q=R.rand()*2*pi,np.sqrt(R.rand())*.085;S(m,'gloss',.0105,(.29+q*np.cos(a),.060+.010*R.rand(),.12+q*np.sin(a)),((.42,.07,.05),(.80,.70,.52),(.12,.06,.06))[int(R.rand()*3)],sx=1.4,n=6)
    return m
def lg_lad():   # a log with notches cut in it, leaning
    m=M();o=M();T(o,'bark',[(0,0,0),(0,2.55,0)],.085,10,(.85,.72,.58))
    for i in range(7):y=.32+.32*i;b0(o,'pine',.15,.10,.055,0,y,.062,(.72,.54,.35),r=.01);b0(o,'pine',.17,.030,.085,0,y-.055,.060,(.66,.48,.30),r=.008)
    m.merge(o,(0,.012,.34),rx=-.26);return m
def lg_mat():   # corn husk mat: flat braids sewn in an oval
    m=M();a,b=.92,.60
    for k in range(14):q=1-k*.066;c=(HSK,(.66,.53,.28),(.78,.67,.42))[k%3];T(m,'wool',[(a*q*np.cos(t),.012,b*q*np.sin(t)) for t in np.linspace(0,2*pi,33)],.034,6,c)
    b0(m,'wool',a*1.9,.008,b*1.7,0,.006,0,HSK,r=.003) if 0 else cY(m,'wool',.12,.018,0,0,0,HSK,n=16);return m
def lg_ldl():   # wooden bowls and long ladles
    m=M()
    for x,z,r,c in((-.12,0,.135,(.40,.25,.14)),(.17,.05,.10,(.52,.34,.19)),(.17,.05,.0,(0,0,0))):
        if r:L(m,'pine',[(0,0),(r*.42,0),(r*.92,r*.36),(r,r*.60),(r*.93,r*.60),(r*.80,r*.36),(r*.3,r*.12),(0,r*.11)],(x,0,z),c,n=24)
    for (x,z,ry,c) in((-.10,.02,.7,(.58,.40,.23)),(.20,.04,-1.0,(.48,.31,.17))):
        o=M();S(o,'pine',.042,(0,.0,0),c,sy=.45,n=12);T(o,'pine',[(0,.008,.03),(0,.07,.13),(0,.115,.25),(0,.105,.285)],.0085,8,c,k=4);m.merge(o,(x,.06,z),ry=ry)
    return m
def lg_rck():   # outdoor rack: squash rings and split fish drying over a pole
    m=M()
    for x in(-.75,.75):[T(m,'bark',[(x,0,z),(x,1.62,-z*.10)],.026,7,(.8,.7,.6)) for z in(-.36,.36)]
    for y in(1.50,1.02):cX(m,'bark',.022,1.75,0,y,0 if y>1.2 else .13,(.8,.7,.6),n=8)
    for i in range(11):x=-.60+.12*i;ring9=.052;o=M();ring(o,'gloss',ring9,.015,(0,0,0),(.88,.52,.12) if i%3 else (.90,.72,.28),n=16,q=7);m.merge(o,(x,1.50-ring9+.012,0),rz=pi/2)
    for i in range(6):x=-.55+.22*i;b0(m,'gloss',.085,.27,.012,x,1.02-.13,.15,(.62,.34,.24),r=.005);fan7(m,'gloss',[(x-.055,.70),(x+.055,.70),(x,.78)],.152,.010,(.40,.30,.26))
    return m
def lg_grd():   # garden mound: corn, beans climbing it, squash round its foot
    m=M();L(m,'soil',[(0,0),(.62,0),(.55,.09),(.34,.19),(0,.23)],(0,0,0),(.62,.5,.4),n=26);R=np.random.RandomState(7);G1,G2,G3=(.13,.24,.055),(.09,.20,.05),(.15,.28,.08)
    def blade(P,w,c):
        P=np.array(P,float);d=P[-1]-P[0];s=np.array((-d[2],0,d[0]));s/=np.linalg.norm(s)+1e-9;k=len(P);V=[];F=[]
        for i,p in enumerate(P):q=w*np.sin(pi*(.12+.88*i/(k-1)));V+=[p-s*q,p+s*q]
        for i in range(k-1):a=2*i;F+=[[a,a+1,a+3],[a,a+3,a+2],[a,a+3,a+1],[a,a+2,a+3]]
        m.add('gloss',np.array(V),np.array(F),np.zeros((len(V),2)),C=np.tile(np.array(c,float),(len(V),1)))
    for j in range(5):
        a=j*2*pi/5+.3;x,z=.17*np.cos(a),.17*np.sin(a);h=1.75+.22*R.rand();T(m,'gloss',[(x,.17,z),(x*1.1,h*.6,z*1.1),(x*1.15,h,z*1.15)],.015,7,(.24,.34,.12))
        for i in range(7):y=.40+i*(h-.55)/7;b=a+i*2.4;l=.46-.03*i;blade([(x+np.cos(b)*l*t,y+.30*t-.62*t*t*(.8+.05*i),z+np.sin(b)*l*t) for t in np.linspace(0,1,6)],.034,(G1,G2,G3)[i%3])
        for q in range(7):b=q*2*pi/7;T(m,'cord',[(x*1.15,h,z*1.15),(x*1.15+.06*np.cos(b),h+.17,z*1.15+.06*np.sin(b))],.0035,5,(.62,.48,.22))
        for y,b in((.92,a+.8),(1.10,a+3.6)):cob(m,(x*1.1,y,z*1.1),(np.cos(b)*.5,1,np.sin(b)*.5),(.28,.42,.13),.20,.028);T(m,'cord',[(x*1.1+np.cos(b)*.09,y+.18,z*1.1+np.sin(b)*.09),(x*1.1+np.cos(b)*.13,y+.22,z*1.1+np.sin(b)*.13)],.010,6,(.45,.18,.08))
        T(m,'cord',[(x*(1+.03*t)+.028*np.cos(6.5*t),.2+1.05*t/2.6 if 0 else .20+.40*t,z*(1+.03*t)+.028*np.sin(6.5*t)) for t in np.linspace(0,2.6,20)],.0045,5,(.20,.36,.10))
        for i in range(8):y=.34+.115*i;b=i*2.1+a;fan7_=[(x*1.05+.05*np.cos(b),y,z*1.05+.05*np.sin(b))];S(m,'gloss',.042,fan7_[0],G3 if i%2 else G2,sy=.30,sx=1.2,n=7)
    for i in range(17):a=i*2.399;r=.38+.24*((i*7)%5)/5;x,z=r*np.cos(a),r*np.sin(a);y=.20+.06*(i%3);o=M();[S(o,'gloss',.060,(.050*np.cos(b),0,.050*np.sin(b)),(G2,G1)[i%2],sy=.16,n=8) for b in(0,1.26,2.5,3.8,5.0)];m.merge(o,(x,y,z),rx=.25*np.sin(a),rz=-.25*np.cos(a));T(m,'cord',[(x*.7,.10,z*.7),(x,y,z)],.006,5,G3)
    squ63(m,(.44,.05,.30),.10,(.82,.40,.06));squ63(m,(-.50,.04,.14),.085,(.86,.66,.15));squ63(m,(-.10,.05,.55),.07,(.10,.18,.07),2);[S(m,'gloss',.030,(x,.24,z),(.95,.62,.08),sy=.8,n=8) for x,z in((.30,-.42),(-.35,-.36),(.55,-.05))];return m
_k='haudenosaunee traditional woodland indigenous longhouse';_s='Longhouse'
add12(_s,'Beds',[('lg_bnk','Longhouse bench with furs and a storage shelf','sleeping platform bed bunk '+_k,lg_bnk)])
add12(_s,'Heating and cooling',[('lg_fir','Hearth ring with a clay pot','fire pit fireplace cooking stones '+_k,lg_fir)])
add12(_s,'Kitchen',[('lg_mor','Log mortar and two-headed pestle','corn pounder grinder '+_k,lg_mor),('lg_pot','Round-bottomed clay pot','cooking pottery '+_k,lg_pot),('lg_ldl','Carved bowls and ladles','wooden spoon dish '+_k,lg_ldl)])
add12(_s,'Food',[('lg_squ','Squashes, a gourd and a bowl of beans','pumpkin vegetables harvest '+_k,lg_squ)])
add12(_s,'Food',[('lg_crn','Three braids of corn','maize husks hanging drying '+_k,lg_crn)],'c')
add12(_s,'Storage',[('lg_brl','Bark barrel of corn','bin elm container '+_k,lg_brl),('lg_bsk','Splint basket with a lid','woven ash container '+_k,lg_bsk)])
add12(_s,'Rugs',[('lg_mat','Corn husk mat','braided oval rug '+_k,lg_mat)])
add12(_s,'Little things',[('lg_lad','Notched log ladder','climb pole '+_k,lg_lad)])
add12(_s,'Garden',[('lg_grd','Corn, beans and squash on one mound','three sisters vegetable plants '+_k,lg_grd),('lg_rck','Drying rack with squash rings and fish','smoke food '+_k,lg_rck)])
LAMP.update(lg_fir=(.45,.9));KM63={};KIT2+=KIT12[K63:]
