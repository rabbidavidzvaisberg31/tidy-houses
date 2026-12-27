"""Toilet paper in every form, and the dispensers of a bathroom (runs in kit2's namespace, after kit46). Wall pieces: height counted from their middle. All our own drawing, no maker's marks."""
FIN7=['#ffffff','#e3b968','#46464a','#cf8c66','#f2efe8'];WDT7=['#ffffff','#c9b08c','#8a6a52','#5c4a40'];ENM7=['#ffffff','#b9c9cf','#8fa58d','#d9b45a','#a5433a','#3c4757','#2b2b2e'];PAP7=(1.05,1.05,1.05);CRD7=(.62,.47,.32)
def roll7(m,c=(0,0,0),r=.055,h=.10,lie=0,ry=0,lite=0):   # a roll standing on c, or lying (lie=1: its middle at c, along x)
    o=M();P,F,U=lathe([(.0205,0),(r-.003,0),(r,.003),(r,h-.003),(r-.003,h),(.0205,h),(.0205,0)],20 if lite else 34);o.add('cotton',P,F,U*.5,PAP7,flat(P,F));P,F,U=lathe([(.0205,.0015),(.0190,.0015),(.0190,h-.0015),(.0205,h-.0015)],10 if lite else 20);o.add('card',P,F,U,CRD7)
    for k in range(0 if lite else 3):   # the edges of the layers at both ends
        for y in(-.0002,h+.0002):ring(o,'cotton',.024+(r-.028)*(k+.5)/3,.0006,(0,y,0),(.86,.86,.85),n=26,q=3)
    if lie:q=M();q.merge(o,(0,-h/2,0));m.merge(q,c,rz=pi/2,ry=ry)
    else:m.merge(o,c,ry=ry)
    return m
def tail7(m,x,y,z,l=.10,w=.098):   # the loose sheet hanging down the front, a little curled at its end
    n=9;t=np.linspace(0,1,n);Y=y-l*t;Z=z+.0015+.010*t**3;P=[];F=[]
    for i in range(n):P+=[(x-w/2,Y[i],Z[i]),(x+w/2,Y[i],Z[i])]
    for i in range(n-1):a=2*i;F+=[[a,a+2,a+3],[a,a+3,a+1]]
    P=np.array(P);F=np.array(F);U=P[:,:2]*.5;m.add('cotton',P,F,U,PAP7);m.add('cotton',P-[0,0,.0006],F[:,::-1],U,(.93,.93,.93))
    BW(m,'cotton',w,.0010,.0012,(x,y-l*.72,z+.0045),(.84,.84,.83),r=.0003);return m
def rose7(m,c,r=.024,mat='steel'):   # the round plate where a stem meets the wall
    q=M();L(q,mat,[(0,0),(r,0),(r,.003),(r*.86,.007),(r*.42,.009),(0,.009)],n=26);m.merge(q,c,rx=pi/2)
def tube7():
    m=M();P,F,U=lathe([(.0205,0),(.0190,0),(.0190,.10),(.0205,.10),(.0205,0)],26);m.add('card',P,F[:,::-1],U,CRD7,flat(P,F[:,::-1]));o=M();o.merge(m,(0,-.05,0));q=M();q.merge(o,(0,.0207,0),rz=pi/2,ry=.4);return q
def one7(r=.055):m=M();roll7(m,r=r);return m
def pyr7():
    m=M();y=0
    for n in(4,3,2,1):[roll7(m,((i-(n-1)/2)*.114,y,0),ry=i+y*9,lite=1) for i in range(n)];y+=.1005
    return m
def pack7():
    m=M();[roll7(m,((i-1)*.112,.101*j,(k-.5)*.112),lite=1) for i in range(3) for j in range(2) for k in range(2)];w,h,d=.346,.210,.234;BW(m,'clear',w,h,d,(0,h/2,0),r=.026);BW(m,'card',w-.05,.075,.0015,(0,.10,d/2+.0008),(.42,.62,.78),r=.0005);[BW(m,'card',.05-.008*i,.008,.0008,(-.09+.02*i,.118-.018*i,d/2+.0020),(.97,.97,.97),r=.0002) for i in range(2)]
    S(m,'card',.020,(.08,.10,d/2+.0012),(.97,.97,.97),n=16,sy=1) if 0 else None;limb(m,'plas',[(-.07,h-.004,0),(-.055,h+.040,0),(.055,h+.040,0),(.07,h-.004,0)],[.006]*4,n=8);return m
def bskt7():
    m=M();w,d,h=.36,.25,.17
    for j in range(9):
        y=.012+j*(h-.02)/8;f=1+.05*(y/h);W,D=w/2*f,d/2*f;c=np.array([(W*np.sign(np.cos(a))*abs(np.cos(a))**.45,y+.004*np.sin(12*a+j*pi),D*np.sign(np.sin(a))*abs(np.sin(a))**.45) for a in np.linspace(0,2*pi,61)]);tube(m,'rattan',c,.0095,6)
    BW(m,'rattan',w-.02,.012,d-.02,(0,.008,0),r=.004);g=rnd(5)
    for i,(x,z,y) in enumerate(((-.115,-.06,.015),(0,-.06,.015),(.115,-.06,.015),(-.115,.058,.015),(0,.058,.015),(.115,.058,.015),(-.06,0,.116),(.055,.004,.116))):roll7(m,(x,y,z),ry=i,lite=1)
    for s in(-1,1):T(m,'rattan',[(s*w*.525,h-.02,-.05),(s*(w*.525+.022),h+.012,-.03),(s*(w*.525+.022),h+.012,.03),(s*w*.525,h-.02,.05)],.007,n=8,k=5)
    return m
def can7():
    m=M();r=.075;P,F,U=lathe([(0,0),(r-.004,0),(r,.004),(r,.40),(r+.004,.404),(r+.004,.410),(r-.004,.412),(r-.004,.02),(0,.02)],44);m.add('enamel',P,F,U,(1,1,1),flat(P,F));[ring(m,'steel',r+.001,.0022,(0,y,0),n=44,q=6) for y in(.03,.38)];[roll7(m,(0,.02+.101*i,0),lite=i<3) for i in range(4)];q=M();L(q,'enamel',[(0,.016),(.05,.013),(r+.003,.004),(r+.004,0),(0,0)][::-1],n=40);S(q,'steel',.014,(0,.027,0),n=14);m.merge(q,(.115,.0,.03));return m
def stnd7():
    m=M();L(m,'steel',[(0,0),(.095,0),(.098,.004),(.096,.010),(.060,.014),(.014,.018),(0,.018)],n=44);cy(m,'steel',.0075,.66,(0,.014,0),n=16);T(m,'steel',[(0,.655,0),(0,.695,0),(.016,.712,0),(.05,.714,0),(.150,.714,0)],.0065,n=12,k=5);S(m,'steel',.0105,(.152,.714,0),n=14);roll7(m,(.082,.6985,0),lie=1);tail7(m,.082,.6985,.0545,.12)
    [roll7(m,(0,.020+.1005*i,0),ry=i) for i in range(3)];return m
def hold7():
    m=M();rose7(m,(-.072,0,0));T(m,'steel',[(-.072,0,.006),(-.072,0,.045),(-.066,0,.066),(-.045,0,.072),(.066,0,.072)],.0065,n=12,k=5);S(m,'steel',.0098,(.068,0,.072),n=14);roll7(m,(0,-.0125,.072),lie=1);tail7(m,0,-.0125,.1265);return m
def shlf7():
    m=M();BW(m,'steel',.20,.006,.105,(0,.085,.0535),r=.002);BW(m,'steel',.20,.010,.004,(0,.090,.105),r=.0015);BW(m,'steel',.20,.12,.004,(0,.030,.002),r=.001);[BW(m,'steel',.004,.085,.030,(s*.080,.043,.068),r=.001) for s in(-1,1)];cy(m,'steel',.009,.156,(-.078,.008,.068),n=16,rz=-pi/2);roll7(m,(0,-.0035,.068),lie=1);tail7(m,0,-.0035,.1225);BW(m,'black',.072,.007,.148,(.035,.0925,.060),(.03,.03,.035),r=.003,ry=pi/2) if 0 else None;return m
def dbl7():
    m=M();BW(m,'steel',.27,.034,.006,(0,.012,.003),r=.003)
    for s in(-1,0,1):T(m,'steel',[(s*.124,.012,.004),(s*.124,.012,.058),(s*.124,.006,.070)],.0055,n=10,k=4)
    cy(m,'steel',.006,.252,(-.126,.002,.070),n=14,rz=-pi/2);[S(m,'steel',.0095,(s*.127,.002,.070),n=12) for s in(-1,1)];[roll7(m,(s*.062,-.011,.070),lie=1) for s in(-1,1)];tail7(m,-.062,-.011,.1245);tail7(m,.062,-.011,.1245,.05);return m
def wood7():   # turned roller between two shaped brackets on a paneled back
    m=M();BW(m,'oak',.205,.150,.014,(0,.018,.007),r=.005,uvrot=False);BW(m,'oak',.165,.110,.006,(0,.018,.017),(.92,.90,.88),r=.004,uvrot=False);pr=[(0,.045),(.030,.045),(.062,.020),(.085,.016),(.092,0),(.085,-.016),(.050,-.020),(.022,-.050),(0,-.050)]
    for s in(-1,1):
        P=np.array([(s*.082-.008*0+dx,y,z+.012) for dx in(-.008,.008) for z,y in pr]);n=len(pr);F=[]
        for i in range(1,n-1):F+=[[0,i,i+1],[n,n+i+1,n+i]]
        for i in range(n):j=(i+1)%n;F+=[[i,i+n,j+n],[i,j+n,j]]
        F=np.array(F);c=P.mean(0);X=P[F];v=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]);F=np.where((((X.mean(1)-c)*v).sum(1)<0)[:,None],F[:,::-1],F);m.add('oak',P,F,P[:,[2,1]],(1,1,1),flat(P,F));S(m,'brass',.007,(s*.093,0,.086),n=12)
    cy(m,'oak',.0135,.150,(-.075,0,.082),(.80,.76,.72),n=18,rz=-pi/2);roll7(m,(0,-.0045,.082),lie=1);tail7(m,0,-.0045,.1365);return m
def porc7():
    m=M();BW(m,'ceramic',.165,.165,.012,(0,0,.006),r=.006);[BW(m,'ceramic',.018,.052,.075,(s*.066,0,.042),r=.008) for s in(-1,1)];cy(m,'oak',.011,.118,(-.059,0,.064),n=16,rz=-pi/2);roll7(m,(0,-.0075,.064),lie=1);tail7(m,0,-.0075,.1185);[S(m,'steel',.004,(s*.07,t*.07,.012),n=8,sy=1) for s in(-1,1) for t in(-1,1)];return m
def jumb7():
    m=M();w,h,d=.29,.31,.12;q=M();cy(q,'plas',.150,d,(0,0,0),(.92,.93,.94),n=56);m.merge(q,(0,.005,0),rx=pi/2);BW(m,'plas',w,.15,d,(0,-.075,d/2),(.92,.93,.94),r=.012);q=M();cy(q,'black',.112,.004,(0,0,0),(.10,.11,.13),n=44);m.merge(q,(0,.012,d-.001),rx=pi/2);q=M();ring(q,'plas',.113,.0035,(0,0,0),(.80,.81,.83),n=44);m.merge(q,(0,.012,d+.002),rx=pi/2)
    q=M();cy(q,'cotton',.074,.002,(0,0,0),PAP7,n=40);cy(q,'card',.030,.0026,(0,0,0),CRD7,n=26);m.merge(q,(0,.012,d+.003),rx=pi/2);BW(m,'black',.13,.010,.05,(0,-.151,d/2+.012),BK6,r=.002);tail7(m,0,-.150,d/2+.008,.075,.092);cy(m,'steel',.006,.004,(0,.143,d),n=12,rx=pi/2);return m
def spar7():   # a rail that keeps spare rolls on the wall
    m=M();BW(m,'oak',.10,.56,.014,(0,0,.007),r=.005);[BW(m,'oak',.10,.012,.060,(0,y,.035),r=.004) for y in(-.265,)];[limb(m,'steel',[(s*.045,y,.012),(s*.052,y,.060),(s*.030,y,.108),(0,y,.120)],[.0028]*4,n=7) for y in(-.17,.03,.22) for s in(-1,1)];[roll7(m,(0,-.258+.1015*i,.066),ry=i,lite=1) for i in range(4)];return m
def ptow7():
    m=M();w,h,d=.27,.36,.105;BW(m,'enamel',w,h,d,(0,0,d/2),r=.010);BW(m,'black',w-.07,.030,d-.03,(0,-h/2+.012,d/2),BK6,r=.004);BW(m,'black',.012,.13,.002,(0,.02,d+.0005),(.12,.13,.14),r=.0008);BW(m,'cotton',.004,.118,.003,(0,.012,d+.0005),PAP7,r=.0005) if 0 else None;cy(m,'steel',.007,.004,(0,h/2-.035,d),n=14,rx=pi/2)
    for i,(l,z) in enumerate(((.070,.055),(.052,.047))):tail7(m,.004*i,-h/2+.010,z,l,w-.085)
    return m
def soap7():
    m=M();w,h,d=.095,.20,.085;BW(m,'plas',w,h,d,(0,0,d/2),(.95,.95,.94),r=.018);BW(m,'clear',.030,.10,.003,(0,.025,d+.001),r=.001);BW(m,'gloss',.026,.070,.002,(0,.011,d),(.55,.78,.72),r=.0008);BW(m,'steel',.070,.034,.016,(0,-.068,d+.004),r=.006);cy(m,'steel',.006,.018,(0,-.116,d*.62),n=12);return m
def pump7(mat='ceramic'):
    m=M();L(m,mat,[(0,0),(.034,0),(.036,.003),(.036,.105),(.030,.120),(.016,.127),(.016,.133),(0,.133)],n=36);cy(m,'steel',.0170,.014,(0,.131,0),n=22);cy(m,'steel',.0045,.030,(0,.144,0),n=10);T(m,'steel',[(-.008,.176,0),(.012,.178,0),(.036,.174,0),(.040,.164,0)],.0055,n=10,k=4);cy(m,'steel',.013,.008,(0,.171,0),n=18);return m
def trio7():
    m=M();BW(m,'steel',.27,.16,.006,(0,.0,.003),r=.003)
    for i,c in enumerate(((.93,.93,.92),(.82,.86,.84),(.86,.82,.76))):
        x=(i-1)*.088;BW(m,'plas',.078,.185,.066,(x,0,.040),c,r=.014);BW(m,'steel',.050,.026,.014,(x,-.060,.076),r=.005);cy(m,'steel',.0045,.014,(x,-.105,.046),n=10);BW(m,'gloss',.026,.052,.002,(x,.022,.0735),((.45,.66,.62),(.74,.58,.40),(.55,.50,.70))[i],r=.0008)
    return m
def dry7():
    m=M();P=[(0,.13),(.055,.13),(.118,.10),(.140,.03),(.140,-.05),(.105,-.12),(0,-.13)];BW(m,'enamel',.27,.24,.13,(0,.01,.065),r=.040);q=M();ring(q,'steel',.030,.006,(0,0,0),n=30);cy(q,'steel',.024,.012,(0,0,0),n=26);m.merge(q,(0,.045,.131),rx=pi/2);T(m,'steel',[(0,-.085,.07),(0,-.118,.082),(0,-.142,.112)],.026,n=20,k=5);S(m,'black',.021,(0,-.146,.119),BK6,n=14,sy=.5);return m
def cups7():
    m=M();BW(m,'enamel',.090,.012,.090,(0,.205,.047),r=.004);BW(m,'enamel',.050,.42,.006,(0,0,.003),r=.002);q=M();P,F,U=lathe([(.036,0),(.036,.36),(.034,.36),(.034,0),(.036,0)],30);q.add('clear',P,F,U);m.merge(q,(0,-.160,.047));ring(m,'steel',.037,.004,(0,-.160,.047),n=30);ring(m,'steel',.037,.004,(0,.198,.047),n=30)
    for i in range(20):q=M();L(q,'paper',[(.021,0),(.0305,.052),(.0318,.053),(.0318,.055),(.0300,.054)],n=22);m.merge(q,(0,-.186+.0135*i,.047))
    return m
_t='bathroom restroom loo wc tp '
add7('Bathroom',[('bt_roll','Roll of toilet paper',_t+'single tissue',one7,None),('bt_low','Nearly finished roll',_t+'toilet paper last sheets',lambda:one7(.030),None),('bt_tube','Empty cardboard tube',_t+'toilet paper roll craft',tube7,None),('bt_pack','Twelve-pack of toilet paper',_t+'rolls bulk package stock spare',pack7,None),('bt_pyr','Ten rolls of toilet paper in a pyramid',_t+'stack spare',pyr7,None),('bt_bskt','Basket of toilet paper',_t+'spare rolls wicker storage',bskt7,WDT7),('bt_can','Canister for spare rolls',_t+'toilet paper storage tin',can7,ENM7),('bt_stnd','Toilet paper stand',_t+'holder dispenser floor spare rolls',stnd7,FIN7),('bt_pump','Soap pump',_t+'dispenser hand wash bottle sink',pump7,['#ffffff','#b9c9cf','#8fa58d','#d8b9a4','#3c4757','#2b2b2e'])])
add7('Bathroom',[('bt_hold','Toilet paper holder',_t+'dispenser wall arm roll',hold7,FIN7),('bt_shlf','Toilet paper holder with a shelf',_t+'dispenser wall phone roll',shlf7,FIN7),('bt_dbl','Holder for two rolls',_t+'toilet paper dispenser wall double',dbl7,FIN7),('bt_wood','Wooden toilet paper holder',_t+'dispenser wall antique roller bracket',wood7,WDT7),('bt_porc','Porcelain toilet paper holder',_t+'dispenser wall tile antique ceramic',porc7,['#ffffff','#b9c9cf','#9fb39b','#e0b9ae','#e2d2a0','#2f3336']),('bt_jumb','Big-roll toilet paper dispenser',_t+'jumbo school office public wall',jumb7,None),('bt_spar','Wall rack for spare rolls',_t+'toilet paper storage holder',spar7,WDT7),('bt_ptow','Paper towel dispenser',_t+'hand towels school office public kitchen wall',ptow7,ENM7),('bt_soap','Wall soap dispenser',_t+'hand wash push school office public',soap7,None),('bt_trio','Shower dispenser for shampoo, conditioner and soap',_t+'wall three bottles',trio7,FIN7),('bt_dry','Hand dryer',_t+'hot air electric school office public wall',dry7,ENM7),('bt_cups','Paper cup dispenser',_t+'wall mouthwash dentist',cups7,ENM7)],kind='w')
KM47=dict(bt_bskt='rattan',bt_can='enamel',bt_stnd='steel',bt_pump='ceramic',bt_hold='steel',bt_shlf='steel',bt_dbl='steel',bt_wood='oak',bt_porc='ceramic',bt_spar='oak',bt_ptow='enamel',bt_trio='steel',bt_dry='enamel',bt_cups='enamel')
KIT2+=[k for k in KIT7 if k[0][:3]=='bt_']
