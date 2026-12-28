"""For the Dutch canal house: a tiled hearth, a linen cupboard on ball feet, a cupboard bed, brass and blue-and-white ware."""
K94=len(KIT12);_k='dutch canal house amsterdam holland '
_BL=(.17,.29,.58);_B2=(.34,.47,.74);_IV=(.95,.95,.93);_OA=(.74,.54,.37);_OD=(.50,.35,.24);_BR=(1.0,.86,.56);_PW=(.62,.63,.66);_TR=(.80,.22,.20)
def _bx(m,mat,w,h,d,c,C):X(m,mat,w,h,d,c,C,r=.0)
def _t(m,x,y,z,s,k):   # one white tile's small blue picture, and a mark in every corner
    z+=.0006;u=s/2;c=_BL if k%5 else _B2
    for a in(-1,1):
        for b in(-1,1):disc5(m,'gloss',x+a*u*.80,y+b*u*.80,z,u*.10,c,6);disc5(m,'gloss',x+a*u*.60,y+b*u*.82,z,u*.055,_B2,5);disc5(m,'gloss',x+a*u*.82,y+b*u*.60,z,u*.055,_B2,5)
    def P(q,C=c):V=np.array([(x+a*u,y+b*u,z) for a,b in q]);n=len(V);m.add('gloss',V,np.array([[0,i,i+1] for i in range(1,n-1)]),V[:,:2],C,np.tile((0,0,1.),(n,1)))
    P([(-.42,-.36),(.42,-.36),(.36,-.30),(-.36,-.30)],_B2);j=k%6
    if j==0:P([(-.34,-.24),(.34,-.24),(.24,-.38),(-.22,-.38)]);P([(-.02,-.20),(.02,-.20),(.02,.46),(-.02,.46)]);P([(.04,-.14),(.32,-.12),(.05,.40)],_B2);P([(-.05,-.14),(-.05,.32),(-.28,-.10)])   # a ship
    elif j==1:P([(-.02,-.34),(.02,-.34),(.02,.10),(-.02,.10)]);P([(-.15,.12),(0,.04),(.15,.12),(.13,.40),(.05,.28),(0,.44),(-.05,.28),(-.13,.40)][:3]+[(.12,.40),(0,.30),(-.12,.40)]);P([(.02,-.24),(.24,.0),(.06,-.12)],_B2);P([(-.02,-.24),(-.06,-.12),(-.24,.0)],_B2)   # a tulip
    elif j==2:P([(-.16,-.32),(.16,-.32),(.09,.10),(-.09,.10)]);P([(-.10,.10),(.10,.10),(0,.24)],_B2);[P([(e*.02-f*.02,.10+f*.02),(e*.34-f*.05,.10+e*f*.34),(e*.34+f*.03,.10+e*f*.30),(e*.03,.09)],_B2) for e in(-1,1) for f in(-1,1)] if 0 else [T(m,'gloss',[(x-u*.30,y+u*(.10-e*.30),z+.001),(x+u*.30,y+u*(.10+e*.30),z+.001)],u*.030,1,_B2,k=0) for e in(-1,1)]   # a mill
    elif j==3:P([(-.24,-.02),(-.02,-.12),(.20,.00),(.10,.12),(-.06,.12)]);P([(.16,.02),(.36,.10),(.20,.10)],_B2);P([(-.20,.02),(-.44,.14),(-.26,-.06)],_B2);P([(-.03,-.30),(.01,-.30),(.01,-.10),(-.03,-.10)])   # a bird
    elif j==4:[P([(e-.03,-.32),(e+.03,-.32),(e+.02,.0),(e-.02,.0)]) for e in(-.2,.2)];P([(-.36,-.02),(-.04,-.02),(-.20,.36)],_B2);P([(.05,-.02),(.35,-.02),(.20,.28)])   # trees
    else:P([(-.26,-.32),(.14,-.32),(.14,-.02),(-.26,-.02)]);P([(-.32,-.02),(.20,-.02),(-.06,.26)],_B2);P([(.22,-.32),(.32,-.32),(.32,.22),(.27,.38),(.22,.22)])   # a house and a tower
def _tiles(m,x0,x1,y0,y1,z,s=.13,k0=0):   # a sheet of glaze, thin gray joints, a picture on every tile
    nx,ny=max(1,round((x1-x0)/s)),max(1,round((y1-y0)/s));a,b=(x1-x0)/nx,(y1-y0)/ny;X(m,'gloss',x1-x0,y1-y0,.010,((x0+x1)/2,(y0+y1)/2,z+.005),_IV,r=.0);z+=.010
    def ln(p,q,r,t):V=np.array([(p,r,z+.0005),(q,r,z+.0005),(q,t,z+.0005),(p,t,z+.0005)]);m.add('matte',V,np.array([[0,1,2],[0,2,3]]),V[:,:2],(.66,.66,.64),np.tile((0,0,1.),(4,1)))
    for i in range(1,nx):ln(x0+a*i-.0014,x0+a*i+.0014,y0,y1)
    for j in range(1,ny):ln(x0,x1,y0+b*j-.0014,y0+b*j+.0014)
    for i in range(nx):
        for j in range(ny):_t(m,x0+a*(i+.5),y0+b*(j+.5),z,min(a,b),k0+i*3+j*7+i*j)
def _ball(m,x,z,r,C=_OD,mat='oak'):L(m,mat,[(0,0),(r*.55,0),(r*.96,r*.42),(r,r*.85),(r*.80,r*1.35),(r*.45,r*1.62),(r*.5,r*1.7),(0,r*1.7)],(x,0,z),C,n=20)
def _pan(m,x,y,w,h,z,C,C2,mat='oak'):   # a raised panel in a deep molded frame
    for a,b,p,q in((w,.030,0,h/2-.015),(w,.030,0,-h/2+.015),(.030,h-.06,w/2-.015,0),(.030,h-.06,-w/2+.015,0)):X(m,mat,a,b,.030,(x+p,y+q,z+.015),C2,r=.007)
    for a,b,p,q in((w-.06,.018,0,h/2-.039),(w-.06,.018,0,-h/2+.039),(.018,h-.096,w/2-.039,0),(.018,h-.096,-w/2+.039,0)):X(m,mat,a,b,.018,(x+p,y+q,z+.009),C,r=.005)
    X(m,mat,w-.15,h-.15,.024,(x,y,z+.012),C,r=.010)
def _pil(m,x,y0,y1,z,C):   # a twisted half column
    n=30;h=y1-y0;[X(m,'oak',.10,.07,.05,(x,y,z+.02),_OD,r=.006) for y in(y0+.035,y1-.035)];T(m,'oak',[(x,y0+.06,z+.01),(x,y1-.06,z+.01)],.024,4,C)
    for q in(0,pi):T(m,'oak',[(x+.018*np.cos(q+a),y0+.07+(h-.14)*i/n,z+.012+.018*np.sin(q+a)) for i,a in enumerate(np.linspace(0,7*pi,n+1))],.017,n,C)
def dukas(op=0):   # wide linen cupboard: heavy cornice, two paneled doors, a long drawer, ball feet
    m=M();W,D,H=1.78,.66,2.18;C,C2=_OA,_OD;y0=.17
    for s in(-1,1):_ball(m,s*(W/2-.12),D/2-.12,.095);X(m,'oak',.10,.16,.10,(s*(W/2-.10),.08,-D/2+.10),C2,r=.006)
    X(m,'oak',W,.07,D,(0,y0+.035,0),C2,r=.012);X(m,'oak',W-.08,.26,D-.06,(0,y0+.20,-.01),C,r=.004);f=D/2-.04;[_pan(m,s*.40,y0+.20,.76,.19,f,C,C2) for s in(-1,1)];[cZ(m,'brass',.020,.03,s*.40,y0+.20,f+.03,_BR) for s in(-1,1)]
    X(m,'oak',W-.02,.05,D-.02,(0,y0+.355,0),C2,r=.010);b,t=y0+.38,H-.30
    for s in(-1,1):X(m,'oak',.035,t-b,D-.08,(s*(W/2-.06),(t+b)/2,-.02),C,r=.003)
    X(m,'oak',W-.10,t-b,.02,(0,(t+b)/2,-D/2+.03),C2,r=.002);X(m,'oak',W-.10,.03,D-.08,(0,b+.015,-.02),C,r=.002);X(m,'oak',W-.10,.03,D-.08,(0,t-.015,-.02),C,r=.002)
    dw=W/2-.115;zf=f-.03
    for s in(-1,0,1):
        if s==0 and op:continue
        _pil(m,s*(W/2-.075),b+.01,t-.01,zf+.025,C2)
    def door(o,s):   # from its hinge at 0 toward s
        X(o,'oak',dw,t-b-.03,.028,(s*dw/2,(t+b)/2,-.014),C,r=.003);h=(t-b-.10);_pan(o,s*dw/2,b+.05+h*.70,dw-.08,h*.56,0,C,C2);_pan(o,s*dw/2,b+.03+h*.20,dw-.08,h*.36,0,C,C2);cZ(o,'brass',.014,.035,s*(dw-.045),(t+b)/2-.05,.02,_BR)
    for s in(-1,1):o=M();door(o,-s);m.merge(o,(s*(W/2-.11),0,zf+.014),ry=(-s*1.95 if 0 else s*1.9) if op else 0)
    if op:   # sheets and tablecloths in even piles
        ys=[b+.03]+[b+.03+(t-b-.06)*i/4 for i in(1,2,3)]
        for y in ys[1:]:X(m,'oak',W-.17,.022,D-.16,(0,y,-.03),C,r=.003)
        g=rnd(7)
        for y in ys:
            for i in range(4):
                n=3+(i+int(y*9))%4;x=-.60+.40*i;c=((.96,.95,.92),(.90,.92,.94),(.95,.90,.80),(.78,.84,.90))[(i+int(y*7))%4];[X(m,'linen',.33,.036,.36,(x+g.uniform(-.006,.006),y+.011+.019+.038*j,-.02),c,r=.010) for j in range(n)];X(m,'linen',.34,.008,.36,(x,y+.013+.038*n,-.02),_BL,r=.002) if i%2 else None
    y=t
    for h,e in((.06,.00),(.05,.03),(.07,.055),(.04,.10),(.05,.13)):X(m,'oak',W+e*2,h,D+e,(0,y+h/2,e/2-.0),C2 if e in(.03,.10) else C,r=.010);y+=h
    return m
def dubed():   # a bed inside a cupboard, short doors folded back, a drawer for a child below
    m=M();W,D,H=2.14,1.22,2.20;C,C2=_OA,_OD;f=D/2-.02;w=1.62
    X(m,'oak',W,H-.10,.025,(0,H/2,-D/2+.013),C2,r=.002);[X(m,'oak',.03,H-.10,D-.03,(s*(W/2-.015),H/2,0),C,r=.002) for s in(-1,1)];X(m,'oak',W,.05,D,(0,.025,0),C2,r=.004);X(m,'oak',W,.03,D,(0,H-.10,0),C,r=.002)
    for s in(-1,1):X(m,'oak',(W-w)/2,H-.10,.035,(s*(W+w)/4,H/2,f),C,r=.004);_pan(m,s*(W+w)/4,1.36,(W-w)/2-.03,1.28,f+.016,C,C2);_pan(m,s*(W+w)/4,.37,(W-w)/2-.03,.50,f+.016,C,C2)
    X(m,'oak',w,.60,.035,(0,.33,f),C,r=.004);[_pan(m,s*.41,.34,.76,.44,f+.016,C,C2) for s in(-1,1)];[cZ(m,'brass',.017,.03,s*.41,.34,f+.05,_BR) for s in(-1,1)]
    X(m,'oak',w,.10,.035,(0,H-.16,f),C,r=.004);V=np.linspace(-w/2,w/2,17);[X(m,'oak',w/16+.002,.05+.045*np.sin((i+.5)*pi/4)**2,.03,((V[i]+V[i+1])/2,H-.22,f),C2,r=.0) for i in range(16)]
    X(m,'oak',w+.10,.035,.10,(0,.645,f+.02),C2,r=.008);BW(m,'linen',W-.10,.20,D-.12,(0,.70,-.02),(.93,.92,.88),r=.06)
    [BW(m,'linen',.62,.16,.42,(-W/2+.40,.86+.09*i,-.02-.02*i),(.97,.97,.95),r=.07,rz=-.25*i) for i in(0,1)];BW(m,'linen',.30,.03,D-.16,(-.38,.835,-.02),(.97,.97,.95),r=.014);BW(m,'wool',1.28,.07,D-.14,(.40,.84,-.02),_B2,r=.032)
    for i in range(5):X(m,'wool',.05,.008,D-.16,(-.05+.24*i,.879,-.02),_IV,r=.002)
    for s in(-1,1):drap9(m,(s*(w/2-.01),f-.05),(s*(w/2-.36),f-.05),.68,H-.20,_B2,folds=5,amp=.020,tie=1.2,mat='linen')
    y=H-.10
    for h,e in((.04,.0),(.05,.03),(.05,.07)):X(m,'oak',W+e*2,h,D+e,(0,y+h/2,e/2),C2 if e==.03 else C,r=.009);y+=h
    return m
def duhrt():   # hearth: sides and back of picture tiles, a wooden hood shelf with a pleated valance, plates along it
    m=M();W,D,H=1.62,.46,1.42;X(m,'slate' if 0 else 'stone',W+.10,.05,D+.36,(0,.025,.18),(.34,.35,.37),r=.008);b=.05;w=1.02;h=.92;z=-D/2
    X(m,'gloss',W,H-b,.03,(0,(H+b)/2,z+.015),_IV,r=.0)
    for s in(-1,1):X(m,'stone',(W-w)/2-.004,H-b-.10,D-.10,(s*(W+w)/4,(H-.10+b)/2,-.05),(.82,.81,.78),r=.003);_tiles(m,s*(W+w)/4-(W-w)/4+.008,s*(W+w)/4+(W-w)/4-.008,b,H-.12,D/2-.099,.142,3 if s>0 else 0)
    X(m,'stone',w,H-.10-h-b,D-.12,(0,(H-.10+h+b)/2,-.05),(.82,.81,.78),r=.002);_tiles(m,-w/2+.004,w/2-.004,b+h,H-.12,D/2-.108,.142,5)
    X(m,'brick',w,h,.05,(0,b+h/2,z+.06),(.36,.30,.28),r=.002)
    for s in(-1,1):   # brass fire dogs, turned
        L(m,'brass',[(0,0),(.05,0),(.05,.015),(.02,.03),(.016,.10),(.045,.15),(.016,.20),(.020,.26),(.052,.31),(.045,.36),(.012,.39),(.018,.42),(0,.435)],(s*.32,b,.12),_BR,n=18,sm=1);bar7(m,'black',(s*.32,b+.08,.12),(s*.32,b+.08,-.12),.012,(.3,.3,.3));bar7(m,'black',(s*.32,b,-.12),(s*.32,b+.08,-.12),.012,(.3,.3,.3))
    for i,(y,zz,r) in enumerate(((.13,.03,.050),(.13,-.08,.052),(.225,-.025,.045))):cX(m,'bark',r,.62-.05*i,.01*i,b+y,zz,(.55,.42,.32),n=12);[cX(m,'paper',r*.86,.004,e*(.31-.025*i)+.01*i,b+y,zz,(.86,.68,.46),n=12) for e in(-1,1)]
    g=rnd(4);[S(m,'glow',g.uniform(.02,.036),(g.uniform(-.24,.24),b+g.uniform(.03,.10),g.uniform(-.08,.06)),(1.0,.42,.12),n=7) for _ in range(16)]
    C,C2=_OA,_OD;y=H-.12
    for hh,e in((.05,.0),(.05,.05),(.045,.10)):X(m,'oak',W+.06+e*2,hh,D+e,(0,y+hh/2,.02+e/2),C2 if e==.05 else C,r=.010);y+=hh
    n=40;hv=.17;X_=np.linspace(-W/2-.02,W/2+.02,n+1);V=[];F=[];U=[]
    for i,x in enumerate(X_):zz=D/2+.045+.012*np.sin(i*pi*.5*1.0+.3)*(1 if i%2 else -1);V+=[(x,H-.125,D/2+.045),(x,H-.125-hv,zz)];U+=[(x*2,0),(x*2,hv*2)]
    for i in range(n):k=2*i;F+=[[k,k+1,k+3],[k,k+3,k+2]]
    m.add('linen',np.array(V),np.array(F),np.array(U),_B2);m.add('linen',np.array(V)-[0,0,.004],np.array(F)[:,::-1],np.array(U),_B2);[X(m,'linen',W+.05,.012,.004,(0,H-.125-hv+.022,D/2+.060),_IV,r=.0)]
    for i,x in enumerate((-.62,-.31,0,.31,.62)):o=M();plt9(o,.115 if i%2 else .14,0,0,0,6,seed=i,rx=pi/2-.16,C=_BL);m.merge(o,(x,y+(.115 if i%2 else .14)*.985,D/2-.18))
    return m
def _spin(m,x,z,y0,y1,C=_OD,r=.021,k=3):   # a turned post, all balls and rings
    h=y1-y0;P=[(0,y0),(r,y0)]
    for i in range(k):a,b=y0+h*i/k,y0+h*(i+1)/k;d=b-a;P+=[(r,a+d*.10),(r*.60,a+d*.16),(r*1.18,a+d*.30),(r*.62,a+d*.44),(r*.9,a+d*.55),(r*.62,a+d*.66),(r*1.18,a+d*.80),(r*.6,a+d*.92),(r,a+d*.97)]
    L(m,'oak',P+[(r,y1),(0,y1)],(x,0,z),C,n=12)
def duchr(arm=0):   # rush seat, turned posts, three curved slats
    m=M();W,D,s_=.46 if not arm else .56,.40,.44;C=_OD
    for s in(-1,1):
        _spin(m,s*(W/2-.02),D/2-.02,0,.66 if arm else s_+.02,C);_spin(m,s*(W/2-.02),-D/2+.02,0,s_,C);T(m,'oak',[(s*(W/2-.02),s_-.01,-D/2+.02),(s*(W/2-.02),.75,-D/2-.01),(s*(W/2-.02),1.02,-D/2-.065)],.019,8,C,k=5);S(m,'oak',.030,(s*(W/2-.02),1.045,-D/2-.070),C,n=12)
        for y in(.13,.25):bar7(m,'oak',(s*(W/2-.02),y,D/2-.02),(s*(W/2-.02),y,-D/2+.02),.011,C)
        if arm:lmb6(m,'oak',[(s*(W/2-.02),.685,D/2+.03),(s*(W/2-.02),.675,.02),(s*(W/2-.02),.70,-D/2-.0)],.045,.028,C)
    for z,y in((D/2-.02,.16),(D/2-.02,.29),(-D/2+.02,.20)):bar7(m,'oak',(-W/2+.02,y,z),(W/2-.02,y,z),.012,C)
    for i,y in enumerate((.60,.76,.92)):
        z=-D/2-.012-.10*(y-.55)*1.1;o=M();upr(o,'oak',[(-W/2+.03,-.03),(W/2-.03,-.03),(W/2-.03,.022),(W*.2,.045),(0,.030),(-W*.2,.045),(-W/2+.03,.022)],0,.014,C,r=.004);m.merge(o,(0,y,z),rx=-.12)
    # the rush: four triangles woven to the middle
    n=9
    for i in range(n):
        e=1-(i+.5)/n;w,d=(W-.01)*e,(D-.0)*e;t=.014+.006*(1-e);y=s_+.008-.004*(1-e);c=((.86,.72,.46),(.78,.64,.40),(.90,.77,.52))[i%3]
        for s in(-1,1):X(m,'rattan',w+.02,.030,D/2/n+.001,(0,y,s*d/2),c,r=.006);X(m,'rattan',W/2/n+.001,.030,d+.0,(s*w/2,y,0),c,r=.006)
    return m
def dulea():   # square chair of dark leather with rows of brass nails
    m=M();W,D=.54,.46;C=(.34,.22,.16);LE=(.40,.25,.18)
    for s in(-1,1):
        _spin(m,s*(W/2-.025),D/2-.025,0,.40,C,.024);_spin(m,s*(W/2-.025),-D/2+.025,0,.40,C,.024,2);X(m,'oak',.045,.68,.040,(s*(W/2-.025),.74,-D/2+.02),C,r=.005);L(m,'brass',[(0,0),(.018,0),(.014,.012),(.024,.030),(.012,.05),(0,.055)],(s*(W/2-.025),1.08,-D/2+.02),_BR,n=14);bar7(m,'oak',(s*(W/2-.025),.13,D/2-.03),(s*(W/2-.025),.13,-D/2+.03),.013,C)
    bar7(m,'oak',(-W/2+.03,.13,0),(W/2-.03,.13,0),.013,C);X(m,'oak',W,.05,D,(0,.41,0),C,r=.004);BW(m,'leather',W+.01,.075,D+.02,(0,.465,.004),LE,r=.030);BW(m,'leather',W-.09,.36,.055,(0,.86,-D/2+.026),LE,r=.022)
    for i in range(12):x=-W/2+.02+(W-.04)*i/11;S(m,'brass',.0085,(x,.442,D/2+.013),_BR,n=6);
    for i in range(10):
        x=-W/2+.065+(W-.13)*i/9;[S(m,'brass',.0075,(x,y,-D/2+.054),_BR,n=6) for y in(.70,1.02)]
    for i in range(6):[S(m,'brass',.0075,(s*(W/2-.065),.73+.052*i,-D/2+.054),_BR,n=6) for s in(-1,1)]
    return m
def dutab():   # pull-out table: legs like great bulbs, a low rail all round
    m=M();W,D,H=1.86,.88,.765;C,C2=_OA,_OD
    for x in(-1,1):
        for z in(-1,1):L(m,'oak',[(0,0),(.055,0),(.062,.03),(.055,.07),(.045,.085),(.045,.17),(.040,.18),(.046,.20),(.066,.24),(.105,.33),(.112,.40),(.090,.48),(.050,.545),(.040,.56),(.056,.575),(.056,.60),(0,.60)],(x*(W/2-.17),0,z*(D/2-.15)),C2,n=24,sm=1);X(m,'oak',.11,.09,.11,(x*(W/2-.17),.128,z*(D/2-.15)),C,r=.006)
    for z in(-1,1):X(m,'oak',W-.34,.055,.065,(0,.13,z*(D/2-.15)),C,r=.008);X(m,'oak',W-.24,.11,.028,(0,.655,z*(D/2-.115)),C,r=.004);[X(m,'oak',.10,.055,.008,(-.66+.22*i,.655,z*(D/2-.099)),C2,r=.003) for i in range(7)]
    for x in(-1,1):X(m,'oak',.065,.055,D-.30,(x*(W/2-.17),.13,0),C,r=.008);X(m,'oak',.028,.11,D-.23,(x*(W/2-.115),.655,0),C,r=.004)
    X(m,'oak',W-.05,.024,D-.03,(0,.722,0),C2,r=.006);X(m,'oak',W-.44,.030,D,(0,.750,0),C,r=.008);[X(m,'oak',.215,.030,D,(s*(W/2-.108),.750,0),C,r=.008) for s in(-1,1)];return m
def dugat():   # oval gateleg table, legs twisted like rope
    m=M();C,C2=(.66,.46,.31),_OD;H=.74
    def rope(x,z,y0,y1):
        T(m,'oak',[(x,y0,z),(x,y1,z)],.013,3,C2);n=26
        for q in(0,pi):T(m,'oak',[(x+.013*np.cos(q+a),y0+(y1-y0)*i/n,z+.013*np.sin(q+a)) for i,a in enumerate(np.linspace(0,8*pi,n+1))],.013,n,C2)
        [X(m,'oak',.046,.05,.046,(x,y,z),C2,r=.004) for y in(y0,y1)];_b=0
    for x in(-1,1):[rope(x*.36,z*.16,.10,.66) for z in(-1,1)];[S(m,'oak',.030,(x*.36,.030,z*.16),C2,n=12) for z in(-1,1)];bar7(m,'oak',(x*.36,.10,-.16),(x*.36,.10,.16),.016,C2)
    for z in(-1,1):bar7(m,'oak',(-.36,.10,z*.16),(.36,.10,z*.16),.016,C2);X(m,'oak',.72,.09,.024,(0,.675,z*.16),C2,r=.003);rope(-z*.05 if 0 else z*.10,z*.44,.10,.66);S(m,'oak',.030,(z*.10,.030,z*.44),C2,n=12);[bar7(m,'oak',(-z*.20,y,z*.17),(z*.10,y,z*.44),.015,C2) for y in(.10,.665)]
    a=np.linspace(0,2*pi,44,endpoint=False);slab(m,'oak',[(.66*np.cos(t),.52*np.sin(t)) for t in a],.722,.026,C,r=.008);[X(m,'oak',1.27,.002,.004,(0,.7490,s*.19),(.30,.21,.15),r=.0) for s in(-1,1)];return m
def duchd(n=8):   # brass chandelier: a great mirror ball, curved arms in two rows, candles
    m=M();cy(m,'brass',.055,.02,(0,-.02,0),_BR,n=24);bar7(m,'brass',(0,-.02,0),(0,-.32,0),.007,_BR);y=-.92
    L(m,'brass',[(0,-1.08),(.014,-1.075),(.022,-1.055),(.010,-1.04),(.05,-1.03),(.105,-.985),(.128,-.92),(.105,-.855),(.05,-.81),(.022,-.80),(.030,-.765),(.050,-.74),(.030,-.71),(.018,-.69),(.034,-.64),(.052,-.60),(.030,-.555),(.016,-.53),(.024,-.47),(.034,-.44),(.016,-.40),(.010,-.32),(0,-.31)],C=_BR,n=36,sm=2)
    for k,(R,ya,yh,q) in enumerate(((.42,-.74,-.70,0),(.27,-.58,-.46,.5))):
        for i in range(n):
            a=2*pi*(i+q)/n;c,s=np.cos(a),np.sin(a);P=[(.04,ya),(R*.35,ya-.10),(R*.66,ya-.12),(R*.93,ya-.05),(R*1.0,yh-.035)];T(m,'brass',[(r*c,h,r*s) for r,h in P],.0075,14,_BR,k=10);T(m,'brass',[(r*c,h,r*s) for r,h in((R*.52,ya-.115),(R*.62,ya-.03),(R*.50,ya+.0),(R*.44,ya-.045))],.0045,6,_BR,k=5)
            L(m,'brass',[(0,-.02),(.012,-.02),(.042,.0),(.044,.006),(.014,.008),(.014,.032),(0,.032)],(R*c,yh-.02,R*s),_BR,n=12);cy(m,'gloss',.0095,.085,(R*c,yh+.005,R*s),(.96,.93,.84),n=10);S(m,'glow',.0085,(R*c,yh+.105,R*s),(1.,.80,.42),n=8,sy=2.0)
    return m
def dutul():   # a tower of blue and white ware, a tulip in every spout
    m=M();g=rnd(6)
    for i,(y,r) in enumerate(((.0,.135),(.115,.112),(.215,.090),(.30,.068))):
        h=(.115,.10,.085,.075)[i];L(m,'gloss',[(0,y),(r,y),(r*1.05,y+.012),(r*.86,y+h*.45),(r*.92,y+h*.8),(r*.66,y+h),(0,y+h)],C=_IV,n=4 if 0 else 24);ring(m,'gloss',r*1.045,.003,(0,y+.012,0),_BL,n=30,q=5);ring(m,'gloss',r*.90,.0022,(0,y+h*.8,0),_BL,n=30,q=5)
        for j in range(6):
            a=j*pi/3+i*.5;o=M();flower5(o,0,0,0,.020,_BL,5,'gloss');m.merge(o,(r*.885*np.sin(a),y+h*.42,r*.885*np.cos(a)),ry=a)
            a+=pi/6;c,s=np.sin(a),np.cos(a);T(m,'gloss',[(r*.8*c,y+h*.55,r*.8*s),(r*1.12*c,y+h*.62,r*1.12*s),(r*1.24*c,y+h*.95,r*1.24*s)],.011,5,_IV,k=4)
            p=np.array((r*1.24*c,y+h*.95,r*1.24*s));e=g.uniform(.10,.17);t=p+np.array((c*.06,e,s*.06));T(m,'matte',[tuple(p),tuple(p+(t-p)*.6+[c*.01,.01,s*.01]),tuple(t)],.0032,4,(.30,.48,.22),k=4);C=((.86,.18,.16),(.95,.78,.24),(.96,.94,.90),(.90,.45,.55),(.52,.24,.46))[(i*2+j)%5]
            L(m,'petal',[(0,0),(.014,.004),(.021,.018),(.019,.034),(.010,.048),(.013,.050)],tuple(t),C,n=8,sm=1);leaf(m,tuple(p),a+.5,1.0,.10,.022,(.34,.50,.26),nt=4) if j%2 else None
    L(m,'gloss',[(0,.375),(.05,.375),(.03,.40),(.045,.43),(.030,.47),(.034,.475),(0,.47)],C=_IV,n=18);L(m,'petal',[(0,0),(.018,.004),(.026,.022),(.023,.042),(.012,.060)],(0,.52,0),(.86,.18,.16),n=9,sm=1);bar7(m,'matte',(0,.46,0),(0,.525,0),.004,(.30,.48,.22));return m
def duplt():   # wall: a plate shelf in dark oak, blue and white plates and pewter spoons
    m=M();W,H,D=1.24,.98,.14;C=_OD;[X(m,'oak',.026,H,D,(s*(W/2-.013),0,D/2),C,r=.004) for s in(-1,1)];X(m,'oak',W,H-.02,.014,(0,0,.007),_OA,r=.002)
    for y in(-H/2+.012,-.13,.22,H/2-.012):X(m,'oak',W-.02,.022,D,(0,y,D/2),C,r=.004)
    X(m,'oak',W+.08,.045,D+.05,(0,H/2+.018,D/2+.02),C,r=.010)
    for y0,r,n in((-.119,.145,4),(.231,.108,5)):
        X(m,'oak',W-.05,.012,.012,(0,y0+r*1.25,D-.012),C,r=.002)
        for i in range(n):o=M();plt9(o,r,0,0,0,6+i%2,seed=i,rx=pi/2-.14,C=(_BL,_B2)[i%2]);m.merge(o,(-W/2+W*(i+.5)/n,y0+r*.99,.052))
    X(m,'oak',W-.08,.03,.02,(0,-.24,.028),C,r=.004)
    for i in range(9):x=-.46+.115*i;S(m,'steel',.021,(x,-.225-.17,.040),_PW,n=8,sy=1.35);bar7(m,'steel',(x,-.37,.040),(x,-.225,.040),.0038,_PW);S(m,'steel',.007,(x,-.222,.040),_PW,n=6)
    return m
def dujar():   # three jars and two beakers for the top of a cupboard
    m=M()
    def jar(x,k,lid):
        L(m,'gloss',[(0,0),(.050*k,0),(.056*k,.02*k),(.095*k,.13*k),(.105*k,.20*k),(.080*k,.265*k),(.052*k,.285*k),(.054*k,.31*k)]+([(0,.31*k)] if lid else [(.046*k,.31*k),(.044*k,.28*k)]),(x,0,0),_IV,n=30,sm=1);[ring(m,'gloss',r*k,.0028,(x,y*k,0),_BL,n=32,q=5) for r,y in((.0565,.022),(.0815,.262),(.055,.300))]
        if lid:L(m,'gloss',[(.060*k,.31*k),(.062*k,.318*k),(.048*k,.35*k),(.018*k,.365*k),(.012*k,.375*k),(.022*k,.395*k),(0,.41*k)],(x,0,0),_IV,n=26,sm=1);S(m,'gloss',.018*k,(x,.40*k,0),_BL,n=12)
        for i in range(6):a=i*pi/3;o=M();flw9(o,0,0,0,.040*k,_BL if i%2 else _B2,6);[lf9(o,0,-.035*k,0,q,.035*k) for q in(-.6,pi+.6)];m.merge(o,(x+.1045*k*np.sin(a),.185*k,.1045*k*np.cos(a)),ry=a)
    jar(0,1.12,1);jar(-.44,.95,1);jar(.44,.95,1)
    for s in(-1,1):L(m,'gloss',[(0,0),(.036,0),(.040,.012),(.034,.05),(.036,.14),(.060,.235),(.056,.235),(.030,.14)],(s*.225,0,0),_IV,n=26,sm=1);[ring(m,'gloss',r,.0026,(s*.225,y,0),_BL,n=28,q=5) for r,y in((.040,.013),(.0355,.10),(.0585,.230))];[(lambda o:(flower5(o,0,0,0,.022,_BL,5,'gloss'),m.merge(o,(s*.225+.0385*np.sin(a),.165,.0385*np.cos(a)),ry=a)))(M()) for a in np.arange(5)*2*pi/5]
    return m
def dupic():   # wall: sixty tiles that make one picture, a ship under full sail
    m=M();n,k,s=6,8,.13;W,H=n*s,k*s;X(m,'oak',W+.09,H+.09,.022,(0,0,.011),_OD,r=.004)
    [X(m,'gloss',s-.003,s-.003,.008,(-W/2+s*(i+.5),-H/2+s*(j+.5),.024),tuple(np.array(_IV)*(1-.03*((i*5+j*3)%4)/3)),r=.0) for i in range(n) for j in range(k)]
    for a,b,p,q in((W+.09,.045,0,H/2+.022),(W+.09,.045,0,-H/2-.022),(.045,H,W/2+.022,0),(.045,H,-W/2-.022,0)):X(m,'oak',a,b,.044,(p,q,.022),_OD,r=.008)
    z=[.0290]
    def P(Q,C):V=np.array([(a,b,z[0]) for a,b in Q]);c=V.mean(0);V=np.vstack([c,V]);l=len(Q);A=sum(Q[i][0]*Q[(i+1)%l][1]-Q[(i+1)%l][0]*Q[i][1] for i in range(l));f=[[0,i+1,(i+1)%l+1] for i in range(l)];m.add('gloss',V,np.array(f if A>0 else [t[::-1] for t in f]),V[:,:2],C,np.tile((0,0,1.),(l+1,1)));z[0]+=.00025
    for j in range(5):
        y=-.44+.045*j;x=np.linspace(-W/2+.01,W/2-.01,25);u=y+.012*np.sin(x*30+j*1.7);P([(a,b) for a,b in zip(x,u)]+[(a,b-.016) for a,b in zip(x[::-1],u[::-1])],(_BL,_B2)[j%2])
    P([(-.27,-.20),(.30,-.16),(.31,-.05),(.24,-.06),(.21,-.12),(-.18,-.14),(-.29,-.07),(-.33,-.08)],_BL);P([(-.22,-.20),(.26,-.17),(.22,-.27),(-.16,-.27)],_B2);[P([(x-.010,-.185),(x+.010,-.185),(x+.010,-.165),(x-.010,-.165)],_IV) for x in np.linspace(-.18,.20,8)]
    for x,h in((-.17,.27),(.02,.40),(.19,.24)):P([(x-.006,-.13),(x+.006,-.13),(x+.006,h),(x-.006,h)],_BL)
    for x,y,w,h in((-.17,-.04,.075,.12),(-.17,.10,.055,.10),(.02,-.05,.095,.15),(.02,.12,.075,.13),(.02,.27,.05,.08),(.19,-.03,.065,.11),(.19,.10,.045,.08)):P([(x-w,y),(x-w*.3,y+.014),(x+w*.5,y+.012),(x+w,y),(x+w*.82,y+h),(x-w*.82,y+h)],_B2);P([(x-w*.86,y+h*.40),(x+w*.90,y+h*.38),(x+w*.89,y+h*.48),(x-w*.86,y+h*.50)],_BL)
    for x,h in((-.17,.27),(.02,.40),(.19,.24)):P([(x+.006,h),(x+.075,h-.012),(x+.055,h-.024),(x+.075,h-.036),(x+.006,h-.040)],_BL)
    [P([(x-.03,y),(x,y+.012),(x+.03,y),(x+.028,y-.004),(x,y+.005),(x-.028,y-.004)],_BL) for x,y in((-.27,.40),(-.20,.43),(.26,.41))];return m
def dufot():   # a wooden box with a coal dish inside, to keep feet warm
    m=M();s=.24;C=_OA;[X(m,'oak',s,.17,.014,(0,.095,q*(s/2-.007)),C,r=.003) for q in(-1,1)];[X(m,'oak',.014,.17,s-.028,(q*(s/2-.007),.095,0),C,r=.003) for q in(-1,1)];X(m,'oak',s+.012,.014,s+.012,(0,.187,0),_OD,r=.004);X(m,'oak',s,.012,s,(0,.008,0),_OD,r=.002)
    for x in(-1,0,1):[cy(m,'matte',.013,.0016,(x*.066,.1935,z*.066),(.10,.07,.05),n=12) for z in(-1,0,1)]
    [disc5(m,'matte',x*.05,.10+y*.04,s/2+.0008,.011,(.10,.07,.05),12) for x in(-1,0,1) for y in(-1,1)];T(m,'brass',[(-.09,.19,0),(-.07,.29,0),(0,.32,0),(.07,.29,0),(.09,.19,0)],.0055,14,_BR,k=10);return m
def dumir():   # a mirror in a black frame of rippled moldings
    m=M();w,h=.62,.80;E=(.13,.11,.10);X(m,'mirror',w-.22,h-.22,.006,(0,0,.018),r=.0);X(m,'oak',w-.04,h-.04,.012,(0,0,.006),E,r=.002)
    for i,(e,d,t) in enumerate(((.0,.030,.030),(.030,.024,.044),(.054,.030,.030),(.084,.022,.040))):
        a,b=w-2*e,h-2*e
        for q in(-1,1):X(m,'gloss',a,d,t,(0,q*(b/2-d/2),t/2),E,r=.007);X(m,'gloss',d,b-2*d,t,(q*(a/2-d/2),0,t/2),E,r=.007)
    e=.069
    for i in range(34):[X(m,'gloss',.007,.022,.006,(-w/2+e+(w-2*e)*(i+.5)/34,q*(h/2-e),.032),(.22,.19,.17),r=.002) for q in(-1,1)]
    for i in range(42):[X(m,'gloss',.022,.007,.006,(q*(w/2-e),-h/2+e+(h-2*e)*(i+.5)/42,.032),(.22,.19,.17),r=.002) for q in(-1,1)]
    return m
_GN=(.24,.36,.32)
def _box(m,W,H=.86,D=.60,C=_GN):X(m,'enamel' if 0 else 'card',W,H-.10,D-.03,(0,.10+(H-.10)/2,-.012),C,r=.004);X(m,'card',W-.02,.10,D-.10,(0,.05,-.03),(.12,.13,.13),r=.002)
def dusnk():   # stone sink on a green cupboard, a brass pump-shaped tap, tiles behind
    m=M();W=1.12;_box(m,W);[_pan(m,s*.275,.46,.50,.62,.275,_GN,_GN,'card') for s in(-1,1)];[cZ(m,'brass',.014,.03,s*.05,.60,.32,_BR) for s in(-1,1)]
    X(m,'stone',W+.03,.04,.62,(0,.88,0),(.44,.45,.47),r=.008);w=.62
    for a,b,p,q in((w,.05,0,.21),(w,.05,0,-.17),(.05,.33,w/2-.025,.02),(.05,.33,-w/2+.025,.02)):X(m,'ceramic',a,.05,b,(p,.915,q),_IV,r=.014)
    X(m,'ceramic',w-.08,.008,.32,(0,.905,.02),(.84,.85,.84),r=.002);cy(m,'steel',.026,.004,(0,.909,.02),(.6,.6,.6),n=16)
    L(m,'brass',[(0,0),(.040,0),(.034,.02),(.024,.04),(.024,.22),(.034,.24),(.034,.27),(.012,.30),(.018,.32),(0,.335)],(0,.90,-.235),_BR,n=22);T(m,'brass',[(0,1.12,-.22),(0,1.17,-.12),(0,1.16,-.02),(0,1.08,.01)],.014,12,_BR,k=8);T(m,'brass',[(.03,1.15,-.235),(.10,1.20,-.225),(.13,1.06,-.215)],.008,8,_BR,k=6);S(m,'brass',.016,(.13,1.05,-.215),_BR,n=10)
    _tiles(m,-W/2,W/2,.90,1.41,-.300,.13,2);return m
def dubas(dr=0):
    m=M();W=.62;_box(m,W);X(m,'stone',W+.004,.04,.62,(0,.88,0),(.44,.45,.47),r=.006)
    if dr:
        for y,h in((.72,.20),(.485,.24),(.225,.24)):_pan(m,0,y,.56,h,.275,_GN,_GN,'card');cZ(m,'brass',.014,.03,0,y,.31,_BR)
    else:_pan(m,0,.46,.56,.68,.275,_GN,_GN,'card');cZ(m,'brass',.014,.03,.20,.66,.32,_BR)
    _tiles(m,-W/2,W/2,.90,1.41,-.300,.13,4 if dr else 1);return m
def duupr():   # wall: cupboard with small panes, cups on hooks under it
    m=M();W,H,D=.62,.80,.34;C=_GN;X(m,'card',W,H,.014,(0,0,.007),C,r=.002);[X(m,'card',.02,H,D,(s*(W/2-.01),0,D/2),C,r=.003) for s in(-1,1)];[X(m,'card',W,.022,D,(0,y,D/2),C,r=.003) for y in(-H/2+.011,-.13,.13,H/2-.011)];X(m,'card',W+.05,.045,D+.03,(0,H/2+.02,D/2+.012),C,r=.010)
    for a,b,p,q in((W,.045,0,H/2-.023),(W,.045,0,-H/2+.023),(.045,H-.09,W/2-.023,0),(.045,H-.09,-W/2+.023,0),(.018,H-.09,0,0),(W-.09,.018,0,.13),(W-.09,.018,0,-.13)):X(m,'card',a,b,.022,(p,q,D+.008),C,r=.004)
    X(m,'clear',W-.08,H-.08,.004,(0,0,D+.004),(.94,.97,.97),r=.0);cZ(m,'brass',.012,.025,W/2-.022,-.06,D+.03,_BR)
    for y in(-.378,-.119,.141):
        for i in range(3):
            x=-.18+.18*i
            if (i+int(y*10))%2:o=M();plt9(o,.085,0,0,0,5,seed=i,rx=pi/2-.15,C=_BL);m.merge(o,(x,y+.086,.10))
            else:L(m,'gloss',[(0,0),(.030,0),(.032,.008),(.050,.05),(.056,.075),(.052,.075),(.044,.045),(0,.012)],(x,y,.17),_IV,n=20);ring(m,'gloss',.0545,.0024,(x,y+.073,.17),_BL,n=22,q=5)
    return m
_G4=['#ffffff','#d9e2ea','#e9d2b8','#b8c2b0','#caa7a0']
add12('Dutch canal house','Storage',[('du_kas','Linen cupboard on ball feet','cupboard wardrobe armoire linen sheets oak '+_k,dukas),('du_kas_o','Linen cupboard, open','cupboard wardrobe linen sheets oak open '+_k,lambda:dukas(1))])
add12('Dutch canal house','Beds',[('du_bed','Bed built into a cupboard','bed box bed cupboard curtains oak '+_k,dubed)])
add12('Dutch canal house','Heating and cooling',[('du_hrt','Hearth of blue picture tiles','fireplace hearth tiles fire mantel plates '+_k,duhrt),('du_fot','Foot warmer with a brass handle','foot stove warmer box coal '+_k,dufot)])
add12('Dutch canal house','Seating',[('du_chr','Rush-seat chair with ball-turned posts','chair dining rush oak '+_k,duchr),('du_arm','Rush-seat armchair','armchair chair rush oak '+_k,lambda:duchr(1)),('du_lea','Leather chair with brass nails','chair dining leather nails '+_k,dulea)])
add12('Dutch canal house','Tables',[('du_tab','Pull-out table with bulb legs','table dining oak extending '+_k,dutab),('du_gat','Oval gateleg table with twisted legs','table folding drop leaf oak '+_k,dugat)])
add12('Dutch canal house','Lamps',[('du_chd','Brass ball chandelier','light ceiling candle chandelier brass '+_k,duchd)],'c')
add12('Dutch canal house','Little things',[('du_tul','Tower of tulips in blue and white','tulip vase flowers tulips pottery '+_k,dutul),('du_jar','Jars and beakers in blue and white','jar vase set pottery '+_k,dujar)])
add12('Dutch canal house','Wall art',[('du_pic','Tile picture of a ship','tiles picture ship sea blue '+_k,dupic),('du_mir','Mirror in a rippled black frame','mirror black frame ebony '+_k,dumir)],'w')
add12('Dutch canal house','Kitchen',[('du_snk','Sink with a tiled back','sink kitchen pump tap tiles cupboard '+_k,dusnk),('du_bas','Green kitchen cupboard, tiled back','base cabinet counter kitchen tiles '+_k,dubas),('du_drw','Green kitchen drawers, tiled back','drawers cabinet counter kitchen tiles '+_k,lambda:dubas(1))])
add12('Dutch canal house','Kitchen',[('du_upr','Green wall cupboard with small panes','wall cabinet kitchen cups plates '+_k,duupr),('du_plt','Plate shelf with pewter spoons','shelf plates rack spoons pewter '+_k,duplt)],'w')
KIT2+=KIT12[K94:]
