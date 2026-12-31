"""For the stone courtyard house of Jerusalem: low divans, woven stools, wood inlaid with shell, painted pottery, blown glass, olive wood, a tray for coffee, sesame bread, a cat (kit2's namespace, after kit68). Our own designs of everyday things of the city."""
K69=len(KIT12);SHL,CB9,TQ9,GR9b,IVO,LEM=(.86,.83,.76),(.045,.13,.42),(.10,.42,.46),(.16,.36,.20),(.90,.88,.82),(.88,.66,.14);OLV=(1.05,.86,.60);IRJ=(.07,.07,.075)
def pol9(m,mat,x,y,z,r,n,C,a0=0,t=.0012,k=None):   # a flat many-sided spot, or a star when k is given
    Q=[((r if (k is None or i%2==0) else r*k)*np.cos(a0+i*2*pi/(n if k is None else 2*n)),(r if (k is None or i%2==0) else r*k)*np.sin(a0+i*2*pi/(n if k is None else 2*n))) for i in range(n if k is None else 2*n)];V=np.array([(x,y,z+t)]+[(x+a,y+b,z+t) for a,b in Q]);N_=len(Q);m.add(mat,V,np.array([[0,i+1,(i+1)%N_+1] for i in range(N_)]),V[:,:2],C,np.tile((0,0,1.),(N_+1,1)))
def inl9(m,w,h,x,y,z,d=.030,star=True,C=SHL):   # a panel inlaid with shell: a double line, small diamonds between, a star in the middle
    for a in(0,d):
        for s in(-1,1):pb9(m,'gloss',w-2*a,.0035,.0016,x,y+s*(h/2-a),z,C);pb9(m,'gloss',.0035,h-2*a,.0016,x+s*(w/2-a),y,z,C)
    for (L_,al) in((w,1),(h,0)):
        n=max(2,round(L_/.045))
        for i in range(n):
            u=-L_/2+L_*(i+.5)/n
            for s in(-1,1):pol9(m,'gloss',*((x+u,y+s*(h/2-d/2)) if al else (x+s*(w/2-d/2),y+u)),z,d*.30,4,C)
    if star:
        r=min(w,h)*.5-d-.012
        if r>.02:
            pol9(m,'gloss',x,y,z,r*.86,8,C,pi/8,k=.62);pol9(m,'walnut',x,y,z+.0004,r*.60,8,(.55,.45,.4),pi/8,k=.62);pol9(m,'gloss',x,y,z+.0008,r*.34,8,C,0,k=.70)
            for e in(-1,1):
                if max(w,h)>1.6*min(w,h):[pol9(m,'gloss',*((x+e*(r*1.25+q*.05),y) if w>h else (x,y+e*(r*1.25+q*.05))),z,.017-.004*q,4,C) for q in range(max(0,int((max(w,h)/2-r*1.3-d)/.05)))]
def jediv(W=2.0,arm=True):   # low divan: a paneled box, a thick mattress, long bolsters against the wall
    m=M();D=.86;b0(m,'walnut',W,.05,D-.04,0,.045,0,r=.008);b0(m,'walnut',W-.04,.20,D-.08,0,.165,0,r=.006);n=max(1,round(W/.62))
    for i in range(n):w=(W-.10)/n;inl9(m,w-.04,.15,-W/2+.05+w*(i+.5),.165,D/2-.037,.020)
    b0(m,'walnut',W+.02,.03,D,0,.28,0,r=.010);BW(m,'linen',W-.02,.17,D-.05,(0,.375,.0),(1,1,1),r=.05,puff=.012,seg=.12)
    for i in range(int(W/.16)):pb9(m,'linen',.018,.002,D-.13,-W/2+.09+.16*i,.4625,.01,IVO)
    k=max(1,round(W/.7));w=(W-.04)/k
    for i in range(k):BW(m,'linen',w-.02,.38,.17,(-W/2+.02+w*(i+.5),.645,-D/2+.12),(1,1,1),r=.07,puff=.03,seg=.08,rx=-.12);b0(m,'linen',.05,.385,.176,-W/2+.02+w*(i+.5),.645,-D/2+.122,IVO,r=.07,rx=-.12) if 0 else None
    if arm:
        for s in(-1,1):o=M();L(o,'linen',[(0,-.33),(.085,-.33),(.105,-.31),(.105,.31),(.085,.33),(0,.33)],(0,0,0),(.92,.92,.92),n=20,sm=0);[ring(o,'linen',.106,.006,(0,y,0),IVO,n=20,q=5) for y in(-.24,.24)];m.merge(o,(s*(W/2-.13),.565,.05),rx=pi/2)
    return m
def jesto(h=.32,w=.38):   # low stool: four posts, two rows of rungs, a seat woven of straw rope
    m=M();a=w/2-.02
    for x in(-a,a):
        for z in(-a,a):cy(m,'oak',.019,h,(x,0,z),(1,1,1),n=10)
    for s in(-1,1):[cX(m,'oak',.011,w-.04,0,y,s*a,(1,1,1),n=8) for y in(h*.30,h*.58)];[cZ(m,'oak',.011,w-.04,s*a,y,-a,(1,1,1),n=8) for y in(h*.36,h*.64)]
    wov9(m,w-.015,w-.015,h-.03);return m
def wov9(m,w,d,y,C=(.80,.64,.36)):   # a rope seat woven from the four corners to the middle
    n=9;b0(m,'rattan',w,.026,d,0,y,0,[q*.8 for q in C],r=.012)
    for i in range(n):
        t=(i+.5)/n;a=w/2*(1-t);b=d/2*(1-t);e=w/2/n*.86;c=[q*(.90+.14*(i%2)) for q in C]
        for s in(-1,1):pb9(m,'rattan',2*a,.005,e,0,y+.0135+.0004*i,s*b,c);pb9(m,'rattan',e,.005,2*b,s*a,y+.0138+.0004*i,0,c)
def jecha():   # plain turned chair with a rope seat, painted frame
    m=M();a=.19;h=.46
    for x in(-a,a):
        cy(m,'oak',.019,h,(x,0,a),(1,1,1),n=10);T(m,'oak',[(x,0,-a),(x,.46,-a),(x,.90,-a-.06)],.019,10,(1,1,1),k=5);S(m,'oak',.022,(x,.905,-a-.06),(1,1,1),n=8)
    for s in(-1,1):[cX(m,'oak',.011,2*a,0,y,s*a,(1,1,1),n=8) for y in(.14,.27)];[cZ(m,'oak',.011,2*a,s*a,y,-a,(1,1,1),n=8) for y in(.18,.31)]
    for y,z in((.60,-.205),(.72,-.222),(.84,-.243)):b0(m,'oak',2*a,.062,.016,0,y,z,(1,1,1),r=.007)
    wov9(m,.41,.41,.445);return m
def chst9(W,H,D,rows,cols,feet=.12):   # a chest of drawers with every front inlaid
    m=M();b0(m,'walnut',W,H-feet-.03,D,0,feet+(H-feet-.03)/2,0,r=.006);b0(m,'walnut',W+.05,.035,D+.03,0,H-.0175,.0,r=.010);z=D/2+.001
    for x in(-1,1):
        for k in(-1,1):upr(m,'walnut',[(0,0),(.10,0),(.10,-.02),(.045,-feet),(0,-feet)] if x<0 else [(-.10,0),(0,0),(0,-feet),(-.045,-feet),(-.10,-.02)],-.02,.04,(1,1,1),.004,c=(x*W/2,feet+.004,k*(D/2-.03)))
    y0=feet+.03;hh=(H-feet-.08)/rows
    for j in range(rows):
        c_=cols if j==rows-1 else 1;w=(W-.05)/c_
        for i in range(c_):
            x=-W/2+.025+w*(i+.5);y=y0+hh*(j+.5);b0(m,'walnut',w-.012,hh-.014,.018,x,y,z+.006,(.92,.92,.92),r=.004);inl9(m,w-.05,hh-.05,x,y,z+.0158,.022)
            for q in((0,) if c_>1 else (-w*.30,w*.30)):S(m,'brass',.011,(x+q,y,z+.026),(1,1,1),n=10)
    pb9(m,'gloss',W+.02,.004,.0016,0,H-.018,D/2+.0155,SHL);return m
def jewar():   # wardrobe: two inlaid doors, a mirror between, a curved crest
    m=M();W,H,D=1.36,2.05,.58;b0(m,'walnut',W,H-.10,D,0,.10+(H-.10)/2-.05,0,r=.006);b0(m,'walnut',W+.05,.09,D+.03,0,.045,0,r=.012);b0(m,'walnut',W+.07,.05,D+.05,0,H-.075,0,r=.014);z=D/2+.001
    P=[(-W/2-.02,0)]+[(u,.05+.19*max(0,np.cos(u/(W/2)*pi/2))**1.5+(.05*np.exp(-(u/.10)**2))) for u in np.linspace(-W/2-.02,W/2+.02,29)]+[(W/2+.02,0)];o=M();fan7(o,'walnut',P,0,.035,(1,1,1));pol9(o,'gloss',0,.14,.0355,.055,8,SHL,pi/8,k=.62);[pol9(o,'gloss',e*u,.075,.0355,.026-.003*i,4,SHL) for e in(-1,1) for i,u in enumerate((.13,.24,.34,.43))];m.merge(o,(0,H-.052,D/2-.01))
    for x in(-.44,.44):
        b0(m,'walnut',.42,H-.30,.022,x,.12+(H-.30)/2,z+.008,(.92,.92,.92),r=.005)
        for y,h in((.46,.60),(1.30,.98)):inl9(m,.34,h,x,y,z+.0195,.028)
        S(m,'brass',.014,(x-np.sign(x)*.18,.98,z+.032),(1,1,1),n=10)
    b0(m,'walnut',.40,H-.30,.022,0,.12+(H-.30)/2,z+.008,(.92,.92,.92),r=.005);inl9(m,.345,H-.38,0,.12+(H-.30)/2,z+.0195,.022,False);b0(m,'mirror',.285,H-.44,.003,0,.12+(H-.30)/2,z+.021,r=.0005);return m
def jemir():   # looking glass in a wide frame of shell and dark wood, a pointed crest
    m=M();W,H=.66,.92;f=.085
    for s in(-1,1):b0(m,'walnut',f,H,.032,s*(W/2-f/2),0,.017,r=.006);b0(m,'walnut',W-2*f,f,.032,0,s*(H/2-f/2),.017,r=.006)
    b0(m,'mirror',W-2*f+.006,H-2*f+.006,.004,0,0,.012,r=.0005)
    for s in(-1,1):inl9(m,f-.012,H-.012,s*(W/2-f/2),0,.0335,.012,False);inl9(m,W-2*f,f-.012,0,s*(H/2-f/2),.0335,.012,False)
    for s in(-1,1):[pol9(m,'gloss',s*(W/2-f/2),y,.0335,.020,8,SHL,pi/8,k=.62) for y in np.linspace(-H/2+f/2,H/2-f/2,9)];[pol9(m,'gloss',x,s*(H/2-f/2),.0335,.020,8,SHL,pi/8,k=.62) for x in np.linspace(-.2,.2,5)]
    P=[(-.24,0)]+[(u,.02+.13*(1-abs(u)/.24)**.8) for u in np.linspace(-.24,.24,21)]+[(.24,0)];o=M();fan7(o,'walnut',P,0,.026,(1,1,1));pol9(o,'gloss',0,.066,.0265,.036,8,SHL,pi/8,k=.62);[pol9(o,'gloss',e*u,.026,.0265,.013,4,SHL) for e in(-1,1) for u in(.07,.12,.16)];m.merge(o,(0,H/2-.004,.026));return m
def jebkg():   # folding game board lying open, inlaid points, thirty counters, two dice
    m=M();W,D=.50,.46;y=.040
    for s in(-1,1):
        x=s*W/4;b0(m,'walnut',W/2-.004,.012,D,x,.007,0,r=.003)
        for e in(-1,1):b0(m,'walnut',W/2-.004,.040,.018,x,.030,e*(D/2-.009),r=.003);b0(m,'walnut',.018,.040,D-.036,x+e*(W/4-.011),.030,0,r=.003)
        pb9(m,'oak',W/2-.042,.002,D-.038,x,.0142,0,(.80,.62,.42))
        for i in range(6):
            u=x-(W/2-.042)/2+(W/2-.042)*(i+.5)/6
            for e in(-1,1):
                c=SHL if (i+(e>0))%2 else (.30,.16,.10);V=np.array([(u-.014,.0157,e*(D/2-.020)),(u+.014,.0157,e*(D/2-.020)),(u,.0157,e*.045)]);m.add('gloss',V,np.array([[0,1,2]] if e>0 else [[0,2,1]]),V[:,[0,2]],c,np.tile((0,1.,0),(3,1)))
        for e in(-1,1):[pb9(m,'gloss',.010,.0014,.010,x-(W/4-.03)+(W/2-.06)*i/9,.0503,e*(D/2-.009),SHL) for i in range(10)]
    pt=lambda k:(((-1 if k%12>=6 else 1)*W/4)+((5-k%6)-2.5)*(W/2-.042)/6,1 if k<12 else -1)
    for k,n,c in((0,2,0),(5,5,1),(7,3,1),(11,5,0),(12,5,1),(16,3,0),(18,5,0),(23,2,1)):
        i=k%12;x=(W/4 if i<6 else -W/4)+(((5-i) if i<6 else (11-i))-2.5)*(W/2-.042)/6;x=x if k<12 else (W/4 if i>=6 else -W/4)+((i%6)-2.5)*(W/2-.042)/6;e=1 if k<12 else -1
        for j in range(n):cy(m,'gloss',.0142,.008,(x,.0155,e*(D/2-.034-.0292*j)),(IVO,(.09,.05,.035))[c],n=14)
    for x,z,r in((.10,.012,.4),(.145,-.010,1.1)):o=M();b0(o,'gloss',.012,.012,.012,0,.006,0,IVO,r=.002);[S(o,'black',.0013,(a,.012,b),(.04,.04,.04),n=5) for a,b in((-.003,-.003),(.003,.003),(0,0))];m.merge(o,(x,.0155,z),ry=r)
    return m
def bird9(m,x,y,z,s,k=1.,C=TQ9,mat='gloss'):   # a painted bird in profile on a flat ground
    P=lambda q:[(x+s*u*k,y+v*k) for u,v in q][::(1 if s>0 else -1)];f=lambda q,t,c:fan7(m,mat,P(q),z+t,.0004,c)
    f([(-.150,-.052),(-.120,-.020),(-.050,.012),(.000,.030),(.034,.052),(.050,.072),(.072,.074),(.082,.062),(.108,.056),(.082,.048),(.074,.026),(.060,-.004),(.030,-.032),(-.015,-.042),(-.060,-.036)],.0,C);f([(-.105,-.028),(-.060,.004),(-.005,.020),(.028,.008),(.004,-.016),(-.050,-.022)],.0006,CB9);disc5(m,mat,x+s*.066*k,y+.062*k,z+.0014,.005*k,IVO,8);[T(m,mat,[(x+s*u*k,y-.036*k,z+.001),(x+s*(u+.004)*k,y-.070*k,z+.001)],.0018*k,4,(.45,.25,.12)) for u in(-.002,.016)]
def flw9(m,x,y,z,r,C=CB9,n=5,mat='gloss'):
    for i in range(n):a=2*pi*i/n+pi/2;pol9(m,mat,x+r*.58*np.cos(a),y+r*.58*np.sin(a),z,r*.42,7,C)
    pol9(m,mat,x,y,z+.0006,r*.28,7,LEM)
def lf9(m,x,y,z,a,l,C=GR9b,mat='gloss'):c,s=np.cos(a),np.sin(a);fan7(m,mat,[(x+l*(u*c-v*s),y+l*(u*s+v*c)) for u,v in((0,0),(.35,-.20),(.75,-.14),(1,0),(.75,.14),(.35,.20))],z,.0004,C)
def jetil():   # panel of twenty-five painted tiles: a tree of flowers, two birds, a border of vines
    m=M();W=.95;b0(m,'walnut',W,W,.022,0,0,.011,r=.006);t=.17;[b0(m,'gloss',t-.004,t-.004,.010,(i-2)*t,(j-2)*t,.026,IVO,r=.002) for i in range(5) for j in range(5)];z=.0315;R=np.random.default_rng(4)
    for s in(-1,1):
        for al in(0,1):
            for a,w in((.405,.007),(.300,.004)):pb9(m,'gloss',*((2*a,w) if al else (w,2*a)),.0012,*((0,s*a) if al else (s*a,0)),z,CB9)
            for i in range(9):
                u=-.35+.0875*i;p=(u,s*.352) if al else (s*.352,u)
                if i%2==0:flw9(m,*p,z+.0004,.034,(CB9,TQ9)[i//2%2])
                else:[lf9(m,*p,z+.0002,(0 if al else pi/2)+q*2.6+.5*s,.040) for q in(0,1,)]
    P=[(0,-.285),(.012,-.16),(-.010,-.02),(.006,.10),(0,.22)];T(m,'gloss',[(a,b,z+.0005) for a,b in P],.0055,5,(.32,.18,.08),k=5);fan7(m,'gloss',[(-.13,-.292),(.13,-.292),(.09,-.262),(.03,-.250),(-.05,-.255)],z,.0006,GR9b)
    for y,l,s in((-.13,.20,1),(-.09,.20,-1),(.02,.19,1),(.05,.19,-1),(.15,.12,1),(.17,.12,-1)):
        q=[(0,y),(s*l*.5,y+.035),(s*l,y+.03+.03*(l>.15))];T(m,'gloss',[(a,b,z+.0005) for a,b in q],.0032,4,(.32,.18,.08),k=4);flw9(m,s*l,y+.035+.03*(l>.15),z+.0008,.040,CB9 if l>.15 else (.66,.16,.10));flw9(m,s*l*.52,y+.062,z+.0008,.024,TQ9)
        for u in(.25,.42,.68,.84):[lf9(m,s*l*u,y+.02+.02*u,z+.0004,(.9 if e>0 else -.8) if s>0 else (pi-.9 if e>0 else pi+.8),.045) for e in(-1,1)]
    flw9(m,0,.235,z+.0008,.046,CB9,6);[bird9(m,s*.175,-.215,z+.0008,-s,.82) for s in(-1,1)];return m
def plt9(m,r,x,y,z,k=6,seed=0,rx=0,ry=0,C=CB9):   # a painted plate lying flat: a flower, leaves, a border of dots
    o=M();L(o,'gloss',[(0,0),(r*.55,0),(r*.62,.006),(r,.026),(r-.002,.031),(r*.64,.012),(0,.010)],(0,0,0),IVO,n=30);q=M()
    flw9(q,0,0,.0105,r*.26,C,6);[flw9(q,r*.40*np.cos(a),r*.40*np.sin(a),.0112,r*.10,(TQ9,(.66,.16,.10))[i%2]) for i,a in enumerate(np.arange(k)*2*pi/k)];[lf9(q,r*.27*np.cos(a),r*.27*np.sin(a),.0105,a,r*.22) for a in np.arange(k)*2*pi/k+pi/k];o.merge(q,(0,0,0),rx=-pi/2)
    for i in range(k*3):a=i*2*pi/(k*3);S(o,'gloss',r*.045,(r*.83*np.cos(a),.0205,r*.83*np.sin(a)),(C,TQ9,LEM)[i%3],n=6,sy=.35)
    ring(o,'gloss',r*.985,.0028,(0,.0295,0),C,n=30,q=5);ring(o,'gloss',r*.70,.0016,(0,.0145,0),C,n=30,q=4);m.merge(o,(x,y,z),rx=rx,ry=ry);return m
def jepot():   # painted pottery: a jug, a bowl, and two plates, one leaning on a little stand
    m=M();J=[(0,0),(.045,0),(.050,.006),(.072,.05),(.080,.095),(.064,.15),(.040,.185),(.038,.21),(.052,.245),(.049,.247),(.034,.212),(0,.20)];L(m,'gloss',J,(-.17,0,-.03),IVO,n=28,sm=2);T(m,'gloss',[(-.21,.225,-.03),(-.275,.20,-.03),(-.275,.13,-.03),(-.243,.085,-.03)],.0085,7,CB9,k=5)
    for y,r,c in((.012,.055,CB9),(.150,.066,CB9),(.243,.052,CB9),(.190,.041,TQ9)):ring(m,'gloss',r,.0028,(-.17,y,-.03),c,n=26,q=5)
    for i in range(6):
        a=i*pi/3;o=M();flw9(o,0,0,0,.026,(CB9,(.66,.16,.10))[i%2]);[lf9(o,.0,-.022,0,q,.028) for q in(-.6,pi+.6)];m.merge(o,(-.17+.0805*np.sin(a),.092,-.03+.0805*np.cos(a)),ry=a)
    L(m,'gloss',[(0,0),(.045,0),(.048,.012),(.085,.040),(.110,.075),(.106,.077),(.080,.046),(0,.018)],(.04,0,.10),IVO,n=28,sm=2);ring(m,'gloss',.109,.003,(.04,.076,.10),CB9,n=28,q=5)
    for i in range(8):a=i*pi/4;o=M();flw9(o,0,0,0,.017,(TQ9,CB9)[i%2],5);p=M();p.merge(o,(0,0,0),rx=.62);m.merge(p,(.04+.0975*np.sin(a),.056,.10+.0975*np.cos(a)),ry=a)
    plt9(m,.125,.16,.128,-.075,6,rx=pi/2-.22);[T(m,'black',[(.16+s*.05,.0,.0),(.16+s*.05,.012,-.045),(.16+s*.05,.10,-.115)],.0035,5,IRJ,k=3) for s in(-1,1)];plt9(m,.085,.215,0,.11,5);return m
def jepla():   # five painted plates for a wall
    m=M()
    for x,y,r,k,c in((0,0,.16,8,CB9),(-.27,.17,.105,6,TQ9),(.27,.17,.105,6,CB9),(-.27,-.17,.105,6,CB9),(.27,-.17,.105,6,TQ9)):o=M();plt9(o,r,0,0,0,k,C=c);m.merge(o,(x,y,0),rx=pi/2)
    return m
def jegls():   # hand-blown glass in deep blue and sea green: a tall bottle, a jug, a low bowl
    m=M();B1,B2,B3=(.03,.12,.50),(.05,.36,.44),(.10,.30,.62);L(m,'gloss',[(0,0),(.050,0),(.060,.010),(.066,.06),(.052,.12),(.022,.17),(.017,.24),(.026,.275),(.023,.276),(.014,.24),(0,.23)],(-.13,0,-.02),B1,n=26,sm=2);T(m,'gloss',[(-.13+.018,.225,-.02),(-.13+.060,.215,-.02),(-.13+.062,.15,-.02),(-.13+.040,.13,-.02)],.0045,6,B2,k=4)
    L(m,'gloss',[(0,0),(.040,0),(.056,.02),(.068,.065),(.055,.11),(.036,.135),(.040,.165),(.050,.180),(.047,.181),(.034,.15),(0,.13)],(.02,0,-.055),B2,n=26,sm=2);T(m,'gloss',[(.055,.165,-.055),(.115,.155,-.055),(.115,.09,-.055),(.085,.06,-.055)],.0055,6,B1,k=4);[ring(m,'gloss',.0365,.0025,(.02,.136+.006*i,-.055),B1,n=22,q=4) for i in(0,1)]
    L(m,'gloss',[(0,0),(.040,0),(.043,.010),(.085,.032),(.098,.060),(.095,.061),(.078,.036),(0,.012)],(.10,0,.075),B3,n=28,sm=2);ring(m,'gloss',.0968,.0032,(.10,.061,.075),B1,n=28,q=5)
    [L(m,'gloss',[(0,0),(.022,0),(.026,.03),(.032,.075),(.030,.075),(.023,.03),(0,.008)],(x,0,z),c,n=16,sm=1) for x,z,c in((-.06,.085,B1),(-.135,.09,B2))];return m
def jeolw():   # bowl, spoons, a salt pot and a small board of olive wood
    m=M();L(m,'oak',[(0,0),(.055,0),(.060,.008),(.110,.045),(.130,.085),(.124,.088),(.100,.052),(0,.020)],(-.07,0,-.03),OLV,n=30,sm=2);[ring(m,'walnut',r,.0011,(-.07,y,-.03),(.75,.6,.45),n=30,q=4) for r,y in((.088,.026),(.120,.066))]
    for a,l,c in((.55,.27,1.),(.95,.25,.86)):o=M();limb(o,'oak',[(0,0,0),(.08,0,0),(l-.06,0,0)],[.011,.010,.013],[.007,.007,.008],[q*c for q in OLV],up=(0,1,0),k=5);S(o,'oak',.026,(l-.03,0,0),[q*c for q in OLV],n=12,sy=.30,sx=1.4);m.merge(o,(-.10,.050,-.02),ry=a,rz=.34)
    L(m,'oak',[(0,0),(.032,0),(.036,.01),(.036,.05),(.030,.055),(0,.055)],(.13,0,-.07),OLV,n=22);L(m,'oak',[(.037,.055),(.030,.066),(.008,.072),(.009,.082),(0,.088)],(.13,0,-.07),[q*.8 for q in OLV],n=22,sm=1);b0(m,'oak',.24,.014,.12,.10,.007,.09,OLV,r=.006);pb9(m,'walnut',.20,.0008,.002,.10,.0142,.075,(.7,.55,.4));pb9(m,'walnut',.17,.0008,.002,.11,.0142,.105,(.7,.55,.4));return m
def jebrd():   # long rings of sesame bread on a wooden tray, with a twist of herbs in paper
    m=M();b0(m,'oak',.62,.014,.40,0,.012,0,(.80,.66,.48),r=.004);[b0(m,'oak',*((.64,.045,.016) if h else (.016,.045,.42)),*((0,.022,s*.203) if h else (s*.314,.022,0)),(.72,.58,.42),r=.004) for h in(0,1) for s in(-1,1)];R=np.random.default_rng(8)
    for x,z,q,y in((-.17,-.06,.12,.040),(.0,-.05,-.10,.040),(.17,-.06,.06,.040),(-.10,.03,.35,.078),(.09,.04,-.28,.078)):
        o=M();n=28;A=np.linspace(0,2*pi,n+1);P=[(.060*np.cos(a)*(1+.0*a),0,.135*np.sin(a)) for a in A];T(o,'matte',P,.0215,8,(.62,.33,.12),k=0)
        for i in range(54):a=R.uniform(0,2*pi);t=R.uniform(-.7,1.2);r=.0222;c=np.array((.060*np.cos(a),0,.135*np.sin(a)));nx=np.array((np.cos(a)*.135,0,np.sin(a)*.060));nx/=np.linalg.norm(nx);p=c+nx*r*np.sin(t)+np.array((0,r*np.cos(t),0));S(o,'matte',.0030,tuple(p),(.88,.78,.55),n=4,sy=.7)
        m.merge(o,(x,y,z),ry=q)
    L(m,'paper',[(0,0),(.012,0),(.045,.075),(.043,.075),(0,.03)],(.24,.020,.14),(.92,.88,.76),n=14);S(m,'matte',.036,(.24,.082,.14),(.20,.26,.10),n=10,sy=.5);return m
def jespk():   # three open sacks: chickpeas, lentils, dried apricots; a tin scoop
    m=M();R=np.random.default_rng(6)
    for x,z,r,h,c,q,s_ in((-.22,-.05,.17,.36,(.74,.56,.30),.0125,1.),(.17,-.10,.165,.32,(.50,.20,.08),.0085,.55),(.02,.19,.15,.26,(.84,.38,.06),.021,.55)):
        L(m,'jute',[(0,0),(r*.86,0),(r*.98,.03),(r*1.04,h*.5),(r*.96,h*.88),(r*1.03,h*.96),(r*1.06,h),(r*1.02,h+.015),(r*.93,h),(r*.90,h*.90),(0,h*.90)],(x,0,z),(.86,.74,.54),n=24,sm=2);L(m,'matte',[(r*.92,h*.92),(r*.6,h+.012),(r*.25,h+.050),(0,h+.058)],(x,0,z),[v*.8 for v in c],n=20,sm=1)
        for i in range(90 if q<.02 else 54):t=i*2.4;d=r*.88*np.sqrt((i+.5)/(90 if q<.02 else 54));y=h+.058-(d/r)**1.6*.075;S(m,'matte',q,(x+d*np.cos(t),y+.002,z+d*np.sin(t)),[v*R.uniform(.82,1.18) for v in c],n=5,sy=s_)
    o=M();L(o,'alu',[(0,0),(.030,0),(.034,.10),(.031,.10),(.027,.004),(0,.004)],(0,0,0),(.75,.75,.76),n=14);T(o,'alu',[(0,-.002,0),(0,-.07,0)],.007,6,(.7,.7,.7));m.merge(o,(.19,.375,-.06),rx=1.15,ry=.5);return m
def jeoil():   # a square tin and a bottle of olive oil, and a dish of olives
    m=M();TN=(.62,.60,.22);b0(m,'alu',.13,.24,.10,-.10,.12,-.02,TN,r=.008);b0(m,'alu',.131,.10,.101,-.10,.12,-.02,IVO,r=.004);cy(m,'alu',.018,.022,(-.07,.24,-.02),(.8,.8,.8),n=14);T(m,'alu',[(-.15,.24,-.02),(-.145,.265,-.02),(-.105,.265,-.02),(-.10,.24,-.02)],.004,5,(.8,.8,.8),k=3)
    [lf9(m,-.10+.0*s,.105,.0312,pi/2+s*q,.032,(.24,.32,.14)) for s in(-1,1) for q in(.5,1.2)];[S(m,'matte',.0085,(-.10+x,.135+y,.0315),(.20,.24,.08),n=8,sy=1.25) for x,y in((-.012,0),(.012,.004))]
    L(m,'gloss',[(0,0),(.034,0),(.037,.006),(.037,.14),(.030,.165),(.013,.19),(.012,.23),(.015,.232),(.015,.24),(0,.24)],(.03,0,-.05),(.36,.36,.05),n=22,sm=0);cy(m,'oak',.011,.022,(.03,.236,-.05),(.9,.72,.5),n=10);L(m,'gloss',[(0,0),(.035,0),(.040,.008),(.070,.030),(.076,.042),(.073,.043),(.062,.030),(0,.012)],(.10,0,.055),IVO,n=24,sm=1);ring(m,'gloss',.0748,.0025,(.10,.0425,.055),CB9,n=24,q=5);R=np.random.default_rng(2)
    for i in range(24):t=i*2.4;d=.052*np.sqrt((i+.5)/24);S(m,'gloss',.0095,(.10+d*np.cos(t),.036+.010*(1-d/.052),.055+d*np.sin(t)),((.24,.27,.07),(.07,.04,.05),(.32,.30,.10))[R.integers(0,3)],n=7,sy=.95,sx=1.2)
    return m
def jecof():   # beaten copper tray on folding legs: a long-handled pot, four small cups, dates
    m=M();R_=.31;y=.44;CP=(.80,.44,.30)
    for q in(0,pi/2):
        for s in(-1,1):o=M();T(o,'walnut',[(s*.22,0,.03*s),(-s*.17,y-.02,.03*s)],.013,7,(1,1,1),k=1);m.merge(o,(0,0,0),ry=q+pi/4)
    ring(m,'walnut',.175,.010,(0,y-.018,0),(1,1,1),n=28,q=6);L(m,'brass',[(0,y),(R_-.02,y),(R_,y+.018),(R_+.006,y+.030),(R_-.004,y+.030),(R_-.024,y+.006),(0,y+.005)],(0,0,0),CP,n=44)
    o=M();[pol9(o,'brass',0,0,.0001*i,r,k_,c,a,k=f) for i,(r,k_,c,a,f) in enumerate(((.24,16,(.66,.33,.20),0,.86),(.17,12,CP,0,.80),(.10,8,(.66,.33,.20),pi/8,.62)))];m.merge(o,(0,y+.0055,0),rx=-pi/2);[ring(m,'brass',r,.0018,(0,y+.006,0),(.60,.30,.18),n=40,q=4) for r in(.26,.275)]
    o=M();L(o,'brass',[(0,0),(.043,0),(.047,.006),(.040,.045),(.026,.070),(.030,.088),(.040,.100),(.037,.100),(.024,.072),(0,.066)],(0,0,0),CP,n=24,sm=2);T(o,'brass',[(.034,.088,0),(.09,.108,0),(.20,.135,0)],.0052,7,(.8,.6,.35),k=3);S(o,'matte',.024,(0,.070,0),(.10,.05,.03),n=10,sy=.16);m.merge(o,(-.04,y+.006,-.05),ry=2.6)
    for i,a in enumerate((.35,1.35,-.75,2.2)):
        x,z=.165*np.sin(a),.165*np.cos(a);L(m,'gloss',[(0,0),(.022,0),(.036,.006),(.038,.009),(.020,.005),(0,.005)],(x,y+.006,z),IVO,n=18);L(m,'gloss',[(0,.006),(.014,.006),(.024,.040),(.0215,.040),(.012,.011),(0,.011)],(x,y+.006,z),IVO,n=16);S(m,'gloss',.0205,(x,y+.040,z),(.08,.04,.025),n=9,sy=.10);ring(m,'gloss',.0234,.0018,(x,y+.041,z),CB9,n=16,q=4);T(m,'gloss',[(x+.021,y+.038,z),(x+.034,y+.034,z),(x+.018,y+.020,z)],.0022,4,IVO,k=3)
    L(m,'gloss',[(0,0),(.03,0),(.055,.018),(.053,.020),(.028,.006),(0,.006)],(-.155,y+.006,.075),IVO,n=20);R=np.random.default_rng(1)
    for i in range(9):t=i*2.4;d=.030*np.sqrt((i+.5)/9);o=M();S(o,'gloss',.0095,(0,0,0),(.22,.09,.03),n=7,sx=1.8);m.merge(o,(-.155+d*np.cos(t),y+.022+.006*(i<3),.075+d*np.sin(t)),ry=R.uniform(0,3))
    return m
def jelmp():   # three globes of blown glass on brass chains from one plate
    m=M();L(m,'brass',[(0,0),(.085,0),(.080,-.018),(.02,-.030),(0,-.030)][::-1],(0,0,0),n=26)
    for i,(a,y,r,c) in enumerate(((.4,-.62,.105,(.25,.46,.95)),(2.5,-.84,.090,(.30,.80,.72)),(4.6,-1.04,.098,(1.,.74,.34)))):
        x,z=.13*np.cos(a),.13*np.sin(a);T(m,'brass',[(.05*np.cos(a),-.02,.05*np.sin(a)),(x*.9,-.12,z*.9),(x,y+r+.05,z)],.0032,5,(1,1,1),k=3);L(m,'brass',[(0,0),(.020,-.004),(.036,-.030),(.040,-.052),(0,-.05)][::-1],(x,y+r+.055,z),n=18);L(m,'shade',[(0,-r*1.10),(r*.45,-r*.98),(r*.85,-r*.55),(r,0),(r*.86,r*.50),(r*.46,r*.90),(.036,r*1.06),(0,r*1.06)],(x,y,z),c,n=26,sm=2);[ring(m,'brass',q,.0026,(x,y+h,z),(1,1,1),n=26,q=4) for q,h in((r*1.008,0),)];S(m,'brass',.010,(x,y-r*1.12,z),(1,1,1),n=8)
    return m
def jeiro():   # iron and glass lantern, six-sided, with a small domed top; hangs in a passage or a court
    m=M();n=6;P=lambda r,y:[(r*np.cos(i*2*pi/n),y,r*np.sin(i*2*pi/n)) for i in range(n)];T(m,'black',[(0,0,0),(0,-.44,0)],.0055,6,IRJ);L(m,'black',[(0,0),(.05,0),(.045,-.02),(0,-.03)][::-1],(0,0,0),IRJ,n=16);L(m,'black',[(0,-.43),(.03,-.45),(.075,-.49),(.115,-.55),(.150,-.565),(.150,-.575),(0,-.575)][::-1],(0,0,0),IRJ,n=6)
    a,b=P(.135,-.575),P(.100,-.90)
    for i in range(n):
        j=(i+1)%n;T(m,'black',[a[i],b[i]],.0060,5,IRJ);[T(m,'black',[q[i],q[j]],.006,5,IRJ) for q in(a,b)];A_,B_,C_,D_=map(np.array,(a[i],a[j],b[j],b[i]));V=np.array([A_,B_,C_,D_])*[.96,1,.96];nn=np.cross(B_-A_,D_-A_);nn/=np.linalg.norm(nn);cc=(A_+C_)/2*[1,0,1];F=np.array([[0,1,2],[0,2,3]]);F=F if nn@cc>0 else F[:,::-1];nn=nn if nn@cc>0 else -nn;m.add('shade',V,F,np.array([(0,0),(1,0),(1,1),(0,1.)]),(1.,.86,.58),np.tile(nn,(4,1)))
        M1=(A_+D_)/2+(B_-A_)*0;M2=(B_+C_)/2;T(m,'black',[tuple((A_+B_)/2),tuple((D_+C_)/2)],.003,4,IRJ);T(m,'black',[tuple(M1),tuple(M2)],.003,4,IRJ)
    L(m,'black',[(.10,-.90),(.08,-.925),(.02,-.95),(.026,-.968),(0,-.99)][::-1],(0,0,0),IRJ,n=6);return m
def jenic():   # cupboard set in a wall niche: a round head, two paneled doors below, shelves above
    m=M();W,H,D=1.10,2.05,.20;w=W-.24
    ST9b=(.92,.86,.74);b0(m,'limest',W,.10,D+.03,0,-H/2+.05,D/2,ST9b,r=.006);[b0(m,'limest',.12,H-.20-w/2+.1,D,s*(W/2-.06),-H/2+.10+(H-.20-w/2)/2-.0,D/2,ST9b,r=.004) for s in(-1,1)];ys=H/2-.12-w/2+.0;nn=11
    for i in range(nn):q=pi*(i+.5)/nn;R_=w/2+.06;o=M();b0(o,'limest',.12,pi*(w/2+.06)/nn-.004,D,0,0,0,((.92,.86,.74),(.88,.70,.60))[i%2],r=.004);m.merge(o,(R_*np.cos(q),ys+R_*np.sin(q),D/2),rz=q)
    b0(m,'plast',w,H-.22,.012,0,-.02,.008,(.95,.93,.88),r=.001);y0=-H/2+.10
    for y in(y0+.72,y0+1.06,y0+1.38):b0(m,'walnut',w-.01,.026,D-.03,0,y,D/2-.01,r=.005)
    for s in(-1,1):x=s*w/4;b0(m,'walnut',w/2-.006,.68,.024,x,y0+.355,D-.035,r=.004);inl9(m,w/2-.09,.56,x,y0+.355,D-.022,.026);S(m,'brass',.012,(s*.028,y0+.40,D-.010),(1,1,1),n=10)
    for x,c,h in((-.30,CB9,.15),(-.18,TQ9,.11),(.28,(.10,.30,.62),.17)):L(m,'gloss',[(0,0),(.030,0),(.045,h*.35),(.028,h*.75),(.020,h*.85),(.030,h),(0,h*.98)],(x,y0+1.074,.10),c,n=18,sm=2)
    for x,r in((-.24,.10),(.02,.12),(.27,.10)):o=M();plt9(o,r,0,0,0,6,C=(CB9,TQ9)[x>.1]);m.merge(o,(x,y0+.735+r,.05),rx=pi/2-.18)
    for i,(x,h) in enumerate(((-.27,.20),(-.235,.22),(-.198,.19),(-.16,.21))):b0(m,'leather',.030,h,.12,x,y0+1.394+h/2,.09,((.30,.10,.06),(.10,.18,.26),(.16,.24,.14),(.42,.26,.10))[i],r=.003)
    return m
def jebed(W=1.62):   # low bed with an inlaid headboard, striped cover
    m=M();Lh=2.08;b0(m,'walnut',W,.18,Lh-.04,0,.21,0,r=.008);[b0(m,'walnut',.07,.12,.07,s*(W/2-.06),.06,q*(Lh/2-.08),r=.01) for s in(-1,1) for q in(-1,1)];n=max(2,round(W/.5));[inl9(m,W/n-.05,.12,-W/2+W/n*(i+.5),.21,Lh/2-.019,.020) for i in range(n)]
    P=[(-W/2-.03,.10)]+[(u,.86+.22*max(0,np.cos(u/(W/2+.03)*pi/2))**.75) for u in np.linspace(-W/2-.03,W/2+.03,31)]+[(W/2+.03,.10)];z=-Lh/2;fan7(m,'walnut',P,z-.02,.05,(1,1,1));k=2 if W>1.2 else 1
    for i in range(k):inl9(m,(W-.12)/k-.03,.34,-W/2+.06+(W-.12)/k*(i+.5),.68,z+.0305,.030)
    pol9(m,'gloss',0,.955,z+.0305,.062,8,SHL,pi/8,k=.62)
    BW(m,'linen',W-.06,.20,Lh-.12,(0,.40,.02),IVO,r=.06,puff=.02,seg=.14);BW(m,'linen',W-.02,.05,1.38,(0,.505,.32),(1,1,1),r=.022,puff=.010,seg=.12);[b0(m,'linen',W-.015,.054,.022,0,.506,z_,c,r=.010) for z_,c in((-.30,IVO),(-.24,(.9,.68,.3)),(-.18,IVO),(.72,IVO),(.78,(.9,.68,.3)),(.84,IVO))]
    for i in range(2 if W>1.2 else 1):s=(i*2-1) if W>1.2 else 0;BW(m,'linen',min(.66,W-.2),.13,.40,(s*W/4,.555,-.76),IVO,r=.055,puff=.045,seg=.08);BW(m,'linen',.40,.12,.32,(s*W/4,.64,-.62),(1,1,1),r=.05,puff=.045,seg=.07,rx=-.6)
    return m
def jetbl(W=2.1,D=.92):   # long table of olive wood boards on a trestle of turned posts
    m=M();n=5;[b0(m,'oak',W,.040,D/n-.003,0,.745,-D/2+D/n*(i+.5),[q*(.94+.05*((i*7)%3)) for q in OLV],r=.006) for i in range(n)]
    for s in(-1,1):
        x=s*(W/2-.32);b0(m,'oak',.10,.07,D-.14,x,.690,0,OLV,r=.012);b0(m,'oak',.13,.07,D-.10,x,.035,0,OLV,r=.018);[L(m,'oak',[(0,0),(.052,0),(.055,.05),(.032,.09),(.050,.20),(.056,.30),(.040,.42),(.030,.48),(.048,.53),(.050,.59),(0,.59)],(x,.068,z),OLV,n=18,sm=1) for z in(-.24,.24)]
    b0(m,'oak',W-.62,.07,.045,0,.26,0,OLV,r=.010);return m
def jesid():   # small eight-sided side table, inlaid, pointed openings between the legs
    m=M();n=8;r=.23;h=.50;Q=[(r*np.sin((i+.5)*2*pi/n),r*np.cos((i+.5)*2*pi/n)) for i in range(n)]
    o=M();w=2*r*np.sin(pi/n);ap=r*np.cos(pi/n);P=[(-w/2,0),(-w/2+.028,0),(-w/2+.028,.20)]+[((-w/2+.028)*np.cos(t)*1.0,.20+.13*np.sin(t)) for t in np.linspace(.35,pi/2,5)]+[(-(-w/2+.028)*np.cos(t),.20+.13*np.sin(t)) for t in np.linspace(pi/2,.35,5)[1:]]+[(w/2-.028,.20),(w/2-.028,0),(w/2,0),(w/2,h-.02),(-w/2,h-.02)]
    fan7(o,'walnut',P,0,.014,(1,1,1));pol9(o,'gloss',0,.405,.0145,.040,8,SHL,pi/8,k=.62);[pb9(o,'gloss',.0035,h-.06,.0014,s*(w/2-.012),h/2,.0148,SHL) for s in(-1,1)];pb9(o,'gloss',w-.03,.0035,.0014,0,h-.032,.0148,SHL)
    for i in range(n):m.merge(o,((ap-.014)*np.sin(i*2*pi/n),0,(ap-.014)*np.cos(i*2*pi/n)),ry=i*2*pi/n)
    L(m,'walnut',[(0,h-.02),(r+.018,h-.02),(r+.022,h-.008),(r+.018,h+.002),(0,h+.002)],(0,0,0),n=8,sm=0);q=M();[pol9(q,'gloss' if i%2==0 else 'walnut',0,0,.0003*i,a,8,SHL if i%2==0 else (.8,.7,.6),pi/8,k=f) for i,(a,f) in enumerate(((.215,.92),(.205,.92),(.150,.62),(.105,.62),(.060,.62)))];m.merge(q,(0,h+.0025,0),rx=-pi/2);return m
def jerug(W=1.7,Lh=2.5,cs=((.42,.06,.05),(.06,.12,.24),(.86,.80,.66),(.74,.44,.10),(.10,.26,.22)),seed=0):   # flat-woven wool rug: bands of plain color, rows of diamonds and teeth, a knotted fringe
    m=M();A,B_,C_,D_,E_=cs;pb9(m,'wool',W,.008,Lh,0,.004,0,A);y=.0082;band=lambda z,w,c,h=0:pb9(m,'wool',W,.0009,w,0,y+h,z,c)
    def dia(z,r,n,c,c2=None):
        for i in range(n):
            x=-W/2+W*(i+.5)/n;V=np.array([(x-W/n*.46,y+.0016,z),(x,y+.0016,z+r),(x+W/n*.46,y+.0016,z),(x,y+.0016,z-r)]);m.add('wool',V,np.array([[0,1,2],[0,2,3]]),V[:,[0,2]],c,np.tile((0,1.,0),(4,1)))
            if c2:V=V*1.;V[:,1]+=.0006;V[:,0]=x+(V[:,0]-x)*.5;V[:,2]=z+(V[:,2]-z)*.5;m.add('wool',V,np.array([[0,1,2],[0,2,3]]),V[:,[0,2]],c2,np.tile((0,1.,0),(4,1)))
    def teeth(z,h,n,c):
        for i in range(n):x0=-W/2+W*i/n;x1=x0+W/n;V=np.array([(x0,y+.0014,z),((x0+x1)/2,y+.0014,z+h),(x1,y+.0014,z)]);m.add('wool',V,np.array([[0,1,2]] if h>0 else [[0,2,1]]),V[:,[0,2]],c,np.tile((0,1.,0),(3,1)))
    k=max(3,round(Lh/.62));l=Lh/k
    for i in range(k):
        z=-Lh/2+l*(i+.5);c=(B_,E_)[i%2];band(z,l*.44,c);dia(z,l*.19,round(W/.20),C_,A);[band(z+s*l*.25,l*.055,C_) for s in(-1,1)];[band(z+s*l*.31,l*.045,D_) for s in(-1,1)];teeth(z+l*.355,l*.075,round(W/.09),B_);teeth(z-l*.355,-l*.075,round(W/.09),B_)
    for s in(-1,1):[pb9(m,'wool',.007,.004,.06,-W/2+W*(i+.5)/round(W/.035),.003,s*(Lh/2+.03),C_) for i in range(round(W/.035))]
    return m
def jeger():   # red and pink geraniums in three old tins
    m=M();R=np.random.default_rng(14)
    for x,z,r,h,c,f in((-.20,0,.085,.20,(.30,.42,.50),(.72,.05,.05)),(.02,.03,.095,.23,(.66,.52,.16),(.86,.24,.38)),(.23,-.01,.080,.18,(.56,.20,.14),(.72,.05,.05))):
        L(m,'alu',[(0,0),(r,0),(r,h),(r-.003,h),(r-.004,h-.02),(0,h-.02)],(x,0,z),c,n=22);[ring(m,'alu',r+.001,.003,(x,y,z),[q*.8 for q in c],n=22,q=4) for y in(.012,h*.35,h*.65,h-.004)];cy(m,'soil',r-.005,.004,(x,h-.022,z),n=16)
        for i in range(24):a=i*2.4;d=.13*np.sqrt((i+.5)/24);y=h+.05+.10*R.uniform(.2,1)*(1-d/.2);b=(x+d*.5*np.cos(a),h-.01,z+d*.5*np.sin(a));e=(x+d*np.cos(a),y,z+d*np.sin(a));T(m,'leafm',[b,e],.0026,4,(.24,.36,.14),k=1);leaf(m,e,a,.35,.062,.066,((.14,.32,.09),(.19,.38,.12))[i%2],.7,'heart',4,ns=3)
        for i in range(5):
            a=i*2.5+x*9;d=.05+.06*R.random();T(m,'leafm',[(x,h,z),(x+d*np.cos(a),h+.20+.05*R.random(),z+d*np.sin(a))],.0030,4,(.26,.38,.16),k=1);cx_,cy_,cz_=x+d*np.cos(a),h+.235+.02*R.random(),z+d*np.sin(a)
            for q in range(15):t=q*2.4;u=1-1.5*(q+.5)/15;s_=np.sqrt(1-u*u);S(m,'petal',.0135,(cx_+.030*s_*np.cos(t),cy_+.026*u,cz_+.030*s_*np.sin(t)),[v*R.uniform(.85,1.1) for v in f],n=5,sy=.7)
    return m
def jepom():   # young pomegranate tree in a clay pot, hung with fruit
    m=M();L(m,'terra',[(0,0),(.17,0),(.18,.01),(.225,.32),(.245,.33),(.245,.375),(.220,.375),(.215,.34),(0,.34)],(0,0,0),(.92,.80,.70),n=30);cy(m,'soil',.214,.004,(0,.338,0),n=20);R=np.random.default_rng(9);BK=(.26,.20,.15);c=np.array([0,1.40,0])
    for k in range(3):a=k*2.1;T(m,'matte',[(.03*np.cos(a),.33,.03*np.sin(a)),(.05*np.cos(a),.65,.05*np.sin(a)),(.10*np.cos(a+.4),1.05,.10*np.sin(a+.4))],.015,6,BK,k=5)
    for i in range(38):
        a=i*2.4;u=1-1.8*(i+.5)/38;s_=np.sqrt(max(0,1-u*u));e=c+np.array([.44*s_*np.cos(a),.44*u,.44*s_*np.sin(a)])*R.uniform(.78,1.08);b=np.array([.09*np.cos(a),1.02+.12*R.random(),.09*np.sin(a)]);w=curve([tuple(b),tuple((b+e)/2+[0,.05,0]),tuple(e)],4);tube(m,'matte',w,.0045,4,BK)
        for j in range(15):t=.30+.70*(j+.5)/15;leaf(m,w[int(t*(len(w)-1))],a+j*2.4,.5-.8*R.random(),.085*(.8+.4*R.random()),.030,((.15,.33,.09),(.20,.40,.12),(.11,.26,.07))[R.integers(0,3)],.4,'oval',2,ns=2)
        if i%4==1:f=e-[0,.075,0];S(m,'gloss',.043,tuple(f),(.62,.09,.07) if i%8==1 else (.74,.26,.10),n=12);[S(m,'matte',.006,(f[0]+.010*np.cos(q),f[1]-.048,f[2]+.010*np.sin(q)),(.60,.22,.10),n=4,sy=1.8) for q in np.arange(5)*2*pi/5]
    return m
def jecat():   # a ginger cat asleep in a ring on a round cushion
    m=M();L(m,'linen',[(0,0),(.20,0),(.245,.02),(.262,.055),(.245,.088),(.20,.100),(.10,.092),(0,.090)],(0,0,0),(1,1,1),n=32,sm=2);ring(m,'linen',.262,.006,(0,.055,0),IVO,n=32,q=5);G_,G2,W_=(.62,.30,.10),(.42,.17,.05),(.88,.82,.72);y=.155
    A=np.radians(np.linspace(-35,225,14));P=[(.108*np.cos(a),y-.004*(i%2)*0,-.108*np.sin(a)*.94) for i,a in enumerate(A)];wd=np.interp(np.linspace(0,1,14),[0,.12,.35,.62,.85,1],[.050,.068,.078,.086,.090,.060]);limb(m,'teddy',P,list(wd*1.72),list(wd*1.62),G_,k=3)
    for i in range(3,12):   # darker bands over the back
        a=A[i];w=wd[i]*.862;o=M();T(o,'teddy',[(w*np.cos(t),w*.965*np.sin(t),0) for t in np.linspace(.15,2.9,9)],.0062,5,G2,k=1);m.merge(o,P[i],ry=a+0.)
    h=np.array([.115,.150,.108]);S(m,'teddy',.058,tuple(h),G_,n=18,sy=.86,sx=1.05);S(m,'teddy',.026,(h[0]-.030,h[1]-.016,h[2]+.040),W_,n=12,sy=.72);S(m,'matte',.0055,(h[0]-.040,h[1]-.004,h[2]+.063),(.55,.22,.20),n=7,sy=.8)
    for e,(x,z) in enumerate(((.040,.022),(-.028,-.030))):o=M();L(o,'teddy',[(0,.042),(.010,.026),(.021,0),(0,-.004)][::-1],(0,0,0),G_,n=8,sm=0);S(o,'matte',.010,(0,.014,.010),(.72,.42,.36),n=6,sy=1.3);m.merge(o,(h[0]+x,h[1]+.040,h[2]+z),ry=-.7,rz=(-.35,.35)[e])
    for x,z,r in((-.004,.056,-.35),(-.052,.026,-1.1)):o=M();T(o,'black',[(-.009,.002,0),(0,-.0015,.0014),(.009,.002,0)],.0013,4,(.08,.04,.03),k=3);m.merge(o,(h[0]+x,h[1]+.010,h[2]+z),ry=r)
    limb(m,'teddy',[(.040,.115,-.125),(.150,.112,-.085),(.200,.112,.0),(.190,.112,.085),(.120,.112,.165),(.040,.112,.180)],[.036,.036,.034,.032,.030,.020],None,G_,k=5);S(m,'teddy',.017,(.036,.113,.181),W_,n=8,sx=1.5);[S(m,'teddy',.021,(x,.112,z),W_,n=9,sy=.7,sx=1.5) for x,z in((.045,.140),(.010,.118))];return m
def jesol():   # water warmed by the sun: a glass-fronted panel, a white tank on a frame
    m=M();o=M();b0(o,'alu',1.0,.075,1.9,0,0,0,(.75,.76,.78),r=.008);b0(o,'gloss',.93,.004,1.83,0,.0385,0,(.02,.03,.055),r=.001);[pb9(o,'gloss',.022,.003,1.80,-.41+.0911*i,.0405,0,(.035,.05,.085)) for i in range(10)];m.merge(o,(0,.66,.10),rx=.62)
    for s in(-1,1):T(m,'alu',[(s*.47,.0,.86),(s*.47,.12,.86)],.016,6,(.6,.6,.62),k=1);T(m,'alu',[(s*.47,0,-.66),(s*.47,1.18,-.66)],.018,6,(.6,.6,.62),k=1);T(m,'alu',[(s*.47,.03,.86),(s*.47,.03,-.66)],.014,6,(.6,.6,.62),k=1);T(m,'alu',[(s*.47,.62,-.66),(s*.47,.03,.30)],.012,6,(.6,.6,.62),k=1)
    cX(m,'gloss',.25,1.16,0,1.44,-.68,(.86,.87,.88),n=32);[S(m,'gloss',.25,(s*.58,1.44,-.68),(.86,.87,.88),n=22,sx=.22) for s in(-1,1)];[b0(m,'alu',.035,.012,.46,s*.36,1.185,-.68,(.6,.6,.62)) for s in(-1,1)]
    T(m,'copperp' if 0 else 'brass',[(.50,1.22,-.63),(.60,1.44,-.62),(.66,1.44,-.68),(.60,1.44,-.68)],.013,7,(.75,.42,.28),k=4);T(m,'brass',[(-.50,.14,.86),(-.60,.12,.80),(-.60,.20,-.50),(-.46,1.0,-.68),(-.42,1.22,-.68)],.013,7,(.75,.42,.28),k=4);return m
def jelin():   # washing on a line between two posts
    m=M();W=2.4;[cy(m,'black',.020,1.86,(s*W/2,0,0),IRJ,n=12) for s in(-1,1)];[L(m,'stonef',[(0,0),(.17,0),(.18,.02),(.17,.09),(0,.09)],(s*W/2,0,0),n=20) for s in(-1,1)];[b0(m,'black',.03,.03,.40,s*W/2,1.82,0,IRJ) for s in(-1,1)]
    ln=lambda x,z:1.82-.05*(1-(2*x/W)**2)
    for z in(-.17,.17):T(m,'white',[(x,ln(x,z),z) for x in np.linspace(-W/2,W/2,9)],.0028,4,(.9,.9,.88),k=1)
    def cl(P,x,z,c,mat='linen'):g=[(x+a,ln(x,z)-.004+b) for a,b in P];fan7(m,mat,g,z-.004,.008,c);fan7(m,mat,[(-a,b) for a,b in g],0,.0004,c) if 0 else None;o=M();fan7(o,mat,[(-a,b) for a,b in g],0,.0006,c);m.merge(o,(0,0,z-.0045),ry=pi)
    sh=[(-.20,0),(-.36,-.20),(-.27,-.28),(-.20,-.19),(-.20,-.62),(.20,-.62),(.20,-.19),(.27,-.28),(.36,-.20),(.20,0),(.07,-.02),(0,-.06),(-.07,-.02)];tr=[(-.18,0),(-.21,-.86),(-.05,-.86),(0,-.34),(.05,-.86),(.21,-.86),(.18,0)];sq=lambda w,h:[(-w/2,0),(-w/2,-h),(w/2,-h),(w/2,0)]
    for P,x,z,c in((sh,-.78,.17,(.86,.88,.90)),(tr,-.18,.17,(.10,.15,.26)),(sq(.46,.80),.36,.17,(.78,.46,.20)),(sh,.84,.17,(.32,.50,.58)),(sq(.95,1.05),-.56,-.17,(.92,.90,.84)),(sq(.40,.56),.22,-.17,(.42,.56,.44)),(sq(.62,.90),.80,-.17,(.86,.80,.66))):
        cl(P,x,z,c);xs=[p[0] for p in P if p[1]>-.03];[b0(m,'oak',.012,.05,.018,x+u,ln(x+u,z)-.002,z,(.9,.7,.45),r=.002) for u in(min(xs)+.03,max(xs)-.03)]
    return m
def bs9(W,k=0,snk=0):   # kitchen cabinet: limestone slab, wood doors with a small arch, or drawers
    m=M();D=.62;H=.88;b0(m,'walnut',W-.02,.09,D-.10,0,.045,-.02,(.6,.6,.6));y1=.62 if snk else H-.04;b0(m,'walnut',W,y1-.09,D-.03,0,.09+(y1-.09)/2,-.005,r=.004);z=D/2-.02
    if snk:[b0(m,'walnut',.018,.24,D-.03,s*(W/2-.009),.72,-.005,r=.002) for s in(-1,1)];b0(m,'walnut',W-.02,.24,.018,0,.72,-D/2+.019,r=.002);[b0(m,'walnut',W/2-.31,.24,.018,s*(W/4+.155),.72,D/2-.029,r=.002) for s in(-1,1)]
    if snk:
        for s in(-1,1):b0(m,'limest',(W-.62)/2+.01,.045,D+.02,s*(W/2-(W-.62)/4),H-.022,.01,(1.05,1.0,.92),r=.008)
        b0(m,'limest',.62,.045,.09,0,H-.022,-D/2+.045,(1.05,1.0,.92),r=.006);b0(m,'limest',.62,.24,.05,0,H-.115,D/2+.012,(1.05,1.0,.92),r=.014);[b0(m,'limest',.03,.20,.46,s*.295,H-.12,.03,(1.0,.95,.88),r=.004) for s in(-1,1)];b0(m,'limest',.60,.20,.03,0,H-.12,-.20,(1.0,.95,.88),r=.004);b0(m,'limest',.60,.02,.48,0,H-.215,.03,(.96,.91,.84),r=.002)
        for i in range(5):o=M();b0(o,'limest',.030,.13,.010,0,0,0,(.92,.86,.76),r=.005);m.merge(o,((i-2)*.11,H-.115,D/2+.038),rz=pi/4 if 0 else 0)
        T(m,'brass',[(0,H-.01,-.262),(0,H+.22,-.262),(0,H+.28,-.20),(0,H+.26,-.11),(0,H+.20,-.10)],.012,9,k=5);[(cy(m,'brass',.013,.05,(s*.10,H,-.262),n=12),cX(m,'brass',.006,.07,s*.10,H+.055,-.262,n=8)) for s in(-1,1)];cX(m,'brass',.009,.20,0,H+.03,-.262,n=10)
    else:b0(m,'limest',W+.01,.045,D+.02,0,H-.022,.01,(1.05,1.0,.92),r=.010)
    n=max(1,round(W/.45));w=(W-.03)/n;top=H-.06 if not snk else H-.25
    for i in range(n):
        x=-W/2+.015+w*(i+.5)
        if k:
            for y0,y1 in((.11,.36),(.37,.62),(.63,.82)):b0(m,'walnut',w-.010,y1-y0,.020,x,(y0+y1)/2,z+.004,(.94,.94,.94),r=.004);inl9(m,w-.07,y1-y0-.06,x,(y0+y1)/2,z+.0145,.018);S(m,'brass',.012,(x,(y0+y1)/2,z+.030),n=10)
        else:
            h=top-.11;b0(m,'walnut',w-.010,h,.020,x,.11+h/2,z+.004,(.94,.94,.94),r=.004);a=w/2-.07;P=[(x-a,.17),(x+a,.17)]+[(x+a*np.cos(t),top-.06-a+a*np.sin(t)) for t in np.linspace(0,pi,11)];fan7(m,'walnut',P,z+.0135,.006,(.72,.72,.72));pol9(m,'gloss',x,.11+h*.46,z+.0205,.040,8,SHL,pi/8,k=.62);S(m,'brass',.012,(x+(w/2-.035)*(1 if i%2==0 else -1),.11+h*.62,z+.022),n=10)
    return m
def jeupr():   # open wall shelf with arches and a rail of hooks, jars and cups on it
    m=M();W,H,D=.98,.74,.25
    for x in(-W/2+.012,0,W/2-.012):b0(m,'walnut',.024,H-.12,D,x,.06,D/2,r=.004)
    for y in(-H/2+.12,.06,H/2-.012):b0(m,'walnut',W,.024,D,0,y,D/2,r=.005)
    b0(m,'walnut',W-.02,H-.13,.008,0,.06,.006,(.8,.8,.8));b0(m,'walnut',W,.07,.018,0,-H/2+.075,.012,r=.004);[T(m,'brass',[(x,-H/2+.075,.02),(x,-H/2+.068,.05),(x,-H/2+.045,.055),(x,-H/2+.035,.04)],.0035,5,k=3) for x in np.linspace(-W/2+.08,W/2-.08,6)]
    for s in(-1,1):
        x0,x1=(-W/2+.024,-.012) if s<0 else (.012,W/2-.024);c=(x0+x1)/2;r=(x1-x0)/2
        for y1 in(H/2-.024,.048):P=[(x0,y1)]+[(c-r*np.cos(t),y1-.075+.065*np.sin(t)) for t in np.linspace(0,pi,13)]+[(x1,y1)];fan7(m,'walnut',P[::-1],D-.016,.014,(1,1,1))
    R=np.random.default_rng(5)
    for i,(x,y,k) in enumerate(((-.38,.072,0),(-.26,.072,1),(-.14,.072,0),(.12,.072,1),(.24,.072,0),(.37,.072,1),(-.36,-.238,2),(-.20,-.238,2),(.17,-.238,3),(.35,-.238,3))):
        if k<2:cy(m,'gloss',.042,.12,(x,y,.12),((.62,.36,.10),(.40,.12,.06),(.72,.58,.28),(.24,.28,.12),(.80,.74,.60),(.30,.16,.10))[i%6],n=16);cy(m,'oak',.044,.022,(x,y+.12,.12),(.9,.75,.55),n=16)
        elif k==2:[L(m,'gloss',[(0,0),(.03,0),(.060,.028),(.057,.030),(.028,.006),(0,.006)],(x,y+.013*q,.13),(IVO,CB9,IVO)[q],n=18) for q in range(3)]
        else:L(m,'gloss',[(0,0),(.030,0),(.040,.03),(.042,.075),(.039,.075),(.036,.03),(0,.008)],(x,y,.13),(TQ9,CB9)[x>.3],n=18,sm=1);ring(m,'gloss',.041,.0025,(x,y+.075,.13),IVO,n=18,q=4)
    return m
def jehtr():   # round oil heater for a cold stone room, a kettle on top
    m=M();L(m,'gloss',[(0,.02),(.19,.02),(.20,.03),(.20,.15),(.19,.165),(.13,.17),(0,.17)],(0,0,0),(1,1,1),n=30);[S(m,'black',.018,(.15*np.cos(a),.018,.15*np.sin(a)),IRJ,n=8) for a in np.arange(4)*pi/2+pi/4];L(m,'black',[(.115,.17),(.12,.19),(.115,.22)],(0,0,0),IRJ,n=26);cy(m,'glow',.098,.22,(0,.20,0),(1.,.42,.12),n=24)
    for i in range(22):a=i*2*pi/22;T(m,'steel',[(.155*np.cos(a),.17,.155*np.sin(a)),(.155*np.cos(a),.50,.155*np.sin(a))],.0032,4,(.8,.8,.8),k=1)
    [ring(m,'steel',.155,.004,(0,y,0),(.8,.8,.8),n=30,q=5) for y in(.18,.27,.36,.50)];L(m,'gloss',[(.10,.43),(.165,.50),(.17,.515),(.16,.525),(0,.525)],(0,0,0),(1,1,1),n=30);T(m,'steel',[(-.165,.46,0),(-.22,.52,0),(-.19,.60,0),(0,.62,0),(.19,.60,0),(.22,.52,0),(.165,.46,0)],.005,6,(.7,.7,.7),k=5) if 0 else None
    L(m,'alu',[(0,0),(.085,0),(.092,.012),(.088,.06),(.060,.095),(.045,.10),(.040,.105),(0,.112)],(0,.527,0),(.82,.83,.84),n=26,sm=2);S(m,'black',.010,(0,.645,0),IRJ,n=8);T(m,'alu',[(.075,.565,0),(.115,.585,0),(.135,.625,0)],.010,8,(.82,.83,.84),k=4);T(m,'black',[(-.07,.61,0),(-.075,.69,0),(0,.72,0),(.075,.69,0),(.07,.61,0)],.006,6,IRJ,k=5);return m
_k='jerusalem old city middle east levant courtyard stone house'
_s='Jerusalem courtyard'
add12(_s,'Seating',[('je_div','Low divan with bolsters','sofa couch '+_k,jediv,['#8f3427','#2f4f86','#3f6b4c','#b98a3a','#6b4a78','#d8c7a6']),('je_dv2','Small low divan','loveseat sofa seat '+_k,lambda:jediv(1.15,False),['#8f3427','#2f4f86','#3f6b4c','#b98a3a','#6b4a78','#d8c7a6']),('je_sto','Low stool with a rope seat','woven straw small '+_k,jesto,['#c89a64','#4f86a6','#5f8a62','#a8483a','#f0ead8']),('je_cha','Chair with a rope seat','dining kitchen painted '+_k,jecha,['#c89a64','#4f86a6','#5f8a62','#a8483a','#f0ead8'])])
add12(_s,'Tables',[('je_tbl','Long table of olive wood','dining trestle '+_k,jetbl),('je_sid','Eight-sided table inlaid with shell','side end '+_k,jesid),('je_cof','Copper tray table with small coffees','coffee cups dates serving '+_k,jecof)])
add12(_s,'Storage',[('je_inc','Chest of drawers inlaid with shell','dresser mother of pearl '+_k,lambda:chst9(1.10,.92,.50,3,2)),('je_nst','Little chest inlaid with shell','nightstand bedside drawers '+_k,lambda:chst9(.50,.58,.40,2,1)),('je_war','Wardrobe inlaid with shell','closet armoire mirror '+_k,jewar)])
add12(_s,'Storage',[('je_nic','Arched wall cupboard in stone','niche shelves plates '+_k,jenic)],'w')
add12(_s,'Beds',[('je_bed','Low bed inlaid with shell','queen double '+_k,jebed,['#8f3427','#2f4f86','#3f6b4c','#b98a3a','#6b4a78','#d8c7a6']),('je_bd2','Single low bed inlaid with shell','twin '+_k,lambda:jebed(1.0),['#8f3427','#2f4f86','#3f6b4c','#b98a3a','#6b4a78','#d8c7a6'])])
add12(_s,'Kitchen',[('je_bs1','Kitchen cabinet with a limestone top','base cupboard '+_k,lambda:bs9(.90)),('je_bs2','Kitchen drawers with a limestone top','base cabinet '+_k,lambda:bs9(.90,1)),('je_snk','Limestone sink with a brass tap','farm basin '+_k,lambda:bs9(1.05,0,1))])
add12(_s,'Kitchen',[('je_upr','Kitchen shelf with small arches','jars cups hooks rack '+_k,jeupr)],'w')
add12(_s,'Dishes',[('je_pot','Painted pottery with blue flowers','jug bowl plates ceramic '+_k,jepot),('je_olw','Olive wood bowl and spoons','salt board kitchen '+_k,jeolw),('je_gls','Blown glass in blue and green','bottle jug bowl vase '+_k,jegls)])
add12(_s,'Food',[('je_brd','Sesame bread rings','bagel bakery tray herbs '+_k,jebrd),('je_oil','Olive oil and a dish of olives','tin bottle '+_k,jeoil),('je_spk','Sacks of chickpeas, lentils and apricots','market dried beans '+_k,jespk)])
add12(_s,'Little things',[('je_bkg','Backgammon board, open for a game','dice counters inlaid '+_k,jebkg),('je_cat','Ginger cat asleep on a cushion','pet kitten animal '+_k,jecat,['#4f86a6','#8f3427','#5f8a62','#b98a3a','#f0ead8'])])
add12(_s,'Wall art',[('je_til','Painted tiles with two birds','panel tree flowers ceramic '+_k,jetil),('je_pla','Five plates painted with flowers','pottery ceramic '+_k,jepla),('je_mir','Mirror inlaid with shell','looking glass '+_k,jemir)],'w')
add12(_s,'Rugs',[('je_rug','Flat-woven rug with diamonds','wool stripes fringe '+_k,jerug),('je_rg2','Flat-woven rug in blue and sand','wool stripes fringe diamonds '+_k,lambda:jerug(1.7,2.5,((.10,.20,.36),(.52,.40,.24),(.88,.83,.70),(.62,.24,.12),(.16,.34,.38)))),('je_run','Flat-woven runner','hall rug wool stripes fringe diamonds '+_k,lambda:jerug(.80,2.5,((.24,.30,.16),(.46,.10,.07),(.88,.82,.68),(.76,.50,.14),(.08,.16,.26))))])
add12(_s,'Lamps',[('je_lmp','Three globes of blown glass','hanging pendant chandelier '+_k,jelmp),('je_iro','Iron lantern with six panes','hanging pendant '+_k,jeiro)],'c')
add12(_s,'Heating and cooling',[('je_htr','Round oil heater with a kettle','stove paraffin kerosene '+_k,jehtr,['#3f6b5a','#2f4f86','#a8483a','#d8c7a6'])])
add12(_s,'Plants',[('je_ger','Geraniums in old tins','flowers pots red pink '+_k,jeger),('je_pom','Pomegranate tree in a clay pot','fruit '+_k,jepom)])
add12(_s,'Outdoors',[('je_lin','Washing on a line','laundry clothes drying '+_k,jelin)])
add12(_s,'Roof',[('je_sol','Water heater warmed by the sun','solar tank panel '+_k,jesol)])
LAMP.update(je_lmp=(-.80,1.7),je_iro=(-.76,1.3),je_htr=(.31,.35));KM69={**{'je_'+i:'linen' for i in 'div dv2 bed bd2 cat'.split()},'je_sto':'oak','je_cha':'oak','je_htr':'gloss'};KIT2+=KIT12[K69:]
