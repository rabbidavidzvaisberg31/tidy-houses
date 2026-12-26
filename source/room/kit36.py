"""Made for the Brooklyn brownstone of 1888 (runs in kit2's namespace, after kit35): walnut with lighter burl panels, thin gilded lines, rows of turned spindles, sunflowers, marble tops, tufted plush, gaslight. All our own drawing."""
WN6=(.33,.185,.105);BU6=(.52,.31,.16);GO6=(.84,.62,.26);MR6=(.93,.91,.87);IR6=(.07,.07,.075);IV6=(.93,.90,.82);CO6=(.80,.44,.26);SI6=(.80,.80,.80)
WD6=['#ffffff','#3a2a24','#c08a58','#8a4a30','#e9e2d2'];PL6=['#7a2f3a','#2f4a3f','#2f3d5a','#a9803e','#5d3f5e','#c9bda4','#2c2b2d'];PT6=['#ffffff','#8fae9b','#c98f8a','#7b8fa3','#c9a24f'];IR_=['#ffffff','#4f6f5a','#f2efe6','#7a3440']
bx6=bx4
def go6(m,x0,x1,y0,y1,z,t=.004):ln5(m,x0,x1,y0,y1,z,t,GO6,'brass')
def sun6(m,x,y,z,r=.045,C=GO6,mat='brass',n=12):   # a sunflower cut into the wood and gilded
    o=M();P=[];F=[]
    for i in range(n):
        a=i*2*pi/n;c,s=np.cos(a),np.sin(a);k=len(P);P+=[(r*.42*c+r*.13*s,r*.42*s-r*.13*c,0),(r*.80*c+r*.15*s,r*.80*s-r*.15*c,0),(r*c,r*s,0),(r*.80*c-r*.15*s,r*.80*s+r*.15*c,0),(r*.42*c-r*.13*s,r*.42*s+r*.13*c,0)];F+=[[k,k+1,k+2],[k,k+2,k+3],[k,k+3,k+4]]
    P=np.array(P)+[x,y,z];m.add(mat,P,np.array(F),P[:,:2],C,np.tile((0,0,1.),(len(P),1)));cy(m,mat,r*.32,.002,(x,y,z),C,rx=pi/2,n=16)
SPN=[(0,0),(.9,0),(.9,.08),(.45,.12),(.45,.20),(1.,.34),(.62,.50),(1.,.66),(.45,.80),(.45,.88),(.9,.92),(.9,1),(0,1)];SPS=[(.9,0),(.9,.08),(.45,.14),(1.,.34),(.62,.50),(1.,.66),(.45,.86),(.9,.92),(.9,1)]
def spn6(m,x0,x1,y,h,z,n,r=.010,C=WN6,ax='x',mat='walnut'):   # a row of small turned spindles between two bars
    for i in range(n):u=x0+(x1-x0)*(i+.5)/n;L(m,mat,[(a*r,b*h) for a,b in SPS],(u,y,z) if ax=='x' else (z,y,u),C,n=6,fl=False)
def leg6(m,x,z,h,r=.030,y=0,C=WN6,mat='walnut'):L(m,mat,[(0,0),(r*.55,0),(r*.60,.03*h),(r*.95,.07*h),(r*.62,.12*h),(r*.70,.16*h),(r*1.0,.60*h),(r*.70,.66*h),(r*1.15,.72*h),(r*.80,.78*h),(r*1.1,.82*h),(r*1.1,h),(0,h)],(x,y,z),C,n=12)
def crs6(m,w,y,z,h=.12,t=.030,C=WN6,mat='walnut',sf=True):   # a crest: stepped sides, a point in the middle, a sunflower
    upr(m,mat,np.array([(-w/2,y),(w/2,y),(w/2,y+h*.30),(w*.36,y+h*.30),(w*.30,y+h*.55),(w*.16,y+h*.60),(w*.10,y+h*.85),(0,y+h),(-w*.10,y+h*.85),(-w*.16,y+h*.60),(-w*.30,y+h*.55),(-w*.36,y+h*.30),(-w/2,y+h*.30)]),z-t/2,t,C,.004)
    if sf:sun6(m,0,y+h*.45,z+t/2+.0012,h*.30);[pbx(m,'brass',w*.20,.004,.0015,(s*w*.27,y+h*.17,z+t/2+.0008),GO6) for s in(-1,1)]
def fb6(m,mat,w,h,d,x,y,z,C=(1,1,1)):pbx(m,mat,w,h,d,(x,y+h/2,z),C)   # the leanest box, y is the under side
def pan6(m,w,h,x,y,z,C=WN6,k=0,mat='walnut'):   # a drawer or door: walnut, a burl panel, gilded line, a drop pull; k: handle at the side
    bx6(m,mat,w-.006,h-.006,.020,x,y+.003,z,C);i=min(.040,w*.14,h*.20);fb6(m,mat,w-2*i,h-2*i,.008,x,y+i,z+.012,BU6 if C==WN6 else C);go6(m,x-w/2+i*.55,x+w/2-i*.55,y+i*.55,y+h-i*.55,z+.0108,.0035)
    if k:kx=x+k*(w/2-i*.55);bx6(m,'brass',.018,.055,.006,kx,y+h*.50,z+.014,GO6);S(m,'brass',.010,(kx,y+h*.50+.028,z+.026),GO6,n=10)
    else:
        for q in((0,) if w<.45 else (-.27,.27)):bx6(m,'brass',.050,.016,.004,x+q*w,y+h/2+.004,z+.018,GO6);T(m,'brass',[(x+q*w-.020,y+h/2+.010,z+.022),(x+q*w-.016,y+h/2-.016,z+.030),(x+q*w+.016,y+h/2-.016,z+.030),(x+q*w+.020,y+h/2+.010,z+.022)],.0028,6,GO6,k=3)
def tuf6(m,w,h,at,rx=0,nx=4,ny=3,d=.09,mat='linen'):   # buttoned plush
    o=M();cush(o,w,h,d,(0,0,0),mat,puff=.022)
    for j in range(ny):
        for i in range(nx-(j%2)):S(o,mat,.011,(-w/2+w*(i+.5+(j%2)*.5)/nx,-h/2+h*(j+.5)/ny,d/2+.012),(.92,.92,.92),n=6)
    m.merge(o,at,rx=rx)
def top6(m,w,d,y,x=0,z=0,t=.026,C=MR6):bx6(m,'marbt',w,t,d,x,y,z,C,r=.007)
# ---------- seats
def bschr(n=1,arm=0,tri=0):   # parlor chairs and sofas: turned front legs, tufted backs in open frames with a crest
    w=(.56 if not arm else .68) if n==1 else .60*n+.14;d=.62;m=M();h=.40
    [leg6(m,s*(w/2-.045),d/2-.05,.27,.034) for s in(-1,1)];n>1 and leg6(m,0,d/2-.05,.27,.034);[bx6(m,'walnut',.045,.27,.045,s*(w/2-.05),0,-d/2+.04,WN6) for s in(-1,1)]
    bx6(m,'walnut',w,.075,d,0,.255,0,WN6);go6(m,-w/2+.03,w/2-.03,.275,.310,d/2+.0012,.0035);cush(m,w-.03,.14,d-.04,(0,.375,.01),'linen',puff=.035)
    o=M();ps=[-w/2+w*(i+.5)/n for i in range(n)];bw=w/n
    for i,x in enumerate(ps):
        H=.62 if not(tri and i==n//2) else .74;q=M();[bx6(q,'walnut',.045,H,.040,s*(bw/2-.030),0,0,WN6) for s in(-1,1)];[S(q,'walnut',.026,(s*(bw/2-.030),H+.012,0),WN6,n=12) for s in(-1,1)];bx6(q,'walnut',bw-.10,.05,.032,0,H-.075,0,WN6);bx6(q,'walnut',bw-.10,.04,.030,0,.06,0,WN6);spn6(q,-bw/2+.07,bw/2-.07,H-.155,.08,0,max(5,round(bw/.07)),.009)
        crs6(q,bw-.08,H-.028,0,.13);bx6(q,'walnut',bw-.10,.026,.030,0,H-.180,0,WN6);tuf6(q,bw-.12,H-.30,(0,.10+(H-.30)/2,.012),nx=4 if bw>.55 else 3,ny=3,d=.075);bx6(q,'linen',bw-.12,H-.30,.012,0,.10,-.022,(1,1,1));o.merge(q,(x,0,0))
    m.merge(o,(0,.31,-d/2+.045),rx=-.13)
    if arm or n>1:
        for s in(-1,1):x=s*(w/2-.03);bx6(m,'walnut',.050,.030,d-.10,x,.615,.0,WN6,r=.01);cush(m,.056,.035,.26,(x,.655,.03),'linen',puff=.012);L(m,'walnut',[(a*.022,b*.20) for a,b in SPN],(x,.415,d/2-.075),WN6,n=10);spn6(m,-d/2+.14,d/2-.12,.415,.20,x,5,.009,ax='z');[bx6(m,'walnut',.04,.09,.04,x,.325,d/2-.075,WN6)]
    return m
def bsrok():   # a rocker that swings on springs above a fixed base
    m=M();w,d=.62,.66
    for s in(-1,1):bx6(m,'walnut',.050,.055,d+.12,s*(w/2-.03),.02,0,WN6,r=.015);[bx6(m,'walnut',.06,.02,.07,s*(w/2-.03),0,z,WN6) for z in(-d/2,d/2)];T(m,'walnut',[(s*(w/2-.03),.145,-d/2-.02),(s*(w/2-.03),.105,0),(s*(w/2-.03),.145,d/2+.02)],.024,10,WN6,k=6);[T(m,'black',[(s*(w/2-.03)+.012*np.cos(a),.075+.030*a/9,z+.012*np.sin(a)) for a in np.linspace(0,9*1.0,26)],.0035,5,IR6) for z in(-.10,.10)]
    spn6(m,-w/2+.06,w/2-.06,.035,.0301,d/2+.02,1,.01) if 0 else None;bx6(m,'walnut',w-.06,.04,.04,0,.03,d/2-.02,WN6);bx6(m,'walnut',w-.06,.04,.04,0,.03,-d/2+.02,WN6);o=bschr(1,1);q=M();q.merge(o,(0,0,0));m.merge(q,(0,.10,0),rx=-.05);return m
def bsdin():   # dining chair: caned seat, a back of spindles and a crest with cut lines
    m=M();w,d=.46,.44;[leg6(m,s*(w/2-.03),d/2-.03,.43,.024) for s in(-1,1)];[T(m,'walnut',[(s*(w/2-.03),0,-d/2-.02),(s*(w/2-.03),.44,-d/2+.03),(s*(w/2-.035),.96,-d/2-.05)],.017,8,WN6,k=5) for s in(-1,1)];bx6(m,'walnut',w,.045,d,0,.43,0,WN6);bx6(m,'rattan',w-.09,.006,d-.09,0,.473,0,(.95,.82,.60))
    o=M();bx6(o,'walnut',w-.07,.035,.022,0,.16,0,WN6);bx6(o,'walnut',w-.07,.030,.022,0,.32,0,WN6);spn6(o,-w/2+.06,w/2-.06,.195,.125,0,7,.009);bx6(o,'walnut',w-.04,.10,.026,0,.42,0,WN6);crs6(o,w-.04,.515,0,.07,.026);go6(o,-w/2+.06,w/2-.06,.44,.50,.0142,.0035);m.merge(o,(0,.42,-d/2+.030),rx=-.13);[T(m,'walnut',[(-w/2+.03,y,d/2-.03),(w/2-.03,y,d/2-.03)],.009,7,WN6) for y in(.16,.24)];[T(m,'walnut',[(s*(w/2-.03),.20,d/2-.03),(s*(w/2-.03),.20,-d/2)],.009,7,WN6) for s in(-1,1)];return m
def bsbor():   # a round tufted seat for the middle of a hall, with a fern on top
    m=M();R=.62;L(m,'walnut',[(0,0),(R-.04,0),(R-.03,.05),(R-.06,.08),(0,.08)],(0,0,0),WN6,n=40);L(m,'linen',[(0,.08),(R-.02,.08),(R,.16),(R,.34),(R-.03,.41),(R-.12,.445),(.30,.44),(.27,.60),(.21,.86),(.20,.90),(0,.90)],(0,0,0),(1,1,1),n=44);L(m,'walnut',[(0,.89),(.235,.89),(.245,.915),(.225,.94),(0,.94)],(0,0,0),WN6,n=36)
    for j,(r,y) in enumerate(((.262,.66),(.232,.78))):[S(m,'linen',.012,(r*np.cos(a),y,r*np.sin(a)),(.9,.9,.9),n=8) for a in(np.arange(14)+.5*(j%2))*2*pi/14]
    T(m,'linen',[((R+.002)*np.cos(a),.095,(R+.002)*np.sin(a)) for a in np.linspace(0,2*pi,49)],.010,7,(.80,.72,.55));[T(m,'linen',[((R+.006)*np.cos(a),.09,(R+.006)*np.sin(a)),((R+.006)*np.cos(a),.02,(R+.006)*np.sin(a))],.0045,5,(.80,.72,.55)) for a in np.arange(72)*2*pi/72]
    L(m,'brass',[(0,.94),(.09,.94),(.12,.99),(.135,1.06),(.128,1.06),(.10,.99),(0,.98)],(0,0,0),GO6,n=28);g=rnd(4)
    for i in range(34):
        a=i*2.4;r=.16+.20*g.rand();q=[(.03*np.cos(a),1.04,.03*np.sin(a)),(r*.6*np.cos(a),1.22+.08*g.rand(),r*.6*np.sin(a)),(r*1.25*np.cos(a),1.12+.10*g.rand(),r*1.25*np.sin(a))];c=curve(q,5);T(m,'matte',c,.0022,4,(.17,.30,.10));[leaf(m,p,a+s*1.25,.15,.075*(1-.5*t),.026,(.16,.33,.11),.2,'oval',2,ns=1) for t,p in zip(np.linspace(0,1,len(c)),c) for s in(-1,1) if t>.15]
    return m
def bshal():   # hall settle with a lid, high spindled back
    m=M();w,d=1.16,.44;bx6(m,'walnut',w,.36,d,0,.06,0,WN6);[pan6(m,.50,.26,s*.27,.10,d/2+.002) for s in(-1,1)];bx6(m,'walnut',w+.04,.026,d+.03,0,.42,.01,WN6,r=.008);cush(m,w-.12,.06,d-.08,(0,.475,.02),'linen',puff=.012);[bx6(m,'walnut',.055,1.25,.055,s*(w/2-.028),0,-d/2+.028,WN6) for s in(-1,1)];[S(m,'walnut',.034,(s*(w/2-.028),1.28,-d/2+.028),WN6,n=14) for s in(-1,1)]
    for y in(.62,.94,1.10):bx6(m,'walnut',w-.10,.045,.034,0,y,-d/2+.028,WN6)
    spn6(m,-w/2+.07,w/2-.07,.985,.115,-d/2+.028,15,.010);[pan6(m,.33,.27,x,.667,-d/2+.024,k=0) if 0 else (bx6(m,'walnut',.32,.27,.018,x,.665,-d/2+.028,BU6),go6(m,x-.13,x+.13,.695,.905,-d/2+.0388),sun6(m,x,.80,-d/2+.0392,.06)) for x in(-.345,0,.345)];crs6(m,w-.12,1.145,-d/2+.028,.17,.034)
    for s in(-1,1):bx6(m,'walnut',.05,.032,d-.04,s*(w/2-.03),.70,.0,WN6,r=.01);L(m,'walnut',[(a*.022,b*.26) for a,b in SPN],(s*(w/2-.03),.44,d/2-.06),WN6,n=10)
    return m
# ---------- tables
def bsctr(w=.92,d=.66):   # center table: marble top with cut corners, four turned columns on a cross foot
    m=M();h=.74;k=.13;Q=lambda s:np.array([(-w/2+k,-d/2),(w/2-k,-d/2),(w/2,-d/2+k),(w/2,d/2-k),(w/2-k,d/2),(-w/2+k,d/2),(-w/2,d/2-k),(-w/2,-d/2+k)])*s;slab(m,'marbt',Q(1),h-.026,.026,MR6,.006);slab(m,'walnut',Q(.90),h-.115,.088,WN6,.004);[sun6(m,x,h-.07,d*.45+.0012,.032) for x in(-.22,0,.22)];[pbx(m,'brass',.12,.003,.0015,(x,h-.07,d*.45+.0008),GO6) for x in(-.11,.11)]
    for a in range(4):c,s=np.cos(a*pi/2+pi/4),np.sin(a*pi/2+pi/4);leg6(m,.13*c,.13*s,.42,.030,.20);T(m,'walnut',[(.05*c,.18,.05*s),(.24*c,.16,.24*s),(.38*c,.05,.31*s),(.40*c,.02,.32*s)],.030,8,WN6,k=5)
    L(m,'walnut',[(0,0),(.05,.0),(.06,.05),(.10,.08),(.10,.12),(0,.12)],(0,.10,0),WN6,n=20);L(m,'walnut',[(0,0),(.035,0),(.045,.05),(.02,.10),(.0,.14)],(0,.22,0),WN6,n=16);return m
def bsdtb(w=2.05,d=1.12):   # dining table that pulls apart for leaves, on five fat legs
    m=M();h=.76;bx6(m,'walnut',w,.030,d,0,h-.030,0,WN6,r=.010);bx6(m,'walnut',w-.10,.085,d-.10,0,h-.115,0,WN6);[pbx(m,'black',.0025,.0315,d+.001,(x,h-.0148,0),(.12,.07,.04)) for x in(-.32,0,.32)];[go6(m,x-.26,x+.26,h-.095,h-.050,d/2-.049) for x in(-.65,0,.65)];[leg6(m,x,z,h-.115,.058) for x in(-w/2+.12,w/2-.12) for z in(-d/2+.12,d/2-.12)];leg6(m,0,0,h-.115,.062);return m
def bsstb():m=M();w,h=.42,.70;bx6(m,'walnut',w,.022,w,0,h-.022,0,WN6,r=.006);bx6(m,'walnut',w-.06,.05,w-.06,0,h-.072,0,WN6);[leg6(m,a*(w/2-.05),b*(w/2-.05),h-.07,.017) for a in(-1,1) for b in(-1,1)];bx6(m,'walnut',w-.08,.016,w-.08,0,.20,0,WN6);[spn6(m,-w/2+.07,w/2-.07,.216,.06,s*(w/2-.05),6,.007) for s in(-1,1)];[bx6(m,'walnut',w-.10,.012,.014,0,.276,s*(w/2-.05),WN6) for s in(-1,1)];return m
def bslib():   # library table, leather top, two drawers
    m=M();w,d,h=1.45,.78,.76;bx6(m,'walnut',w,.032,d,0,h-.032,0,WN6,r=.010);bx6(m,'linen',w-.14,.004,d-.14,0,h,0,(1,1,1));go6_=[pbx(m,'brass',*s,(x,h+.0045,z),GO6) for s,x,z in(((w-.16,.0015,.004),0,(d-.16)/2),((w-.16,.0015,.004),0,-(d-.16)/2),((.004,.0015,d-.16),(w-.16)/2,0),((.004,.0015,d-.16),-(w-.16)/2,0))];bx6(m,'walnut',w-.08,.13,d-.08,0,h-.162,0,WN6);[pan6(m,.60,.115,s*.33,h-.156,d/2-.040) for s in(-1,1)]
    for s in(-1,1):[leg6(m,s*(w/2-.14),z,h-.24,.036,.08) for z in(-.24,.24)];bx6(m,'walnut',.10,.08,d-.02,s*(w/2-.14),0,0,WN6,r=.02);spn6(m,-.17,.17,.08,h-.24,s*(w/2-.14),3,.020,ax='z')
    bx6(m,'walnut',w-.28,.05,.06,0,.10,0,WN6);return m
def bsdsk():   # a roll-front desk with drawers and pigeonholes
    m=M();w,d=1.32,.74
    for s in(-1,1):bx6(m,'walnut',.40,.70,d-.04,s*(w/2-.20),.04,0,WN6);[pan6(m,.36,.205,s*(w/2-.20),.075+.215*j,d/2-.018) for j in range(3)];bx6(m,'walnut',.42,.05,d-.02,s*(w/2-.20),0,0,WN6)
    pan6(m,.50,.11,0,.62,d/2-.018);bx6(m,'walnut',w-.80,.13,d-.06,0,.61,-.01,WN6);bx6(m,'walnut',w+.03,.030,d+.02,0,.74,0,WN6,r=.008);bx6(m,'linen',w-.20,.003,.34,0,.770,.16,(1,1,1));z0=-d/2
    for s in(-1,1):upr_=np.array([(z0,.77),(d/2-.14,.77),(d/2-.16,.85),(d/2-.24,.95),(d/2-.36,1.05),(z0+.22,1.12),(z0,1.12)]);o=M();upr(o,'walnut',np.c_[-upr_[:,0],upr_[:,1]],-.016,.032,WN6,.003);m.merge(o,(s*(w/2-.02),0,0),ry=pi/2)
    bx6(m,'walnut',w,.024,.26,0,1.12,z0+.12,WN6);bx6(m,'walnut',w-.05,.34,.014,0,.775,z0+.01,WN6);bx6(m,'walnut',w-.06,.014,.22,0,.90,z0+.12,WN6);bx6(m,'walnut',w-.06,.014,.22,0,1.01,z0+.12,WN6);[pbx(m,'walnut',.010,.34,.215,(-w/2+.05+(w-.1)*i/8,.945,z0+.12),WN6) for i in range(1,8)]
    c=curve([(0,1.125,z0+.26),(0,1.09,z0+.33),(0,1.055,z0+.40)],4);[T(m,'walnut',[(-w/2+.04,p[1],p[2]),(w/2-.04,p[1],p[2])],.012,7,BU6) for p in c];g=rnd(5);[pbx(m,'paper',.10,.055,.12,(-w/2+.05+(w-.1)*(i+.5)/8,.815+.115*j,z0+.12),(.90,.85,.72)) for i in range(8) for j in range(3) if g.rand()<.45];crs6(m,w*.6,1.144,z0+.05,.12);return m
def bsnst():m=M();w,d,h=.44,.40,.74;bx6(m,'walnut',w,h-.08,d,0,.05,0,WN6);bx6(m,'walnut',w+.02,.05,d+.02,0,0,0,WN6);pan6(m,w-.04,.14,0,h-.18,d/2+.002);pan6(m,w-.04,.46,0,.075,d/2+.002,k=1);sun6(m,0,.31,d/2+.0145,.07);top6(m,w+.04,d+.03,h-.030);bx6(m,'marbt',w+.02,.11,.018,0,h-.004,-d/2,MR6);return m
# ---------- cases
def bsbuf():   # sideboard: marble, mirror, little shelves on spindles, a high crest
    m=M();w,d=1.62,.54;bx6(m,'walnut',w,.82,d,0,.06,0,WN6);bx6(m,'walnut',w+.03,.06,d+.03,0,0,.0,WN6);[pan6(m,w/3-.03,.15,x,.70,d/2+.002) for x in(-w/3,0,w/3)];[(pan6(m,w/3-.03,.58,x,.095,d/2+.002,k=k),sun6(m,x,.385,d/2+.0145,.10)) for x,k in((-w/3,1),(0,1),(w/3,-1))];[bx6(m,'walnut',.030,.80,.014,x,.07,d/2+.004,WN6) for x in(-w/6,w/6)];top6(m,w+.05,d+.04,.88,t=.028);z=-d/2+.03
    bx6(m,'walnut',w-.04,1.02,.035,0,.905,z,WN6);bx6(m,'mirror',.84,.78,.006,0,.955,z+.020,(1,1,1));go6(m,-.45,.45,.925,1.765,z+.0185,.006)
    for s in(-1,1):
        for y in(1.24,1.56):bx6(m,'walnut',.30,.020,.20,s*.62,y,z+.10,WN6,r=.006);L(m,'walnut',[(a*.016,b*(.30 if y<1.3 else .30)) for a,b in SPN],(s*.755,y-.31,z+.185),WN6,n=9);spn6(m,s*.62-.13,s*.62+.13,y+.02,.045,z+.19,6,.006);bx6(m,'walnut',.28,.010,.012,s*.62,y+.065,z+.19,WN6)
        L(m,'walnut',[(a*.026,b*.90) for a,b in SPN],(s*.47,.91,z+.035),WN6,n=10)
    bx6(m,'walnut',w+.02,.06,.13,0,1.90,z+.04,WN6);[bx6(m,'walnut',.035,.035,.05,x,1.865,z+.05,WN6) for x in np.linspace(-w/2+.05,w/2-.05,17)];crs6(m,w*.72,1.96,z+.03,.26,.036);[S(m,'walnut',.036,(s*(w/2-.03),1.99,z+.05),WN6,n=14) for s in(-1,1)];return m
def bsbks():   # bookcase with two glass doors over two drawers
    m=M();w,d,h=1.26,.42,2.18;[bx6(m,'walnut',.030,h,d,s*(w/2-.015),0,0,WN6) for s in(-1,1)];bx6(m,'walnut',w-.05,h,.014,0,0,-d/2+.007,WN6);bx6(m,'walnut',w-.02,.10,d-.02,0,0,0,WN6);[bx6(m,'walnut',w-.055,.020,d-.05,0,y,-.01,WN6) for y in(.40,.80,1.18,1.56,1.94)];bx6(m,'walnut',w-.05,.25,d-.03,0,.12,0,WN6);[pan6(m,w/2-.03,.235,s*w/4,.13,d/2+.002) for s in(-1,1)]
    for s in(-1,1):
        x=s*(w/4-.003);W=w/2-.03;[bx6(m,'walnut',.055,1.56,.022,x+q*(W/2-.0275),.40,d/2+.0,WN6) for q in(-1,1)];[bx6(m,'walnut',W-.10,hh,.022,x,y,d/2,WN6) for y,hh in((.40,.07),(1.87,.09))];pbx(m,'clear',W-.11,1.40,.004,(x,1.17,d/2),(1,1,1));spn6(m,x-W/2+.07,x+W/2-.07,1.775,.095,d/2,7,.007);bx6(m,'walnut',W-.10,.018,.018,x,1.757,d/2,WN6);sun6(m,x,1.915,d/2+.0125,.030);bx6(m,'brass',.016,.05,.006,x-s*(W/2-.028),1.10,d/2+.013,GO6)
    bx6(m,'walnut',w+.08,.05,d+.06,0,2.00,.01,WN6);bx6(m,'walnut',w,.12,d,0,2.05,0,WN6);[sun6(m,xx,2.11,d/2+.0012,.036) for xx in(-.42,-.21,0,.21,.42)];bx6(m,'walnut',w+.12,.035,d+.09,0,2.17,.015,WN6);crs6(m,w*.7,2.205,d/2-.06,.17);return m
def bsete():   # a tall whatnot of shelves and spindles for a corner or a wall
    m=M();w,d=.78,.34;ys=(.10,.46,.82,1.16,1.46)
    for i,y in enumerate(ys):
        k=1-.055*i;bx6(m,'walnut',w*k,.020,d*k,0,y,0,WN6,r=.006);[bx6(m,'walnut',.03,.04,.012,q,y-.034,d*k/2-.02,WN6) for q in(-w*k/2+.06,0,w*k/2-.06)]
        if i<4:H=ys[i+1]-y-.02;[L(m,'walnut',[(a*.016,b*H) for a,b in SPN],(s*(w*k/2-.05),y+.02,z*(d*k/2-.04)),WN6,n=9) for s in(-1,1) for z in(-1,1)]
        i>0 and (spn6(m,-w*k/2+.07,w*k/2-.07,y+.02,.045,-d*k/2+.02,9,.006),bx6(m,'walnut',w*k-.09,.010,.012,0,y+.065,-d*k/2+.02,WN6))
    [L(m,'walnut',[(0,0),(.016,0),(.024,.04),(.016,.08),(.018,.10),(0,.10)],(s*(w/2-.05),0,z*(d/2-.04)),WN6,n=10) for s in(-1,1) for z in(-1,1)];crs6(m,w*.62,1.48,-d*.38,.16,.022);return m
def bswdr():   # wardrobe with a long mirror in each door
    m=M();w,d,h=1.36,.58,2.20;bx6(m,'walnut',w,h-.14,d,0,.10,0,WN6);bx6(m,'walnut',w+.03,.10,d+.03,0,0,0,WN6)
    for s in(-1,1):x=s*(w/4-.004);W=w/2-.03;bx6(m,'walnut',W,1.56,.024,x,.42,d/2+.010,WN6);bx6(m,'mirror',W-.16,1.24,.006,x,.56,d/2+.022,(1,1,1));go6(m,x-W/2+.055,x+W/2-.055,.53,1.83,d/2+.0232,.005);sun6(m,x,1.905,d/2+.0234,.045);bx6(m,'brass',.018,.06,.008,x-s*(W/2-.028),1.10,d/2+.024,GO6);pan6(m,W,.28,x,.125,d/2+.010)
    for x in(-w/2+.02,0,w/2-.02):L(m,'walnut',[(a*.020,b*1.54) for a,b in SPN],(x,.43,d/2+.020),WN6,n=9)
    bx6(m,'walnut',w+.06,.05,d+.05,0,h-.14,.01,WN6);bx6(m,'walnut',w,.10,d,0,h-.09,0,WN6);bx6(m,'walnut',w+.10,.035,d+.08,0,h+.01,.015,WN6);crs6(m,w*.72,h+.045,d/2-.05,.24,.036);return m
def bsdrs():   # dresser: drawers, marble, a tall mirror with candle shelves
    m=M();w,d=1.16,.50;bx6(m,'walnut',w,.74,d,0,.06,0,WN6);bx6(m,'walnut',w+.03,.06,d+.03,0,0,0,WN6);[pan6(m,w-.04,.215,0,.085+.225*j,d/2+.002) for j in range(3)];top6(m,w+.04,d+.03,.80);z=-d/2+.03
    for s in(-1,1):bx6(m,'walnut',.24,.15,d-.10,s*(w/2-.13),.826,-.03,WN6);pan6(m,.22,.13,s*(w/2-.13),.836,d/2-.078);top6(m,.27,d-.07,.976,s*(w/2-.13),-.03,.020);L(m,'walnut',[(a*.022,b*1.10) for a,b in SPN],(s*.34,.85,z+.02),WN6,n=10);bx6(m,'walnut',.15,.016,.13,s*.44,1.50,z+.05,WN6,r=.005);bx6(m,'walnut',.02,.10,.09,s*.44,1.40,z+.03,WN6)
    bx6(m,'walnut',.70,1.24,.030,0,.83,z,WN6);bx6(m,'mirror',.54,1.02,.006,0,.90,z+.017,(1,1,1));go6(m,-.30,.30,.875,1.945,z+.0162,.005);bx6(m,'walnut',.84,.05,.09,0,2.05,z+.02,WN6);crs6(m,.74,2.10,z+.01,.22,.034);[S(m,'walnut',.028,(s*.38,2.12,z+.02),WN6,n=12) for s in(-1,1)];return m
def bstre():   # hall stand: a mirror, pegs for hats, a marble shelf, arms and pans for umbrellas
    m=M();w,d=1.06,.36;z=-d/2+.03;[bx6(m,'walnut',.06,2.10,.045,s*(w/2-.03),0,z,WN6) for s in(-1,1)];[S(m,'walnut',.036,(s*(w/2-.03),2.13,z),WN6,n=14) for s in(-1,1)];bx6(m,'walnut',.52,1.96,.030,0,.10,z,WN6);bx6(m,'mirror',.42,.92,.006,0,.96,z+.017,(1,1,1));go6(m,-.235,.235,.935,1.905,z+.0162,.005)
    for y in(.86,1.30,1.94):bx6(m,'walnut',w-.10,.05,.032,0,y,z,WN6)
    for s in(-1,1):spn6(m,min(s*.27,s*.46),max(s*.27,s*.46),1.35,.59,z,3,.013);spn6(m,min(s*.27,s*.46),max(s*.27,s*.46),.91,.39,z,3,.013);[(T(m,'brass',[(s*x,y,z+.02),(s*x,y+.01,z+.13),(s*x,y+.05,z+.155)],.007,7,GO6,k=4),S(m,'brass',.014,(s*x,y+.055,z+.156),GO6,n=10)) for x,y in((.365,1.325),(.365,1.965),(.49,1.66))]
    for s in(-1,1):T(m,'walnut',[(s*(w/2-.03),.72,z),(s*(w/2-.03),.74,d/2-.06),(s*(w/2-.03),.66,d/2-.02),(s*(w/2-.03),.60,d/2-.03)],.018,8,WN6,k=5);T(m,'walnut',[(s*(w/2-.03),.61,d/2-.03),(s*.28,.61,d/2-.03)],.012,8,WN6);bx6(m,'black',.27,.030,.20,s*(w/2-.17),.05,.03,IR6);bx6(m,'walnut',.29,.05,.23,s*(w/2-.17),0,.03,WN6)
    bx6(m,'walnut',.50,.14,.28,0,.58,z+.15,WN6);pan6(m,.46,.12,0,.59,z+.292);top6(m,.56,.32,.72,0,z+.155,.024);[leg6(m,s*.20,z+.25,.58,.022) for s in(-1,1)];crs6(m,w*.86,1.99,z+.005,.30,.036);return m
def bsmus():m=M();w,d,h=.56,.38,1.02;bx6(m,'walnut',w,h-.14,d,0,.12,0,WN6);[leg6(m,a*(w/2-.03),b*(d/2-.03),.12,.022) for a in(-1,1) for b in(-1,1)];pan6(m,w-.05,h-.36,0,.15,d/2+.002,k=1);sun6(m,0,.52,d/2+.0145,.085);[pbx(m,'brass',.004,.26,.0015,(0,.33,d/2+.0142),GO6)];[leaf(m,(0,.34+.05*i,d/2+.016),0,0,.07,.022,GO6,.0,'oval',2,ns=1,rx=0) for i in()];pan6(m,w-.05,.12,0,h-.17,d/2+.002);bx6(m,'walnut',w+.05,.026,d+.04,0,h-.02,0,WN6,r=.006);spn6(m,-w/2+.04,w/2-.04,h+.006,.07,-d/2+.03,8,.008);bx6(m,'walnut',w-.02,.016,.020,0,h+.076,-d/2+.03,WN6);return m
# ---------- beds
def bsbed(w=1.60):   # tall headboard with a deep crest, burl panels
    m=M();l=2.05;hb=M();H=1.72;bx6(hb,'walnut',w+.06,H,.05,0,0,0,WN6);n=3 if w>1.2 else 2;pw=(w-.10)/n;[(bx6(hb,'walnut',pw-.08,.62,.012,-w/2+.05+pw*(i+.5),.88,.030,BU6),go6(hb,-w/2+.05+pw*i+.025,-w/2+.05+pw*(i+1)-.025,.855,1.525,.0262,.005),sun6(hb,-w/2+.05+pw*(i+.5),1.19,.0375,.10)) for i in range(n)];spn6(hb,-w/2+.06,w/2-.06,1.555,.11,.030,round(w/.085),.009);bx6(hb,'walnut',w+.02,.018,.035,0,1.665,.025,WN6);bx6(hb,'walnut',w+.16,.055,.12,0,H,.01,WN6);[bx6(hb,'walnut',.10,H+.02,.08,s*(w/2+.03),0,0,WN6) for s in(-1,1)];crs6(hb,w*.80,H+.055,.01,.34,.040);[L(hb,'walnut',[(0,0),(.04,0),(.03,.04),(.05,.09),(.02,.14),(0,.20)],(s*(w/2+.03),H+.055,.01),WN6,n=14) for s in(-1,1)];m.merge(hb,(0,0,-l/2-.03))
    fb=M();bx6(fb,'walnut',w+.06,.72,.05,0,0,0,WN6);[(bx6(fb,'walnut',pw-.08,.34,.012,-w/2+.05+pw*(i+.5),.24,.030,BU6),go6(fb,-w/2+.05+pw*i+.025,-w/2+.05+pw*(i+1)-.025,.215,.605,.0262,.005)) for i in range(n)];bx6(fb,'walnut',w+.12,.045,.10,0,.72,0,WN6,r=.012);[bx6(fb,'walnut',.09,.76,.08,s*(w/2+.02),0,0,WN6) for s in(-1,1)];m.merge(fb,(0,0,l/2+.03));[bx6(m,'walnut',.04,.22,l,s*(w/2+.01),.18,0,WN6) for s in(-1,1)]
    cush(m,w-.02,.24,l-.04,(0,.44,0),'cotton',C=(.96,.95,.92),puff=.02);cush(m,w+.05,.10,l*.70,(0,.545,l*.13),'linen',puff=.018);[cush(m,.68 if w>1.2 else .66,.15,.42,(x,.63,-l/2+.27),'cotton',C=(.97,.96,.93),puff=.05,rx=-.18) for x in((-.38,.38) if w>1.2 else (0,))];cush(m,w+.04,.035,.24,(0,.590,-l*.21),'cotton',C=(.97,.96,.93),puff=.008);return m
def bscra():   # cradle hung between two posts
    m=M();[(bx6(m,'walnut',.05,.86,.05,s*.50,.05,0,WN6),bx6(m,'walnut',.05,.05,.50,s*.50,0,0,WN6,r=.015),S(m,'walnut',.032,(s*.50,.94,0),WN6,n=14),cy(m,'brass',.014,.03,(s*.475,.80,0),GO6,rz=pi/2,n=12)) for s in(-1,1)];bx6(m,'walnut',.96,.045,.04,0,.13,0,WN6)
    bx6(m,'walnut',.84,.020,.38,0,.40,0,WN6);[bx6(m,'walnut',.84,.022,.022,0,.70,s*.19,WN6) for s in(-1,1)];[spn6(m,-.40,.40,.42,.28,s*.19,12,.010) for s in(-1,1)];[(bx6(m,'walnut',.022,.42 if s<0 else .34,.40,s*.43,.40,0,WN6)) for s in(-1,1)];cush(m,.78,.09,.34,(0,.465,0),'cotton',C=(.97,.96,.93),puff=.02);cush(m,.50,.045,.36,(.12,.53,0),'linen',puff=.012);cush(m,.20,.06,.26,(-.28,.535,0),'cotton',C=(.97,.96,.93),puff=.02);return m
# ---------- fire and heat
def bsman():   # marble mantel with an arched iron grate, and a gilded mirror above
    m=M();w,d,h=1.52,.32,1.12;C=(.90,.88,.84);[bx6(m,'marbt',.24,h-.10,d-.06,s*(w/2-.14),0,-.02,C) for s in(-1,1)];[bx6(m,'marbt',.28,.14,d-.02,s*(w/2-.14),0,-.01,C) for s in(-1,1)];[bx6(m,'marbt',.14,.62,.02,s*(w/2-.14),.22,d/2-.045,(.80,.78,.74)) for s in(-1,1)]
    a=np.linspace(0,pi,17);ar=[(.39*np.cos(t),.52+.30*np.sin(t)) for t in a];upr(m,'marbt',np.array([(-w/2+.26,.52),(-w/2+.26,h-.10),(w/2-.26,h-.10),(w/2-.26,.52)]+ar),-.08,.17,C,.0) if 0 else None
    for (x0,y0),(x1,y1) in zip(ar,ar[1:]):upr(m,'marbt',np.array([(x1,y1),(x0,y0),(x0,h-.09),(x1,h-.09)]) if x0>x1 else np.array([(x0,y0),(x1,y1),(x1,h-.09),(x0,h-.09)]),-.12,.22,C,.0)
    [bx6(m,'marbt',.12,h-.10,.22,s*.445,0,-.01,C) for s in(-1,1)];bx6(m,'marbt',w-.20,.10,d-.05,0,h-.13,-.02,C);[bx6(m,'marbt',.16,.24,.07,x,h-.36,d/2-.05,(.94,.93,.90),r=.02) for x in(0,)];sun6(m,0,h-.24,d/2-.0135,.055);top6(m,w+.12,d+.06,h-.03,0,.01,.045,C);sun6(m,-w/2+.14,.92,d/2-.049,.045);sun6(m,w/2-.14,.92,d/2-.049,.045)
    bx6(m,'black',.80,.84,.02,0,0,-.13,IR6);[T(m,'black',[(.375*np.cos(t)*k,.10+.42+.29*np.sin(t)*k,.02) for t in a],.012,7,IR6) for k in(1.,.86)];[bx6(m,'black',.025,.50,.02,s*.37,.02,.02,IR6) for s in(-1,1)]
    for j in range(5):T(m,'black',[(-.27,.17+.042*j,.045),(-.20,.17+.042*j,.085),(.20,.17+.042*j,.085),(.27,.17+.042*j,.045)],.008,7,IR6,k=3)
    bx6(m,'black',.60,.03,.20,0,.13,-.02,IR6);bx6(m,'black',.60,.05,.03,0,.02,.06,IR6);g=rnd(7)
    for i in range(46):x,z=g.uniform(-.23,.23),g.uniform(-.09,.055);y=.185+.17*g.rand()*(1-abs(x)*2.2);hot=g.rand()<.45;S(m,'glow' if hot else 'matte',.030+.014*g.rand(),(x,y,z),(1,.45+.3*g.rand(),.15) if hot else (.05,.045,.045),n=7)
    z=-d/2+.04;bx6(m,'brass',1.30,1.22,.04,0,h+.015,z,GO6);bx6(m,'mirror',1.10,1.02,.006,0,h+.115,z+.022,(1,1,1));[bx6(m,'brass',.10,1.24,.06,s*.60,h+.015,z+.012,GO6) for s in(-1,1)];bx6(m,'brass',1.36,.07,.09,0,h+1.23,z+.02,GO6);crs6(m,.92,h+1.30,z+.02,.24,.04,GO6,'brass',False);cy(m,'brass',.055,.02,(0,h+1.41,z+.045),GO6,rx=pi/2,n=20);[S(m,'brass',.035,(s*.62,h+1.33,z+.03),GO6,n=12) for s in(-1,1)];return m
def bsreg():   # a pierced iron grille for warm air
    m=M();w,h=.42,.34;ln5(m,-w/2+.014,w/2-.014,.014,h-.014,.004,.028,(1,1,1),'black');bx6(m,'black',w-.04,h-.04,.002,0,.02,-.002,(.10,.10,.10))
    for i in range(7):
        for j in range(5):x=-w/2+.05+(w-.10)*i/6;y=.05+(h-.10)*j/4;ring(m,'black',.023,.0032,(x,y,.005),(1,1,1),n=14,rx=pi/2,q=5);pbx(m,'black',.012,.012,.004,(x,y,.005),(1,1,1),rz=pi/4) if 0 else pbx(m,'black',.012,.012,.004,(x,y,.005),(1,1,1))
    return m
# ---------- gaslight and oil lamps
GL6=[(.030,0),(.055,.020),(.075,.055),(.070,.095),(.082,.115),(.079,.115),(.066,.095),(.071,.055),(.051,.022),(.026,.004)]
def shd6(m,c,k=1.,mat='shade',C=(1,.96,.88)):L(m,mat,[(a*k,b*k) for a,b in GL6],c,C,n=20,fl=False);S(m,'glow',.020*k,(c[0],c[1]+.055*k,c[2]),(1,.80,.45),n=10)
def bsgas(n=6,R=.46,H=1.0):   # gasolier: a turned stem, curling arms with small keys, etched shades
    m=M();cy(m,'brass',.075,.016,(0,H-.016,0),GO6,n=24);[T(m,'brass',[(.012*a,H-.01,0),(.012*a,.42,0)],.006,7,GO6) for a in(-1,1)] if 0 else T(m,'brass',[(0,H-.01,0),(0,.20,0)],.009,8,GO6);L(m,'brass',[(0,0),(.012,.0),(.030,.03),(.020,.06),(.055,.10),(.070,.145),(.045,.19),(.020,.22),(.034,.26),(.018,.30),(.026,.42),(.012,.50),(0,.50)],(0,.02,0),GO6,n=24);S(m,'brass',.018,(0,.012,0),GO6,n=12);ring(m,'brass',R*.42,.005,(0,.31,0),GO6,n=36)
    for i in range(n):
        a=i*2*pi/n;c,s=np.cos(a),np.sin(a);p=lambda r,y:(r*c,y,r*s);T(m,'brass',[p(.05,.17),p(R*.34,.10),p(R*.72,.08),p(R*.98,.15),p(R,.24)],.0075,8,GO6,k=5);T(m,'brass',[p(.03,.36),p(R*.42,.31),p(R*.58,.20),p(R*.46,.13),p(R*.38,.17)],.0045,7,GO6,k=5);S(m,'brass',.014,p(R*.98,.135),GO6,n=10);L(m,'brass',[(0,0),(.012,0),(.036,.012),(.032,.018),(0,.018)],p(R,.235),GO6,n=16);T(m,'brass',[p(R*.86,.115),p(R*.86,.085)],.004,6,GO6);shd6(m,(R*c,.250,R*s))
        for k in(0,):[pbx(m,'clear',.007,.030,.007,((R*.42)*np.cos(a+q),.285,(R*.42)*np.sin(a+q)),(1,1,1)) for q in(.0,.52)]
    return m
def bshlg():   # hall lantern: a round body of ruby and clear glass in brass
    m=M();H=.86;cy(m,'brass',.055,.012,(0,H-.012,0),GO6,n=20);T(m,'brass',[(0,H,0),(0,.50,0)],.006,7,GO6);L(m,'brass',[(0,.43),(.115,.43),(.12,.45),(.06,.47),(.03,.52),(0,.54)],(0,0,0),GO6,n=24);L(m,'shade',[(.060,.0),(.090,.10),(.105,.24),(.110,.43),(.107,.43),(.102,.24),(.087,.10),(.057,.0)],(0,0,0),(1,.55,.42),n=24,fl=False);[T(m,'brass',[(.111*np.cos(a),.43,.111*np.sin(a)),(.107*np.cos(a),.24,.107*np.sin(a)),(.092*np.cos(a),.10,.092*np.sin(a)),(.062*np.cos(a),0,.062*np.sin(a))],.005,6,GO6) for a in np.arange(6)*pi/3];cy(m,'brass',.066,.014,(0,-.012,0),GO6,n=20);L(m,'brass',[(0,-.06),(.010,-.05),(.022,-.03),(.03,-.012),(0,-.012)],(0,0,0),GO6,n=14);S(m,'glow',.026,(0,.20,0),(1,.80,.45),n=10);m2=M();m2.merge(m,(0,.06,0));return m2
def bscei():m=M();cy(m,'brass',.12,.014,(0,.146,0),GO6,n=28);L(m,'brass',[(0,.10),(.03,.10),(.045,.12),(.09,.146),(0,.146)],(0,0,0),GO6,n=22);L(m,'shade',[(0,0),(.06,.006),(.105,.035),(.125,.075),(.110,.110),(.095,.118),(.092,.112),(.119,.075),(.100,.038),(.058,.011),(0,.005)],(0,0,0),(1,.96,.88),n=26,fl=False);[S(m,'brass',.007,(.115*np.cos(a),.105,.115*np.sin(a)),GO6,n=8) for a in np.arange(3)*2*pi/3];return m
def bssco():   # gas bracket with a jointed arm
    m=M();cy(m,'brass',.055,.014,(0,.10,.007),GO6,rx=pi/2,n=22);sun6(m,0,.10,.0155,.044);T(m,'brass',[(0,.10,.01),(0,.075,.09),(.02,.06,.15),(.03,.10,.21),(.03,.17,.215)],.007,8,GO6,k=5);T(m,'brass',[(0,.12,.02),(.0,.16,.07),(.01,.12,.11),(.005,.085,.09)],.004,6,GO6,k=5);S(m,'brass',.012,(.015,.062,.145),GO6,n=10);L(m,'brass',[(0,0),(.012,0),(.036,.012),(.032,.018),(0,.018)],(.03,.165,.215),GO6,n=16);shd6(m,(.03,.18,.215),1.05);return m
def bstbl():   # parlor lamp: a painted glass globe on a painted glass font
    m=M();L(m,'brass',[(0,0),(.095,0),(.10,.012),(.075,.030),(.045,.045),(0,.045)],(0,0,0),GO6,n=28);[S(m,'brass',.012,(.09*np.cos(a),.006,.09*np.sin(a)),GO6,n=8) for a in np.arange(4)*pi/2+pi/4];L(m,'ceramic',[(0,.045),(.04,.045),(.085,.09),(.098,.14),(.080,.19),(.040,.215),(0,.215)],(0,0,0),(1,1,1),n=30);L(m,'brass',[(0,.21),(.045,.21),(.05,.225),(.035,.25),(.055,.275),(.052,.285),(0,.285)],(0,0,0),GO6,n=24);S(m,'shade',.115,(0,.385,0),(1,.90,.80),n=26);L(m,'clear',[(.026,.48),(.024,.60),(.021,.60),(.023,.48)],(0,0,0),(1,1,1),n=16,fl=False);g=rnd(3)
    for Y,R_ in((.385,.1165),(.14,.099)):
        for i in range(6):
            a=i*pi/3+.3;b=.16*np.sin(i*2.1);d=np.array([np.cos(a)*np.cos(b),np.sin(b),np.sin(a)*np.cos(b)]);p=np.array([0,Y,0])+d*R_;[S(m,'matte',.013,tuple(p+q*np.array([-np.sin(a)*np.cos(t),np.sin(t),np.cos(a)*np.cos(t)])-d*.004),(.78,.34,.36) if q else (.92,.76,.40),n=7) for q,t in[(0,0)]+[(.015,t) for t in np.arange(5)*2*pi/5]];[leaf(m,p+np.array([-np.sin(a),0,np.cos(a)])*s*.028-d*.002,a,.0,.032,.012,(.26,.40,.20),.0,'oval',2,ns=1) for s in(-1,1)]
    return m
def bsstu():   # study lamp: brass post, a tank at one side, a green shade at the other
    m=M();L(m,'brass',[(0,0),(.085,0),(.09,.012),(.03,.030),(.012,.045),(0,.045)],(0,0,0),GO6,n=26);T(m,'brass',[(0,.03,0),(0,.52,0)],.007,8,GO6);ring(m,'brass',.022,.004,(0,.545,0),GO6,rx=pi/2,n=18);L(m,'brass',[(0,0),(.040,0),(.042,.01),(.042,.16),(.020,.185),(0,.185)],(-.10,.24,0),GO6,n=22);T(m,'brass',[(-.10,.25,0),(0,.245,0),(.10,.25,0)],.009,8,GO6);cy(m,'brass',.020,.09,(.10,.24,0),GO6,n=16);L(m,'glossgreen' if 0 else 'shade',[(.028,.120),(.070,.095),(.120,.02),(.117,.018),(.067,.090),(.026,.115)],(.10,.325,0),(.25,.62,.36),n=30,fl=False);L(m,'clear',[(.016,.0),(.022,.03),(.014,.07),(.013,.17),(.011,.17),(.012,.07),(.019,.03),(.013,.0)],(.10,.33,0),(1,1,1),n=16,fl=False);S(m,'glow',.014,(.10,.365,0),(1,.8,.45),n=10);return m
def bsflo():   # standing piano lamp with a big frilled shade
    m=M();[T(m,'brass',[(.02*np.cos(a),.26,.02*np.sin(a)),(.13*np.cos(a),.20,.13*np.sin(a)),(.17*np.cos(a),.06,.17*np.sin(a)),(.215*np.cos(a),.012,.215*np.sin(a))],.010,8,GO6,k=5) for a in np.arange(3)*2*pi/3];cy(m,'marbt',.115,.016,(0,.56,0),MR6,n=28);ring(m,'brass',.115,.008,(0,.568,0),GO6,n=32);T(m,'brass',[(0,.20,0),(0,1.30,0)],.012,10,GO6);[L(m,'brass',[(0,0),(.022,.01),(.030,.03),(.022,.05),(0,.06)],(0,y,0),GO6,n=16) for y in(.30,.62,.92,1.22)];L(m,'ceramic',[(0,0),(.03,0),(.075,.05),(.080,.09),(.045,.13),(0,.13)],(0,1.28,0),(.80,.56,.52),n=26)
    a=np.linspace(0,2*pi,73);R=lambda y:.27-.17*y**.8;P=[];ys=np.linspace(0,1,9)
    for y in ys:P+=[((R(y)+.010*(1-y)*np.cos(18*t))*np.cos(t),1.42+.24*y,(R(y)+.010*(1-y)*np.cos(18*t))*np.sin(t)) for t in a]
    P=np.array(P);k=73;F=np.array([f for j in range(8) for i in range(72) for f in([j*k+i,(j+1)*k+i,(j+1)*k+i+1],[j*k+i,(j+1)*k+i+1,j*k+i+1])]);N=smooth(P,F);q=1 if (N*(P-[0,1.5,0]))[:,[0,2]].sum()>0 else -1;F=F if q>0 else F[:,::-1];N=N*q;m.add('shade',P,F,P[:,:2],(1,.72,.62),N);m.add('shade',P-N*.003,F[:,::-1],P[:,:2],(1,.80,.70),-N);[T(m,'linen',[((.272+.010*np.cos(18*t))*np.cos(t),1.425,(.272+.010*np.cos(18*t))*np.sin(t)),(.275*np.cos(t),1.365,.275*np.sin(t))],.0032,4,(.90,.70,.52)) for t in np.arange(72)*2*pi/72];S(m,'glow',.03,(0,1.50,0),(1,.8,.5),n=10);return m
# ---------- on the walls
def bspie():   # a mirror from the floor almost to the ceiling, with a low marble shelf
    m=M();w,h=.92,2.70;z=-.10;bx6(m,'walnut',w,h,.05,0,0,z,WN6);bx6(m,'mirror',w-.22,h-.62,.006,0,.42,z+.028,(1,1,1));go6(m,-w/2+.075,w/2-.075,.385,h-.165,z+.0262,.007);[L(m,'walnut',[(a*.026,b*(h-.62)) for a,b in SPN],(s*(w/2-.035),.42,z+.035),WN6,n=10) for s in(-1,1)];bx6(m,'walnut',w+.02,.34,.20,0,0,z+.08,WN6);[pan6(m,.40,.24,s*.22,.05,z+.182) for s in(-1,1)] if 0 else (bx6(m,'walnut',w-.14,.20,.010,0,.07,z+.182,BU6),sun6(m,0,.17,z+.1885,.075),go6(m,-w/2+.05,w/2-.05,.05,.29,z+.1812,.005));top6(m,w+.08,.27,.34,0,z+.095);bx6(m,'walnut',w+.12,.07,.14,0,h-.13,z+.04,WN6);[bx6(m,'walnut',.035,.04,.05,x,h-.17,z+.06,WN6) for x in np.linspace(-w/2+.04,w/2-.04,11)];crs6(m,w*.84,h-.06,z+.03,.30,.040);return m
def fr6(m,w,h,C=GO6,mat='brass',t=.06):   # a picture frame with a raised inner line
    for y in(0,h-t):bx6(m,mat,w,t,.030,0,y,.015,C,r=.008);[bx6(m,mat,t,h-2*t+.004,.030,s*(w/2-t/2),t-.002,.015,C,r=.008) for s in(-1,1)] if 0 else None
    for s in(-1,1):bx6(m,mat,t,h,.030,s*(w/2-t/2),0,.015,C,r=.008)
    ln5(m,-w/2+t+.004,w/2-t-.004,t+.004,h-t-.004,.024,.010,C,mat);[sun6(m,a*(w/2-t/2),h/2+b*(h/2-t/2),.0312,t*.36,(.55,.36,.12)) for a in(-1,1) for b in(-1,1)]
def bsovm():m=M();a=np.linspace(0,2*pi,61);T(m,'brass',[(.30*np.cos(t),.40+.38*np.sin(t),.018) for t in a],.026,10,GO6);T(m,'brass',[(.265*np.cos(t),.40+.345*np.sin(t),.022) for t in a],.008,7,GO6);upr(m,'mirror',np.array([(.272*np.cos(t),.40+.352*np.sin(t)) for t in a[:-1]]),.010,.006,(1,1,1),.0);crs6(m,.34,.775,.016,.13,.022,GO6,'brass',False);return m
def bsbrg():   # an etching of our own: the new bridge, two stone towers with pointed arches, ships below
    m=M();w,h=.98,.66;fr6(m,w,h,WN6,'walnut',.055);z=.0165;IN_=(.22,.17,.13);bx6(m,'paper',w-.10,h-.10,.004,0,.05,.010,(.93,.89,.79));P=lambda a,b,c,d,C=IN_,zz=z:pbx(m,'paper',c,d,.0012,(a,b,zz-.003),C);yr=.27
    for s in(-1,1):
        x=s*.19;P(x,.335,.080,.33,(.42,.35,.28));P(x,.505,.092,.014);[upr(m,'paper',np.array([(x+q-.013,.29),(x+q+.013,.29),(x+q+.013,.40),(x+q,.435),(x+q-.013,.40)]),z-.0022,.001,(.93,.89,.79),.0) for q in(-.020,.020)];P(x,.155,.10,.05,(.36,.30,.24))
        [P(x,y,.080,.0016) for y in np.arange(.19,.50,.022)]
        for dz in(0,.006):T(m,'paper',[(x,.505-dz,z),(s*.09,.36-dz,z),(0,.312-dz,z)],.0013,4,IN_,k=5);T(m,'paper',[(x,.505-dz,z),(s*.30,.39-dz,z),(s*.43,.285-dz,z)],.0013,4,IN_,k=5)
        for t in np.linspace(.04,.96,13):
            for a_,b_,mn in((x,0,.312),(x,s*.43,.285)):q=a_+(b_-a_)*t;yy=(.505-mn)*(1-t)**1.7+mn;T(m,'paper',[(q,yy,z),(q,yr,z)],.0006,3,IN_)
        [T(m,'paper',[(x,.50,z),(x-s*k,yr,z)],.0006,3,IN_) for k in(.05,.10,.15,-.06,-.12,-.18)]
    P(0,yr,w-.112,.010);P(0,yr-.008,w-.112,.003);P(0,.095,w-.112,.075,(.74,.70,.60));g=rnd(12);[P(g.uniform(-.40,.40),g.uniform(.065,.135),g.uniform(.02,.09),.0012) for _ in range(60)]
    for x,k in((-.33,1.),(.04,.8),(.34,.9)):upr(m,'paper',np.array([(x-.05*k,.135),(x-.04*k,.115),(x+.04*k,.115),(x+.055*k,.140)]),z-.002,.0012,IN_,.0);[T(m,'paper',[(x+q*k,.13,z),(x+q*k,.13+.10*k,z)],.0011,4,IN_) for q in(-.022,.018)];[upr(m,'paper',np.array([(x+q*k-.016*k,.148),(x+q*k+.018*k,.148),(x+q*k+.012*k,.148+.066*k),(x+q*k-.010*k,.148+.066*k)]),z-.0018,.001,(.80,.75,.65),.0) for q in(-.022,.018)]
    for i in range(26):x=-.42+.84*i/25;P(x,.150+.0,.030,g.uniform(.02,.055),(.60,.55,.46),z-.0008)
    return m
def bssam():   # a stitched sampler: letters, a house with a stoop, two trees
    m=M();w,h=.50,.58;fr6(m,w,h,WN6,'walnut',.045);bx6(m,'cotton',w-.08,h-.08,.004,0,.04,.010,(.92,.87,.75));z=.0135;s_=.0062;px=lambda i,j,C:pbx(m,'cotton',s_*.92,s_*.92,.0014,(-.197+s_*i,.062+s_*j,z),C);R_,B_,G_,Y_=(.62,.20,.18),(.20,.30,.46),(.22,.40,.24),(.76,.56,.22)
    F5=dict(A='010101111101101',B='110101110101110',C='011100100100011',D='110101101101110',E='111100110100111',F='111100110100100',G='011100101101011',H='101101111101101',I='111010010010111',K='101101110101101',L='100100100100111',M='101111111101101',N='110101101101101',O='010101101101010',P='110101110100100',R='110101110101101',S='011100010001110',T='111010010010010',U='101101101101111',W='101101111111101',Y='101101010010010')
    for r,(t,C) in enumerate((('ABCDEFGHI',R_),('KLMNOPRST',B_))):
        for k,c in enumerate(t):
            for q,b in enumerate(F5[c]):b=='1' and px(5+6*k+q%3+r%1,68-9*r-q//3,C)
    for t,j,o in(('HOME',10,20),('AT THE STOOP',2,6)):
        k=o
        for c in t:
            if c==' ':k+=2;continue
            for q,b in enumerate(F5[c]):b=='1' and px(k+q%3,j+0-q//3+4,G_ if j>5 else R_)
            k+=4
    for i in range(17):
        for j in range(26):
            win=i in(3,4,8,9,13,14) and j%9 in(4,5,6);dr=i in(12,13,14) and j<8;px(24+i,20+j,(.90,.80,.50) if win else (.20,.12,.10) if dr else (.48,.27,.20))
    [px(23+i,46,(.20,.12,.10)) for i in range(19)];[px(36+k,20-1-k%1,(.55,.40,.32)) for k in range(4)]
    for x0 in(12,52):
        [px(x0,20+j,(.35,.22,.12)) for j in range(7)];[px(x0+i,27+j,G_) for i in range(-4,5) for j in range(0,10) if i*i/18+(j-4.5)**2/24<1];[px(x0+i,27+j,R_) for i,j in((-2,3),(1,6),(2,2),(-1,7))]
    [px(i,j,(B_,Y_)[(i//2)%2]) for i in range(1,63,1) for j in(0,73) if i%4<2];return m
def bsclk():   # wall clock in a tall case with a crest
    m=M();w,h,d=.32,.72,.14;bx6(m,'walnut',w,h,d,0,.06,0,WN6);bx6(m,'walnut',w+.06,.03,d+.04,0,.05,.01,WN6);bx6(m,'walnut',w+.06,.035,d+.04,0,h+.05,.01,WN6);crs6(m,w,h+.085,.03,.14,.024);[L(m,'walnut',[(a*.013,b*(h-.05)) for a,b in SPN],(s*(w/2-.016),.09,d/2+.006),WN6,n=9) for s in(-1,1)];y=.56;cy(m,'white',.115,.004,(0,y,d/2+.001),IV6,rx=pi/2,n=40);ring(m,'brass',.118,.007,(0,y,d/2+.005),GO6,rx=pi/2,n=40)
    for i in range(12):a=i*pi/6;o=M();pbx(o,'black',.005 if i%3 else .009,.022,.001,(0,.092,0),IR6);m.merge(o,(0,y,d/2+.0058),rz=-a)
    for a,l,t in((.9,.060,.007),(-1.3,.085,.005)):o=M();pbx(o,'black',t,l,.0012,(0,l/2,0),IR6);m.merge(o,(0,y,d/2+.0072),rz=-a)
    bx6(m,'black',.20,.28,.002,0,.11,d/2+.0,(.10,.06,.04));go6(m,-.105,.105,.105,.395,d/2+.0022,.005);T(m,'brass',[(0,.39,d/2+.008),(0,.21,d/2+.008)],.003,6,GO6);cy(m,'brass',.040,.006,(0,.19,d/2+.006),GO6,rx=pi/2,n=26);pbx(m,'clear',.20,.28,.002,(0,.25,d/2+.016),(1,1,1));return m
def bsbel():   # bells on curled springs, one for each room
    m=M();bx6(m,'walnut',.92,.14,.020,0,.16,.010,WN6);go6(m,-.44,.44,.175,.285,.0212)
    for i in range(6):x=-.375+.15*i;T(m,'brass',[(x,.25,.024),(x+.030,.30,.032),(x+.045,.24,.034),(x+.012,.215,.034),(x,.165,.036)],.0035,6,GO6,k=5);L(m,'brass',[(.030,0),(.026,.014),(.018,.034),(.008,.044),(0,.046),(0,.040),(.014,.030),(.023,.012),(.026,0)],(x,.115,.036),GO6,n=18,fl=False);S(m,'brass',.007,(x,.115,.036),GO6,n=8);pbx(m,'paper',.075,.020,.001,(x,.190,.0218),(.93,.90,.80));pbx(m,'black',.045,.003,.001,(x,.190,.0226),IR6)
    return m
def bstub_():   # speaking tube with a whistle
    m=M();cy(m,'brass',.045,.010,(0,.08,.005),GO6,rx=pi/2,n=22);T(m,'brass',[(0,.08,.01),(0,.08,.05)],.014,10,GO6);L(m,'brass',[(.014,0),(.020,.018),(.036,.036),(.033,.036),(.012,.012)],(0,.08,.045),GO6,n=22,fl=False,rx=pi/2) if 0 else cy(m,'brass',.030,.016,(0,.08,.058),GO6,rx=pi/2,n=22);cy(m,'ceramic',.021,.010,(0,.08,.068),IV6,rx=pi/2,n=18);T(m,'brass',[(.0,.108,.060),(.016,.135,.058),(0,.150,.058),(-.016,.135,.058),(0,.108,.060)],.0022,5,GO6,k=4);return m
# ---------- kitchen
def bsrng():   # a coal range of black iron with nickel trim and a warming shelf
    m=M();w,d=1.16,.66;C=IR6;N_=SI6;bx6(m,'black',w,.58,d,0,.20,0,C);[L(m,'black',[(0,0),(.03,0),(.022,.06),(.034,.13),(.05,.20),(0,.20)],(a*(w/2-.07),0,b*(d/2-.07)),C,n=12) for a in(-1,1) for b in(-1,1)];bx6(m,'black',w+.06,.030,d+.06,0,.78,0,C,r=.010);T(m,'alu',[(-w/2-.02,.785,d/2+.06),(w/2+.02,.785,d/2+.06)],.012,8,N_);[T(m,'alu',[(x,.785,d/2+.02),(x,.785,d/2+.06)],.007,6,N_) for x in(-w/2+.02,0,w/2-.02)]
    for x,z in((-.38,.12),(-.38,-.16),(-.05,.12),(-.05,-.16),(.30,.12),(.30,-.16)):cy(m,'black',.115,.005,(x,.810,z),(.10,.10,.105),n=30);ring(m,'black',.115,.0035,(x,.814,z),C,n=30,q=5);pbx(m,'black',.05,.004,.012,(x,.817,z),C)
    def dr(x,y,ww,hh):bx6(m,'black',ww,hh,.020,x,y,d/2+.004,C);ln5(m,x-ww/2+.025,x+ww/2-.025,y+.025,y+hh-.025,d/2+.0152,.008,N_,'alu');sun6(m,x,y+hh/2,d/2+.0155,min(ww,hh)*.24,N_,'alu',14);T(m,'alu',[(x+ww/2-.06,y+hh-.055,d/2+.02),(x+ww/2-.01,y+hh-.055,d/2+.045)],.007,7,N_)
    dr(.14,.30,.62,.36);dr(-.40,.46,.28,.24);dr(-.40,.24,.28,.17);bx6(m,'black',.60,.05,.012,.14,.70,d/2+.004,C);[pbx(m,'alu',.012,.035,.002,(.14+.05*i,.725,d/2+.0112),N_) for i in range(-5,6)]
    bx6(m,'black',w,.62,.03,0,.81,-d/2+.015,C);ln5(m,-w/2+.05,w/2-.05,.87,1.20,-d/2+.0312,.008,N_,'alu');sun6(m,0,1.035,-d/2+.0315,.10,N_,'alu',14);bx6(m,'black',w+.04,.025,.26,0,1.40,-d/2+.13,C,r=.008);T(m,'alu',[(-w/2,1.455,-d/2+.25),(w/2,1.455,-d/2+.25)],.007,7,N_);[T(m,'alu',[(x,1.42,-d/2+.25),(x,1.455,-d/2+.25)],.005,6,N_) for x in(-w/2,0,w/2)];[T(m,'black',[(s*(w/2-.04),1.24,-d/2+.03),(s*(w/2-.04),1.30,-d/2+.16),(s*(w/2-.04),1.40,-d/2+.22)],.012,7,C,k=4) for s in(-1,1)];cy(m,'black',.075,.96,(.0,1.42,-d/2+.10),C,n=24);[cy(m,'alu',.079,.018,(0,y,-d/2+.10),N_,n=24) for y in(1.43,1.90)];return m
def bsice():   # oak icebox: a door for the block of ice, one for food
    m=M();w,d,h=.82,.54,1.36;C=(.72,.47,.25);bx6(m,'oak',w,h-.10,d,0,.08,0,C);[bx6(m,'oak',.06,.08,.06,a*(w/2-.03),0,b*(d/2-.03),C) for a in(-1,1) for b in(-1,1)];bx6(m,'oak',w+.05,.035,d+.04,0,h-.03,.01,C,r=.008)
    def dr(x,y,ww,hh,k):bx6(m,'oak',ww,hh,.026,x,y,d/2+.012,C);bx6(m,'oak',ww-.12,hh-.12,.010,x,y+.06,d/2+.026,(.82,.57,.32));bx6(m,'brass',.085,.030,.012,x+k*(ww/2-.05),y+hh*.5,d/2+.030,GO6);bx6(m,'brass',.024,.080,.012,x+k*(ww/2-.035),y+hh*.5-.03,d/2+.034,GO6);[bx6(m,'brass',.075,.040,.006,x-k*(ww/2-.035),y+hh*q-.02,d/2+.028,GO6) for q in(.2,.8)]
    dr(-.205,.78,.38,.50,1);dr(.205,.12,.38,1.16,-1);dr(-.205,.12,.38,.62,1);cy(m,'alu',.11,.05,(-.2,0.0,d/2-.10),SI6,n=20);return m
def bssin():   # soapstone sink on turned legs with a brass pump-like tap
    m=M();w,d,h=1.10,.58,.86;C=(.36,.39,.40);[leg6(m,a*(w/2-.07),b*(d/2-.07),h-.22,.032) for a in(-1,1) for b in(-1,1)];bx6(m,'matte',w,.03,d,0,h-.24,0,C)
    for s in(-1,1):bx6(m,'matte',w,.22,.045,0,h-.22,s*(d/2-.022),C,r=.006);bx6(m,'matte',.045,.22,d-.09,s*(w/2-.022),h-.22,0,C,r=.006)
    bx6(m,'matte',.035,.17,d-.09,.02,h-.22,0,C);bx6(m,'matte',w,.34,.035,0,h,-d/2+.018,C,r=.006);[cy(m,'brass',.022,.006,(x,h-.209,0),GO6,n=16) for x in(-.26,.29)]
    for x in(-.10,.14):cy(m,'brass',.024,.012,(x,h+.18,-d/2+.042),GO6,rx=pi/2,n=16);T(m,'brass',[(x,h+.18,-d/2+.04),(x,h+.18,-d/2+.12),(x+.0,h+.165,-d/2+.17),(x,h+.13,-d/2+.175)],.011,8,GO6,k=4);T(m,'brass',[(x-.03,h+.225,-d/2+.10),(x+.03,h+.225,-d/2+.10)],.006,7,GO6);T(m,'brass',[(x,h+.18,-d/2+.10),(x,h+.225,-d/2+.10)],.006,7,GO6)
    T(m,'brass',[(-.26,h-.24,0),(-.26,.34,0),(-.26,.26,-.06),(-.26,.32,-.13),(-.26,.32,-d/2+.02)],.018,9,GO6,k=4);return m
def bsbas(k=0):   # base cabinet: beaded boards, brass bin pulls
    m=M();w,d,h=.90,.60,.88;C=WN6;bx6(m,'walnut',w,h-.13,d-.04,0,.09,-.02,C);bx6(m,'walnut',w-.02,.09,d-.10,0,0,-.03,C);bin_=lambda x,y,z:(L(m,'brass',[(0,0),(.034,0),(.030,.014),(.016,.022),(0,.024)],(x,y,z),GO6,n=18) if 0 else bx6(m,'brass',.075,.030,.024,x,y,z,GO6,r=.010))
    if k:
        for j,(y,hh) in enumerate(((.12,.26),(.39,.22),(.62,.17))):bx6(m,'walnut',w-.05,hh-.012,.022,0,y,d/2-.030,C);go6(m,-w/2+.055,w/2-.055,y+.025,y+hh-.040,d/2-.0178);[bin_(s*.22,y+hh*.42,d/2-.012) for s in(-1,1)]
    else:
        bx6(m,'walnut',w-.05,.155,.022,0,.62,d/2-.030,C);[bin_(s*.22,.685,d/2-.012) for s in(-1,1)]
        for s in(-1,1):x=s*(w/4-.012);bx6(m,'walnut',w/2-.035,.48,.022,x,.12,d/2-.030,C);[pbx(m,'black',.003,.36,.001,(x-.12+.04*i,.36,d/2-.0185),(.12,.06,.035)) for i in range(7)];go6(m,x-.155,x+.155,.165,.555,d/2-.0178);S(m,'brass',.014,(x-s*.175,.40,d/2-.004),GO6,n=12)
    top6(m,w+.02,d+.01,h-.035,0,0,.035);return m
def bsupr():   # wall cupboard, two glazed doors, a rail of spindles on top
    m=M();w,d,h=.90,.34,.86;[bx6(m,'walnut',.022,h,d,s*(w/2-.011),0,0,WN6) for s in(-1,1)];[bx6(m,'walnut',w-.03,.020,d-.02,0,y,-.005,WN6) for y in(0,.29,.57,h-.02)];bx6(m,'walnut',w-.03,h,.010,0,0,-d/2+.005,WN6)
    for s in(-1,1):x=s*(w/4-.002);W=w/2-.01;[bx6(m,'walnut',.050,h-.02,.020,x+q*(W/2-.025),.01,d/2+.006,WN6) for q in(-1,1)];[bx6(m,'walnut',W-.09,.055,.020,x,y,d/2+.006,WN6) for y in(.01,h-.065)];pbx(m,'clear',W-.10,h-.13,.004,(x,h/2,d/2+.004),(1,1,1));S(m,'brass',.011,(x-s*(W/2-.025),.38,d/2+.026),GO6,n=10)
    bx6(m,'walnut',w+.05,.03,d+.05,0,h,.01,WN6,r=.006);spn6(m,-w/2+.03,w/2-.03,h+.03,.075,d/2-.01,13,.008);bx6(m,'walnut',w,.016,.022,0,h+.105,d/2-.01,WN6);return m
def bsisl():m=M();w,d,h=1.40,.72,.80;bx6(m,'oak',w,.045,d,0,h-.045,0,(.78,.60,.40),r=.008);bx6(m,'walnut',w-.12,.12,d-.12,0,h-.165,0,WN6);[pan6(m,.50,.105,s*.30,h-.160,d/2-.058) for s in(-1,1)];[leg6(m,a*(w/2-.10),b*(d/2-.10),h-.16,.040) for a in(-1,1) for b in(-1,1)];bx6(m,'walnut',w-.18,.020,d-.18,0,.18,0,WN6);return m
def bsgrd():m=M();bx6(m,'walnut',.17,.13,.17,0,.012,0,WN6);bx6(m,'walnut',.20,.014,.20,0,0,0,WN6);bx6(m,'walnut',.20,.014,.20,0,.14,0,WN6);bx6(m,'walnut',.13,.07,.016,0,.035,.086,BU6);S(m,'brass',.009,(0,.07,.099),GO6,n=10);L(m,'black',[(0,.154),(.035,.154),(.045,.18),(.085,.225),(.080,.228),(.036,.185),(0,.175)],(0,0,0),(.55,.12,.10),n=24,fl=False);T(m,'black',[(0,.18,0),(0,.265,0)],.006,7,IR6);T(m,'black',[(0,.265,0),(.06,.268,.02),(.12,.262,.05)],.006,7,IR6,k=3);L(m,'walnut',[(0,0),(.012,0),(.016,.02),(.010,.036),(0,.038)],(.12,.262,.05),WN6,n=12);return m
def bsket():m=M();L(m,'brass',[(0,0),(.095,0),(.105,.012),(.098,.06),(.070,.10),(.045,.112),(0,.112)],(0,0,0),CO6,n=32);L(m,'brass',[(0,0),(.044,0),(.030,.014),(.008,.020),(0,.020)],(0,.112,0),CO6,n=22);S(m,'ceramic',.010,(0,.140,0),(.93,.9,.85),n=10);T(m,'brass',[(.090,.045,0),(.135,.075,0),(.155,.125,0),(.178,.130,0)],.014,9,CO6,k=5);T(m,'brass',[(-.055,.10,0),(-.075,.18,0),(0,.215,0),(.075,.18,0),(.055,.10,0)],.0055,7,CO6,k=5);T(m,'walnut',[(-.035,.212,0),(.035,.212,0)],.011,9,WN6);return m
# ---------- bath
def bstbx():   # a copper tub inside a paneled walnut case
    m=M();w,d,h=1.76,.78,.60;bx6(m,'walnut',w,.08,d,0,0,0,WN6)
    for s in(-1,1):bx6(m,'walnut',w,h-.08,.03,0,.08,s*(d/2-.015),WN6);bx6(m,'walnut',.03,h-.08,d-.06,s*(w/2-.015),.08,0,WN6)
    n=4;pw=(w-.08)/n;[(bx6(m,'walnut',pw-.10,.34,.010,-w/2+.04+pw*(i+.5),.15,d/2+.004,BU6),go6(m,-w/2+.04+pw*i+.03,-w/2+.04+pw*(i+1)-.03,.125,.515,d/2+.0012,.005)) for i in range(n)];a=np.linspace(0,2*pi,41)[:-1];sq=lambda v:np.sign(v)*abs(v)**.55;I=np.array([((w/2-.12)*sq(np.cos(t)),(d/2-.11)*sq(np.sin(t))) for t in a]);O=np.array([(w/2*np.sign(np.cos(t))*min(1,abs(np.cos(t))/max(abs(np.sin(t)),1e-6)) if abs(np.sin(t))>abs(np.cos(t)) else w/2*np.sign(np.cos(t)),d/2*np.sign(np.sin(t))*min(1,abs(np.sin(t))/max(abs(np.cos(t)),1e-6)) if abs(np.cos(t))>abs(np.sin(t)) else d/2*np.sign(np.sin(t))) for t in a])
    k=len(a);i=np.arange(k);j=(i+1)%k
    def strip(A,ya,B,yb,mat,C,up):
        P=np.r_[np.c_[A[:,0],np.full(k,ya),A[:,1]],np.c_[B[:,0],np.full(k,yb),B[:,1]]];F=np.r_[np.c_[i,j,k+i],np.c_[j,k+j,k+i]];nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);good=(nn[:,1].sum()>0) if up else (nn*(-P[F[:,0]]*[1,0,1])).sum()>0;F=F if good else F[:,::-1];m.add(mat,P,F,P[:,[0,2]],C,smooth(P,F) if not up else np.tile((0,1.,0),(2*k,1)))
    strip(O*1.02,h+.03,I,h+.03,'walnut',WN6,1);strip(O*1.02,h,O*1.02,h+.03,'walnut',WN6,0);strip(I,h+.03,I*[.93,.86],h-.22,'brass',CO6,0);strip(I*[.93,.86],h-.22,I*[.80,.62],h-.40,'brass',CO6,0);P=np.c_[I[:,0]*.80,np.full(k,h-.40),I[:,1]*.62];c=np.array([[0,h-.40,0]]);P=np.r_[P,c];F=np.c_[j,i,np.full(k,k)];m.add('brass',P,F,P[:,[0,2]],CO6,np.tile((0,1.,0),(k+1,1)))
    # outside of the rim: the case edge seen from the side
    [bx6(m,'walnut',w+.036,.030,.02,0,h,s*(d/2+.008),WN6) for s in(-1,1)];[bx6(m,'walnut',.02,.030,d+.03,s*(w/2+.008),h,0,WN6) for s in(-1,1)]
    for s in(-1,1):cy(m,'brass',.020,.05,(w/2-.055,h+.03,s*.09),GO6,n=14);[T(m,'brass',[(w/2-.055-.028*np.cos(q),h+.085,s*.09-.028*np.sin(q)),(w/2-.055+.028*np.cos(q),h+.085,s*.09+.028*np.sin(q))],.006,6,GO6) for q in(0,pi/2)]
    T(m,'brass',[(w/2-.055,h+.03,0),(w/2-.055,h+.13,0),(w/2-.12,h+.15,0),(w/2-.19,h+.11,0)],.012,9,GO6,k=4);return m
def bstoi():   # a high oak tank, a long pull chain, a bowl with blue flowers
    m=M();d=.62;L(m,'ceramic',[(0,0),(.13,0),(.135,.03),(.105,.07),(.10,.16),(.13,.24),(.185,.33),(.20,.385),(.18,.39),(.15,.33),(.08,.26),(0,.25)],(0,0,.06),IV6,n=32);bx6(m,'ceramic',.20,.30,.20,0,.06,-.13,IV6,r=.03);g=rnd(6)
    for i in range(12):a=i*2*pi/12;y=.30;R=.172;[S(m,'gloss',.009,(R*np.cos(a)+q*np.cos(t)*np.sin(a)*1.,y+q*np.sin(t),.06+R*np.sin(a)-q*np.cos(t)*np.cos(a)),(.22,.34,.62),n=6) for q,t in[(0,0)]+[(.013,t) for t in np.arange(4)*pi/2]]
    ring(m,'oak',.165,.026,(0,.405,.06),(.62,.38,.20),n=36,q=8);o=M();ring(o,'oak',.160,.030,(0,0,.165),(.62,.38,.20),n=36,q=8) if 0 else cy(o,'oak',.190,.018,(0,0,.19),(.62,.38,.20),n=36);m.merge(o,(0,.42,-.135),rx=-1.62);z=-d/2+.10;bx6(m,'oak',.50,.28,.20,0,1.92,z,(.62,.38,.20));bx6(m,'oak',.54,.026,.23,0,2.20,z,(.62,.38,.20),r=.006);bx6(m,'oak',.40,.17,.008,0,1.975,z+.102,(.74,.49,.28));[bx6(m,'black',.03,.16,.16,s*.17,1.76,z-.02,IR6) for s in(-1,1)]
    T(m,'brass',[(0,1.92,z),(0,.62,z),(0,.40,z+.03),(0,.36,-.10)],.018,10,GO6,k=4);[cy(m,'brass',.026,.016,(0,y,z),GO6,n=16) for y in(1.88,1.20,.60)];T(m,'brass',[(.20,2.14,z+.02),(.30,2.14,z+.06)],.007,6,GO6);[ring(m,'brass',.009,.0022,(.30,2.12-.022*i,z+.06),GO6,n=8,rx=pi/2,q=4) for i in range(38)];L(m,'ceramic',[(0,0),(.012,.002),(.018,.02),(.012,.055),(.006,.07),(0,.07)],(.30,1.22,z+.06),IV6,n=14);return m
def bswst():   # washstand: marble, a painted bowl, walnut doors
    m=M();w,d,h=.92,.52,.82;bx6(m,'walnut',w,h-.10,d,0,.06,0,WN6);bx6(m,'walnut',w+.02,.06,d+.02,0,0,0,WN6);[pan6(m,w/2-.03,.50,s*w/4,.09,d/2+.002,k=-s) for s in(-1,1)];pan6(m,w-.04,.13,0,.605,d/2+.002);top6(m,w+.04,d+.03,h-.034,t=.030);bx6(m,'marbt',w+.02,.24,.022,0,h-.004,-d/2,MR6,r=.006);[bx6(m,'marbt',.022,.12,.24,s*(w/2),h-.004,-d/2+.12,MR6) for s in(-1,1)] if 0 else None
    L(m,'ceramic',[(.205,.0),(.215,.010),(.205,.016),(.185,.006),(.12,.0015),(0,.0015),(0,-.001),(.205,-.001)],(0,h-.003,.03),IV6,n=40,fl=False);cy(m,'ceramic',.165,.001,(0,h-.0005,.03),(.80,.82,.84),n=36);cy(m,'brass',.018,.002,(0,h+.001,.03),GO6,n=14);g=rnd(2)
    for i in range(10):a=i*2*pi/10;[S(m,'gloss',.0075,(.192*np.cos(a)+q*np.cos(t),h+.009,.03+.192*np.sin(a)+q*np.sin(t)),(.70,.30,.34) if q else (.92,.76,.4),n=6) for q,t in[(0,0)]+[(.011,t) for t in np.arange(5)*2*pi/5]]
    for s in(-1,1):cy(m,'brass',.017,.05,(s*.16,h-.004,-d/2+.10),GO6,n=14);[T(m,'brass',[(s*.16-.026*np.cos(q),h+.052,-d/2+.10-.026*np.sin(q)),(s*.16+.026*np.cos(q),h+.052,-d/2+.10+.026*np.sin(q))],.0055,6,GO6) for q in(0,pi/2)];T(m,'brass',[(s*.16,h+.02,-d/2+.10),(s*.15,h+.07,-d/2+.13),(s*.12,h+.075,-d/2+.18),(s*.105,h+.045,-d/2+.20)],.008,8,GO6,k=4)
    return m
def bsmdc():m=M();w,h,d=.50,.62,.14;bx6(m,'walnut',w,h,d,0,.03,0,WN6);bx6(m,'mirror',w-.12,h-.12,.005,0,.09,d/2+.004,(1,1,1));go6(m,-w/2+.045,w/2-.045,.075,h-.015,d/2+.0012,.005);bx6(m,'walnut',w+.05,.026,d+.04,0,h+.03,.01,WN6);bx6(m,'walnut',w+.05,.022,d+.04,0,.012,.01,WN6);crs6(m,w*.8,h+.056,.02,.13,.024);S(m,'brass',.010,(w/2-.028,.36,d/2+.012),GO6,n=10);return m
# ---------- small things
def bsste():   # a viewer for double photographs, with cards
    m=M();o=M();upr(o,'walnut',np.array([(-.075,-.035),(.075,-.035),(.085,.0),(.075,.035),(-.075,.035),(-.085,0)]),0,.05,WN6,.004);[cy(o,'clear',.020,.004,(s*.034,0,.052),(1,1,1),rx=pi/2,n=18) for s in(-1,1)];[ring(o,'brass',.021,.003,(s*.034,0,.052),GO6,rx=pi/2,n=18) for s in(-1,1)];pbx(o,'walnut',.022,.010,.24,(0,-.040,-.10),WN6);pbx(o,'walnut',.18,.012,.010,(0,-.034,-.17),WN6);pbx(o,'paper',.175,.085,.002,(0,.014,-.17),(.80,.66,.48));[pbx(o,'paper',.072,.066,.0025,(s*.040,.016,-.1695),(.46,.36,.26)) for s in(-1,1)];T(o,'walnut',[(0,-.045,-.02),(0,-.13,-.02)],.010,9,WN6);m.merge(o,(0,.145,.03));cy(m,'walnut',.055,.014,(0,0,.01),WN6,n=24)
    [pbx(m,'paper',.178,.0022,.088,(.17+.003*np.sin(i*3),.0015+.0024*i,.05+.004*np.cos(i*2)),(.84,.72,.54) if i%2 else (.76,.60,.42)) for i in range(12)];return m
def bsdom():   # flowers of wax under a glass dome
    m=M();L(m,'walnut',[(0,0),(.115,0),(.12,.012),(.105,.030),(0,.030)],(0,0,0),(.09,.07,.06),n=36);g=rnd(9);L(m,'ceramic',[(0,.03),(.022,.03),(.032,.07),(.022,.10),(.028,.115),(0,.115)],(0,0,0),IV6,n=18);CC=[(.80,.30,.34),(.94,.86,.80),(.92,.70,.34),(.62,.36,.56),(.88,.54,.50)]
    for i in range(26):
        y=1-1.35*(i+.5)/26;r=np.sqrt(max(0,1-y*y));a=i*2.39996;p=np.array([.066*r*np.cos(a),.20+.070*y,.066*r*np.sin(a)]);C=CC[i%5];q=.012+.006*g.rand();S(m,'cotton',q,tuple(p),C,n=8);n_=(p-[0,.19,0]);n_/=np.linalg.norm(n_);u=np.cross(n_,[0,1,.1]);u/=np.linalg.norm(u);v=np.cross(n_,u);[S(m,'cotton',q*.62,tuple(p+n_*q*.35+(u*np.cos(t)+v*np.sin(t))*q*.95),tuple(min(1,c*1.08) for c in C),n=6) for t in np.arange(5)*2*pi/5];i%2==0 and leaf(m,p-n_*.008,a,.2,.045,.018,(.24,.42,.20),.2,'oval',2,ns=1)
    a=np.linspace(0,pi/2,10);L(m,'clear',[(.096,.030),(.096,.24)]+[(.096*np.cos(t),.24+.096*np.sin(t)) for t in a[1:]]+[(.093*np.cos(t),.24+.093*np.sin(t)) for t in a[::-1]]+[(.093,.030)],(0,0,0),(1,1,1),n=36,fl=False);return m
def bsalb():   # a thick album with a clasp, on its own little easel
    m=M();o=M();bx6(o,'linen',.23,.29,.055,0,0,0,(1,1,1),r=.010);bx6(o,'brass',.225,.275,.040,0,.0075,.004,(.86,.68,.34));go6(o,-.095,.095,.03,.26,.0285,.004);sun6(o,0,.145,.029,.050);[bx6(o,'brass',.030,.030,.003,a*.098,.0+(b>0)*.258+.001,.027,GO6) for a in(-1,1) for b in(-1,1)];bx6(o,'brass',.012,.04,.060,.114,.125,0,GO6);m.merge(o,(0,.030,.0),rx=-.28);T(m,'brass',[(-.09,.004,.055),(-.09,.03,.03),(-.06,.19,-.045),(-.06,.004,-.12)],.004,6,GO6,k=3);T(m,'brass',[(.09,.004,.055),(.09,.03,.03),(.06,.19,-.045),(.06,.004,-.12)],.004,6,GO6,k=3);T(m,'brass',[(-.09,.028,.032),(.09,.028,.032)],.004,6,GO6);T(m,'brass',[(-.09,.022,.055),(.09,.022,.055)],.005,6,GO6);return m
def bsvas():   # tall painted vase with gold handles
    m=M();L(m,'ceramic',[(0,0),(.055,0),(.060,.012),(.034,.040),(.040,.07),(.085,.16),(.090,.21),(.060,.28),(.034,.32),(.036,.36),(.062,.39),(.058,.392),(.030,.36),(.028,.32),(0,.31)],(0,0,0),(1,1,1),n=36);[ring(m,'brass',r,.004,(0,y,0),GO6,n=36,q=5) for r,y in((.058,.006),(.035,.045),(.035,.322),(.061,.390))];[T(m,'brass',[(s*.034,.345,0),(s*.085,.36,0),(s*.105,.30,0),(s*.086,.235,0)],.006,8,GO6,k=5) for s in(-1,1)];o=M();cy(o,'ceramic',.046,.003,(0,0,0),(.93,.89,.78),rx=pi/2,n=26);ring(o,'brass',.047,.003,(0,0,.001),GO6,rx=pi/2,n=26,q=5);[S(o,'gloss',.012,(.017*np.cos(t),.017*np.sin(t),.002),(.76,.30,.36),n=8) for t in np.arange(5)*2*pi/5];S(o,'gloss',.010,(0,0,.005),(.92,.74,.36),n=8);[leaf(o,(s*.022,-.022,.004),0 if s>0 else pi,.0,.026,.012,(.26,.42,.22),.0,'oval',2,ns=1) for s in(-1,1)];m.merge(o,(0,.195,.0895));return m
def bspea():   # peacock feathers in a tall jar
    m=M();L(m,'ceramic',[(0,0),(.075,0),(.085,.04),(.095,.20),(.075,.34),(.050,.40),(.060,.43),(.056,.43),(.045,.40),(0,.39)],(0,0,0),(1,1,1),n=30);g=rnd(11)
    for i in range(15):
        a=i*2.4;r=.10+.24*g.rand();h=.78+.34*g.rand();p=curve([(.015*np.cos(a),.40,.015*np.sin(a)),(r*.45*np.cos(a),h*.75,r*.45*np.sin(a)),(r*np.cos(a),h,r*np.sin(a))],7);T(m,'matte',p[::2],.0022,3,(.55,.50,.34));d=p[-1]-p[-2];d/=np.linalg.norm(d);o=M();ell=lambda R,k,z,C,mat='gloss':upr(o,mat,np.array([(R*np.cos(t),R*k*np.sin(t)+R*.25) for t in np.linspace(0,2*pi,13)[:-1]]),z,.001,C,.0)
        ell(.038,1.35,0,(.22,.40,.16),'matte');ell(.027,1.2,.0012,(.72,.52,.20));ell(.020,1.1,.0022,(.10,.52,.52));ell(.012,1.,.0032,(.10,.12,.44));m.merge(o,tuple(p[-1]),ry=pi/2-a,rx=-.35);q=M();q.merge(o,(0,0,0),ry=pi);m.merge(q,tuple(p[-1]-np.array([0,.0,0])),ry=pi/2-a,rx=-.35)
        for k in range(8,len(p)-1,2) if len(p)>9 else range(2,len(p)-1):[leaf(m,p[k],a+s*1.1,.5,.045,.007,(.24,.40,.16),.3,'oval',2,ns=1) for s in(-1,1)]
    return m
def bsclm():   # black marble mantel clock like a small temple
    m=M();w,h,d=.40,.27,.15;C=(.10,.10,.105);bx6(m,'marbt',w+.05,.03,d+.04,0,0,0,C,r=.004);bx6(m,'marbt',w,h-.07,d,0,.03,0,C);bx6(m,'marbt',w+.03,.022,d+.03,0,h-.04,0,C,r=.004);[(cy(m,'marbt',.016,h-.10,(s*(w/2-.035),.045,d/2+.012),(.50,.24,.18),n=16),[cy(m,'brass',.020,.012,(s*(w/2-.035),y,d/2+.012),GO6,n=16) for y in(.036,h-.052)]) for s in(-1,1)];upr(m,'marbt',np.array([(-w/2,h-.018),(w/2,h-.018),(0,h+.075)]),-d/2,d,C,.003);sun6(m,0,h+.012,d/2+.0012,.024);y=.130;cy(m,'white',.066,.004,(0,y,d/2+.001),IV6,rx=pi/2,n=36);ring(m,'brass',.069,.006,(0,y,d/2+.004),GO6,rx=pi/2,n=36)
    for i in range(12):o=M();pbx(o,'black',.004,.014,.001,(0,.052,0),IR6);m.merge(o,(0,y,d/2+.0056),rz=-i*pi/6)
    for a,l in((.8,.034),(-1.1,.050)):o=M();pbx(o,'black',.004,l,.0012,(0,l/2,0),IR6);m.merge(o,(0,y,d/2+.0066),rz=-a)
    return m
def bstea():   # silver tea service on a footed tray
    m=M();a=np.linspace(0,2*pi,41)[:-1];slab(m,'alu',np.c_[.25*np.cos(a),.17*np.sin(a)],.012,.007,SI6,.002);T(m,'alu',[(.25*np.cos(t),.022,.17*np.sin(t)) for t in np.linspace(0,2*pi,49)],.006,7,SI6);[S(m,'alu',.012,(x,.010,z),SI6,n=8) for x in(-.17,.17) for z in(-.09,.09)];[T(m,'alu',[(s*.24,.022,-.05),(s*.30,.035,0),(s*.24,.022,.05)],.006,7,SI6,k=4) for s in(-1,1)]
    def pot(x,z,k,sp=1,lid=1):
        L(m,'alu',[(0,0),(.030*k,0),(.034*k,.008*k),(.018*k,.022*k),(.030*k,.04*k),(.062*k,.075*k),(.066*k,.11*k),(.046*k,.15*k),(.040*k,.165*k),(0,.165*k)],(x,.019,z),SI6,n=28);lid and (L(m,'alu',[(0,0),(.040*k,0),(.026*k,.022*k),(.010*k,.030*k),(0,.030*k)],(x,.019+.165*k,z),SI6,n=22),S(m,'walnut',.010*k,(x,.019+.205*k,z),WN6,n=10));T(m,'walnut' if k>.9 else 'alu',[(x-.044*k,.019+.150*k,z),(x-.100*k,.019+.160*k,z),(x-.105*k,.019+.09*k,z),(x-.062*k,.019+.075*k,z)],.0060*k,8,WN6 if k>.9 else SI6,k=5)
        if sp:T(m,'alu',[(x+.058*k,.019+.08*k,z),(x+.095*k,.019+.10*k,z),(x+.115*k,.019+.155*k,z),(x+.130*k,.019+.165*k,z)],.010*k,9,SI6,k=5)
    pot(-.05,-.05,1.12);pot(.12,-.02,.72);pot(-.10,.075,.60,0,1);pot(.02,.09,.55,1,0);return m
def bscrd():m=M();L(m,'alu',[(0,0),(.05,0),(.052,.008),(.014,.025),(.012,.065),(.03,.078),(.115,.088),(.122,.098),(.112,.096),(0,.086)],(0,0,0),SI6,n=36);g=rnd(3);[pbx(m,'paper',.085,.0012,.050,(g.uniform(-.03,.03),.0905+.0016*i,g.uniform(-.03,.03)),(.95,.92,.84),ry=g.uniform(-1,1)) if 0 else (lambda o:(pbx(o,'paper',.085,.0012,.050,(0,0,0),(.95,.92,.84)),pbx(o,'black',.045,.0004,.003,(0,.0008,0),IR6),m.merge(o,(g.uniform(-.03,.03),.0905+.0018*i,g.uniform(-.03,.03)),ry=g.uniform(-1,1))))(M()) for i in range(7)];return m
# ---------- for children
def bsdol():   # a doll's house that looks like this very house, open at the back
    m=M();w,h,d=.52,1.00,.40;BR=(.45,.27,.20);t=.014;[bx6(m,'gloss',t,h,d,s*(w/2-t/2),.05,0,(.56,.24,.18)) for s in(-1,1)];bx6(m,'gloss',w,h,t,0,.05,d/2-t/2,BR);[bx6(m,'gloss',w-t,t,d-t,0,y,0,(.80,.66,.46)) for y in(.05,.27,.54,.79)];bx6(m,'gloss',w+.02,.02,d+.02,0,h+.05,0,(.22,.20,.19));bx6(m,'gloss',w+.10,.05,.07,0,h+.02,d/2+.02,(.17,.26,.20));[bx6(m,'gloss',.022,.06,.045,x,h-.04,d/2+.018,(.17,.26,.20)) for x in np.linspace(-w/2+.03,w/2-.03,6)];bx6(m,'walnut',w+.14,.05,d+.36,0,0,.12,WN6)
    for i,x in enumerate((-.165,0,.165)):
        for y,hh in((.31,.19),(.59,.16),(.84,.13)):
            if i==2 and y<.4:continue
            pbx(m,'gloss',.085,hh,.004,(x,y+hh/2,d/2+.001),(.62,.70,.74));ln5(m,x-.047,x+.047,y,y+hh,d/2+.004,.012,(.55,.36,.27),'gloss');pbx(m,'gloss',.005,hh,.003,(x,y+hh/2,d/2+.0042),IV6);pbx(m,'gloss',.085,.005,.003,(x,y+hh/2,d/2+.0042),IV6);bx6(m,'gloss',.125,.016,.026,x,y+hh+.004,d/2+.012,(.52,.33,.25))
    [(pbx(m,'gloss',.08,.10,.004,(x,.16,d/2+.001),(.55,.62,.66)),ln5(m,x-.044,x+.044,.11,.21,d/2+.004,.010,(.55,.36,.27),'gloss')) for x in(-.165,0)];bx6(m,'gloss',.095,.21,.008,.165,.285,d/2,(.17,.26,.20));S(m,'brass',.006,(.20,.38,d/2+.012),GO6,n=8);bx6(m,'gloss',.15,.02,.03,.165,.50,d/2+.014,(.52,.33,.25))
    for i in range(8):bx6(m,'gloss',.15,.285-.05-.030*i,.026,.165,.05,d/2+.04+.026*i,(.58,.39,.30));
    bx6(m,'gloss',.15,.235,.03,.165,.05,d/2+.014,(.58,.39,.30))
    for s in(-1,1):T(m,'gloss',[(.165+s*.075,.38,d/2+.02),(.165+s*.075,.38,d/2+.04),(.165+s*.075,.16,d/2+.245)],.009,7,(.52,.33,.25));[T(m,'gloss',[(.165+s*.075,.28-.030*i,d/2+.045+.026*i),(.165+s*.075,.375-.030*i,d/2+.045+.026*i)],.004,5,(.52,.33,.25)) for i in range(8)];bx6(m,'gloss',.024,.14,.024,.165+s*.075,.05,d/2+.255,(.52,.33,.25))
    return m
def bstrn():   # a tin locomotive with two cars
    m=M();def_=0
    def wh(o,x,z,r):cy(o,'gloss',r,.010,(x,r,z),(.62,.14,.12),rx=pi/2,n=18);cy(o,'brass',r*.35,.013,(x,r,z),GO6,rx=pi/2,n=10)
    o=M();cy(o,'gloss',.034,.15,(-.03,.075,0),(.12,.22,.18),rz=pi/2,n=24) if 0 else T(o,'gloss',[(-.02,.075,0),(.12,.075,0)],.034,24,(.12,.22,.18));[ring(o,'brass',.035,.003,(x,.075,0),GO6,n=22,rx=pi/2,q=5) if 0 else T(o,'brass',[(x,.075,0),(x+.006,.075,0)],.036,22,GO6) for x in(.02,.07,.112)];bx6(o,'gloss',.09,.10,.085,-.065,.035,0,(.62,.14,.12));bx6(o,'gloss',.11,.010,.10,-.065,.135,0,IR6);bx6(o,'gloss',.24,.016,.07,.0,.028,0,IR6);L(o,'gloss',[(0,0),(.010,0),(.010,.05),(.024,.075),(.020,.075),(0,.06)],(.095,.105,0),IR6,n=16);L(o,'brass',[(0,0),(.014,0),(.016,.014),(.008,.026),(0,.028)],(.045,.106,0),GO6,n=14);upr(o,'gloss',np.array([(.12,.012),(.165,.008),(.12,.05)]),-.035,.07,(.62,.14,.12),.002);[wh(o,x,z,r) for z in(-.040,.030) for x,r in((-.075,.036),(-.0,.036),(.085,.020))];[pbx(o,'black',.045,.04,.087,(-.065,.105,0),IR6)];m.merge(o,(.20,0,0))
    for i,C in enumerate(((.80,.58,.22),(.18,.32,.48))):o=M();bx6(o,'gloss',.20,.080,.080,0,.040,0,C);bx6(o,'gloss',.215,.012,.095,0,.120,0,IR6);bx6(o,'gloss',.21,.012,.070,0,.028,0,IR6);[pbx(o,'gloss',.026,.034,.082,(x,.088,0),IV6) for x in(-.075,-.0375,0,.0375,.075)];[wh(o,x,z,.020) for x in(-.065,.065) for z in(-.040,.030)];m.merge(o,(-.05-.235*i,0,0));T(m,'black',[(.065-.235*i,.034,0),(.10-.235*i,.034,0)],.004,6,IR6) if 1 else None
    return m
def bsblk():   # wooden blocks with letters
    m=M();g=rnd(15);F5=dict(B='110101110101110',K='101101110101101',L='100100100100111',N='110101101101101',Y='101101010010010',O='010101101101010',R='110101110101101',A='010101111101101',C='011100100100011',E='111100110100111');s=.045
    for t,(x,y,z,r) in zip('BKLYNOARCE',((-.075,0,.03,.1),(-.02,0,.035,-.15),(.035,0,.03,.05),(.09,0,.02,.3),(-.05,s,.03,.0),(.012,s,.032,.12),(-.02,2*s,.03,-.2),(.10,0,-.05,.7),(-.10,0,-.05,-.5),(.03,0,-.055,.4))):
        C=[(.74,.22,.18),(.20,.36,.56),(.24,.46,.28),(.84,.60,.20)][g.randint(4)];o=M();bx6(o,'gloss',s,s,s,0,0,0,(.88,.70,.46),r=.003);ln5(o,-s/2+.005,s/2-.005,.005,s-.005,s/2+.0006,.0025,C,'gloss');[pbx(o,'gloss',.0058,.0052,.001,((q%3-1)*.0066,s/2+.012-(q//3)*.006,s/2+.0008),C) for q,b in enumerate(F5[t]) if b=='1'];pbx(o,'gloss',s-.012,.0008,s-.012,(0,s+.0002,0),C);m.merge(o,(x,y,z),ry=r)
    return m
# ---------- to eat, Brooklyn style
def bsegg():   # chocolate egg cream in a soda glass
    m=M();L(m,'clear',[(.028,.0),(.030,.004),(.028,.05),(.040,.15),(.0385,.15),(.026,.05),(0,.012),(0,0)],(0,0,0),(1,1,1),n=28,fl=False);L(m,'gloss',[(0,.012),(.0255,.05),(.034,.115),(0,.115)],(0,0,0),(.42,.25,.15),n=26);L(m,'cotton',[(0,.115),(.034,.115),(.0385,.148),(.034,.163),(.018,.170),(0,.171)],(0,0,0),(.97,.94,.88),n=26);T(m,'gloss',[(.010,.03,0),(-.014,.25,.004)],.004,8,(.86,.30,.28));T(m,'alu',[(-.010,.03,.01),(.020,.23,-.006)],.0022,6,SI6);S(m,'alu',.006,(.020,.232,-.006),SI6,n=8);return m
def bschs():   # cheesecake with cherries, one slice out
    m=M();a=np.linspace(.38,2*pi-.02,45);R=.12;Q=np.r_[[[0,0]],np.c_[R*np.cos(a),R*np.sin(a)]];L(m,'ceramic',[(0,0),(.06,0),(.055,.010),(.02,.02),(.02,.065),(.05,.075),(.155,.080),(.158,.086),(0,.086)],(0,0,0),IV6,n=44);slab(m,'bake',Q*1.03,.086,.012,(.72,.48,.26),.002);slab(m,'cotton',Q,.098,.052,(.97,.91,.76),.0);slab(m,'gloss',Q*.88,.150,.004,(.58,.06,.10),.001);g=rnd(4)
    for i in range(34):r=R*.80*np.sqrt((i+.5)/34);t=i*2.4;t=t%(2*pi);.5<t<2*pi-.12 and S(m,'gloss',.0125,(r*np.cos(t),.160,r*np.sin(t)),(.62,.05,.09),n=10)
    return m
def bsprz():   # soft pretzels with salt on a peg
    m=M();cy(m,'oak',.055,.014,(0,0,0),(.70,.48,.28),n=24);T(m,'oak',[(0,.01,0),(0,.30,0)],.009,9,(.70,.48,.28));S(m,'oak',.014,(0,.305,0),(.70,.48,.28),n=10);T(m,'oak',[(-.10,.265,0),(.10,.265,0)],.008,8,(.70,.48,.28));g=rnd(8)
    for x,rz,z in((-.075,.05,.012),(.072,-.08,.012),(-.070,.0,-.018),(.078,.1,-.018)):
        o=M();p=curve([(-.036,-.054,.014),(-.010,-.020,.013),(.010,.006,.010),(.030,.046,.002),(.062,.034,0),(.060,-.022,0),(.034,-.060,0),(0,-.070,0),(-.034,-.060,0),(-.060,-.022,0),(-.062,.034,0),(-.030,.046,0),(-.010,.006,-.002),(.010,-.020,.004),(.036,-.054,.014)],6);T(o,'bake',p,.0125,9,(.62,.34,.15));[pbx(o,'cotton',.0036,.0036,.0036,(q[0]+g.uniform(-.005,.005),q[1]+g.uniform(-.005,.005),q[2]+.0118),(1,1,1)) for q in p[::2]];m.merge(o,(x,.235,z),rz=rz)
    return m
# ---------- outside
def bsurn():   # iron urn on a square foot, ferns and trailing ivy
    m=M();bx6(m,'black',.34,.10,.34,0,0,0,(1,1,1));bx6(m,'black',.28,.05,.28,0,.10,0,(1,1,1));L(m,'black',[(0,.15),(.10,.15),(.05,.22),(.055,.27),(.15,.33),(.21,.42),(.215,.50),(.19,.56),(.255,.61),(.26,.625),(.22,.62),(0,.58)],(0,0,0),(1,1,1),n=36);[T(m,'black',[(.21*np.cos(a),.38,.21*np.sin(a)),(.30*np.cos(a),.45,.30*np.sin(a)),(.27*np.cos(a),.55,.27*np.sin(a)),(.215*np.cos(a),.52,.215*np.sin(a))],.012,8,(1,1,1),k=5) for a in(0,pi)];cy(m,'soil',.215,.01,(0,.585,0),(1,1,1),n=28);g=rnd(5)
    for i in range(40):a=i*2.4;r=.20+.18*g.rand();c=curve([(.05*np.cos(a),.59,.05*np.sin(a)),(r*.6*np.cos(a),.80+.16*g.rand(),r*.6*np.sin(a)),(r*1.2*np.cos(a),.70+.14*g.rand(),r*1.2*np.sin(a))],5);T(m,'matte',c,.0026,4,(.17,.30,.10));[leaf(m,p,a+s*1.25,.15,.085*(1-.5*t),.030,(.16,.33,.11),.2,'oval',2,ns=1) for t,p in zip(np.linspace(0,1,len(c)),c) for s in(-1,1) if t>.12]
    for i in range(9):a=i*2*pi/9+.2;c=curve([(.20*np.cos(a),.61,.20*np.sin(a)),(.275*np.cos(a),.60,.275*np.sin(a)),(.285*np.cos(a+.1),.46-.12*g.rand(),.285*np.sin(a+.1))],4);T(m,'matte',c,.0025,4,(.20,.26,.12));[leaf(m,p,a+g.uniform(-1,1),-.4,.045,.036,(.20,.36,.16),.2,'oval',2,ns=1) for p in c[2:]]
    return m
def bsfnc(w=1.5):   # a length of iron fence with pointed bars
    m=M();h=1.0;C=(1,1,1);[bx6(m,'black',.045,h+.08,.045,s*(w/2-.022),0,0,C) for s in(-1,1)];[L(m,'black',[(0,0),(.035,0),(.030,.02),(.040,.05),(.015,.09),(0,.12)],(s*(w/2-.022),h+.08,0),C,n=12) for s in(-1,1)];[bx6(m,'black',w-.05,.028,.020,0,y,0,C) for y in(.10,.72,.86)];n=round((w-.1)/.125)
    for i in range(n):
        x=-w/2+.045+(w-.09)*(i+.5)/n;T(m,'black',[(x,.02,0),(x,h-.04,0)],.008,6,C);L(m,'black',[(0,0),(.010,.0),(.022,.025),(.010,.06),(0,.10)],(x,h-.05,0),C,n=8);ring(m,'black',.045,.005,(x+(w-.09)/n/2,.803,0),C,n=16,rx=pi/2,q=5) if i<n-1 else None
    return m
def bsgbn():   # cast-iron garden seat: fern leaves in the back
    m=M();w,d=1.16,.46;C=(1,1,1);[bx6(m,'black',w,.018,.045,0,.42,-d/2+.045+.062*i,C,r=.005) for i in range(7)]
    for s in(-1,1):x=s*(w/2-.02);T(m,'black',[(x,0,d/2-.02),(x,.20,d/2-.08),(x,.42,d/2-.03),(x,.60,d/2-.02),(x,.66,d/2-.10),(x,.62,-d/2+.10)],.018,8,C,k=5);T(m,'black',[(x,0,-d/2-.04),(x,.22,-d/2+.06),(x,.42,-d/2+.02),(x,.72,-d/2-.05)],.018,8,C,k=5);T(m,'black',[(x,.12,d/2-.05),(x,.20,0),(x,.12,-d/2+.0)],.010,7,C,k=4)
    T(m,'black',[(-w/2+.02,.72,-d/2-.05),(-w*.36,.88,-d/2-.08),(0,.95,-d/2-.09),(w*.36,.88,-d/2-.08),(w/2-.02,.72,-d/2-.05)],.016,8,C,k=6)
    for i in range(9):
        t=-1+2*i/8;x0=t*w*.30;x1=t*w*.45;H=.90-.16*t*t;c=curve([(x0,.44,-d/2+.02),((x0+x1)/2,(.44+H)/2,-d/2-.03),(x1,H,-d/2-.082)],6);T(m,'black',c,.007,6,C)
        for k,p in enumerate(c[1:-1]):
            for s in(-1,1):q=p+np.array([s*.060,.045,-.004]);T(m,'black',[tuple(p),tuple((p+q)/2+[0,.018,0]),tuple(q)],.0055,5,C,k=3)
    return m
def bshit():   # hitching post with a horse's head
    m=M();L(m,'black',[(0,0),(.10,0),(.10,.05),(.055,.09),(.045,.12),(.038,.88),(.058,.92),(.050,.96),(.036,.99),(0,.99)],(0,0,0),(1,1,1),n=20);T(m,'black',[(0,.97,-.02),(0,1.08,-.035),(0,1.19,-.015),(0,1.235,.045),(0,1.20,.125),(0,1.150,.185)],.052,14,(1,1,1),k=6,taper=None) if 0 else None;c=curve([(0,.96,-.01),(0,1.07,-.03),(0,1.18,-.01),(0,1.225,.05),(0,1.185,.125),(0,1.135,.180)],6);n=len(c)
    for i,p in enumerate(c):t=i/(n-1);r=.058-.012*t if t<.55 else .052-.050*(t-.55);S(m,'black',r,tuple(p),(1,1,1),n=14)
    S(m,'black',.033,(0,1.128,.188),(1,1,1),n=12);[upr(m,'black',np.array([(s*.028-.012,1.255),(s*.028+.012,1.255),(s*.032,1.315)]),-.01,.018,(1,1,1),.003) for s in(-1,1)];[S(m,'black',.009,(s*.042,1.205,.085),(1,1,1),n=8) for s in(-1,1)];[S(m,'black',.018,(.006*np.sin(i*2),1.06+.030*i,-.082+.010*np.sin(i)+.0025*i*i*.7),(1,1,1),n=8) for i in range(7)];ring(m,'brass',.045,.006,(0,1.075,.185),GO6,n=22,rx=pi/2);return m
def bsboo():m=M();bx6(m,'stone' if 0 else 'black',.34,.035,.20,0,0,0,(1,1,1),r=.006);[T(m,'black',[(s*.12,.03,0),(s*.12,.17,0),(s*.09,.215,0),(s*.06,.19,0),(s*.075,.165,0)],.010,8,(1,1,1),k=5) for s in(-1,1)];bx6(m,'black',.24,.030,.008,0,.10,0,(1,1,1));return m
def bslmp():   # gas street lamp for a garden: fluted post, crossbar, four-sided lantern
    m=M();C=(1,1,1);L(m,'black',[(0,0),(.14,0),(.14,.06),(.09,.12),(.10,.30),(.06,.38),(.045,.42),(.036,1.60),(.055,1.64),(.030,1.70),(.026,1.90),(0,1.90)],(0,0,0),C,n=16);T(m,'black',[(-.24,1.72,0),(.24,1.72,0)],.011,8,C);[S(m,'black',.018,(s*.24,1.72,0),C,n=10) for s in(-1,1)]
    def fru(y0,r0,y1,r1,mat,c):
        for i in range(4):a=i*pi/2+pi/4;b=a+pi/2;P=np.array([(r0*np.cos(a),y0,r0*np.sin(a)),(r0*np.cos(b),y0,r0*np.sin(b)),(r1*np.cos(b),y1,r1*np.sin(b)),(r1*np.cos(a),y1,r1*np.sin(a))]);nn=np.cross(P[1]-P[0],P[2]-P[0]);o=P.mean(0)*[1,0,1];F=np.array([[0,1,2],[0,2,3]]) if nn@o>0 else np.array([[0,2,1],[0,3,2]]);nn=nn if nn@o>0 else -nn;m.add(mat,P,F,P[:,:2],c,np.tile(nn/np.linalg.norm(nn),(4,1)))
    fru(1.92,.12,2.28,.20,'shade',(1,.95,.82));fru(2.28,.23,2.42,.07,'black',C);fru(2.42,.07,2.50,.05,'black',C);[T(m,'black',[(.12*np.cos(a),1.91,.12*np.sin(a)),(.205*np.cos(a),2.29,.205*np.sin(a))],.010,6,C) for a in np.arange(4)*pi/2+pi/4];bx6(m,'black',.19,.022,.19,0,1.90,0,C);bx6(m,'black',.34,.022,.34,0,2.272,0,C);L(m,'black',[(0,0),(.05,0),(.03,.03),(.035,.05),(0,.10)],(0,2.50,0),C,n=12);return m
def bslin():   # washing on a line between two pulleys
    m=M();w=2.6;h=1.95;[(bx6(m,'black',.05,h+.10,.05,s*w/2,0,0,(.30,.20,.13)),bx6(m,'black',.32,.05,.32,s*w/2,0,0,(.30,.20,.13)),cy(m,'alu',.045,.018,(s*(w/2-.03),h,.04),SI6,rx=pi/2,n=18)) for s in(-1,1)];[T(m,'cord',[(-w/2+.03,h+q*.045,.04),(0,h+q*.045-.05,.04),(w/2-.03,h+q*.045,.04)],.004,5,(.88,.84,.74),k=6) for q in(-1,1)];g=rnd(21);CC=[(.95,.94,.90),(.62,.74,.80),(.95,.94,.90),(.80,.44,.42),(.94,.90,.78)]
    for i,(x,ww,hh) in enumerate(((-.88,.62,.95),(-.28,.42,.60),(.22,.46,.72),(.70,.34,.52),(1.02,.20,.42))):
        y=h-.05-.045*(1-(2*x/w)**2);nx,ny=13,7;P=np.array([(x+(u-.5)*ww,y-v*hh,.04+.020*np.sin(u*9+i*2)*(.35+v)+.03*v*np.sin(i+1.)) for v in np.linspace(0,1,ny) for u in np.linspace(0,1,nx)]);F=np.array([f for a in range(ny-1) for b in range(nx-1) for f in([a*nx+b,(a+1)*nx+b,(a+1)*nx+b+1],[a*nx+b,(a+1)*nx+b+1,a*nx+b+1])]);N=smooth(P,F);q=1 if N[:,2].mean()>0 else -1;F=F if q>0 else F[:,::-1];N=N*q;m.add('cotton',P+N*.002,F,P[:,:2],CC[i],N);m.add('cotton',P-N*.002,F[:,::-1],P[:,:2],CC[i],-N);[pbx(m,'oak',.010,.050,.012,(x+s*ww*.42,y+.012,.04),(.78,.58,.36)) for s in(-1,1)]
    return m
# ---------- doors: walnut, two leaves for the front, an etched pane above a burl panel
def bsdor(n=0,op=False):
    W=(.92,1.62,2.72)[n];H=2.10;m=M();L_=(1,2,4)[n];w=W/L_;t=.046
    def lf(o,s):
        c=s*w/2;[fb6(o,'walnut',.105,H,t,c+q*(w/2-.0535),0,0,WN6) for q in(-1,1)];g=w-.21;[fb6(o,'walnut',g,hh,t,c,y,0,WN6) for y,hh in((0,.20),(.74,.13),(H-.13,.13))];fb6(o,'walnut',g,.55,.020,c,.195,0,WN6);fb6(o,'walnut',g,H-1.0,.014,c,.87,0,WN6) if not n==1 else pbx(o,'clear',g,H-1.0,.006,(c,.87+(H-1.0)/2,0),(1,1,1))
        for z in(-1,1):
            q=M();fb6(q,'walnut',g-.012,.53,.012,0,.205,.0135,BU6);go6(q,-g/2+.035,g/2-.035,.245,.695,.0205,.005);sun6(q,0,.47,.0205,min(.10,g*.26))
            if n==1:o1=.0045;ln5(q,-g/2+.035,g/2-.035,.92,H-.18,o1,.006,(.95,.95,.94),'paper');sun6(q,0,1.43,o1,min(.11,g*.30),(.95,.95,.94),'paper');[pbx(q,'paper',.004,.30,.001,(0,y,o1),(.95,.95,.94)) for y in(1.16,1.70)]
            else:fb6(q,'walnut',g-.012,H-1.012,.012,0,.876,.0135,BU6);go6(q,-g/2+.035,g/2-.035,.92,H-.175,.0205,.005)
            o.merge(q,(c,0,0),ry=0 if z>0 else pi)
        [(fb6(o,'brass',.050,.19,.006,c+s*(w/2-.053),.93,z*(t/2+.003),GO6),S(o,'brass',.028,(c+s*(w/2-.053),1.03,z*(t/2+.045)),GO6,n=10),T(o,'brass',[(c+s*(w/2-.053),1.03,z*t/2),(c+s*(w/2-.053),1.03,z*(t/2+.03))],.010,8,GO6)) for z in(-1,1)]
    for i in range(L_):
        s=1 if i%2==0 else -1;pair=i//2;pw=W/max(1,L_//2);x=-W/2 if L_==1 else -W/2+pair*pw+(0 if s>0 else pw);o=M();lf(o,s);m.merge(o,(x,0,0),ry=(-s*1.50 if op else 0))
    return m
KM36={};DN='Eastlake'
add12(DN,'Seating',[('bs_chr','Parlor chair with a spindled crest','side chair tufted plush walnut brownstone',bschr,PL6),('bs_arm','Parlor armchair with spindles','easy chair tufted plush walnut brownstone',lambda:bschr(1,1),PL6),('bs_set','Parlor settee for two','loveseat sofa tufted plush brownstone',lambda:bschr(2,1),PL6),('bs_sof','Parlor sofa with a high middle','couch three seat tufted plush brownstone',lambda:bschr(3,1,1),PL6),('bs_rok','Platform rocker','rocking chair springs plush brownstone',bsrok,PL6),('bs_din','Dining chair with cane and spindles','walnut crest brownstone',bsdin,WD6),('bs_bor','Round tufted seat with a fern','ottoman pouf hall lobby plush brownstone',bsbor,PL6),('bs_hal','Hall settle with a lid','bench storage spindles entry brownstone',bshal,PL6)])
add12(DN,'Tables',[('bs_ctr','Marble center table','parlor turned columns brownstone',bsctr,WD6),('bs_dtb','Dining table that pulls apart','extension leaves turned legs brownstone',bsdtb,WD6),('bs_stb','Small spindled side table','square lamp table shelf brownstone',bsstb,WD6),('bs_lib','Library table with a leather top','desk writing drawers brownstone',bslib,PL6),('bs_dsk','Roll-front desk with pigeonholes','secretary office letters brownstone',bsdsk,WD6),('bs_nst','Marble-top night stand','nightstand bedside sunflower brownstone',bsnst,WD6)])
add12(DN,'Storage',[('bs_buf','Sideboard with mirror and spindled shelves','buffet dining marble crest brownstone',bsbuf,WD6),('bs_bks','Bookcase with glass doors and spindles','library shelves brownstone',bsbks,WD6),('bs_ete','Whatnot of five shelves','etagere corner curio spindles brownstone',bsete,WD6),('bs_wdr','Wardrobe with mirrored doors','armoire closet crest brownstone',bswdr,WD6),('bs_drs','Dresser with a tall mirror','chest drawers marble candle shelves brownstone',bsdrs,WD6),('bs_tre','Hall stand with mirror and hat pegs','hall tree umbrella coat entry brownstone',bstre,WD6),('bs_mus','Music cabinet','sheet music burl sunflower brownstone',bsmus,WD6)])
add12(DN,'Beds',[('bs_bed','Walnut bed with a towering headboard','queen crest burl sunflowers brownstone',bsbed,PL6),('bs_bd2','Single walnut bed with a crest','twin burl sunflowers brownstone',lambda:bsbed(.98),PL6),('bs_cra','Swinging cradle','baby spindles nursery brownstone',bscra,PL6)])
add12(DN,'Heating and cooling',[('bs_man','Marble mantel with a coal grate and gilded mirror','fireplace overmantel arch brownstone',bsman)])
add12(DN,'Heating and cooling',[('bs_reg','Pierced iron warm-air grille','register vent furnace brownstone',bsreg,IR_)],'w')
add12(DN,'Lamps',[('bs_gas','Six-arm gasolier','chandelier ceiling gaslight brass brownstone',bsgas),('bs_gs3','Three-arm gasolier','chandelier ceiling gaslight brass brownstone',lambda:bsgas(3,.32,.90)),('bs_hlg','Hall lantern of ruby glass','pendant ceiling brass red brownstone',bshlg),('bs_cei','Small glass bowl ceiling light','flush brass hall closet brownstone',bscei)],'c')
add12(DN,'Lamps',[('bs_sco','Gas bracket with an etched shade','sconce wall light brass brownstone',bssco)],'w')
add12(DN,'Lamps',[('bs_tbl','Parlor lamp with painted roses','table oil lamp globe brownstone',bstbl,PT6),('bs_stu','Study lamp with a green shade','table desk student oil brass brownstone',bsstu),('bs_flo','Standing piano lamp with a frilled shade','floor lamp brass marble fringe brownstone',bsflo)])
add12(DN,'Wall art',[('bs_pie','Pier mirror from floor to crest','tall hall parlor marble shelf brownstone',bspie,WD6),('bs_ovm','Oval gilded mirror','looking glass wall brownstone',bsovm),('bs_brg','Etching of the new bridge','picture river towers ships new york brooklyn',bsbrg,WD6),('bs_sam','Stitched sampler of a brownstone','needlework letters house trees brooklyn',bssam,WD6),('bs_clk','Wall clock with a crest','pendulum time spindles brownstone',bsclk,WD6),('bs_bel','Row of call bells','servants kitchen springs wall brownstone',bsbel,WD6),('bs_spk','Speaking tube','whistle talk between floors wall brownstone',bstub_)],'w')
add12(DN,'Kitchen',[('bs_rng','Black iron coal range','stove oven cooker nickel sunflower brownstone',bsrng),('bs_ice','Oak icebox','refrigerator cold ice block brass brownstone',bsice),('bs_sin','Soapstone sink on turned legs','kitchen basin brass taps brownstone',bssin,WD6),('bs_bs1','Walnut base cabinet with doors','lower counter marble brownstone',bsbas,WD6),('bs_bs2','Walnut base cabinet with drawers','lower counter marble brownstone',lambda:bsbas(1),WD6),('bs_isl','Kitchen work table with drawers','island baking brownstone',bsisl,WD6),('bs_grd','Coffee grinder','mill crank red bowl brownstone',bsgrd),('bs_ket','Copper teakettle','tea stove pot brownstone',bsket)])
add12(DN,'Kitchen',[('bs_upr','Wall cupboard with glass doors and a rail','upper dishes spindles brownstone',bsupr,WD6)],'w')
add12(DN,'Bathroom',[('bs_tub','Copper bathtub in a walnut case','bath paneled brownstone',bstbx,WD6),('bs_toi','High-tank toilet with a pull chain','water closet oak blue flowers brownstone',bstoi),('bs_wst','Marble washstand with a painted bowl','sink vanity roses brownstone',bswst,WD6)])
add12(DN,'Bathroom',[('bs_mdc','Walnut medicine cabinet with a crest','mirror bathroom wall brownstone',bsmdc,WD6)],'w')
add12(DN,'Little things',[('bs_ste','Stereo viewer and cards','stereoscope photographs three dimensional brownstone',bsste),('bs_dom','Wax flowers under a glass dome','bell jar bouquet brownstone',bsdom),('bs_alb','Photograph album on a brass stand','plush clasp family brownstone',bsalb,PL6),('bs_vas','Tall painted vase with gold handles','mantel flowers brownstone',bsvas,PT6),('bs_pea','Peacock feathers in a jar','vase plumes parlor brownstone',bspea,PT6),('bs_clm','Black marble mantel clock','temple columns time brownstone',bsclm),('bs_tea','Silver tea service on a tray','teapot sugar milk brownstone',bstea),('bs_crd','Tray for calling cards','silver visitors hall brownstone',bscrd)])
add12(DN,'Kids',[('bs_dol','Doll\'s house shaped like a brownstone','toy dollhouse stoop',bsdol),('bs_trn','Tin train with two cars','toy locomotive steam',bstrn),('bs_blk','Alphabet blocks','toy wood letters',bsblk)])
add12(DN,'Food',[('bs_egg','Chocolate egg cream','soda fountain drink brooklyn milk syrup seltzer',bsegg),('bs_chs','Cheesecake with cherries','dessert new york brooklyn cake stand',bschs),('bs_prz','Soft pretzels on a stand','salt snack street new york brooklyn',bsprz)])
add12(DN,'Garden',[('bs_urn','Iron urn with ferns and ivy','planter pot stoop brownstone',bsurn,IR_),('bs_gbn','Iron garden seat with fern leaves','bench cast outdoor brownstone',bsgbn,IR_),('bs_hit','Hitching post with a horse\'s head','iron ring sidewalk brownstone',bshit,IR_),('bs_boo','Iron boot scraper','door step mud stoop brownstone',bsboo,IR_),('bs_lin','Washing on a line','laundry clothesline pulley backyard brownstone',bslin)])
add12(DN,'Fences',[('bs_fnc','Iron fence with pointed bars','railing areaway front brownstone',bsfnc,IR_)])
add12(DN,'Outdoor lights',[('bs_lmp','Gas street lamp','post lantern garden path brownstone',bslmp,IR_)])
for j_,x_ in enumerate(('','w','q')):
    for o_ in(0,1):KIT2.append(('drbst'+x_+('_o' if o_ else ''),'Walnut door with a burl panel' if not(j_ or o_) else '','eastlake victorian sunflower etched glass brownstone doorway door' if not(j_ or o_) else '','d','Doors',OO(bsdor,j_,bool(o_)),WD6))
_h=[('linen','chr arm set sof rok bor hal lib bed bd2 cra alb'),('walnut','din ctr dtb stb dsk nst buf bks ete wdr drs tre mus pie brg sam clk bel sin bs1 bs2 isl upr tub wst mdc'),('black','reg urn gbn hit boo fnc lmp'),('ceramic','tbl vas pea')]
for _m,_l in _h:KM36.update({'bs_'+i:_m for i in _l.split()})
KM36.update({'drbst'+x_+o_:'walnut' for x_ in('','w','q') for o_ in('','_o')})
LAMP.update(bs_gas=(1,2.2),bs_gs3=(1,1.6),bs_hlg=(0,1.4),bs_cei=(0,1.5),bs_sco=(0,.8),bs_tbl=(0,.8),bs_stu=(1,.7),bs_flo=(1,1.3),bs_lmp=(0,1.3),bs_man=(0,.7))
