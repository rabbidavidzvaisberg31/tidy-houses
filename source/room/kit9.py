"""Garden tools, outdoor lights, driveway, roof and fences (kit7's namespace)."""
KIT7=[]
RED=(.62,.07,.05);GRN=(.08,.26,.12);YEL=(.86,.60,.06);ORG=(.86,.30,.05);DGR=(.09,.09,.10)
def wheel7(m,c,r,w,C=DGR,hub='alu',HC=(1,1,1),spokes=0):   # axle along x
    o=M();L(o,'plas',[(r*.72,-w/2),(r*.94,-w/2),(r,-w*.3),(r,w*.3),(r*.94,w/2),(r*.72,w/2)],C=C,n=28)
    if spokes:cy(o,hub,r*.12,w*1.2,(0,-w*.6,0),HC,n=12);[bar7(o,hub,(0,0,0),(r*.74*np.cos(a),0,r*.74*np.sin(a)),.0035 if spokes>9 else .008,HC,4) for a in np.arange(spokes)*2*pi/spokes];ring(o,hub,r*.74,.010 if spokes>9 else .014,(0,0,0),HC,30,q=6)
    else:cy(o,hub,r*.73,w*.7,(0,-w*.35,0),HC,n=26);cy(o,hub,r*.2,w*1.1,(0,-w*.55,0),np.array(HC)*.7,n=14)
    m.merge(o,c,rz=pi/2)
def mower():
    m=M();X(m,'gloss',.50,.13,.62,(0,.21,0),RED,.05,seg=.1);[wheel7(m,(s*.29,r,z),r,.05,HC=(.8,.8,.8)) for s in(-1,1) for z,r in((.26,.10),(-.28,.13))];cy(m,'plas',.13,.12,(0,.27,.04),DGR);X(m,'plas',.24,.07,.26,(0,.41,.04),DGR,.03,seg=.05);cy(m,'gloss',.05,.05,(0,.44,.04),RED);X(m,'plas',.10,.09,.08,(.14,.36,.14),(.75,.75,.75),.02)
    for s in(-1,1):T(m,'plas',[(s*.21,.24,-.27),(s*.21,.60,-.55),(s*.21,.98,-.90)],.013,8,DGR)
    bar7(m,'plas',(-.21,.98,-.90),(.21,.98,-.90),.016,DGR);bar7(m,'steel',(-.21,.93,-.80),(.21,.93,-.80),.006);X(m,'canvas',.36,.26,.42,(0,.36,-.52),(.14,.14,.15),.06,seg=.08);return m
def rider():
    m=M();X(m,'gloss',.62,.24,.70,(0,.50,.45),GRN,.07,seg=.1);X(m,'plas',.50,.16,.03,(0,.50,.81),DGR);[X(m,'glow',.10,.05,.02,(s*.18,.56,.825)) for s in(-1,1)];X(m,'gloss',.80,.16,.78,(0,.48,-.42),GRN,.06,seg=.12);X(m,'plas',.42,.05,.42,(0,.35,.0),DGR);X(m,'gloss',1.10,.14,.80,(0,.20,.08),YEL,.05,seg=.15)
    [wheel7(m,(s*.40,.19,.58),.19,.14,HC=YEL,hub='gloss') for s in(-1,1)];[wheel7(m,(s*.46,.27,-.48),.27,.24,HC=YEL,hub='gloss') for s in(-1,1)];X(m,'plas',.44,.10,.42,(0,.62,-.34),YEL,.04,seg=.07);X(m,'plas',.44,.34,.09,(0,.80,-.55),YEL,.04,seg=.07,rx=-.15);bar7(m,'plas',(0,.6,.12),(0,.86,-.02),.02,DGR);o=M();ring(o,'plas',.16,.014,(0,0,0),DGR,30);[bar7(o,'plas',(0,0,0),(.155*np.cos(a),0,.155*np.sin(a)),.01,DGR,5) for a in(0,2.1,4.2)];m.merge(o,(0,.88,-.04),rx=-.5);return m
def barrow(C=GRN):
    m=M();u,v,F=grid(14,14);x=(u-.5);z=(v-.5);e=np.maximum(np.abs(x),np.abs(z))*2;y=.36+.30*np.clip((e-.62)/.38,0,1);k=.72+.42*np.clip((y-.36)/.3,0,1);P=np.stack([x*.62*k*1.15,y+.05*np.clip(z*2,0,1),z*.92*k*1.1+.05],1);N=smooth(P,F);F=F if N[:,1].mean()>0 else F[:,::-1];N=smooth(P,F);[m.add('gloss',P+N*.004*s,F if s>0 else F[:,::-1],np.stack([u,v],1),C,N*s) for s in(1,-1)];wheel7(m,(0,.18,.62),.18,.08,HC=(.8,.8,.8))
    for s in(-1,1):T(m,'oak',[(s*.05,.18,.62),(s*.17,.32,.2),(s*.25,.40,-.4),(s*.28,.52,-.92)],.020,8,TK);T(m,'black',[(s*.23,.36,-.12),(s*.25,.02,-.28),(s*.24,.02,-.38),(s*.25,.40,-.42)],.013,7,k=4);bar7(m,'plas',(s*.275,.50,-.80),(s*.283,.53,-.95),.025,DGR)
    return m
def handle(m,x=0,z=0,y0=.3,h=1.3,D=False):
    bar7(m,'oak',(x,y0,z),(x,h,z),.014,TK)
    if D:T(m,'plas',[(x-.05,h+.10,z),(x-.05,h+.02,z),(x,h-.02,z),(x+.05,h+.02,z),(x+.05,h+.10,z)],.011,7,DGR,k=3);bar7(m,'plas',(x-.055,h+.10,z),(x+.055,h+.10,z),.013,DGR)
def shovel():
    m=M();u,v,F=grid(10,8);t=v;W=.115*np.where(t<.72,1,np.sqrt(np.clip(1-((t-.72)/.28)**2,0,1)));x=(u*2-1)*W;P=np.stack([x,.34-.31*t,.03-.05*(1-(u*2-1)**2)+.04*t],1);N=smooth(P,F);[m.add('steel',P+N*.002*s,F if s>0 else F[:,::-1],np.stack([u,v],1),(.6,.6,.62),N*s) for s in(1,-1)];handle(m,0,-.01,.30,1.0,True);return m
def rakeg():
    m=M();handle(m,0,0,.22,1.55)
    for i in range(17):a=(i-8)*.075;T(m,'plas',[(0,.30,0),(np.sin(a)*.18,.16,.01),(np.sin(a)*.36,.03+.05*abs(a),.02),(np.sin(a)*.37,.0+.05*abs(a),.06)],.004,4,GRN)
    T(m,'plas',[(-.16,.13,.012),(0,.145,.012),(.16,.13,.012)],.006,5,GRN);return m
def raked():
    m=M();handle(m,0,0,.05,1.5);X(m,'steel',.40,.022,.03,(0,.055,0),(.5,.5,.52));[bar7(m,'steel',(( i-6.5)*.029,.05,0),((i-6.5)*.029,-.0,.02),.004,(.5,.5,.52),5) for i in range(14)];return m
def pitchf():
    m=M();handle(m,0,0,.33,1.35);[T(m,'steel',[(0,.36,0),((i-1.5)*.05,.31,-.01),((i-1.5)*.062,.15,-.02),((i-1.5)*.062,.0,.02)],.006,6,(.55,.55,.57),k=3) for i in range(4)];return m
def broom7():
    m=M();handle(m,0,0,.34,1.45);u=rnd(1);[bar7(m,'jute',(.03*u.randn(),.36,.012*u.randn()),(.11*u.randn(),0,.03*u.randn()),.004,(.95,.80,.45),4) for i in range(70)];[ring(m,'plas',.045+.012*i,.004,(0,.31-.05*i,0),RED,16) for i in range(3)];return m
def toolrack():
    m=M();[X(m,'oak',1.15,.09,.03,(0,y,-.06),TK) for y in(1.30,.35)];[X(m,'oak',.05,1.5,.03,(s*.55,.75,-.08),TK) for s in(-1,1)];[m.merge(f(),(x,.05,.0)) for f,x in((shovel,-.42),(rakeg,-.12),(pitchf,.18),(raked,.43))];return m
def blower():
    m=M();S(m,'gloss',.13,(0,.18,0),ORG,sy=.95,sx=1.1);cy(m,'plas',.10,.24,(0,.06,0),DGR,n=20,rx=0);T(m,'plas',[(.03,.13,.05),(.03,.12,.4),(.03,.07,.85)],.045,12,DGR);T(m,'plas',[(-.02,.29,-.10),(0,.36,-.02),(0,.35,.10),(0,.27,.12)],.018,8,DGR,k=5);return m
def trimmer():
    m=M();T(m,'alu',[(0,.10,.0),(0,.6,-.35),(0,1.35,-.88)],.013,8);X(m,'gloss',.17,.18,.26,(0,1.42,-.95),ORG,.05,seg=.07);cy(m,'plas',.055,.07,(0,.03,.02),DGR);L(m,'plas',[(.0,.13),(.12,.12),(.17,.08)],(0,0,-.03),DGR,24);T(m,'plas',[(0,.95,-.60),(-.12,1.08,-.62),(0,1.14,-.66),(.12,1.08,-.62),(0,.95,-.60)],.011,7,DGR,k=4);return m
def hosereel(C=(.10,.38,.16)):
    m=M();[beam(m,'plas',(s*.24,0,z*.24),(s*.24,.52,0),.04,.03,DGR) for s in(-1,1) for z in(-1,1)];o=M();cy(o,'plas',.10,.44,(0,-.22,0),DGR);[cy(o,'plas',.26,.012,(0,s*.21-.006,0),DGR,n=30) for s in(-1,1)];[ring(o,'gloss',.115+.034*j,.017,(0,-.18+.036*i,0),C,30,q=7) for j in range(3) for i in range(11)];m.merge(o,(0,.52,0),rz=pi/2);T(m,'gloss',[(.0,.36,.18),(.02,.10,.32),(.15,.017,.45),(.35,.017,.40),(.40,.017,.60)],.014,8,C,k=7);bar7(m,'brass',(.40,.017,.60),(.41,.03,.74),.016);T(m,'plas',[(s:=.0+.24,.52,0),(.32,.52,0),(.32,.62,0)],.010,6,DGR);return m
def hosew(C=(.10,.38,.16)):
    m=M();X(m,'black',.16,.12,.05,(0,.30,.025),BLK);g=rnd(1)
    for i in range(12):r=.20+.022*(i%4)+.006*g.randn();a=np.linspace(0,2*pi,32);T(m,'gloss',[(r*.95*np.cos(t),.10+r*1.15*np.sin(t),.06+.030*(i//4)+.01*np.sin(t*3+i)) for t in a],.013,6,C)
    return m
def sprink():
    m=M();[X(m,'plas',.05,.025,.34,(s*.13,.0125,0),YEL) for s in(-1,1)];o=M();T(o,'alu',[(-.15,.03,0),(-.08,.10,0),(0,.115,0),(.08,.10,0),(.15,.03,0)],.012,8,k=5);m.merge(o,(0,.03,0));g=rnd(1)
    for i in range(9):
        x=(i-4)*.035
        for s in(-.8,-.35,.1):T(m,'water',[(x,.14,0),(x*4,1.0,s*.5),(x*7,1.35,s*1.0),(x*10,.9,s*1.6),(x*12,.02,s*2.0)],.0028,4,k=6)
    return m
def ladd():
    m=M();[beam(m,'alu',(s*.21,0,.32),(s*.16,1.75,0),.03,.06,(.9,.45,.1)) for s in(-1,1)];[beam(m,'alu',(s*.21,0,-.42),(s*.16,1.75,-.04),.025,.04,(.9,.45,.1)) for s in(-1,1)];[X(m,'alu',.40-.016*i,.025,.08,(0,.28+.28*i,.32-.052*(i+.9)),(.85,.85,.87)) for i in range(5)];X(m,'plas',.36,.05,.18,(0,1.77,-.02),ORG);return m
def firewd():
    m=M();g=rnd(1);[T(m,'black',[(s*.62,1.1,-.17),(s*.62,.05,-.17),(s*.62,.05,.17),(s*.62,1.1,.17)],.014,7) for s in(-1,1)];[X(m,'black',1.24,.025,.025,(0,.09,z)) for z in(-.12,.12)]
    for r in range(8):
        for i in range(9):
            x=-.54+i*.135+.03*(r%2)*2-.02;R=.056+.010*g.rand();y=.17+r*.112;o=M();cy(o,'matte',R,.40+.05*g.rand(),(0,-.21,0),np.array((.20,.13,.09))*(.8+.4*g.rand()),n=9);cy(o,'matte',R*.88,.003,(0,.235,0),(.62,.46,.28),n=9);cy(o,'matte',R*.88,.003,(0,-.217,0),(.62,.46,.28),n=9)
            if abs(x)<.56:m.merge(o,(x,y,0),rx=pi/2,ry=.05*g.randn())
    return m
def compost():
    m=M()
    for i in range(5):
        for s in(-1,1):X(m,'oak',.86,.10,.022,(0,.09+.15*i,s*.40),CED);X(m,'oak',.022,.10,.80,(s*.42,.16+.15*i,0),CED)
    [X(m,'oak',.06,.86,.06,(x*.41,.43,z*.39),CED) for x in(-1,1) for z in(-1,1)];S(m,'soil',.42,(0,.42,0),sy=.55,n=20);g=rnd(1);many(m,'leafm',np.stack([.3*g.randn(120),.62+.04*g.randn(120),.3*g.randn(120)],1)*[.8,1,.8],g.randn(120,3)*[1,.3,1],.10,.05,np.array([(.40,.26,.08),(.22,.30,.08),(.62,.34,.10)])[g.randint(3,size=120)],np.tile([0,1.,0],(120,1)));return m
add7('Tools',[('mower','Lawn mower','yard garden grass tool',mower),('rider','Riding mower','yard garden grass tractor tool',rider),('barro','Wheelbarrow','yard garden tool',barrow,['#15442a','#9c2b2b','#26374a','#e6c36a']),('shovl','Shovel','yard garden tool spade digging',shovel),('rakel','Leaf rake','yard garden tool',rakeg),('raked','Garden rake','yard tool soil',raked),('pitch','Garden fork','yard tool pitchfork',pitchf),('brooo','Outdoor broom','yard tool sweep corn',broom7),('track7','Rack of garden tools','yard shovel rake fork storage',toolrack),('blowr','Leaf blower','yard tool',blower),('trimm','String trimmer','yard tool weed whacker',trimmer),('hosrl','Hose reel','yard garden water tool',hosereel),('sprnk','Sprinkler, running','yard garden water lawn',sprink),('laddr','Stepladder','tool garage',ladd),('firwd','Stack of firewood','yard logs fire storage',firewd),('compo','Compost bin','yard garden',compost)])
add7('Tools',[('hosew','Garden hose on a hook','yard garden water wall',hosew)],'w')
# ---------- light
def plight(h=.45):
    m=M();cy(m,'black',.012,h,(0,0,0),BLK);cy(m,'clear',.04,.09,(0,h,0),n=18);cy(m,'glow',.022,.07,(0,h+.01,0),n=12);L(m,'black',[(0,.055),(.05,.035),(.085,0),(.08,-.004),(0,.02)],(0,h+.09,0),BLK,24);return m
def bolla():m=M();cy(m,'black',.055,.72,(0,0,0),(.09,.09,.10));cy(m,'glow',.048,.09,(0,.72,0),(.9,.9,.9));cy(m,'black',.06,.05,(0,.81,0),(.09,.09,.10));return m
def spotg():m=M();bar7(m,'black',(0,0,0),(0,.14,0),.01,BLK);o=M();cy(o,'black',.045,.13,(0,-.05,0),BLK);cy(o,'glow',.038,.006,(0,.078,0));m.merge(o,(0,.17,0),rx=.6);return m
def lantp(n=1,h=2.1):
    m=M();L(m,'black',[(0,0),(.12,0),(.12,.05),(.06,.12),(.05,.5),(.033,.6),(.030,h-.1),(.05,h-.05),(.05,h)],n=20,C=BLK)
    P=[(0,h,0)] if n==1 else [(s*.30,h-.05,0) for s in(-1,1)]
    if n==2:T(m,'black',[(-.30,h-.05,0),(-.2,h-.16,0),(0,h-.05,0),(.2,h-.16,0),(.30,h-.05,0)],.013,8,BLK,k=6)
    for x,y,z in P:lantern(m,(x,y,z),1)
    return m
def lantern(m,c,k=1.):
    o=M();X(o,'black',.13*k,.02*k,.13*k,(0,.01*k,0),BLK);h=.25*k
    for s in(-1,1):
        for t in(-1,1):beam(o,'black',(s*.055*k,.02*k,t*.055*k),(s*.085*k,h,t*.085*k),.012*k,.012*k,BLK)
        P=[(-.055*k,.02*k,s*.055*k),(.055*k,.02*k,s*.055*k),(.085*k,h,s*.085*k),(-.085*k,h,s*.085*k)];sheet7(o,'clear',P,t=.003);sheet7(o,'clear',[(z,y,x) for x,y,z in P],t=.003)
    S(o,'glow',.030*k,(0,.12*k,0),n=12);cy(o,'enamel',.012*k,.08*k,(0,.02*k,0));q=.105*k;t=h+.12*k
    for a in range(4):o2=M();sheet7(o2,'black',[(-q,h,q),(q,h,q),(0,t,0)],BLK,.006);o.merge(o2,(0,0,0),ry=a*pi/2)
    S(o,'black',.014*k,(0,t+.01*k,0),BLK,n=10);m.merge(o,c)
def lantw():
    m=M();X(m,'black',.10,.22,.02,(0,.02,.01),BLK);T(m,'black',[(0,.06,.02),(0,.12,.10),(0,.10,.17),(0,.02,.17)],.009,7,BLK,k=5);o=M();lantern(o,(0,0,0),1);m.merge(o,(0,-.32,.17));return m
def tiki():
    m=M();bar7(m,'bamboo',(0,0,0),(0,1.35,0),.017,TK);L(m,'rattan',[(.02,1.30),(.055,1.42),(.075,1.55),(.07,1.58),(.0,1.5)],n=18,C=(.8,.6,.4));cy(m,'black',.05,.03,(0,1.57,0),BLK);[leaf(m,(.012*np.cos(k*2.1),1.60,.012*np.sin(k*2.1)),k*2.1,1.5,.15-.02*k,.05,(1.,.45+.1*k,.10),.15,'lance',6,.4,mat='glow',ns=3) for k in range(4)];return m
def stringl(w=5.):
    m=M();g=rnd(1)
    for s in(-1,1):cy(m,'oak',.03,2.5,(s*w/2,0,0),TK,n=10);S(m,'black',.035,(s*w/2,2.5,0),BLK,n=8)
    q=[(x*w/2,2.45-.45*(1-x*x),0) for x in np.linspace(-1,1,33)];tube(m,'black',np.array(q),.005,5,BLK);[(cy(m,'black',.012,.035,(a[0],a[1]-.04,0),BLK,n=8),S(m,'glow',.028,(a[0],a[1]-.065,0),n=10)) for a in q[2:-1:2]];return m
def flood():m=M();X(m,'enamel',.12,.12,.04,(0,0,.02),WHT);[(lambda o:(cy(o,'enamel',.055,.12,(0,0,0),WHT),cy(o,'glow',.048,.006,(0,.118,0)),m.merge(o,(s*.07,-.05,.06),rx=2.0,rz=-s*.35)))(M()) for s in(-1,1)];S(m,'plas',.025,(0,-.08,.05),(.8,.8,.8),n=10);return m
def ledpost():m=M();X(m,'black',.11,1.9,.11,(0,.95,0),(.09,.09,.10));[X(m,'glow',.012,.7,.09,(s*.057,1.45,0),(.9,.9,.9)) for s in(-1,1)];return m
add7('Outdoor lights',[('plght','Path light','yard garden walkway lamp solar',plight),('bolla','Bollard light','yard garden walkway modern lamp',bolla),('spotg','Garden spotlight','yard uplight lamp',spotg),('lantp','Lantern post','yard garden lamp driveway traditional',lantp),('lant2','Double lantern post','yard garden lamp driveway traditional',OO(lantp,2)),('tiki7','Bamboo garden torch','yard garden fire lamp flame',tiki),('strgl','String lights across the yard','garden party lamp',stringl),('ledpo','Modern light column','yard garden lamp',ledpost)])
add7('Outdoor lights',[('lantw','Wall lantern','porch outdoor lamp door',lantw),('flood','Floodlight','outdoor wall lamp security garage',flood)],'w')
LAMP.update(plght=(0,.5),bolla=(0,.76),spotg=(0,.25),lantp=(0,2.2),lant2=(0,2.2),tiki7=(0,1.65),strgl=(0,2.0),ledpo=(0,1.4),lantw=(.2,-.2),flood=(.2,0.))
# ---------- driveway
def evw(post=False):
    m=M();y=1.15 if post else 0
    if post:X(m,'enamel',.16,1.5,.09,(0,.75,-.05),DGR);X(m,'concr',.4,.06,.3,(0,.03,-.03),(.75,.75,.73))
    z=.0;X(m,'enamel',.24,.36,.12,(0,y,z+.06),WHT,.05,seg=.05);X(m,'black',.18,.12,.006,(0,y+.07,z+.121),BLK);X(m,'neon',.12,.008,.004,(0,y+.05,z+.126),(.1,1.,.35));X(m,'led' if 0 else 'neon',.022,.034,.004,(0,y+.09,z+.126),(.1,1.,.35));o=M();X(o,'plas',.05,.16,.05,(0,0,0),DGR,.02);cy(o,'plas',.032,.07,(0,.05,0),DGR,rx=1.2);m.merge(o,(.17,y-.02,z+.08))
    [T(m,'plas',[(.17,y-.10,z+.08),(.15,y-.35-.02*i,z+.09+.02*i),(0,y-.52-.03*i,z+.09+.02*i),(-.14,y-.32-.02*i,z+.09+.02*i),(0,y-.05,z+.10+.02*i),(.12,y-.30,z+.10+.02*i)] if i<2 else [(-.06,y-.18,z+.06),(-.10,y-.3,z+.08),(-.14,y-.32,z+.10)],.011,7,DGR,k=8) for i in range(3)];return m
def wheelb(C=(.10,.24,.14),sym=None,lid=None):
    m=M();w,d,h=.56,.60,.92
    P=[];n=0;u=[(-.38,.02,-.40),(.38,.02,-.40),(.38,.02,.36),(-.38,.02,.36)];lo=np.array([(-.22,.06,-.2),(.22,.06,-.2),(.22,.06,.24),(-.22,.06,.24)]);hi=np.array([(-.28,h,-.30),(.28,h,-.30),(.28,h,.30),(-.28,h,.30)])
    for i in range(4):
        j=(i+1)%4;q=np.array([lo[i],lo[j],hi[j],hi[i]]);c=np.cross(q[1]-q[0],q[3]-q[0]);c/=np.linalg.norm(c);s=np.sign((q.mean(0)-[0,.5,0])@c);F=np.array([[0,1,2],[0,2,3]]);m.add('plas',q,F if s>0 else F[:,::-1],np.array([(0,0),(1,0),(1,1),(0,1)])*.5,C,np.tile(c*s,(4,1)))
    X(m,'plas',.62,.05,.66,(0,h,0),C,.02);X(m,'plas',.60,.05,.70,(0,h+.045,.02),lid or C,.024,seg=.08);X(m,'plas',.44,.04,.05,(0,h-.02,-.37),C,.018);[wheel7(m,(s*.25,.12,-.24),.12,.06,HC=(.2,.2,.2),hub='plas') for s in(-1,1)];X(m,'plas',.40,.05,.02,(0,.72,.285),np.array(C)*.8)
    if sym=='rec':
        for a in range(3):
            o=M();t=.07;beam(o,'enamel',(-t,-.045,0),(t*.55,-.045,0),.006,.022,WHT);sheet7(o,'enamel',[(t*.5,-.075,.0),(t*.5,-.015,.0),(t*.95,-.045,.0)],WHT,.006);m.merge(o,(0,.52,.265),rz=a*2.0944,rx=.06)
    return m
def mailb(C=(.09,.09,.10),brick=False):
    m=M();y=1.05
    if brick:X(m,'brick',.46,1.12,.46,(0,.56,0),seg=.3);X(m,'concr',.54,.06,.54,(0,1.15,0),(.85,.85,.83));X(m,'black',.24,.22,.02,(0,.88,.235),BLK);cy(m,'brass',.01,.03,(0,.94,.25),rx=pi/2);X(m,'enamel',.012,.10,.05,(.24,1.0,.1),RED);return m
    X(m,'oak',.09,y,.09,(0,y/2,0),WHT if 0 else TK);X(m,'oak',.05,.05,.5,(0,y-.06,.08),TK);beam(m,'oak',(0,y-.35,.02),(0,y-.07,.24),.04,.04,TK);o=M();a=np.linspace(0,pi,14);pr=[(-.085,0),(.085,0)]+[(.085*np.cos(t),.12+.085*np.sin(t)) for t in a];q=np.array(pr);n=len(q)
    for i in range(n):
        j=(i+1)%n;A,B_=q[i],q[j];P=np.array([(A[0],A[1],-.24),(B_[0],B_[1],-.24),(B_[0],B_[1],.24),(A[0],A[1],.24)]);w=np.array([B_[1]-A[1],-(B_[0]-A[0]),0.]);w/=np.linalg.norm(w)+1e-9;f=np.cross(P[1]-P[0],P[2]-P[0]);F=np.array([[0,1,2],[0,2,3]]);o.add('gloss',P,F if f@w>0 else F[:,::-1],np.array([(0,0),(.1,0),(.1,.4),(0,.4)]),C,np.tile(w,(4,1)))
    sheet7(o,'gloss',[(x,y_,.242) for x,y_ in pr],np.array(C)*1.1,.01);sheet7(o,'gloss',[(x,y_,-.242) for x,y_ in pr],C,.01);X(o,'steel',.03,.02,.02,(0,.17,.255));X(o,'enamel',.008,.14,.02,(.092,.16,.05),RED);X(o,'enamel',.008,.05,.08,(.092,.22,.08),RED);m.merge(o,(0,y-.03,.08));return m
def bike(C=(.66,.82,.92),kid=False,basket=False):
    m=M();k=.72 if kid else 1.;r=.335*k;o=M();[wheel7(o,(0,r,z*k),r,.035,hub='steel',spokes=20) for z in(-.52,.52)];p=lambda x,y,z:(x*k,y*k,z*k);t=lambda a,b,R=.016,mat='gloss',c=C:bar7(o,mat,p(*a),p(*b),R*k,c)
    t((0,.30,-.06),(0,.78,-.20));t((0,.30,-.06),(0,.72,.36));t((0,.70,-.17),(0,.78,.33));t((0,.66,.375),(0,.84,.32));[t((s*.04,.335,-.52),(s*.02,.30,-.06),.010) for s in(-1,1)];[t((s*.04,.335,-.52),(s*.015,.70,-.175),.009) for s in(-1,1)];[t((s*.045,.335,.52),(s*.03,.66,.375),.012) for s in(-1,1)]
    t((0,.78,-.20),(0,.90,-.235),.012,'steel',(1,1,1));X(o,'black',.13*k,.05*k,.25*k,p(0,.93,-.22),BLK,.025,seg=.04);t((0,.84,.32),(0,.96,.30),.012,'steel',(1,1,1));T(o,'steel',[p(-.28,.98,.18),p(-.2,1.0,.28),p(0,.96,.31),p(.2,1.0,.28),p(.28,.98,.18)],.011*k,7,k=6);[t((s*.28,.98,.18),(s*.285,.975,.10),.016,'plas',DGR) for s in(-1,1)]
    cy(o,'steel',.09*k,.008,p(.05,.30,-.06),rz=-pi/2,n=26);t((.06,.30,-.06),(.07,.16,.03),.009,'steel',(1,1,1));t((-.06,.30,-.06),(-.07,.44,-.15),.009,'steel',(1,1,1));X(o,'black',.09,.02,.06,p(.12,.16,.03),BLK);X(o,'black',.09,.02,.06,p(-.12,.44,-.15),BLK)
    T(o,'black',[p(.055,.39,-.07),p(.055,.36,-.4),p(.055,.36,-.54)],.006*k,4,BLK);T(o,'black',[p(.055,.21,-.07),p(.055,.29,-.4),p(.055,.31,-.54)],.006*k,4,BLK)
    [T(o,'gloss',[(0,z*k+(r+.025)*np.cos(a),0)[::1] and (0,r+(r+.025)*np.sin(a),z*k+(r+.025)*np.cos(a)) for a in np.linspace(q0,q1,9)],.012*k,6,C) for z,q0,q1 in((-.52,.6,3.0),(.52,.5,2.2))]
    if basket:
        for i in range(5):ring4(.32-.04*(4-i)/4,.24-.03*(4-i)/4,.70+.05*i,.004,o,'rattan',TK)
        q=M();q.merge(o)
    t((-.02,.30,-.05),(-.16,.02,-.02),.008,'steel',(1,1,1));m.merge(o,(0,0,0),rz=.09);return m
def scoot(C=(.10,.55,.52)):
    m=M();[wheel7(m,(0,.06,z),.06,.028,HC=C,hub='gloss') for z in(-.30,.32)];X(m,'gloss',.12,.022,.46,(0,.085,-.04),C);T(m,'alu',[(0,.08,.30),(0,.2,.29),(0,.80,.20)],.016,8);bar7(m,'alu',(-.19,.80,.20),(.19,.80,.20),.012);[bar7(m,'plas',(s*.10,.80,.20),(s*.20,.80,.20),.016,DGR) for s in(-1,1)];beam(m,'plas',(0,.10,.0),(.0,.10,.02),.02,.02,DGR);return m
def trike():
    m=M();wheel7(m,(0,.17,.30),.17,.05,HC=WHT,hub='gloss',spokes=8);[wheel7(m,(s*.20,.11,-.25),.11,.05,HC=WHT,hub='gloss',spokes=6) for s in(-1,1)];T(m,'gloss',[(0,.17,.30),(0,.42,.24),(0,.56,.18)],.02,8,RED);T(m,'gloss',[(0,.40,.24),(0,.26,.05),(0,.16,-.25)],.022,8,RED,k=5);X(m,'gloss',.34,.02,.12,(0,.13,-.25),RED);X(m,'gloss',.19,.05,.20,(0,.32,-.06),RED,.025,seg=.04);T(m,'steel',[(-.17,.57,.10),(0,.56,.18),(.17,.57,.10)],.011,7);[bar7(m,'plas',(s*.17,.57,.10),(s*.18,.57,.03),.015,WHT) for s in(-1,1)];return m
def wagon():
    m=M();[wheel7(m,(s*.23,.12,z),.12,.045,HC=WHT,hub='enamel') for s in(-1,1) for z in(-.28,.28)];X(m,'gloss',.42,.02,.86,(0,.23,0),RED);[X(m,'gloss',.02,.15,.86,(s*.21,.30,0),RED) for s in(-1,1)];[X(m,'gloss',.44,.15,.02,(0,.30,s*.43),RED) for s in(-1,1)];T(m,'black',[(0,.20,.42),(0,.24,.62),(0,.62,.98)],.012,7,BLK);T(m,'black',[(0,.62,.98),(-.05,.68,1.0),(0,.74,1.05),(.05,.68,1.0),(0,.62,.98)],.010,6,BLK,k=4);[bar7(m,'black',(-.2,.12,z),(.2,.12,z),.01,BLK) for z in(-.28,.28)];return m
def basksetdummy():pass
def cone7():m=M();X(m,'plas',.28,.025,.28,(0,.0125,0),ORG);L(m,'plas',[(.11,.025),(.06,.27)],C=ORG,n=22);L(m,'plas',[(.0605,.27),(.0385,.37)],C=WHT,n=22);L(m,'plas',[(.0385,.37),(.022,.46),(0,.46)],C=ORG,n=22);return m
add7('Driveway',[('evpos','EV charger on a post','driveway car electric charging station',OO(evw,True)),('binga','Garbage bin','driveway trash can wheels',OO(wheelb,(.13,.13,.14))),('binre','Recycling bin','driveway trash wheels blue',OO(wheelb,(.05,.20,.50),'rec')),('binco','Compost cart','driveway green yard waste organics wheels bin',OO(wheelb,(.07,.27,.11))),('mailb','Mailbox','driveway front yard post',mailb,['#17171a','#f4f2ec','#26374a','#9c2b2b','#5d7468']),('mailk','Brick mailbox','driveway front yard post',OO(mailb,brick=True)),('bikea','Bicycle','driveway garage bike',bike,['#8fb8c4','#c8453c','#26374a','#17171a','#e6c36a','#5d7468']),('bikek','Kids bicycle','driveway garage bike child',OO(bike,(.75,.22,.40),True)),('scoot','Kick scooter','driveway garage kids',scoot,['#4f95a3','#dd7d99','#c8453c','#26374a']),('trike','Tricycle','driveway kids toddler',trike),('wagon','Little red wagon','driveway kids toy',wagon),('conet','Traffic cone','driveway orange sport',cone7)])
add7('Driveway',[('evwal','EV charger','driveway garage car electric charging wall',evw)],'w')
KIT9=KIT7
