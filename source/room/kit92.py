"""Snack cart for the spa, and other small things that came up later."""
K92=len(KIT12);_k='spa wellness club cafe'
_WD=(1.0,1.0,1.0)
def snkcart():   # a trolley with a striped awning: cool water with lemon and cucumber, fruit, nuts, muffins, cups
    m=M();W,D=1.10,.48;g=rnd(8)
    for y,h in((.92,.035),(.50,.028),(.20,.028)):X(m,'pine',W,h,D,(0,y,0),_WD,r=.006)
    for s in(-1,1):
        for q in(-1,1):bar7(m,'brass',(s*(W/2-.035),.11,q*(D/2-.035)),(s*(W/2-.035),1.86 if q<0 else 1.78,q*(D/2-.035)),.012,None or WHT,8)
        for q in(-1,1):o=M();cy(o,'plas',.052,.024,(0,-.012,0),DGR,n=18);m.merge(o,(s*(W/2-.035),.055,q*(D/2-.035)),rz=pi/2)
        bar7(m,'brass',(s*(W/2-.035),1.02,-D/2+.035),(s*(W/2-.035),1.02,D/2-.035),.008,WHT,6)
    bar7(m,'brass',(-W/2+.035,1.02,-D/2+.035),(W/2-.035,1.02,-D/2+.035),.008,WHT,6)
    n=11   # awning: striped, sloping to the front, with a scalloped edge
    for i in range(n):
        w=(W+.16)/n;x=-(W+.16)/2+w*(i+.5);C=(.97,.96,.92) if i%2 else (.42,.60,.55)
        for y,s in((0,1),(-.004,-1)):
            a,b,c,d=(x-w/2,1.72+y,D/2+.16),(x+w/2,1.72+y,D/2+.16),(x+w/2,1.90+y,-D/2-.02),(x-w/2,1.90+y,-D/2-.02);q4(m,'canvas',*((a,b,c,d) if s>0 else (b,a,d,c)),C)
        X(m,'canvas',w,.085,.005,(x,1.68,D/2+.16),C,r=.001);o=M();cy(o,'canvas',w/2,.005,(0,-.0025,0),C,n=16);m.merge(o,(x,1.638,D/2+.16),rx=pi/2)
    # water with a tap
    x=-.36;cy(m,'pine',.105,.09,(x,.9375,0),_WD,n=24);cy(m,'water',.088,.20,(x,1.035,0),n=28);L(m,'clear',[(.098,1.03),(.098,1.30),(.07,1.335)],c=(x,0,0),n=28);cy(m,'pine',.075,.03,(x,1.333,0),_WD,n=20);S(m,'pine',.018,(x,1.375,0),_WD,n=10)
    for i in range(7):
        t=i*.9;C=(1.0,.86,.24) if i%2 else (.60,.80,.42);o=M();cy(o,'matte',.026,.005,(0,-.0025,0),C,n=14);m.merge(o,(x+.062*np.cos(t),1.06+.022*i,.062*np.sin(t)),rx=pi/2,ry=pi/2-t)
    bar7(m,'brass',(x,1.065,.09),(x,1.065,.145),.010,WHT,8);bar7(m,'brass',(x,1.065,.14),(x,1.035,.14),.008,WHT,8);bar7(m,'brass',(x,1.07,.12),(x,1.10,.12),.005,WHT,6)
    for i in range(4):   # tumblers, upside down on a tray
        L(m,'clear',[(.034,.940),(.028,1.045),(0,1.047)],c=(-.18+.075*(i%2),0,-.05+.09*(i//2)),n=16)
    # fruit bowl
    L(m,'ceramic',[(.05,.938),(.06,.945),(.15,1.02),(.156,1.022),(.145,1.012),(.05,.955),(0,.953)],c=(.08,0,-.03),C=(.95,.94,.90),n=30)
    F=[(.86,.20,.14),(1.,.55,.12),(.55,.72,.22),(1.,.56,.13),(.84,.24,.16),(.62,.76,.25)]
    for i in range(6):t=i*pi/3;S(m,'matte',.040,(.08+.075*np.cos(t),1.030,-.03+.075*np.sin(t)),F[i],n=14)
    S(m,'matte',.041,(.08,1.075,-.03),F[1],n=14);S(m,'matte',.038,(.125,1.082,.01),F[0],n=14)
    # muffins under glass
    x=.38;L(m,'ceramic',[(.06,.938),(.03,.95),(.025,.985),(.14,.995),(.142,1.004),(0,1.004)],c=(x,0,0),C=(.95,.94,.90),n=30);L(m,'clear',[(.125,1.005),(.125,1.09),(.09,1.15),(.03,1.175),(0,1.177)],c=(x,0,0),n=28);S(m,'brass',.013,(x,1.188,0),n=10)
    for i in range(5):t=i*2*pi/5+.3;q=(x+.066*np.cos(t),.066*np.sin(t));L(m,'paper',[(.022,1.006),(.030,1.040)],c=(q[0],0,q[1]),C=(.72,.52,.34),n=12);S(m,'matte',.033,(q[0],1.044,q[1]),(.74,.50,.27) if i%2 else (.42,.25,.14),sy=.72,n=12)
    # middle shelf: jars of nuts and dried fruit, a teapot, cups
    for i,C in enumerate(((.70,.47,.26),(.95,.60,.22),(.42,.20,.16),(.86,.76,.55))):
        x=-.42+.135*i;cy(m,'matte',.045,.10,(x,.517,.04),C,n=18);L(m,'clear',[(.052,.516),(.052,.655),(.045,.665)],c=(x,0,.04),n=20);cy(m,'pine',.048,.022,(x,.663,.04),_WD,n=18)
        for k in range(5):t=k*1.26;S(m,'matte',.016,(x+.028*np.cos(t)*(k>0),.620,.04+.028*np.sin(t)*(k>0)),tuple(c*g.uniform(.85,1.1) for c in C),n=6)
    L(m,'ceramic',[(.04,.516),(.075,.55),(.080,.59),(.055,.635),(.03,.645),(0,.645)],c=(.20,0,0),C=(.42,.60,.55),n=24);S(m,'ceramic',.012,(.20,.655,0),(.42,.60,.55),n=8);T(m,'ceramic',[(.27,.57,0),(.31,.60,0),(.325,.635,0)],.011,5,C=(.42,.60,.55),k=8);T(m,'ceramic',[(.128,.625,0),(.085,.62,0),(.085,.57,0),(.124,.56,0)],.007,6,C=(.42,.60,.55),k=6)
    for i in range(3):L(m,'ceramic',[(.022,.516+.034*i),(.040,.566+.034*i),(.037,.566+.034*i),(.02,.524+.034*i),(0,.524+.034*i)],c=(.42,0,.03),C=(.95,.94,.90),n=18)
    # bottom: a basket of bananas and a stack of napkins and plates
    X(m,'rattan',.42,.14,.32,(-.26,.285,0),(1.05,.86,.62),r=.02);[X(m,'rattan',.44,.022,.34,(-.26,.36,0),(.92,.74,.52),r=.01)]
    for i in range(6):o=M();T(o,'matte',[(-.085,.0,0),(-.05,-.030,0),(0,-.042,0),(.05,-.030,0),(.09,.004,0)],.017,4,C=(.98,.83,.22),k=8);m.merge(o,(-.27+.02*(i%2),.405+.010*(i//3),-.10+.045*i),ry=.12*(i-2.5))
    X(m,'linen',.18,.075,.18,(.12,.255,0),(.93,.92,.88),r=.012);[cy(m,'ceramic',.095,.010,(.38,.215+.012*i,0),(.95,.94,.90),n=26) for i in range(6)]
    return m
add12('Club','Food',[('sp_snk','Snack cart with an awning','spa club cafe trolley fruit water muffins nuts tea drinks bar cart party',snkcart,['#dcb98c','#ffffff','#7a4e2c','#d9c7a2'])]) if any(k[4]=='Food' for k in KIT2) and 0 else add12('Club','Tables',[('sp_snk','Snack cart with an awning','spa club cafe trolley fruit water muffins nuts tea drinks bar cart party',snkcart,['#dcb98c','#ffffff','#7a4e2c','#d9c7a2'])])
KIT2+=KIT12[K92:]
