"""Roof things, fences and gates, sports and play (kit7's namespace). Roof pieces lie flat here; the game lays them along the slope. y up = out of the roof, -z = up the slope."""
KIT7=[];import functools as _ft;PP=_ft.partial
def solar(nx=1,nz=1):
    m=M();w,d=1.02,1.62
    for i in range(nx):
        for j in range(nz):
            cx,cz=(i-(nx-1)/2)*(w+.02),(j-(nz-1)/2)*(d+.02);X(m,'alu',w,.035,d,(cx,.085,cz),(.5,.5,.52));X(m,'gloss',w-.05,.004,d-.05,(cx,.104,cz),(.012,.022,.055))
            [X(m,'alu',.004,.001,d-.05,(cx+(a-2.5)*(w-.05)/6,.1066,cz),(.35,.38,.42),seg=9) for a in range(6)];[X(m,'alu',w-.05,.001,.004,(cx,.1066,cz+(a-4.5)*(d-.05)/10),(.35,.38,.42),seg=9) for a in range(10)]
    W,D=nx*(w+.02),nz*(d+.02);[X(m,'alu',W+.06,.03,.04,(0,.05,cz+(j-(nz-1)/2)*(d+.02))) for j in range(nz) for cz in(-.45,.45)];[X(m,'black',.05,.05,.09,(s*W*.4,.02,(j-(nz-1)/2)*(d+.02)+cz)) for s in(-1,1) for j in range(nz) for cz in(-.45,.45)];return m
def skyl(w=.78,d=1.18):
    m=M();[X(m,'alu',w,.10,.06,(0,.05,s*(d/2-.03)),(.16,.16,.17)) for s in(-1,1)];[X(m,'alu',.06,.10,d,(s*(w/2-.03),.05,0),(.16,.16,.17)) for s in(-1,1)];X(m,'gloss',w-.12,.01,d-.12,(0,.085,0),(.20,.30,.38));X(m,'matte',w+.24,.012,d+.24,(0,.006,0),(.14,.14,.15));return m
def domes():m=M();X(m,'enamel',.9,.12,.9,(0,.06,0),WHT);L(m,'gloss',[(.40,.12),(.38,.22),(.26,.33),(.10,.375),(0,.38)],n=30,sm=3,C=(.40,.50,.56));return m
def tubes():m=M();cy(m,'alu',.2,.14,(0,0,0),n=26);L(m,'gloss',[(.19,.14),(.17,.21),(.09,.26),(0,.27)],n=26,sm=3,C=(.62,.70,.74));return m
# upright roof pieces: skirts reach well below y=0 so that they bed into any slope
def dormer(w=1.5,C=WHT,R=(.17,.17,.18),arch=False):   # looks out along +z; the body runs back into the roof
    m=M();h=1.25;d=2.6;zf=0
    clad(m,w,h+.9,(0,-.9,zf-.02),'enamel',C,.05,0,.14)
    for s in(-1,1):clad(m,d,h+.4,(s*(w/2-.02),-.4,zf-d/2),'enamel',C,.05,s*pi/2,.14)
    X(m,'enamel',w-.36,1.0,.05,(0,.58,zf+.03),WHT);X(m,'gloss',w-.50,.86,.02,(0,.58,zf+.052),(.16,.22,.28));X(m,'enamel',.03,.86,.03,(0,.58,zf+.06),WHT);X(m,'enamel',w-.5,.03,.03,(0,.58,zf+.06),WHT);X(m,'enamel',w-.24,.06,.13,(0,.05,zf+.06),WHT);[X(m,'enamel',.10,h+.1,.06,(s*(w/2-.03),h/2-.05,zf+.01),WHT) for s in(-1,1)]
    H=h+w*.42
    sheet7(m,'enamel',[(-w/2,h,zf),(w/2,h,zf),(0,H,zf)],C,.05);o=M();gable(o,d+.1,w,h,H,.14,R);m.merge(o,(0,0,zf-d/2),ry=pi/2);return m
def shedd(w=2.6,C=WHT,R=(.17,.17,.18)):
    m=M();h=1.15;d=2.4;clad(m,w,h+.8,(0,-.8,-.02),'enamel',C,.05,0,.14);[clad(m,d,h+.2,(s*(w/2-.02),-.4,-d/2),'enamel',C,.05,s*pi/2,.14) for s in(-1,1)];n=3
    for i in range(n):x=(i-1)*w/3.15;X(m,'enamel',.66,.86,.05,(x,.56,.03),WHT);X(m,'gloss',.54,.74,.02,(x,.56,.052),(.16,.22,.28));X(m,'enamel',.54,.03,.03,(x,.56,.06),WHT)
    q=lambda x,y,z:(x,y,z);sheet7(m,'enamel',[(-w/2-.15,h-.02,.22),(w/2+.15,h-.02,.22),(w/2+.15,h+.42,-d),(-w/2-.15,h+.42,-d)],WHT,.05);shing(m,-w/2-.15,w/2+.15,h+.0,.22,h+.44,-d,R);return m
def chimy(mat='brick',C=(1,1,1),h=1.5):
    m=M();X(m,mat,.70,h+1.0,.52,(0,h/2-.5,0),C,seg=.3);X(m,mat,.80,.10,.62,(0,h-.18,0),C,seg=.3);X(m,mat,.86,.08,.68,(0,h-.08,0),C,seg=.3);X(m,'concr',.90,.07,.72,(0,h,0),(.8,.8,.78));[L(m,'terra',[(.10,h+.03),(.095,h+.30),(.115,h+.31),(.115,h+.36),(.08,h+.36),(.08,h+.1)],(s*.18,0,0),(.85,.5,.35),n=18) for s in(-1,1)];return m
def cupol(C=WHT):
    m=M();X(m,'enamel',.86,.9,.86,(0,-.10,0),C);X(m,'enamel',.96,.06,.96,(0,.36,0),C)
    for a in range(4):
        o=M();[X(o,'enamel',.56,.05,.02,(0,.47+.07*i,.35),C,rx=.6) for i in range(7)];X(o,'black',.56,.55,.01,(0,.68,.32),(.6,.6,.6));[X(o,'enamel',.09,.62,.09,(s*.33,.69,.33),C) for s in(1,)];X(o,'enamel',.7,.05,.06,(0,.42,.34),C);m.merge(o,(0,0,0),ry=a*pi/2)
    X(m,'enamel',.94,.06,.94,(0,1.02,0),C)
    for a in range(4):o=M();sheet7(o,'alu',[(-.50,1.05,.50),(.50,1.05,.50),(.10,1.48,.10),(-.10,1.48,.10)],(.42,.26,.16),.012);m.merge(o,(0,0,0),ry=a*pi/2)
    X(m,'alu',.21,.02,.21,(0,1.49,0),(.42,.26,.16));return m
def vane(kind='roos'):
    m=M();C=(.10,.10,.11);cy(m,'black',.014,1.05,(0,-.12,0),BLK,n=10);S(m,'brass',.045,(0,.30,0),n=14);[bar7(m,'black',(-.26*np.cos(a),.48,-.26*np.sin(a)),(.26*np.cos(a),.48,.26*np.sin(a)),.007,BLK,6) for a in(0,pi/2)];S(m,'brass',.03,(0,.56,0),n=12)
    bar7(m,'black',(-.36,.68,0),(.40,.68,0),.009,BLK,6);sheet7(m,'black',[(.38,.62,0),(.38,.74,0),(.50,.68,0)],BLK,.01);sheet7(m,'black',[(-.30,.68,0),(-.42,.77,0),(-.46,.77,0),(-.38,.68,0),(-.46,.59,0),(-.42,.59,0)][:4],BLK,.01)
    if kind=='roos':P=[(.13,.98),(.17,.95),(.11,.93),(.10,.86),(.06,.78),(.0,.74),(-.08,.77),(-.17,.90),(-.20,1.0),(-.13,1.03),(-.08,.94),(0,.91),(.04,.97),(.07,1.03)];feet=((.0,.74),)
    else:P=[(-.34,.86),(-.40,.98),(-.24,.90),(-.05,.96),(.14,.95),(.27,.88),(.30,.82),(.20,.77),(0,.76),(-.2,.80)];feet=((.0,.76),)
    if kind=='roos':P=[(.16,.99),(.13,.955),(.155,.93),(.12,.91),(.13,.84),(.09,.76),(.0,.725),(-.08,.755),(-.14,.84),(-.21,.86),(-.25,.95),(-.22,1.04),(-.17,.98),(-.13,1.06),(-.09,.96),(-.04,.89),(.03,.92),(.05,1.0),(.045,1.05),(.07,1.03),(.09,1.07),(.11,1.03),(.14,1.04)]
    else:P=[(-.36,.88),(-.45,.98),(-.38,.97),(-.33,1.03),(-.29,.91),(-.15,.90),(.0,.98),(.16,.99),(.29,.93),(.33,.86),(.30,.80),(.18,.765),(0,.755),(-.18,.80)]
    import manifold3d as _mf
    P=np.array(P)
    for t in _mf.triangulate([P if np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])>0 else P[::-1]]):q=(P if np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])>0 else P[::-1])[t];sheet7(m,'brass',[(x,y,0) for x,y in q],t=.012)
    [bar7(m,'black',(x,.68,0),(x,y+.03,0),.007,BLK,5) for x,y in feet];return m
def dish():m=M();T(m,'steel',[(0,-.05,0),(0,.28,0),(0,.38,.05)],.018,8,k=4);o=M();L(o,'enamel',[(0,-.012),(.14,.0),(.27,.04),(.365,.095),(.36,.10),(.27,.05),(.14,.012),(0,0)],C=(.72,.72,.73),n=34);T(o,'steel',[(0,.03,.33),(0,.18,.26),(0,.36,.05)],.010,6);X(o,'enamel',.08,.09,.06,(0,.38,.03),WHT);m.merge(o,(0,.42,.06),rx=.95);return m
def anten():
    m=M();cy(m,'alu',.014,1.5,(0,-.1,0),n=8);bar7(m,'alu',(0,1.25,-.5),(0,1.25,.55),.010);[bar7(m,'alu',(-l,1.25,z),(l,1.25,z),.005,n=5) for z,l in((-.48,.46),(-.3,.42),(-.12,.38),(.06,.32),(.22,.28),(.38,.24),(.52,.20))];bar7(m,'alu',(-.3,1.0,0),(.3,1.0,0),.007);return m
def turbv():
    m=M();cy(m,'alu',.15,.36,(0,-.18,0),n=22);cy(m,'alu',.17,.02,(0,.18,0),n=22)
    for i in range(16):a=i*pi/8;q=np.array([(.15*np.cos(a+.25*np.sin(pi*t)*0+t*.5),.20+.24*t,.15*np.sin(a+t*.5)) for t in np.linspace(0,1,2)]);T(m,'alu',[(.12*np.cos(a),.20,.12*np.sin(a)),(.19*np.cos(a+.3),.31,.19*np.sin(a+.3)),(.08*np.cos(a+.6),.43,.08*np.sin(a+.6))],.014,5,k=4)
    S(m,'alu',.09,(0,.42,0),sy=.4,n=14);return m
def rvent():m=M();X(m,'matte',.38,.02,.42,(0,.01,0),(.13,.13,.14));X(m,'matte',.28,.11,.28,(0,.06,-.02),(.13,.13,.14),.04,seg=.07);return m
def pipev():m=M();cy(m,'enamel',.05,.55,(0,-.18,0),(.75,.75,.74),n=16);L(m,'plas',[(.13,.0),(.055,.10),(.05,.10)],C=DGR,n=18);return m
def flagr(st=False):   # a short pole with a plain flag for the roof, or a tall one with strings of small flags down to the ground
    m=M();h=5.6 if st else 1.9;L(m,'alu',[(.045,0 if st else -.3),(.022,h)],n=12,C=(.9,.9,.9));S(m,'brass',.05,(0,h+.03,0),n=12)
    if not st:
        u,v,F=grid(16,8);P=np.stack([.025+u*.9,1.84-v*.5-.05*u,.07*np.sin(u*7+v)*u**.5],1);N=smooth(P,F);[m.add('canvas',P+N*.002*s,F if s>0 else F[:,::-1],np.stack([u*2,v],1),(1,1,1),N*s) for s in(1,-1)];return m
    cy(m,'concr',.22,.06,(0,0,0),(.8,.8,.78));CC=[(.72,.16,.10),(.90,.62,.10),(.12,.34,.52),(.20,.48,.26),(.86,.84,.78),(.55,.22,.42)]
    for k in range(4):
        a=k*np.pi/2+np.pi/4;d=np.array([np.cos(a),0,np.sin(a)]);A=np.array([0,5.5,0.]);B=d*1.9;n=13
        Q=[A+(B-A)*q+np.array([0,-.55*q*(1-q)*2,0]) for q in np.linspace(0,1,n+1)];T(m,'canvas',[tuple(q) for q in Q],.006,5,C=(.85,.84,.80));cy(m,'oak',.02,.12,tuple(B),(.45,.30,.17),n=8)
        for i in range(n-1):
            p,q=Q[i]+(Q[i+1]-Q[i])*.18,Q[i]+(Q[i+1]-Q[i])*.82;s_=(q-p)/np.linalg.norm(q-p);e_=d-s_*(d@s_);c=(p+q)/2+e_/np.linalg.norm(e_)*.26;V=np.array([p,q,c]);f=np.cross(q-p,c-p);f/=np.linalg.norm(f)
            for s in(1,-1):m.add('canvas',V+f*.002*s,np.array([[0,1,2]] if s>0 else [[0,2,1]]),np.array([[0,0],[1,0],[.5,1.]]),CC[(i+k)%6],np.tile(f*s,(3,1)))
    return m
def flagp():   # a plain pennant pole the player can recolour
    m=M();L(m,'alu',[(.045,0),(.022,5.6)],n=12,C=(.9,.9,.9));S(m,'brass',.05,(0,5.63,0),n=12);cy(m,'concr',.22,.06,(0,0,0),(.8,.8,.78));u,v,F=grid(16,8);P=np.stack([.025+u*1.5,5.54-v*.8*(1)-.05*u,.07*np.sin(u*7+v)*u**.5],1);N=smooth(P,F);[m.add('canvas',P+N*.002*s,F if s>0 else F[:,::-1],np.stack([u*2,v],1),(1,1,1),N*s) for s in(1,-1)];return m
def rtac():
    m=M();X(m,'enamel',1.1,.72,.9,(0,.42,0),(.72,.72,.70),.02);X(m,'black',1.12,.1,.92,(0,.03,0),BLK);cy(m,'black',.33,.01,(0,.78,0),BLK,n=30);[ring(m,'steel',r,.005,(0,.80,0),n=30,q=4) for r in(.33,.26,.19,.12)];[bar7(m,'steel',(0,.80,0),(.33*np.cos(a),.80,.33*np.sin(a)),.004,n=4) for a in np.arange(6)*pi/3];[X(m,'black',.9,.012,.004,(0,.20+.05*i,.452),BLK,seg=9) for i in range(9)];return m
def antgr():
    m=M();X(m,'black',1.9,.03,1.3,(0,.015,0),(.3,.3,.3));X(m,'soil',1.84,.05,1.24,(0,.05,0));g=rnd(1);n=2600;q=np.stack([(g.rand(n)-.5)*1.82,.06+.03*g.rand(n),(g.rand(n)-.5)*1.22],1);many(m,'leafm',q,np.stack([g.randn(n)*.5,np.ones(n),g.randn(n)*.5],1),.09+.05*g.rand(n),.035,np.array([(.30,.42,.14),(.18,.32,.12),(.50,.36,.20),(.40,.48,.24)])[(g.randint(4,size=n)+(q[:,0]*2).astype(int))%4]*(.6+.5*g.rand(n,1)),np.tile([0,1.,0],(n,1)),2);return m
ROOFLAY|={'solr1','solr4','solr8','skyli','skytu','skydo','rvent','greenr'}
add7('Roof',[('solr1','Solar panel','roof electricity',solar),('solr4','Four solar panels','roof electricity',PP(solar,4)),('solr8','Eight solar panels','roof electricity',PP(solar,4,2)),('skyli','Skylight','roof window',skyl),('skydo','Domed skylight','roof window',domes),('skytu','Sun tunnel','roof window skylight round',tubes),('greenr','Green roof tray','roof plants sedum garden',antgr),('rvent','Roof vent','roof',rvent),
 ('dormr','Gabled dormer','roof window gable attic',dormer),('dorms','Wide shed dormer','roof window attic',shedd),('chimb','Brick chimney','roof fireplace',chimy),('chims','Stone chimney','roof fireplace',PP(chimy,'stone',(.62,.60,.56))),('cupol','Cupola','roof lantern copper',cupol),('vaner','Rooster weathervane','roof',vane),('vanew','Whale weathervane','roof sea',PP(vane,'whale')),('dishs','Satellite dish','roof tv',dish),('anten','TV antenna','roof aerial',anten),('turbv','Turbine vent','roof attic fan spinning',turbv),('pipev','Vent pipe','roof plumbing',pipev),('flagr','Flag on a short pole','roof plain color',flagr,['#8fb8c4','#c8453c','#26374a','#f4f2ec','#5d7468','#e6c36a']),('rtac','Rooftop air conditioner','roof cooling',rtac)])
add7('Garden',[('flags','Flagpole with strings of little flags','yard bunting pennants party fair celebration',PP(flagr,True)),('flagp','Flagpole, plain color flag','yard',flagp,['#8fb8c4','#c8453c','#26374a','#f4f2ec','#5d7468','#e6c36a'])])
# ---------- fences: each runs along x from -w/2 to w/2; gates swing on the left post
def picket(w=1.8,h=1.0,gate=False,op=False,C=WHT):
    m=M();n=round(w/.15)
    def pan(o,x0,x1):
        [X(o,'enamel',x1-x0,.07,.03,((x0+x1)/2,y,-.02),C) for y in(.25,h-.28)];k=round((x1-x0)/.15)
        for i in range(k):x=x0+(i+.5)*(x1-x0)/k;X(o,'enamel',.075,h-.12,.02,(x,.05+(h-.12)/2,.005),C,.003,seg=9);sheet7(o,'enamel',[(x-.0375,h-.07,.005),(x+.0375,h-.07,.005),(x,h,.005)],C,.02)
    for s in(-1,1):X(m,'enamel',.10,h+.08,.10,(s*w/2,(h+.08)/2,0),C);X(m,'enamel',.13,.03,.13,(s*w/2,h+.09,0),C);sheet7(m,'enamel',[(s*w/2-.05,h+.105,-.05),(s*w/2+.05,h+.105,-.05),(s*w/2,h+.16,0)],C,.004)
    if gate:
        o=M();pan(o,.03,w-.13);beam(o,'enamel',(.05,.25,-.02),(w-.16,h-.28,-.02),.02,.06,C);X(o,'black',.10,.03,.02,(w-.15,h-.28,.025),BLK);[X(o,'black',.14,.03,.012,(.08,y,.022),BLK) for y in(.25,h-.28)];m.merge(o,(-w/2+.05,0,0),ry=1.45 if op else 0)
    else:pan(m,-w/2+.05,w/2-.05)
    return m
def privf(w=1.8,h=1.8,gate=False,op=False,C=CED,flat_=False,mat='oak'):
    m=M();[X(m,mat,.10,h+.1,.10,(s*w/2,(h+.1)/2,0),C) for s in(-1,1)];[X(m,mat,.14,.03,.14,(s*w/2,h+.115,0),C) for s in(-1,1)]
    def pan(o,x0,x1):
        if flat_:n=round(h/.135);[X(o,mat,x1-x0,.115,.022,((x0+x1)/2,.08+(i+.5)*(h-.1)/n,0),C,.003,uvrot=True) for i in range(n)];[X(o,mat,.04,h-.1,.03,(x,.08+(h-.1)/2,-.024),C) for x in(x0+.05,x1-.05)]
        else:
            n=round((x1-x0)/.14);[X(o,mat,(x1-x0)/n-.004,h-.12,.022,(x0+(i+.5)*(x1-x0)/n,.05+(h-.12)/2,.004*(i%2)),np.array(C)*(.9+.2*((i*5)%7)/7),.003,seg=9) for i in range(n)];[X(o,mat,x1-x0,.08,.03,((x0+x1)/2,y,-.026),C) for y in(.3,h*.5,h-.3)];X(o,mat,x1-x0,.03,.09,((x0+x1)/2,h-.055,0),C)
    if gate:
        o=M();pan(o,.02,w-.12);beam(o,mat,(.05,.3,-.045),(w-.16,h-.3,-.045),.03,.08,C);X(o,'black',.03,.16,.03,(w-.18,h*.55,.03),BLK);[X(o,'black',.22,.04,.012,(.12,y,.02),BLK) for y in(.3,h-.3)];m.merge(o,(-w/2+.05,0,0),ry=1.45 if op else 0)
    else:pan(m,-w/2+.05,w/2-.05)
    return m
def ironf(w=1.8,h=1.15,gate=False,op=False,C=(.05,.05,.055)):
    m=M()
    for s in(-1,1):X(m,'black',.07,h+.12,.07,(s*w/2,(h+.12)/2,0),C);S(m,'black',.05,(s*w/2,h+.16,0),C,n=12)
    def pan(o,x0,x1):
        [X(o,'black',x1-x0,.03,.03,((x0+x1)/2,y,0),C) for y in(.12,h-.24,h-.10)];n=round((x1-x0)/.115)
        for i in range(n):
            x=x0+(i+.5)*(x1-x0)/n;X(o,'black',.016,h-.05,.016,(x,.05+(h-.05)/2,0),C,.002,seg=9);sheet7(o,'black',[(x-.018,h,0),(x+.018,h,0),(x,h+.09,0)],C,.012)
            if i%2:o2=M();ring(o2,'black',.045,.005,(0,0,0),C,14,q=4);o.merge(o2,(x-(x1-x0)/n/2,h-.17,0),rx=pi/2)
    if gate:o=M();pan(o,.02,w-.10);X(o,'black',.05,.12,.05,(w-.12,h*.55,0),C);m.merge(o,(-w/2+.04,0,0),ry=1.45 if op else 0)
    else:pan(m,-w/2+.035,w/2-.035)
    return m
def railf(w=2.4,h=1.1,gate=False,op=False,C=(.62,.50,.40)):
    m=M();[X(m,'oak',.13,h,.13,(s*w/2,h/2,0),C,.02) for s in(-1,1)]
    if gate:
        o=M();[beam(o,'oak',(.05,y,0),(w-.12,y,0),.04,.10,C) for y in(.25,.55,.90)];beam(o,'oak',(.08,.25,.03),(w-.15,.90,.03),.03,.09,C);[X(o,'oak',.09,.85,.05,(x,.57,0),C) for x in(.06,w-.14)];m.merge(o,(-w/2+.07,0,0),ry=1.45 if op else 0)
    else:
        for i,y in enumerate((.30,.62,.94)):beam(m,'oak',(-w/2,y,-.01),(w/2,y+.015*(-1)**i,.01),.055,.11,np.array(C)*(.9+.1*i))
    return m
def drywl(w=1.8,h=.75):
    m=M();g=rnd(3);y=.0;r=0;X(m,'matte',w-.1,h-.1,.22,(0,(h-.1)/2,0),(.05,.05,.045))
    while y<h-.08:
        H=.11+.05*g.rand();x=-w/2
        while x<w/2-.05:
            l=min(.18+.26*g.rand(),w/2-x);l=l if w/2-x-l>.1 else w/2-x;X(m,'stone',l-.008,H-.008,.36+.05*g.rand(),(x+l/2,y+H/2,.02*g.randn()),np.array((.56,.54,.50))*(.75+.45*g.rand()),.02,seg=.12);x+=l
        y+=H
    [X(m,'stone',w/4-.01,.06,.44,((i-1.5)*w/4,y+.03,0),np.array((.60,.58,.54))*(.85+.25*g.rand()),.012,seg=.2) for i in range(4)];return m
def stucw(w=1.8,h=1.2):m=M();X(m,'plast',w,h,.22,(0,h/2,0),(.92,.86,.76),seg=.4);X(m,'terra',w,.05,.32,(0,h+.025,0),(.95,.72,.56));return m
def brikw(w=1.8,h=.95):m=M();X(m,'brick',w,h,.22,(0,h/2,0),seg=.4);X(m,'concr',w,.06,.30,(0,h+.03,0),(.8,.8,.78));return m
def chainl(w=2.4,h=1.3):
    m=M();[cy(m,'alu',.028,h+.06,(s*w/2,0,0),n=12) for s in(-1,1)];[S(m,'alu',.035,(s*w/2,h+.06,0),n=8) for s in(-1,1)];[bar7(m,'alu',(-w/2,y,0),(w/2,y,0),.015,n=7) for y in(h,.04)];k=.09;n=int((w+h)/k)
    for i in range(n):
        for s in(-1,1):
            a=-w/2+i*k;x0,y0=a,.04;x1=a-h+.04
            y1=h
            if x0>w/2:y0+=x0-w/2;x0=w/2
            if x1<-w/2:y1-=-w/2-x1;x1=-w/2
            if y1-y0>.02:bar7(m,'alu',(s*x0,y0,0),(s*x1,y1,0),.0026,n=3)
    return m
FN=[('fpick','White picket fence','fence yard front traditional',picket,1.8),('fpriv','Cedar privacy fence','fence yard back tall wood',privf,1.8),('fhori','Modern slatted fence','fence yard horizontal wood contemporary',PP(privf,h=1.65,C=(.60,.44,.32),flat_=True),1.8),('firon','Iron fence','fence yard black wrought victorian',ironf,1.8),('frail','Split-rail fence','fence yard rustic farm ranch wood',railf,2.4),('fvinl','White privacy fence','fence yard vinyl tall',PP(privf,h=1.8,C=WHT,mat='enamel'),1.8)]
FW=[('fston','Dry-stone wall','fence yard garden rustic',drywl,1.8),('fbrik','Low brick wall','fence yard garden',brikw,1.8),('fstuc','Stucco wall with tile cap','fence yard garden mediterranean',stucw,1.8),('fchai','Chain-link fence','fence yard metal',chainl,2.4),('hedgl','Boxwood hedge','fence yard garden green privacy',hedge,1.8),('hedgt','Tall privet hedge','fence yard garden green privacy',PP(hedge,1.8,1.9,.6,'birch',4000),1.8)]
for i,n,w,f,l in FN:
    gw=1.2 if l<2 else 2.4;FENCE[i]=l;FENCE[i+'g']=gw;add7('Fences',[(i,n,w,f),(i+'g',n.replace(' fence','')+' gate',w+' gate door opens',PP(f,w=gw,gate=True)),(i+'g_o','','',PP(f,w=gw,gate=True,op=True))])
for i,n,w,f,l in FW:FENCE[i]=l;add7('Fences',[(i,n,w,f)])
KIT10=KIT7
