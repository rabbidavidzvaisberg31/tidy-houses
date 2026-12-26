"""Made for the New Orleans shotgun house of 1895 (runs in kit2's namespace, after kit31): cypress, iron scrolls, painted porch chairs, gas lamps, and a whole street band. All our own drawing."""
CY2=(.78,.55,.34);CYD=(.50,.32,.19);IR2=(.055,.056,.06);BR2=(.93,.74,.36);CP2=(.72,.40,.24);SV2=(.86,.87,.89);WH2=(.96,.95,.91);IV2=(.95,.91,.80)
PT2=['#5f9a98','#f2efe6','#c9713f','#e0b04a','#8a3b3a','#3f5a4a','#e6a9a4','#5a7fa8','#3a3a3a'];FB2=['#8a3b3a','#3f6a62','#c99a45','#6a4a72','#dccfb6','#4a6688','#b9694f'];WD2=['#ffffff','#c98f60','#8a5a3c','#4a352a','#e9e4d8','#7fa39a']
def bx2(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):BW(m,mat,w,h,d,(x,y+h/2,z),C,r=r,uvrot=h>max(w,d) if mat=='oak' else False,**k)   # y is the under side
def trn(m,mat,x,z,y0,y1,r,C,q=0):   # a turned post: beads, a vase, a slim shaft
    h=y1-y0;P=[(0,0),(r*.62,0),(r*.80,.03),(r*.55,.07),(r*.95,.10),(r*.60,.14),(r*.72,.22),(r,.36),(r*.70,.52),(r*.52,.60),(r*.92,.64),(r*.55,.68),(r*.75,.80),(r*.60,.90),(r*.95,.95),(r*.8,1.),(0,1.)];L(m,mat,[(a,y0+b*h) for a,b in P],(x,0,z),C,n=14,sm=0,fl=False)
def scr2(m,mat,x,y,z,R,s,r,C,t0=0.,n=26,turn=1.35):   # a flat iron curl that winds in; s=-1 mirrors it
    a=np.linspace(0,2*pi*turn,n);q=R*(1-.86*a/a[-1]);T(m,mat,[(x+s*(R-q_*np.cos(b+t0)) ,y+q_*np.sin(b+t0),z) for q_,b in zip(q,a)],r,6,C)
def bell2(m,mat,R,l,r0,at,C,**k):   # the flare of a horn, open toward +y, thin metal seen from both sides
    t=np.linspace(0,1,15);o=r0+(R-r0)*(t**4.2*.80+t**1.5*.20);P=[(a,b*l) for a,b in zip(o,t)];P+=[(R+.003,l+.002),(R-.001,l+.004)]+[(max(a-.0025,.001),b*l) for a,b in zip(o[::-1],t[::-1])];L(m,mat,P,at,C,n=40,fl=False,**k)
def legs3(m,R,h,C=IR2,r=.007,x=0,z=0):[T(m,'black',[(x,h,z),(x+R*.55*np.cos(a),h*.55,z+R*.55*np.sin(a)),(x+R*np.cos(a),.008,z+R*np.sin(a))],r,8,C,k=4) for a in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]
# ---------- the band
def notru():   # trumpet, bell down on its peg
    m=M();cy(m,'black',.075,.012,(0,0,0),IR2,n=36);cy(m,'black',.012,.12,(0,.01,0),IR2,n=12);o=M();B2='brass'
    bell2(o,B2,.062,.26,.0058,(0,0,0),BR2);T(o,B2,[(0,.0,0),(0,-.16,0),(-.012,-.185,0),(-.035,-.195,0),(-.058,-.185,0),(-.07,-.16,0),(-.07,.10,0),(-.058,.125,0),(-.035,.135,0),(-.012,.125,.014),(0,.10,.018),(0,-.24,.018)],.0058,10,BR2);cy(o,'steel',.0075,.07,(0,-.29,.018),SV2,n=14);cy(o,'steel',.007,.024,(0,-.313,.018),SV2,r2=.0135,n=18,rz=0)
    for i in range(3):y=-.045+i*.032;cy(o,B2,.0115,.115,(-.095,y,.009),BR2,n=16,rz=-pi/2);cy(o,'steel',.004,.024,(.018,y,.009),SV2,n=8,rz=-pi/2);cy(o,'gloss',.0095,.005,(.042,y,.009),WH2,n=14,rz=-pi/2)
    m.merge(o,(0,.285,0),rx=pi);return m
def notro():   # trombone standing on its bell
    m=M();legs3(m,.23,.40);cy(m,'black',.008,.40,(0,.36,0),IR2,n=12);o=M();bell2(o,'brass',.108,.40,.0085,(0,0,0),BR2);T(o,'brass',[(0,0,0),(0,-.34,0),(-.015,-.385,0),(-.05,-.405,0),(-.085,-.385,0),(-.10,-.34,0),(-.10,.12,0)],.0085,10,BR2);[T(o,'brass',[(-.10+s*0,.10,.045*q),(-.10,.72,.045*q)],.0075,10,BR2) for q in(-1,1) for s in(0,)];T(o,'brass',[(-.10,.72,-.045),(-.10,.755,-.03),(-.10,.768,0),(-.10,.755,.03),(-.10,.72,.045)],.0085,10,BR2,k=3)
    [T(o,'brass',[(-.10,y,-.045),(-.10,y,.045)],.005,8,BR2) for y in(.12,.20)];T(o,'brass',[(-.10,-.20,0),(0,-.20,0)],.005,8,BR2);cy(o,'steel',.009,.04,(-.10,.055,.045),SV2,r2=.015,n=16);m.merge(o,(0,.79,0),rx=pi);T(m,'black',[(0,.42,0),(0,.44,.05),(-.03,.46,.09)],.006,8,IR2) if 0 else None;return m
def nocla():   # clarinet on its peg
    m=M();cy(m,'gloss',.07,.014,(0,0,0),CYD,n=32);o=M();L(o,'gloss',[(.036,.014),(.034,.02),(.020,.07),(.0145,.10),(.0145,.52),(.013,.60),(.0115,.625),(.004,.69),(0,.69)],(0,0,0),(.035,.032,.032),n=20);[ring(o,'steel',.0155,.0022,(0,y,0),SV2,n=20,q=6) for y in(.10,.31,.52,.62)]
    for i in range(6):y=.17+.047*i+(.03 if i>2 else 0);ring(o,'steel',.0075,.0018,(0,y,.0155),SV2,n=16,rx=pi/2,q=6)
    [T(o,'steel',[(s*.010,a,.013),(s*.014,(a+b)/2,.016),(s*.008,b,.016)],.0017,6,SV2) for s,a,b in((1,.12,.28),(-1,.14,.26),(1,.34,.50),(-1,.36,.48))];[S(o,'steel',.0065,(s*.012,y,.013),SV2,sy=.5,n=10) for s,y in((1,.12),(-1,.14),(1,.34),(-1,.36),(1,.50))];m.merge(o);return m
def nosax():   # saxophone on a folding stand
    m=M();legs3(m,.19,.34,x=.02,z=-.03);o=M();P=[(-.115,.735,0),(-.085,.765,0),(-.035,.76,0),(-.002,.725,0),(.004,.66,0),(.010,.45,0),(.018,.24,0),(.030,.13,0),(.075,.075,0),(.125,.085,0),(.152,.14,0),(.162,.24,0)];limb(o,'brass',P,[.012,.015,.018,.021,.026,.037,.050,.060,.066,.069,.070,.074],None,BR2,sq=2,n=18,k=5,cap=False);bell2(o,'brass',.066,.16,.036,(.160,.235,0),BR2,rz=-.10);T(o,'plas',[(-.110,.738,0),(-.165,.70,0)],.0105,12,(.05,.05,.05))
    for i,(y,r) in enumerate(((.62,.011),(.575,.012),(.53,.012),(.44,.014),(.39,.015),(.34,.016),(.27,.019),(.215,.021))):x=np.interp(y,(.13,.24,.45,.66),(.030,.018,.010,.004));w=np.interp(y,(.13,.24,.45,.66),(.030,.025,.0185,.013));cy(o,'brass',r,.006,(x,y,w+.004),BR2,n=18,rx=pi/2);cy(o,'gloss',r*.62,.003,(x,y,w+.009),IV2,n=14,rx=pi/2)
    [T(o,'brass',[(x,a,z),(x,b,z)],.0028,6,BR2) for x,a,b,z in((-.022,.25,.62,.022),(.040,.20,.58,.024),(.050,.12,.30,.030))];[cy(o,'brass',.024,.007,(.200+.0,y,.018),BR2,n=20,rx=pi/2,rz=0) for y in()];[cy(o,'brass',.021,.006,(x,y,.040),BR2,n=20,rx=pi/2) for x,y in((.150,.16),(.158,.225))];m.merge(o,(0,.06,0),rx=-.10);return m
def notub():   # tuba on the floor, bell up
    m=M();C=BR2;a=np.linspace(0,2*pi,30);rl=lambda w,h,cx,cy_,z:[(cx+w*np.sign(np.cos(t))*abs(np.cos(t))**.62,cy_+h*np.sign(np.sin(t))*abs(np.sin(t))**.62,z) for t in a[:-1]]
    limb(m,'brass',[(.10,.72,0),(.115,.45,0),(.115,.22,0),(.09,.10,0),(.02,.055,0),(-.09,.055,0),(-.16,.10,0),(-.185,.22,0),(-.185,.48,0),(-.16,.58,0),(-.10,.62,0),(-.04,.58,0),(-.03,.50,0)],[.13,.115,.105,.098,.092,.085,.078,.070,.060,.052,.045,.038,.034],None,C,sq=2,n=18,k=5,cap=False);bell2(m,'brass',.205,.34,.066,(.098,.70,0),C);limb(m,'brass',rl(.085,.17,-.035,.33,.052),.026,None,C,sq=2,n=12,k=2,loop=True);limb(m,'brass',rl(.055,.12,-.035,.32,.080),.020,None,C,sq=2,n=12,k=2,loop=True)
    for i in range(3):x=-.075+.04*i;cy(m,'brass',.017,.17,(x,.26,.105),C,n=18);cy(m,'steel',.005,.03,(x,.43,.105),SV2,n=8);cy(m,'gloss',.012,.006,(x,.458,.105),WH2,n=16)
    T(m,'brass',[(-.10,.50,.08),(-.14,.62,.09),(-.10,.70,.13),(-.02,.72,.17)],.0085,10,C,k=5);cy(m,'steel',.011,.03,(-.02,.72,.165),SV2,r2=.018,n=18,rx=pi/2);[T(m,'brass',[(-.17,y,.03),(.10,y,.03)],.006,8,C) for y in(.24,.44)];legs3(m,.21,.10,x=-.03);return m
def fid2(m,k,C,end=0):   # fiddle shape, body standing on its lower end at y=0; k is the size, 1 is a fiddle
    t=np.linspace(0,1,25);w=np.interp(t,(0,.05,.14,.28,.38,.46,.55,.62,.72,.84,.94,1),(.030,.075,.100,.098,.076,.057,.058,.074,.083,.078,.050,.022));Q=np.r_[np.c_[w,t*.356],np.c_[-w[::-1],t[::-1]*.356]]*k;upr(m,'gloss',Q,-.019*k,.036*k,C,.004*k);K2=(.045,.04,.04)
    for s in(-1,1):T(m,'plas',[(s*.030*k,.205*k,.0178*k),(s*.036*k,.19*k,.0178*k),(s*.036*k,.16*k,.0178*k),(s*.043*k,.145*k,.0178*k)],.0022*k,6,(.02,.015,.012),k=4);[cy(m,'plas',.0035*k,.001*k,(s*x*k,y*k,.0172*k),(.02,.015,.012),n=10,rx=pi/2) for x,y in((.029,.207),(.044,.143))]
    BW(m,'gloss',.028*k,.135*k,.020*k,(0,.415*k,-.004*k),C,r=.007*k);upr(m,'gloss',np.array([(-.012,.48),(.012,.48),(.018,.30),(.021,.225),(-.021,.225),(-.018,.30)])*k,.010*k,.010*k,K2,.002*k);BW(m,'gloss',.022*k,.080*k,.022*k,(0,.515*k,-.004*k),C,r=.005*k);[cy(m,'gloss',.0085*k,.028*k,(0-.014*k,.562*k,-.008*k),C,n=16,rz=-pi/2)];[(cy(m,'gloss',.0032*k,.028*k,((.010 if s>0 else -.038)*k,y*k,-.002*k),K2,n=8,rz=-pi/2)) for s,y in((1,.50),(-1,.512),(1,.527),(-1,.54))]
    upr(m,'gloss',np.array([(-.007,.02),(.007,.02),(.018,.10),(.016,.112),(-.016,.112),(-.018,.10)])*k,.020*k,.006*k,K2,.002*k);BW(m,'oak',.040*k,.028*k,.004*k,(0,.170*k,.030*k),CY2,r=.001*k);[T(m,'steel',[(x*.6*k,.11*k,.026*k),(x*k,.172*k,.045*k*.98),(x*.55*k,.48*k,.022*k)],.0005*k+.0002,5,SV2) for x in(-.015,-.005,.005,.015)]
    if end:cy(m,'steel',.004*k,end,(0,-end,0),SV2,n=8)
def nobas():m=M();cy(m,'black',.19,.014,(0,0,0),IR2,n=44);T(m,'black',[(0,.01,-.10),(0,.52,-.16),(0,.74,-.17)],.011,8,IR2);T(m,'black',[(-.16,.60,.02),(-.17,.60,-.10),(0,.62,-.17),(.17,.60,-.10),(.16,.60,.02)],.009,8,IR2,k=4);o=M();fid2(o,3.05,(.42,.19,.09),.12);m.merge(o,(0,.13,0),rx=-.06);return m
def nofid():   # fiddle and bow on the wall
    m=M();BW(m,'oak',.05,.09,.012,(-.035,.55,.006),CYD,r=.003);[T(m,'black',[(-.035+s*.016,.555,.01),(-.035+s*.018,.548,.05),(-.035+s*.020,.558,.058)],.003,6,IR2,k=3) for s in(-1,1)];o=M();fid2(o,1,(.55,.24,.10));m.merge(o,(-.035,.05,.042));T(m,'gloss',[(.12,.02,.022),(.112,.30,.020),(.12,.72,.022)],.0042,8,(.30,.13,.07),k=5);T(m,'linen',[(.112,.05,.022),(.112,.71,.022)],.0018,5,(.95,.93,.86));BW(m,'gloss',.014,.035,.014,(.114,.055,.022),(.05,.04,.04),r=.003);cy(m,'black',.004,.03,(.112,.60,0),IR2,n=8,rx=pi/2);return m
def noban():   # banjo on a stand
    m=M();legs3(m,.20,.26,z=-.03);T(m,'black',[(0,.24,-.03),(0,.46,-.12)],.007,8,IR2);[T(m,'black',[(0,.20,-.03),(s*.09,.17,0),(s*.095,.18,.08),(s*.095,.20,.09)],.006,8,IR2,k=4) for s in(-1,1)];o=M();cy(o,'oak',.150,.055,(0,0,-.030),CYD,n=56,rx=pi/2);cy(o,'paper',.139,.004,(0,0,.026),IV2,n=52,rx=pi/2);ring(o,'steel',.143,.0055,(0,0,.027),SV2,n=56,rx=pi/2);[T(o,'steel',[(.155*np.cos(a),.155*np.sin(a),-.02),(.153*np.cos(a),.153*np.sin(a),.026)],.0028,6,SV2) for a in np.arange(18)*2*pi/18]
    BW(o,'oak',.036,.50,.022,(0,.385,.006),CYD,r=.008);BW(o,'gloss',.038,.52,.006,(0,.375,.020),(.05,.04,.04),r=.002);[BW(o,'steel',.037,.0022,.003,(0,.15+.485*(1-2**(-i/12))*1.45,.0235),SV2,r=.0008) for i in range(1,13)];upr(o,'oak',[(-.022,.62),(.022,.62),(.032,.68),(.024,.76),(0,.775),(-.024,.76),(-.032,.68)],-.004,.016,CYD,.003);[(cy(o,'steel',.004,.035,(s*.020,y,-.022),SV2,n=8,rx=pi/2),S(o,'gloss',.008,(s*.020,y,-.028),IV2,n=10)) for s in(-1,1) for y in(.67,.725)];BW(o,'oak',.05,.012,.003,(0,-.055,.034),CY2,r=.001);[T(o,'steel',[(x*.8,-.13,.030),(x,-.055,.042),(x*.75,.62,.026)],.0009,5,SV2) for x in(-.015,-.005,.005,.015)];BW(o,'steel',.03,.05,.006,(0,-.125,.031),SV2,r=.002);m.merge(o,(0,.335,.03),rx=-.17);return m
def nogui():   # parlor guitar on a stand
    m=M();legs3(m,.21,.26,z=-.05);T(m,'black',[(0,.24,-.05),(0,.60,-.13)],.007,8,IR2);[T(m,'black',[(0,.16,-.05),(s*.12,.12,-.01),(s*.125,.125,.09),(s*.125,.15,.10)],.006,8,IR2,k=4) for s in(-1,1)];o=M();t=np.linspace(0,1,27);w=np.interp(t,(0,.03,.12,.28,.42,.56,.66,.80,.92,.98,1),(.05,.11,.170,.180,.150,.112,.112,.130,.115,.06,.03));Q=np.r_[np.c_[w,t*.46],np.c_[-w[::-1],t[::-1]*.46]];upr(o,'oak',Q,-.05,.092,CYD,.004);upr(o,'oak',Q*[.975,.985]+[0,.0035],.040,.005,(.98,.80,.52),.002)
    cy(o,'plas',.045,.0015,(0,.275,.0445),(.02,.015,.012),n=36,rx=pi/2);ring(o,'gloss',.050,.0025,(0,.275,.0455),(.55,.22,.12),n=40,rx=pi/2,q=6);BW(o,'oak',.044,.40,.024,(0,.62,.028),CYD,r=.008);BW(o,'gloss',.046,.50,.006,(0,.565,.046),(.05,.04,.04),r=.002);[BW(o,'steel',.045,.002,.003,(0,.815-.60*(1-2**(-i/12)),.050),SV2,r=.0008) for i in range(0,15)];upr(o,'oak',[(-.024,.815),(.024,.815),(.034,.86),(.034,.97),(.015,.98),(-.015,.98),(-.034,.97),(-.034,.86)],.018,.016,CYD,.003);[(cy(o,'steel',.0035,.012,(s*.034,y,.026),SV2,n=8,rz=-s*pi/2),BW(o,'gloss',.012,.016,.008,(s*.052,y,.026),IV2,r=.003)) for s in(-1,1) for y in(.87,.905,.94)]
    BW(o,'gloss',.13,.022,.010,(0,.115,.049),(.06,.045,.04),r=.003);[T(o,'steel',[(x,.115,.056),(x*.72,.83,.054)],.0009,5,SV2) for x in np.linspace(-.026,.026,6)];m.merge(o,(0,.145,.045),rx=-.16);return m
def noacc():   # button accordion with a red body
    m=M();E='enamel'
    for s,w in((-1,.115),(1,.10)):bx2(m,E,w,.30,.17,s*.155,0,0,r=.014);[bx2(m,'brass',.006,.27,.012,s*(.155+w/2-.022),.015,q*.080,BR2,r=.002) for q in(-1,1)];[bx2(m,'brass',w-.03,.006,.004,s*.155,.03+.05*i,.086,BR2,r=.001) for i in range(6)]
    n=9;[bx2(m,'linen' if i%2 else 'gloss',.022,.272 if i%2 else .290,.140 if i%2 else .160,-.096+.0225*i+.006,.005 if i%2==0 else .014,0,(.14,.05,.05) if i%2 else IV2,r=.003) for i in range(n)]
    for i in range(2):[cy(m,'gloss',.0085,.008,(-.213-.002,.055+.021*j+.0105*i,-.012+.026*i),WH2,n=12,rz=pi/2) for j in range(9)]
    [cy(m,'gloss',.0075,.008,(.205,.09+.03*j,q*.018),WH2,n=12,rz=-pi/2) for j in range(5) for q in(-1,1)];T(m,'leather',[(.20,.27,-.045),(.235,.20,-.05),(.235,.10,-.05),(.20,.03,-.045)],.009,8,(.16,.08,.05),k=5);return m
def nodrm():   # parade drum, snare, cymbal
    m=M();E='enamel'
    cy(m,E,.29,.36,(0,.31,-.18),n=64,rx=pi/2);[ring(m,'oak',.293,.014,(0,.31,z),CY2,n=64,rx=pi/2) for z in(-.165,.165)];[cy(m,'paper',.280,.004,(0,.31,z-.002),IV2,n=60,rx=pi/2) for z in(-.182,.182)];[T(m,'linen',[(.302*np.cos(a),.31+.302*np.sin(a),-.17),(.302*np.cos(a+.17),.31+.302*np.sin(a+.17),.17),(.302*np.cos(a+.34),.31+.302*np.sin(a+.34),-.17)],.0035,5,(.92,.88,.78)) for a in np.arange(12)*2*pi/12 if np.sin(a+.17)>-.93];[bx2(m,'oak',.05,.03,.34,s*.16,0,0,CYD) for s in(-1,1)]
    x=-.50;legs3(m,.19,.36,x=x,z=.12);o=M();cy(o,'steel',.175,.14,(0,0,0),SV2,n=52);[ring(o,'steel',.179,.007,(0,y,0),SV2,n=52) for y in(.01,.13)];cy(o,'paper',.170,.004,(0,.138,0),IV2,n=48);[bx2(o,'steel',.012,.05,.012,.181*np.cos(a),.045,.181*np.sin(a),SV2,ry=-a) for a in np.arange(8)*pi/4];m.merge(o,(x,.50,.12),rx=.10);cy(m,'black',.010,.18,(x,.33,.12),IR2,n=10);[T(m,'oak',[(x-.10+q*.03,.662,.05-.05*q),(x+.14,.655+.012*q,.18+.05*q)],.006,8,CY2) for q in(0,1)]
    x=.46;legs3(m,.20,.40,x=x);cy(m,'steel',.008,.72,(x,.36,0),SV2,n=10);L(m,'brass',[(0,.030),(.022,.030),(.034,.016),(.10,.010),(.205,-.006),(.206,-.008),(.10,.006),(.034,.012),(0,.012)],(x,1.06,0),BR2,n=56,rz=.12);S(m,'gloss',.012,(x,1.105,0),(.05,.05,.05),n=10);return m
def nowsh():   # washboard with thimbles on it
    m=M();w,h=.33,.62;[bx2(m,'oak',.035,h,.022,s*(w/2-.018),0,0,CY2) for s in(-1,1)];bx2(m,'oak',w-.06,.11,.018,0,.49,0,CY2);bx2(m,'oak',w-.06,.035,.018,0,.10,0,CY2);y=np.linspace(.135,.49,85);V=np.concatenate([np.c_[np.full(85,x),y,.004+.0045*np.sin((y-.135)*2*pi/.0237)] for x in(-(w/2-.034),w/2-.034)]);j=np.arange(84);F=np.r_[np.c_[j,j+85,j+86],np.c_[j,j+86,j+1]];d=np.gradient(V[:85,2],y);N=np.c_[0*d,-d,1+0*d];N/=np.linalg.norm(N,axis=1,keepdims=True)
    m.add('steel',V,F,V[:,:2],SV2,np.r_[N,N]);m.add('steel',V-[0,0,.004],F[:,::-1],V[:,:2],SV2,-np.r_[N,N]);return m
def nomus():   # iron music stand with a sheet
    m=M();legs3(m,.24,.20);cy(m,'black',.010,.92,(0,.16,0),IR2,n=12);o=M();[T(o,'black',p,.005,6,IR2) for p in([(-.24,0,.03),(-.24,0,0),(-.25,.16,0),(-.16,.30,0),(0,.35,0),(.16,.30,0),(.25,.16,0),(.24,0,0),(.24,0,.03)],[(-.24,0,.03),(.24,0,.03)],[(-.24,0,0),(.24,0,0)],[(0,0,0),(0,.35,0)])];[scr2(o,'black',s*.02,.15,0,.075,s,.004,IR2) for s in(-1,1)];[(BW(o,'paper',.165,.235,.002,(s*.085,.125,.010),(.98,.96,.90),r=.0006,seg=1),[BW(o,'plas',.135,.0011,.0006,(s*.085,.215-.042*i-.005*q,.0117),(.12,.11,.11),r=.0002,seg=1) for i in range(5) for q in range(5)],[S(o,'plas',.0036,(s*.085-.058+.0135*q,.212-.042*i-.005*((q*7+i*3)%5),.0118),(.08,.07,.07),sy=.75,n=7) for i in range(5) for q in range(9)]) for s in(-1,1)];m.merge(o,(0,1.06,0),rx=-.42);return m
def nopar():   # parade umbrella with a fringe
    m=M();cy(m,'black',.13,.02,(0,0,0),IR2,n=36);T(m,'oak',[(0,.01,0),(0,1.10,0)],.010,10,CY2);n=8;a=np.linspace(0,2*pi,n+1);c0=(0,1.10,0);R=.42;V=[];F=[];Cs=[]
    for i in range(n):
        t=np.linspace(0,1,8);k=len(V)
        for u in t:
            for q in np.linspace(a[i],a[i+1],6):f=(q-a[i])/(a[i+1]-a[i]);sag=.020*np.sin(pi*f)*u;V.append(((R*u-sag*1.2)*np.cos(q),1.10-.17*u**2-sag*0,(R*u-sag*1.2)*np.sin(q)));Cs.append([(.42,.20,.52),(.98,.76,.22)][i%2])
        for r in range(7):
            for q in range(5):b=k+r*6+q;F+=[[b,b+1,b+7],[b,b+7,b+6]]
    V=np.array(V);F=np.array(F);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,1];F=np.where((e<0)[:,None],F[:,::-1],F);N=np.zeros_like(V);np.add.at(N,F.ravel(),np.repeat(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),3,0));N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;m.add('cotton',V,F,V[:,[0,2]],np.array(Cs),N);m.add('cotton',V-N*.002,F[:,::-1],V[:,[0,2]],np.array(Cs)*.7,-N)
    [T(m,'steel',[(0,1.085,0),(R*.55*np.cos(q),1.045,R*.55*np.sin(q)),(R*.985*np.cos(q),.930,R*.985*np.sin(q))],.0022,5,SV2,k=3) for q in a[:-1]];[T(m,'linen',[((R-.012)*np.cos(q),.930,(R-.012)*np.sin(q)),((R+.002)*np.cos(q),.875,(R+.002)*np.sin(q))],.0028,4,(.98,.82,.40)) for q in np.linspace(0,2*pi,73)[:-1]];S(m,'brass',.016,(0,1.115,0),BR2,n=12);return m
# ---------- seats
def norok():   # painted porch rocker with a tall slatted back
    m=M();E='enamel';w=.56;[limb(m,E,[(s*w/2,.065,-.43),(s*w/2,.022,-.15),(s*w/2,.020,.10),(s*w/2,.075,.40)],.028,.045,(1,1,1),up=(1,0,0),k=6) for s in(-1,1)]
    for s in(-1,1):
        T(m,E,[(s*w/2,.03,.20),(s*w/2,.62,.23)],.019,12);T(m,E,[(s*w/2*.96,.03,-.20),(s*w/2*.94,.44,-.22),(s*w/2*.90,1.14,-.40)],.019,12,k=4);S(m,E,.026,(s*w/2*.90,1.155,-.402),n=12);BW(m,E,.095,.022,.53,(s*w/2,.635,.01),r=.009);[T(m,E,[(s*w/2,y,-.20),(s*w/2,y,.21)],.011,8) for y in(.16,.27)]
    for i in range(9):BW(m,E,w-.02,.018,.044,(0,.425-.004*i+.010*abs(i-4)/2,.215-.050*i),r=.006)
    [BW(m,E,.026,.05,.46,(s*(w/2-.02),.395,.0),r=.005) for s in(-1,1)];BW(m,E,w,.05,.024,(0,.395,.225),r=.006);[T(m,E,[(-w/2,y,z),(w/2,y,z)],.011,8) for y,z in((.20,.21),(.20,-.20))]
    o=M();[BW(o,E,.042,.60,.012,(-.205+.0585*i,.32,0),r=.004) for i in range(8)];[BW(o,E,.50,.055+.03*(y>.5),.022,(0,y,0),r=.008) for y in(.03,.64)];m.merge(o,(0,.475,-.232),rx=-.245);return m
def noset():   # spindle settee with a loose cushion
    m=M();w,d=1.34,.60;C=(1,1,1);O2='oak';[trn(m,O2,a*(w/2-.03),b*(d/2-.03),0,.40,.030,CYD) for a in(-1,1) for b in(-1,1)];bx2(m,O2,w,.055,d,0,.36,0,CYD,r=.012);cush(m,w-.08,.10,d-.06,(0,.465,.01),'linen',puff=.02);[T(m,O2,[(s*(w/2-.03),.40,-d/2+.03),(s*(w/2-.03),.98,-d/2-.05)],.020,12,CYD) for s in(-1,1)]
    o=M();[BW(o,O2,w-.06,h,.026,(0,y,0),CYD,r=.008) for y,h in((.12,.035),(.36,.035),(.52,.075))];[trn(o,O2,-w/2+.09+(w-.18)*i/16,0,.14,.35,.011,CYD) for i in range(17)];[trn(o,O2,-w/2+.09+(w-.18)*i/16,0,.375,.49,.009,CYD) for i in range(17)];m.merge(o,(0,.42,-d/2+.028),rx=-.13)
    for s in(-1,1):trn(m,O2,s*(w/2-.03),d/2-.06,.41,.66,.022,CYD);limb(m,O2,[(s*(w/2-.03),.68,-d/2+.0),(s*(w/2-.03),.675,.05),(s*(w/2-.03),.66,d/2-.02),(s*(w/2-.03),.63,d/2+.01)],.05,.030,CYD,up=(1,0,0),k=5);[trn(m,O2,s*(w/2-.03),-.13+.13*i,.41,.66,.010,CYD) for i in range(3)]
    return m
def noice():   # ice-cream parlor chair: twisted wire with a heart in the back
    m=M();h=.46;cy(m,'oak',.185,.022,(0,h-.022,0),CY2,n=44);ring(m,'black',.19,.008,(0,h-.012,0),IR2,n=44);ring(m,'black',.135,.006,(0,.19,0),IR2,n=36);J='black'
    def tw(p,r=.0055,k=6,tn=16):   # two wires wound round each other
        q=curve(np.array(p,float),k);n=len(q);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];t=np.gradient(q,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;u=np.cross(t,(0,0,1.));u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-6;v=np.cross(t,u);[T(m,J,q+(u*np.cos(l*70+f)[:,None]+v*np.sin(l*70+f)[:,None])*r*.8,r*.78,6,IR2) for f in(0,pi)]
    for a in(.75,2.39):tw([(.17*np.cos(a),h-.02,.17*np.sin(a)),(.13*np.cos(a),.20,.13*np.sin(a)),(.205*np.cos(a),.008,.205*np.sin(a))],k=8)
    for s in(-1,1):tw([(s*.20,.008,-.19),(s*.135,.22,-.125),(s*.15,h-.01,-.145),(s*.175,.70,-.19),(s*.12,.86,-.215),(0,.905,-.22)],k=8);tw([(0,.56,-.175),(s*.075,.66,-.187),(s*.082,.755,-.20),(s*.035,.80,-.205),(0,.745,-.20)],.0045,7)
    T(m,J,[(-.16,.555,-.166),(.16,.555,-.166)],.0055,6,IR2);return m
def noarm():   # buttoned parlor chair with a fringe
    m=M();w=.66;[ (trn(m,'oak',a*.24,b*.24,.03,.17,.024,CYD),S(m,'brass',.018,(a*.24,.018,b*.24),BR2,n=12)) for a in(-1,1) for b in(-1,1)];cush(m,w-.02,.18,w-.02,(0,.255,.02),'linen',puff=.02);cush(m,w-.14,.13,w-.12,(0,.40,.05),'linen',puff=.05);a=np.linspace(-.10,pi+.10,9)
    for i,q in enumerate(a):
        o=M();h=.33+.24*max(0,np.sin(q))**1.4;cush(o,.17,h,.13,(0,h/2,0),'linen',puff=.05);S(o,'linen',.010,(0,h*.62,.068),(.8,.8,.8),n=9,sy=.8);m.merge(o,(.285*np.cos(q),.33,-.01-.285*np.sin(q)),ry=-pi/2+q if 0 else np.arctan2(-np.cos(q),np.sin(q)),rx=-.10 if .6<q<2.5 else 0)
    n=52;P=wavy(w/2-.005,w/2-.005,e=5,n=n);[T(m,'linen',[(x,.18,z+.02),(x*1.01,.085,z*1.01+.02)],.0042,4,(.90,.74,.44)) for x,z in P];limb(m,'linen',[(x,.185,z+.02) for x,z in P],.016,.022,(.90,.74,.44),loop=True,k=0,n=8);return m
def nosto():   # counter stool: a wood seat on four bowed iron legs
    m=M();h=.68;slab(m,'oak',wavy(.18,.18,e=2.2),h-.035,.035,CY2,.010);[T(m,'black',[(.12*np.cos(a),h-.04,.12*np.sin(a)),(.14*np.cos(a),.40,.14*np.sin(a)),(.21*np.cos(a),.008,.21*np.sin(a))],.0095,8,IR2,k=5) for a in np.arange(4)*pi/2+pi/4];[ring(m,'black',R,.0075,(0,y,0),IR2,n=40) for R,y in((.155,.24),(.125,.56))];[scr2(m,'black',s*.004,.60,.115,.035,s,.0045,IR2) for s in(-1,1)];return m
# ---------- tables
def noktb():   # kitchen table: enamel top with a colored edge, fat turned legs
    m=M();w,d,h=1.28,.80,.76;bx2(m,'gloss',w,.022,d,0,h-.022,0,WH2,r=.008);bx2(m,'enamel',w+.006,.012,d+.006,0,h-.030,0,r=.004);bx2(m,'enamel',w-.12,.10,d-.12,0,h-.13,0);[(bx2(m,'enamel',.075,.13,.075,a*(w/2-.09),h-.14,b*(d/2-.09)),trn(m,'enamel',a*(w/2-.09),b*(d/2-.09),0,h-.14,.042,(1,1,1))) for a in(-1,1) for b in(-1,1)];bx2(m,'enamel',.42,.075,.012,0,h-.120,d/2-.057,r=.003);cy(m,'gloss',.014,.022,(0,h-.085,d/2-.05),WH2,n=16,rx=pi/2);return m
def nocaf():   # little marble cafe table on an iron foot
    m=M();h=.74;slab(m,'stonef',wavy(.32,.32,e=2),h-.025,.025,(1,1,1),.007);cy(m,'black',.026,h-.12,(0,.09,0),IR2,n=18);[S(m,'black',.040,(0,y,0),IR2,sy=.6,n=14) for y in(.18,.40,h-.08)]
    for i in range(3):a=i*2*pi/3+pi/2;c,s=np.cos(a),np.sin(a);limb(m,'black',[(0,.17,0),(.09*c,.15,.09*s),(.17*c,.06,.17*s),(.25*c,.014,.25*s)],[.030,.026,.022,.036],None,IR2,k=5);T(m,'black',[(0,h-.12,0),(.10*c,h-.10,.10*s),(.20*c,h-.03,.20*s)],.009,8,IR2,k=4)
    return m
def nopat():   # round parlor table: turned legs, a shelf below
    m=M();h=.72;slab(m,'oak',wavy(.38,.38,((8,.035,0),),e=2),h-.03,.03,CYD,.010);cy(m,'oak',.30,.06,(0,h-.09,0),CYD,n=44);slab(m,'oak',wavy(.21,.21,((4,.10,0),),e=2),.20,.022,CYD,.008)
    for i in range(4):a=i*pi/2+pi/4;c,s=np.cos(a),np.sin(a);o=M();trn(o,'oak',0,0,0,h-.08,.026,CYD);m.merge(o,(.29*c,0,.29*s),rx=.0);T(m,'oak',[(.17*c,.21,.17*s),(.29*c,.21,.29*s)],.012,8,CYD);S(m,'brass',.018,(.29*c,.012,.29*s),BR2,n=10,sy=.7)
    return m
def nonst():   # washstand: a drawer, a door, a rail for the towel
    m=M();w,d,h=.56,.42,.70;bx2(m,'oak',w,h-.10,d,0,.08,0);[bx2(m,'oak',.045,.09,.045,a*(w/2-.025),0,b*(d/2-.025)) for a in(-1,1) for b in(-1,1)];bx2(m,'stonef',w+.04,.022,d+.03,0,h-.02,0);bx2(m,'oak',w-.06,.13,.014,0,h-.18,d/2);[bx2(m,'oak',(w-.08)/2,.34,.014,s*(w-.06)/4,.12,d/2) for s in(-1,1)];[bx2(m,'oak',(w-.08)/2-.09,.23,.012,s*(w-.06)/4,.175,d/2+.006,(.80,.80,.80)) for s in(-1,1)];[S(m,'gloss',.014,(x,y,d/2+.022),WH2,n=12) for x,y in((0,h-.115),(-.03,.30),(.03,.30))]
    upr(m,'oak',[(-w/2,0),(w/2,0),(w/2,.05),(w*.28,.10),(.10,.115),(0,.15),(-.10,.115),(-w*.28,.10),(-w/2,.05)],-d/2,.020,(1,1,1),.004,c=(0,h,0));T(m,'oak',[(w/2+.055,h-.06,-d/2+.05),(w/2+.055,h-.06,d/2-.05)],.010,8);[T(m,'oak',[(w/2-.01,h-.06,z),(w/2+.055,h-.06,z)],.008,8) for z in(-d/2+.05,d/2-.05)];return m
def nocon():   # hall table: iron lace under marble
    m=M();w,d,h=1.05,.34,.84;bx2(m,'stonef',w,.025,d,0,h-.025,0,r=.006);[T(m,'black',p,.010,8,IR2) for p in([(-w/2+.05,.01,d/2-.05),(-w/2+.05,h-.03,d/2-.05),(w/2-.05,h-.03,d/2-.05),(w/2-.05,.01,d/2-.05)],[(-w/2+.05,.01,-d/2+.04),(-w/2+.05,h-.03,-d/2+.04),(w/2-.05,h-.03,-d/2+.04),(w/2-.05,.01,-d/2+.04)])];[T(m,'black',[(s*(w/2-.05),y,-d/2+.04),(s*(w/2-.05),y,d/2-.05)],.008,8,IR2) for s in(-1,1) for y in(.14,h-.03)];z=d/2-.05
    T(m,'black',[(-w/2+.05,h-.22,z),(w/2-.05,h-.22,z)],.007,6,IR2);T(m,'black',[(-w/2+.05,.14,z),(w/2-.05,.14,z)],.007,6,IR2);[(scr2(m,'black',x-s*.002,h-.125,z,.040,s,.0055,IR2),scr2(m,'black',x-s*.002,h-.125,z,.022,s,.0045,IR2,pi)) for x in np.linspace(-w/2+.16,w/2-.16,5) for s in(-1,1)]
    for s in(-1,1):scr2(m,'black',s*(w/2-.055),h-.32,z,-.085,s,.0065,IR2);scr2(m,'black',s*(w/2-.055),.24,z,-.075,s,.0065,IR2)
    return m
def shut2(m,w,h,at,C=(1,1,1),mat='enamel',th=.032,**k):   # a louvered shutter leaf, standing
    o=M();[bx2(o,mat,.055,h,th,s*(w/2-.0275),0,0,C) for s in(-1,1)];[bx2(o,mat,w-.10,.075,th,0,y,0,C) for y in(0,h/2-.037,h-.075)]
    for a,b in((.075,h/2-.037),(h/2+.038,h-.075)):
        for y in np.arange(a+.025,b-.005,.036):p=M();bx2(p,mat,w-.105,.040,.007,0,-.02,0,C,r=.002);o.merge(p,(0,y,0),rx=.62)
    m.merge(o,at,**k)
def nocof():   # coffee table from an old shutter under glass
    m=M();w,d,h=1.15,.56,.44;shut2(m,d,w,(-w/2,h-.030,0),rz=-pi/2,rx=0,ry=0) if 0 else None;o=M();shut2(o,d,w,(0,0,0));p=M();p.merge(o,(0,-w/2,0));q=M();q.merge(p,(0,0,0),rx=pi/2);m.merge(q,(0,h-.026,0),ry=pi/2);bx2(m,'clear',w+.02,.008,d+.02,0,h-.008,0,(.86,.93,.91),r=.003);[trn(m,'enamel',a*(w/2-.06),b*(d/2-.05),0,h-.045,.030,(1,1,1)) for a in(-1,1) for b in(-1,1)];return m
# ---------- storage
def nopie():   # pie safe with punched tin doors
    m=M();w,d,h=.96,.42,1.46;bx2(m,'oak',w,.03,d,0,h-.03,0,r=.006);bx2(m,'oak',w-.05,.05,d-.03,0,h-.08,0);[bx2(m,'oak',.05,h-.03,.05,a*(w/2-.045),0,b*(d/2-.04)) for a in(-1,1) for b in(-1,1)];bx2(m,'oak',w-.10,h-.30,.012,0,.24,-d/2+.02);[bx2(m,'oak',w-.08,.02,d-.06,0,y,0) for y in(.24,.60,.96)];bx2(m,'oak',w-.13,.15,d-.07,0,.25,.0);[(bx2(m,'oak',(w-.16)/2,.125,.012,s*(w-.14)/4,.26,d/2-.03),S(m,'gloss',.014,(s*(w-.14)/4,.32,d/2-.010),WH2,n=12)) for s in(-1,1)]
    def tin(o,W,H):   # a tin sheet with a star pricked into it
        quad(o,'steel',W,H,(0,0,0),SV2);k=lambda x,y,r=.0036:cy(o,'plas',r,.0012,(x,y,.0017),(.10,.10,.11),n=6,rx=pi/2);[k(.80*W/2*np.cos(a),.80*H/2*np.sin(a)) for a in np.arange(30)*2*pi/30];[k(r*H*np.cos(a),r*H*np.sin(a),.0042) for i in range(8) for r in(.07,.12,.17,.22) for a in(i*pi/4,)];[k(.15*H*np.cos(a),.15*H*np.sin(a)) for a in np.arange(8)*pi/4+pi/8];[k(a*(W/2-.02),b*(H/2-.02)) for a in(-1,1) for b in(-1,1)]
    for s in(-1,1):
        W=(w-.14)/2-.005;x=s*(W/2+.003);z=d/2-.028;[bx2(m,'oak',.045,.94,.020,x+q*(W/2-.0225),.425,z) for q in(-1,1)];[bx2(m,'oak',W-.08,.045,.020,x,y,z) for y in(.425,.725,1.025,1.32)];[(lambda o:m.merge(o,(x,y,z-.002)))((lambda o:(tin(o,W-.08,.262),o)[1])(M())) for y in(.5975,.8975,1.1965)]
        [(bx2(m,'steel',.012,.94-.0,.004,s*(w/2-.072),.425,.0,SV2) if 0 else None) for _ in(0,)];[quad(m,'steel',d-.12,.27,(s*(w/2-.030),y,0),SV2,ry=s*pi/2) for y in(.62,.94,1.22)]
    cy(m,'brass',.010,.02,(.02,.87,d/2-.02),BR2,n=12,rx=pi/2);return m
def nowdr():   # tall cypress armoire, curved feet, two long doors
    m=M();w,d,h=1.22,.58,2.12;O2='oak';bx2(m,O2,w,h-.32,d,0,.18,0);[limb(m,O2,[(a*(w/2-.05),.22,b*(d/2-.05)),(a*(w/2-.02),.12,b*(d/2-.02)),(a*(w/2-.05),.045,b*(d/2-.05)),(a*(w/2+.0),.010,b*(d/2+.0))],[.10,.075,.042,.055],None,up=(.7,0,.7),k=5) for a in(-1,1) for b in(-1,1)];upr(m,O2,[(-w/2+.06,.18),(w/2-.06,.18),(w/2-.06,.13),(.22,.12),(.10,.085),(0,.10),(-.10,.085),(-.22,.12),(-w/2+.06,.13)],d/2-.03,.026,(1,1,1),.004)
    for i,(k,y,t) in enumerate(((.04,h-.14,.035),(.09,h-.105,.03),(.14,h-.075,.075))):bx2(m,O2,w+k,t,d+k*.8,0,y,0,r=.010)
    for s in(-1,1):
        x=s*(w/4-.008);W=w/2-.055;y0,y1=.24,h-.18;z=d/2;bx2(m,O2,W,y1-y0,.020,x,y0,z+.004)
        for a,b in((.30,.92),(1.00,y1-.06)):t=np.linspace(0,pi,9);top=.05 if b>1 else 0;Q=[(-W/2+.07,a),(W/2-.07,a),(W/2-.07,b-top)]+([(c,b-top+top*np.sin(e)) for c,e in zip(np.linspace(W/2-.07,-W/2+.07,9)[1:-1],t[1:-1])] if top else [])+[(-W/2+.07,b-top)];upr(m,O2,Q,z+.010,.016,(.86,.86,.86),.012,c=(x,0,0))
        [cy(m,'brass',.0065,.16,(s*(w/2-.028),y,z+.012),BR2,n=10) for y in(.40,1.05,1.68)];upr(m,'brass',wavy(.017,.055,((2,.12,0),),e=2),z+.013,.004,BR2,.001,c=(s*.050,1.05,0));[cy(m,'brass',.006,.012,(s*.050,1.05,z+.016),BR2,n=8,rx=pi/2)]
    bx2(m,O2,.026,h-.42,.012,0,.24,d/2+.012);return m
def nodrs():   # dresser with a swinging glass
    m=M();w,d,h=1.08,.48,.82;O2='oak';bx2(m,O2,w-.03,h-.10,d-.02,0,.08,0);[trn(m,O2,a*(w/2-.03),b*(d/2-.03),0,h-.02,.028,(1,1,1)) for a in(-1,1) for b in(1,)];[cy(m,O2,.022,.10,(a*(w/2-.05),0,-d/2+.05),n=14) for a in(-1,1)];bx2(m,O2,w+.04,.028,d+.03,0,h-.028,0,r=.009)
    for i,(y,k) in enumerate(((.10,.22),(.335,.22),(.57,.19))):
        for s in((0,) if i<2 else(-1,1)):W=w-.13 if i<2 else (w-.14)/2;x=s*(w-.13)/4;bx2(m,O2,W,k,.018,x,y,d/2-.006,r=.006);[ (bx2(m,'brass',.09,.022,.004,x+q,y+k/2-.0,d/2+.004,BR2,r=.001),T(m,'brass',[(x+q-.034,y+k/2+.008,d/2+.006),(x+q-.028,y+k/2-.014,d/2+.020),(x+q+.028,y+k/2-.014,d/2+.020),(x+q+.034,y+k/2+.008,d/2+.006)],.003,6,BR2,k=3)) for q in((-.30,.30) if i<2 else(0,))]
    [(trn(m,O2,s*.40,-d/2+.07,h,h+.62,.022,(1,1,1)),S(m,O2,.026,(s*.40,h+.645,-d/2+.07),n=12)) for s in(-1,1)];bx2(m,O2,.82,.05,.05,0,h,-d/2+.07);o=M();t=np.linspace(0,2*pi,49)[:-1];Q=np.c_[.33*np.sign(np.cos(t))*np.abs(np.cos(t))**.75,.36*np.sign(np.sin(t))*np.abs(np.sin(t))**.75];upr(o,O2,Q,-.018,.026,(1,1,1),.008);upr(o,'mirror',Q*.90,.007,.003,(1,1,1),.001);upr(o,O2,[(-.15,.345),(.15,.345),(.09,.39),(.04,.40),(0,.435),(-.04,.40),(-.09,.39)],-.014,.02,(1,1,1),.005);m.merge(o,(0,h+.42,-d/2+.075),rx=-.05);return m
def notrk():   # steamer trunk with ribs and brass corners
    m=M();w,d=.92,.52;t=np.linspace(0,pi,15);Q=np.c_[d/2*np.cos(t),.40+.14*np.sin(t)];bx2(m,'enamel',w,.40,d,0,0,0,r=.003);o=M();upr(o,'enamel',Q,-w/2,w,(1,1,1),.006);m.merge(o,ry=pi/2)
    for x in(-w/2+.03,-.17,.17,w/2-.03):o=M();P=[(x,.02,d/2+.004),(x,.40,d/2+.004)]+[(x,.40+.148*np.sin(q),(d/2+.006)*np.cos(q)) for q in t]+[(x,.02,-d/2-.004)];limb(m,'oak',P,.046,.014,CY2,up=(0,1,.001) if 0 else (1,0,0),k=0,sq=8)
    [bx2(m,'oak',w+.004,.040,.012,0,y,s*(d/2+.004),CY2) for y in(.03,.355) for s in(-1,1)];bx2(m,'black',w+.008,.012,d+.012,0,.398,0,IR2);[bx2(m,'brass',.055,.055,.055,a*(w/2-.023),y,b*(d/2-.022),BR2,r=.010) for a in(-1,1) for b in(-1,1) for y in(0,.35)];[(bx2(m,'brass',.05,.11,.012,x,.345,d/2+.010,BR2,r=.003),bx2(m,'brass',.03,.03,.012,x,.385,d/2+.018,BR2,r=.004)) for x in(-.17,.17)];bx2(m,'brass',.09,.10,.012,0,.34,d/2+.010,BR2,r=.004);[T(m,'leather',[(s*(w/2+.004),.24,-.10),(s*(w/2+.035),.225,-.06),(s*(w/2+.035),.225,.06),(s*(w/2+.004),.24,.10)],.012,8,(.20,.10,.06),k=4) for s in(-1,1)];return m
def nobks():   # open shelves between turned posts
    m=M();w,d=1.02,.32;[slab(m,'oak',wavy(w/2,d/2,e=9),y,.024,(1,1,1),.006) for y in(.10,.46,.82,1.18,1.52)]
    for a in(-1,1):
        for b in(-1,1):[trn(m,'oak',a*(w/2-.04),b*(d/2-.04),y0,y1,.020,(1,1,1)) for y0,y1 in((0,.10),(.124,.46),(.484,.82),(.844,1.18),(1.204,1.52))];L(m,'oak',[(0,0),(.014,0),(.022,.02),(.010,.035),(.020,.055),(0,.085)],(a*(w/2-.04),1.544,b*(d/2-.04)),n=12)
    [trn(m,'oak',-w/2+.12+(w-.24)*i/9,-d/2+.03,1.544,1.63,.008,(1,1,1)) for i in range(10)];bx2(m,'oak',w-.10,.02,.022,0,1.625,-d/2+.03);return m
def noibx():   # oak icebox with brass latches
    m=M();w,d,h=.74,.50,1.22;bx2(m,'oak',w,h-.10,d,0,.08,0);bx2(m,'oak',w+.04,.03,d+.03,0,h-.03,0,r=.008);bx2(m,'oak',w+.02,.05,d+.015,0,.05,0);[cy(m,'oak',.03,.05,(a*(w/2-.05),0,b*(d/2-.05)),n=16) for a in(-1,1) for b in(-1,1)]
    for x,y,W,H,s in((-w/4+.012,.14,w/2-.05,.42,1),(-w/4+.012,.61,w/2-.05,.52,1),(w/4-.012,.14,w/2-.05,.99,-1)):
        bx2(m,'oak',W,H,.028,x,y,d/2,r=.006);bx2(m,'oak',W-.11,H-.11,.012,x,y+.055,d/2+.012,(.84,.84,.84),r=.008);bx2(m,'brass',.030,.075,.010,x+s*(W/2-.018),y+H/2-.037,d/2+.028,BR2,r=.004);T(m,'brass',[(x+s*(W/2-.02),y+H/2,d/2+.03),(x+s*(W/2-.045),y+H/2-.012,d/2+.052),(x+s*(W/2-.075),y+H/2-.035,d/2+.048)],.006,8,BR2,k=4);[cy(m,'brass',.0065,.075,(x-s*(W/2+.002),v,d/2+.022),BR2,n=10) for v in(y+.05,y+H-.125)]
    BW(m,'brass',.13,.035,.003,(-w/4+.012,1.155-.0,d/2+.002),BR2,r=.001) if 0 else None;return m
def nomed():   # low cabinet with shutter doors, for the television
    m=M();w,d,h=1.36,.44,.56;bx2(m,'enamel',w,h-.12,d,0,.09,0);bx2(m,'oak',w+.05,.03,d+.03,0,h-.03,0,CYD,r=.008);[trn(m,'enamel',a*(w/2-.05),b*(d/2-.05),0,.10,.030,(1,1,1)) for a in(-1,1) for b in(-1,1)]
    for i in range(4):shut2(m,(w-.06)/4-.006,h-.17,(-w/2+.03+(w-.06)*(i+.5)/4,.115,d/2+.004),th=.024);S(m,'gloss',.013,(-w/2+.03+(w-.06)*(i+(.90 if i%2==0 else .10))/4,.33,d/2+.026),WH2,n=12)
    return m
# ---------- beds
def ibed(w,l,H0,H1,net=0):   # iron bed: tall bent tubes, scrolls, brass balls
    m=M();J='gloss';C=(1,1,1)
    for z,H,k in((-l/2,H0,1),(l/2,H1,0)):
        T(m,J,[(-w/2,.01,z),(-w/2,H-.18,z),(-w/2+.05,H-.05,z),(-w/2+.18,H,z),(w/2-.18,H,z),(w/2-.05,H-.05,z),(w/2,H-.18,z),(w/2,.01,z)],.017,12,C,k=5);[T(m,J,[(-w/2,y,z),(w/2,y,z)],.0085,8,C) for y in(.34,H-.30)];n=5
        for i in range(1,n+1):x=-w/2+w*i/(n+1);T(m,J,[(x,.34,z),(x,H-.01,z)],.0075,8,C);S(m,'brass',.022,(x,H-.30,z),BR2,n=14)
        for i in range(n+1):
            x=-w/2+w*(i+.5)/(n+1);[scr2(m,J,x-s*.001,H-.14,z,min(.052,w/(n+1)/2-.012),s,.0055,C,0) for s in(-1,1)]
        if k:[scr2(m,J,s*.002,(.34+H-.30)/2+.10,z,.075,s,.006,C) for s in(-1,1)]
        for s in(-1,1):S(m,'brass',.030,(s*w/2,H-.16,z),BR2,n=16);cy(m,'black',.022,.03,(s*w/2,0,z),IR2,n=12)
    [bx2(m,'black',.030,.045,l-.02,s*(w/2-.01),.27,0,IR2) for s in(-1,1)];BW(m,'linen',w-.05,.24,l-.06,(0,.42,0),r=.05,seg=.08);duv0(m,w-.05,l-.04,st=False) if not net else duv0(m,w-.05,l-.04,st=False)
    if net:   # mosquito net falling from a small crown
        top=2.28;cy(m,'brass',.20,.022,(0,top,-.10),BR2,n=48);ring(m,'brass',.20,.010,(0,top+.03,-.10),BR2,n=48);T(m,'brass',[(0,top+.03,-.10),(0,top+.12,-.10)],.005,6,BR2)
        for s in(-1,1):
            for q in(-1,1):   # four gathered curtains, one at each corner
                n=26;t=np.linspace(0,1,16);u=np.linspace(0,1,n);X=[];
                for a in t:
                    e=a**.72;wd=.05+.20*a-.10*np.exp(-((a-.62)/.10)**2);cx=np.interp(e,(0,1),(s*.12,s*(w/2+.055)));cz=np.interp(e,(0,1),(-.10+q*.12,q*(l/2-.02)));ang=np.arctan2(q*l/2,s*w/2)+pi/2;f=(u-.5)*wd*2;rp=.018*(.4+a)*np.sin(u*2*pi*6);X+=[(cx+np.cos(ang)*f_-np.sin(ang)*r_,top-(top-.05)*a,cz+np.sin(ang)*f_+np.cos(ang)*r_) for f_,r_ in zip(f,rp)]
                X=np.array(X);G_=np.arange(16*n).reshape(16,n);A_,B2_,C_,D_=G_[:-1,:-1].ravel(),G_[:-1,1:].ravel(),G_[1:,1:].ravel(),G_[1:,:-1].ravel();F=np.r_[np.c_[A_,B2_,C_],np.c_[A_,C_,D_]];N=smooth(X,F);m.add('cotton',X+N*.0008,F,X[:,:2],(.97,.97,.95),N);m.add('cotton',X-N*.0008,F[:,::-1],X[:,:2],(.93,.93,.91),-N)
                T(m,'linen',[(s*(w/2+.055)*.80+s*(-.055),.86,q*(l/2)*.80),(s*(w/2+.06)*.80,.85,q*(l/2+.05)*.80),(s*(w/2+.055)*.80+s*.055,.86,q*(l/2)*.80)],.010,6,(.90,.74,.44)) if 0 else None
    return m
# ---------- heat, light
def nofir():   # small coal fireplace: iron arch, wood shelf, painted bricks
    m=M();W,D=1.34,.30;w,h=.50,.62;z=D/2-.03;[bx2(m,'enamel',(W-.86)/2,1.14,D-.06,s*(W+.86)/4,0,-.03) for s in(-1,1)];bx2(m,'enamel',.88,.24,D-.06,0,.90,-.03);[bx2(m,'enamel',.13,1.04,.04,s*(W/2-.10),.06,z+.01,r=.006) for s in(-1,1)];[bx2(m,'enamel',.17,.07,.06,s*(W/2-.10),y,z+.015,r=.008) for s in(-1,1) for y in(0,1.03)];bx2(m,'enamel',W+.12,.035,D+.07,0,1.14,.02,r=.010);bx2(m,'enamel',W+.05,.03,D+.03,0,1.11,.01,r=.008);[S(m,'enamel',.055,(s*.20,.99,z-.02),n=18,sy=1.) for s in()];upr(m,'enamel',wavy(.10,.045,((2,.2,0),),e=2),z,.014,(1,1,1),.005,c=(0,1.01,0))
    t=np.linspace(0,pi,19);R=w/2;hs=h-R;J='gloss';I=(.075,.075,.08)
    Q=np.r_[[(R,0)],np.c_[R*np.cos(t),hs+R*np.sin(t)],[(-R,0),(-.43,0),(-.43,.90),(.43,.90),(.43,0)]]   # the iron plate, cut in two halves so each is simple
    for s in(-1,1):
        tt=np.linspace(0,pi/2,10);q=np.r_[np.c_[R*np.cos(tt),hs+R*np.sin(tt)],[(0,.90),(.43,.90),(.43,0),(R,0)]];V=np.c_[q[:,0]*s,q[:,1],np.full(len(q),z-.004)];n=len(q);k=len(tt);F=[]
        for i in range(k-1):F.append((i,i+1,k+1 if i<5 else k))
        F+=[(5,k,k+1),(0,k+1,k+2),(0,k+2,k+3)];F=np.array(F);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,2];F=np.where((e<0)[:,None],F[:,::-1],F);m.add(J,V,F,V[:,:2],I,np.tile((0,0,1.),(n,1)))
        [scr2(m,J,s*.415,.80,z,-.055,s,.007,I),scr2(m,J,s*.29,.83,z,-.040,s,.006,I)];[BW(m,J,.05,.10,.008,(s*.345,y,z),I,r=.004) for y in(.12,.26,.40,.54)]
    limb(m,J,[(R+.012,0,z)]+[((R+.012)*np.cos(a),hs+(R+.012)*np.sin(a),z) for a in t]+[(-R-.012,0,z)],.03,.022,I,k=0);bx2(m,'matte',.90,.92,.02,0,0,-D/2+.02,(.09,.085,.085));[bx2(m,'matte',.02,.9,D-.08,s*.42,0,-.02,(.10,.095,.09)) for s in(-1,1)];bx2(m,'matte',.86,.02,D-.08,0,h+.02,-.02,(.07,.07,.07));bx2(m,'stone',W,.02,.34,0,0,D/2+.14,(.40,.38,.38),r=.004)
    bx2(m,'black',.40,.03,.16,0,.14,0,I);[T(m,'black',[(-.20,y,.085),(-.10,y-.0,.115),(.10,y,.115),(.20,y,.085)],.007,6,I,k=3) for y in(.16,.20,.24,.28)];[bx2(m,'black',.02,.14,.02,s*.18,0,.07,I) for s in(-1,1)];[S(m,'matte',.034,(-.15+.06*(i%6),.19+.04*(i//6),.02+.03*((i*5)%3-1)),(.09,.07,.065),n=9,sy=.8) for i in range(12)];flames0(m,0,.26,.02,.26);return m
def nohtr():   # small gas heater with glowing clay panels
    m=M();w,d,h=.56,.22,.60;bx2(m,'enamel',w,h-.10,.05,0,.08,-d/2+.03);[bx2(m,'enamel',.05,h-.10,d-.04,s*(w/2-.025),.08,0,r=.010) for s in(-1,1)];bx2(m,'enamel',w+.02,.04,d,0,h-.04,0,r=.014);bx2(m,'enamel',w-.08,.07,d-.05,0,.08,.0,r=.006);[limb(m,'enamel',[(a*(w/2-.04),.10,b*(d/2-.05)),(a*(w/2-.01),.05,b*(d/2-.03)),(a*(w/2+.005),.008,b*(d/2-.01))],[.045,.028,.034],k=4) for a in(-1,1) for b in(-1,1)]
    for i in range(5):x=-.18+.09*i;bx2(m,'matte',.072,.32,.028,x,.17,-.02,(.92,.84,.74),r=.006);[bx2(m,'glow',.050,.018,.006,x,.20+.035*j,-.003,(1,.42+.05*j,.14+.04*j),r=.002) for j in range(5)];[bx2(m,'matte',.050,.018,.006,x,.375+.035*j,-.003,(.66,.56,.46),r=.002) for j in range(3)]
    [T(m,'steel',[(-w/2+.05,y,d/2-.02),(w/2-.05,y,d/2-.02)],.004,6,SV2) for y in(.22,.32,.42)];cy(m,'brass',.010,.05,(w/2-.02,.12,0),BR2,n=10,rz=-pi/2);BW(m,'brass',.012,.045,.014,(w/2+.034,.12,0),BR2,r=.004);return m
def flm2(m,x,y,z,k=1):S(m,'glow',.012*k,(x,y+.020*k,z),(1,.66,.24),sy=2.2,n=12);S(m,'glow',.007*k,(x,y+.010*k,z),(.5,.6,1),sy=1.2,n=8)
def lan2(m,y0,k=1,x=0,z=0):   # tapered copper gas lantern, y0 is its under side
    C=CP2;t=.007*k;W0,W1,H=.085*k,.135*k,.30*k;P=lambda w,y:[(x+a*w,y,z+b*w) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];A=P(W0,y0+.04*k);B_=P(W1,y0+.04*k+H)
    for a,b in zip(A,B_):T(m,'brass',[a,b],t,6,C)
    for q in(A,B_):[T(m,'brass',[q[i],q[(i+1)%4]],t,6,C) for i in range(4)]
    for i in range(4):V=np.array([A[i],A[(i+1)%4],B_[(i+1)%4],B_[i]]);n=np.cross(V[1]-V[0],V[3]-V[0]);n/=np.linalg.norm(n);n=n if n@(V.mean(0)-[x,y0+.15,z])>0 else -n;F=np.array([[0,1,2],[0,2,3]]);e=np.cross(V[1]-V[0],V[2]-V[0])@n;m.add('clear',V,F if e>0 else F[:,::-1],V[:,:2],(.92,.95,.93),np.tile(n,(4,1)))
    cy(m,'brass',W0*1.25,.012*k,(x,y0+.030*k,z),C,n=4,ry=pi/4);cy(m,'brass',W1*1.62,.10*k,(x,y0+.05*k+H,z),C,r2=.055*k,n=4,ry=pi/4);cy(m,'brass',.050*k,.05*k,(x,y0+.15*k+H,z),C,n=20);cy(m,'brass',.075*k,.03*k,(x,y0+.20*k+H,z),C,r2=.02*k,n=20);cy(m,'brass',.007*k,.09*k,(x,y0+.04*k,z),BR2,n=8);flm2(m,x,y0+.13*k,z,1.7*k)
def nogas():m=M();cy(m,'brass',.06,.02,(0,-.02,0),CP2,n=24);T(m,'brass',[(0,-.02,0),(0,-.22,0)],.006,8,CP2);lan2(m,-.76,1.0);ring(m,'brass',.022,.005,(0,-.215,0),CP2,n=18,rx=pi/2);return m
def nogaw():   # gas lantern on an iron arm
    m=M();BW(m,'brass',.09,.20,.014,(0,.44,.007),CP2,r=.004);T(m,'brass',[(0,.50,.01),(0,.60,.10),(0,.62,.20),(0,.575,.235)],.008,8,CP2,k=5);T(m,'brass',[(0,.38,.01),(0,.33,.05),(0,.34,.10)],.006,8,CP2,k=4);lan2(m,.082,.92,0,.235);return m
def bshd(m,x,y,z,r=.085,up=1):   # etched bell shade with a scalloped lip
    s=up;Q=[(.022,0),(.030,.010),(.055,.035),(.062,.065),(.070,.095),(r,.125),(r-.003,.127),(.066,.095),(.058,.065),(.050,.036),(.020,.012)];L(m,'clear',[(a,b*s) for a,b in (Q if s>0 else Q[::-1])],(x,y,z),(.98,.90,.78),n=28,fl=False);ring(m,'gloss',r-.001,.003,(x,y+.126*s,z),(.96,.86,.80),n=28,q=6);cy(m,'brass',.024,.016,(x,y-.008,z),BR2,n=16)
def nochd():   # three-arm gas chandelier, wired for electricity
    m=M();L(m,'brass',[(0,0),(.075,0),(.070,-.02),(.03,-.035),(.012,-.05),(0,-.05)][::-1],(0,0,0),BR2,n=28);T(m,'brass',[(0,-.04,0),(0,-.74,0)],.008,10,BR2);[S(m,'brass',r,(0,y,0),BR2,sy=q,n=16) for r,y,q in((.030,-.28,.8),(.045,-.56,1.1),(.025,-.70,.8))];L(m,'brass',[(0,0),(.010,.02),(.022,.05),(.010,.07),(0,.07)],(0,-.82,0),BR2,n=14)
    for i in range(3):a=i*2*pi/3+.5;c,s=np.cos(a),np.sin(a);T(m,'brass',[(0,-.56,0),(.10*c,-.68,.10*s),(.24*c,-.66,.24*s),(.31*c,-.56,.31*s),(.31*c,-.50,.31*s)],.007,8,BR2,k=6);T(m,'brass',[(.05*c,-.45,.05*s),(.14*c,-.50,.14*s),(.17*c,-.60,.17*s),(.11*c,-.60,.11*s),(.10*c,-.55,.10*s)],.004,6,BR2,k=5);bshd(m,.31*c,-.49,.31*s);S(m,'glow',.026,(.31*c,-.435,.31*s),(1,.90,.70),sy=1.4,n=14)
    return m
def nobul():m=M();cy(m,'brass',.085,.03,(0,-.03,0),BR2,n=32);cy(m,'brass',.055,.03,(0,-.055,0),BR2,n=24);S(m,'glow',.095,(0,-.13,0),(1,.92,.78),sy=.86,n=26);ring(m,'brass',.058,.005,(0,-.060,0),BR2,n=28);S(m,'brass',.010,(0,-.215,0),BR2,n=10);return m
def nofan():   # ceiling fan with cane-look blades and a glass bell
    m=M();cy(m,'brass',.07,.04,(0,-.04,0),BR2,n=28);cy(m,'brass',.013,.22,(0,-.25,0),BR2,n=12);cy(m,'gloss',.11,.09,(0,-.34,0),IR2,n=40);[ring(m,'brass',.112,.006,(0,y,0),BR2,n=40) for y in(-.27,-.32)];cy(m,'brass',.06,.05,(0,-.39,0),BR2,n=26)
    for i in range(5):o=M();a=i*2*pi/5;slab(o,'rattan',np.array(wavy(.23,.068,((1,-.06,0),),e=5,n=40))+[.40,0],-.006,.010,(1,1,1),.003);limb(o,'brass',[(.10,0,0),(.15,-.006,0),(.22,-.008,0)],[.035,.028,.055],.008,BR2,up=(0,1,0),k=3);m.merge(o,(0,-.315,0),ry=a)
    bshd(m,0,-.385,0,.10,-1);S(m,'glow',.035,(0,-.445,0),(1,.90,.70),n=14);T(m,'brass',[(.05,-.39,.03),(.05,-.62,.03)],.0015,5,BR2);S(m,'brass',.006,(.05,-.625,.03),BR2,n=8);return m
def nosco():   # wall gas jet with a glass bell
    m=M();L(m,'brass',[(0,0),(.055,0),(.050,.012),(.025,.020),(0,.024)],(0,.10,0),BR2,n=26,rx=pi/2);T(m,'brass',[(0,.10,.015),(0,.05,.06),(0,.05,.13),(0,.10,.155),(0,.15,.155)],.0075,8,BR2,k=6);scr2(m,'brass',0,.10,.06,.0,1,.001,BR2) if 0 else None;T(m,'brass',[(0,.045,.09),(0,.02,.07),(0,.03,.045)],.004,6,BR2,k=4);bshd(m,0,.155,.155,.080);S(m,'glow',.024,(0,.215,.155),(1,.88,.66),sy=1.4,n=14);return m
def notbl():   # parlor lamp: two painted glass balls
    m=M();cy(m,'brass',.075,.03,(0,.0,0),BR2,n=32);cy(m,'brass',.045,.03,(0,.03,0),BR2,n=26);S(m,'ceramic',.085,(0,.13,0),(1,1,1),n=30);cy(m,'brass',.040,.035,(0,.205,0),BR2,n=26);cy(m,'brass',.008,.03,(.045,.215,0),BR2,n=8,rz=-pi/2);S(m,'glow',.105,(0,.335,0),(1,.86,.68),n=32);cy(m,'clear',.022,.09,(0,.425,0),(.95,.95,.92),n=18)
    for (y,R) in((.13,.086),(.335,.106)):[ (S(m,'petal',.019,((R)*np.sin(a+q)*np.cos(e),y+R*np.sin(e),(R)*np.cos(a+q)*np.cos(e)),(.86,.42,.46),sy=.95,n=8)) for a in(0,2.1,4.2) for q,e in((-.13,.10),(.13,.06),(0,-.12),(0,.22))];[(S(m,'leafm',.014,(R*np.sin(a+q)*np.cos(e),y+R*np.sin(e),R*np.cos(a+q)*np.cos(e)),(.24,.42,.22),sy=.6,n=8)) for a in(0,2.1,4.2) for q,e in((-.30,-.08),(.30,-.06),(.24,.20))]
    return m
def noflo():   # standing lamp with a long bead fringe
    m=M();cy(m,'brass',.15,.025,(0,0,0),BR2,n=40);L(m,'brass',[(0,.02),(.05,.025),(.02,.06),(.028,.09),(.011,.13),(.011,.70),(.026,.73),(.011,.77),(.010,1.36),(0,1.36)],(0,0,0),BR2,n=16,fl=False);t=np.linspace(0,1,9);r=.09+.15*t**1.4;y=1.62-.20*t;P=list(zip(r,y));n=8
    L(m,'shade',P[::-1],(0,0,0),(.86,.42,.34),n=n*5,fl=False);L(m,'shade',[(a-.003,b) for a,b in P],(0,0,0),(.98,.72,.50),n=n*5,fl=False);S(m,'glow',.045,(0,1.47,0),(1,.88,.66),n=14);cy(m,'brass',.09,.012,(0,1.615,0),BR2,n=32);S(m,'brass',.016,(0,1.645,0),BR2,n=10);limb(m,'linen',[(.242*np.cos(a),1.415,.242*np.sin(a)) for a in np.linspace(0,2*pi,41)[:-1]],.012,.020,(.92,.74,.40),loop=True,k=0,n=8);[T(m,'linen',[(.243*np.cos(a),1.41,.243*np.sin(a)),(.243*np.cos(a),1.285-.02*(i%2),.243*np.sin(a))],.0030,4,(.92,.74,.40)) for i,a in enumerate(np.linspace(0,2*pi,61)[:-1])];return m
# ---------- on the wall
def nomir():   # gilt mirror with an arched top
    m=M();w,h=.86,1.28;t=np.linspace(0,pi,17);Q=np.r_[[(-w/2,0),(w/2,0)],np.c_[w/2*np.cos(t),h-.26+.26*np.sin(t)]];upr(m,'brass',Q,0,.032,BR2,.012);upr(m,'mirror',Q*[.86,.90]+[0,.065],.0325,.002,(1,1,1),.0005);limb(m,'brass',np.c_[Q*[.88,.92]+[0,.053],np.full(len(Q),.034)],.012,None,BR2,loop=True,k=0,n=8);[S(m,'brass',.0085,(x*.945,y*.955+.030,.034),BR2,n=8) for x,y in Q[2:]];[scr2(m,'brass',s*.004,h+.045,.014,.075,s,.010,BR2) for s in(-1,1)];S(m,'brass',.034,(0,h+.085,.016),BR2,n=16,sy=1.3);[limb(m,'brass',[(s*.10,h+.0,.016),(s*.20,h+.02,.016),(s*.30,h-.06,.016)],[.034,.028,.010],.014,BR2,k=4) for s in(-1,1)];return m
def nohok():m=M();bx2(m,'oak',.72,.10,.020,0,0,.010);[(T(m,'black',[(x,.06,.018),(x,.02,.05),(x,.045,.085)],.006,8,IR2,k=5),S(m,'gloss',.014,(x,.052,.088),WH2,n=12),T(m,'black',[(x,.07,.018),(x,.095,.045),(x,.115,.055)],.005,8,IR2,k=4),S(m,'gloss',.011,(x,.118,.056),WH2,n=12)) for x in np.linspace(-.28,.28,5)];return m
def nobds():   # strings of parade beads on a nail
    m=M();cy(m,'black',.005,.05,(0,.52,0),IR2,n=8,rx=pi/2)
    for j,(C,dx,l,r) in enumerate((((.45,.18,.58),.075,.42,.0075),((.98,.74,.18),.060,.46,.0070),((.12,.52,.28),.090,.36,.0080),((.92,.90,.86),.045,.49,.0060))):
        n=int(2.1*l/(2*r));a=np.linspace(0,2*pi,n+1)[:-1];[S(m,'gloss',r,(dx*np.sin(q)*np.clip(1.05-np.cos(q),.18,1.4)*.75,.515-l*(1-np.cos(q))/2,.012+.009*j+.004*np.cos(q)),C,n=7) for q in a]
    return m
def nomsk():   # feathered party mask
    m=M();a=np.linspace(0,2*pi,41)[:-1];x=.105*np.cos(a);y=.042*np.sin(a)+.022*np.abs(np.cos(a))**2-.020*np.exp(-(np.cos(a)/.22)**2)*(np.sin(a)<0)
    upr(m,'gloss',np.c_[x,y],.010,.010,(.42,.18,.55),.004,c=(0,.12,0));[(upr(m,'plas',np.c_[.030*np.cos(a),.014*np.sin(a)+.010*np.cos(a)*s],.0195,.002,(.03,.02,.03),.0005,c=(s*.048,.128,0)),limb(m,'brass',np.c_[.033*np.cos(a)+s*.048,.017*np.sin(a)+.010*np.cos(a)*s+.128,np.full(40,.0215)],.004,None,BR2,loop=True,k=0,n=6)) for s in(-1,1)]
    for i,q in enumerate(np.linspace(-1.05,1.05,13)):   # feathers
        l=.15-.035*abs(q);C=((.42,.18,.55),(.98,.74,.18),(.12,.50,.28))[i%3];b=(.075*np.sin(q)*1.25,.135+.022*np.cos(q));e=(b[0]+l*np.sin(q),b[1]+l*np.cos(q));limb(m,'petal',[(b[0],b[1],.008),((b[0]+e[0])/2,(b[1]+e[1])/2,.014),(e[0],e[1],.010)],[.012,.030,.004],.003,C,k=4,n=8)
    [S(m,'gloss',.0055,(.092*np.cos(q),.12+.030*np.sin(q)+.018*abs(np.cos(q)),.020),(.98,.85,.4),n=8) for q in np.linspace(.3,pi-.3,7)];return m
def noshl():   # kitchen shelf with a lace edge and cup hooks
    m=M();w=.92;[bx2(m,'enamel',w,.022,.20,0,y,.10) for y in(.10,.42)];[upr(m,'enamel',[(0,0),(0,.50),(.12,.44),(.18,.42),(.17,.36),(.10,.30),(.08,.20),(.17,.12),(.16,.06),(.05,.03)],-.01,.02,(1,1,1),.003,c=(0,0,0),ry=0) if 0 else (lambda o:m.merge(o,(s*(w/2-.02),0,0),ry=-pi/2))((lambda o:(upr(o,'enamel',[(0,0),(.05,.0),(.15,.09),(.19,.10),(.19,.12),(.10,.20),(.08,.30),(.19,.42),(.19,.44),(.06,.52),(0,.54)],-.01,.02,(1,1,1),.003),o)[1])(M())) for s in(-1,1)]
    for y in(.10,.42):[cy(m,'cotton',.026,.002,(-w/2+.04+.052*i*(w-.08)/(.052*16),y+.004,.2015),(.98,.97,.93),n=14,rx=pi/2) for i in range(17)]
    [T(m,'brass',[(x,.10,.10),(x,.080,.10),(x,.068,.112),(x,.074,.125)],.0022,6,BR2,k=3) for x in np.linspace(-w/2+.10,w/2-.10,6)];return m
def noclk():   # wall clock with a painted tin face
    m=M();cy(m,'oak',.17,.035,(0,.17,0),CYD,n=48,rx=pi/2);cy(m,'paper',.142,.004,(0,.17,.034),IV2,n=48,rx=pi/2);ring(m,'brass',.146,.007,(0,.17,.036),BR2,n=48,rx=pi/2);[BW(m,'plas',.006,.026 if i%3 else .036,.002,(.118*np.sin(a),.17+.118*np.cos(a),.039),(.08,.07,.07),r=.0005,rz=-a) for i,a in enumerate(np.arange(12)*pi/6)];[(lambda o:m.merge(o,(0,.17,.041+.002*j),rz=-a))((lambda o:(BW(o,'plas',w_,l_,.002,(0,l_/2-.012,0),(.06,.05,.05),r=.0005),o)[1])(M())) for j,(a,l_,w_) in enumerate(((5.2,.075,.007),(.95,.105,.005)))];cy(m,'brass',.008,.008,(0,.17,.040),BR2,n=12,rx=pi/2);bx2(m,'oak',.12,.13,.030,0,-.10,.015,CYD);BW(m,'paper',.075,.085,.003,(0,-.035,.031),(.90,.86,.74),r=.001);cy(m,'brass',.020,.004,(0,-.050,.033),BR2,n=20,rx=pi/2);T(m,'brass',[(0,-.03,.034),(0,0,.034)],.002,5,BR2);return m
# ---------- kitchen and bath
def nosin():   # iron sink with a drainboard, on legs, a gathered skirt below
    m=M();w,d,h=1.22,.56,.88;tub1(m,.23,.17,h,.17,w,d,'gloss',WH2,.5,x=-.28,z=.03,rim='gloss',RC=WH2) if 0 else None;o=M();tub1(o,.23,.17,h,.17,.60,d,'gloss',WH2,.5,rim='gloss',RC=WH2);m.merge(o,(-w/4,0,0));bx2(m,'gloss',w/2,.02,d,w/4,h-.02,0,WH2,r=.004);[bx2(m,'gloss',.014,.005,d-.14,.07+.062*i,h-.001,.02,(.88,.88,.86),r=.002) for i in range(8)];[bx2(m,'gloss',w+.02,.10,.020,0,h-.095,s*(d/2),WH2,r=.008) for s in(-1,1)];[bx2(m,'gloss',.020,.10,d,s*w/2,h-.095,0,WH2,r=.008) for s in(-1,1)];bx2(m,'gloss',w+.02,.26,.030,0,h,-d/2+.005,WH2,r=.010);[trn(m,'gloss',a*(w/2-.06),b*(d/2-.07),0,h-.09,.026,WH2) for a in(-1,1) for b in(-1,1)]
    n=150;x=np.linspace(-w/2+.03,w/2-.03,n);z=d/2-.035+.012*np.sin(x*2*pi/.052);V=np.concatenate([np.c_[x,np.full(n,y),z*(1 if y>.5 else 1.0)+(0 if y>.5 else .006)] for y in(.06,h-.09)]);j=np.arange(n-1);F=np.r_[np.c_[j,j+n+1,j+n],np.c_[j,j+1,j+n+1]];e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,2];F=np.where((e<0)[:,None],F[:,::-1],F);N=smooth(V,F);m.add('cotton',V,F,V[:,:2],(1,1,1),N);m.add('cotton',V-[0,0,.003],F[:,::-1],V[:,:2],(.8,.8,.8),-N)
    y=h+.15;z=-d/2+.02;[(cy(m,'brass',.014,.05,(-.30+s*.10,y,z),BR2,n=14,rx=pi/2),[BW(m,'brass',.055,.010,.010,(-.30+s*.10,y,z+.06),BR2,r=.004,rz=a) for a in(0,pi/2)]) for s in(-1,1)];T(m,'brass',[(-.40,y,z+.035),(-.20,y,z+.035)],.010,10,BR2);T(m,'brass',[(-.30,y,z+.035),(-.30,y+.05,z+.06),(-.30,y+.045,z+.16),(-.30,y-.01,z+.19)],.010,10,BR2,k=6);return m
def nobas_(dr=0,w=.72):   # base cabinet: cypress doors or drawers under a thick wood top
    m=M();d,h=.58,.88;bx2(m,'enamel',w,h-.14,d-.03,0,.10,0);bx2(m,'enamel',w,.10,d-.10,0,0,-.02,(.55,.55,.55));bx2(m,'oak',w+.01,.04,d+.03,0,h-.04,.01,CY2,r=.006);z=d/2-.012
    if dr:[(bx2(m,'enamel',w-.05,k,.018,0,y,z,r=.005),[(lambda x:(cy(m,'brass',.028,.012,(x,y+k/2-.004,z+.008),BR2,n=20,rx=pi/2),bx2(m,'brass',.062,.022,.022,x,y+k/2-.004,z+.018,BR2,r=.008)))(q*(w*.24)) for q in(-1,1)]) for y,k in((.13,.24),(.385,.22),(.62,.17))]
    else:
        bx2(m,'enamel',w-.05,.14,.018,0,.67,z,r=.005);S(m,'gloss',.015,(0,.74,z+.024),WH2,n=12)
        for s in(-1,1):W=(w-.06)/2;x=s*(W/2+.003);bx2(m,'enamel',W-.004,.51,.018,x,.135,z,r=.004);[bx2(m,'enamel',.006,.38,.004,x-W/2+.075+i*(W-.15)/5,.20,z+.010,(.72,.72,.72),r=.001) for i in range(6)];S(m,'gloss',.014,(s*.035,.47,z+.024),WH2,n=12)
    return m
def noupr():   # wall cabinet with glass doors
    m=M();w,h,d=.80,.78,.32;[bx2(m,'enamel',.02,h,d,s*(w/2-.01),0,d/2) for s in(-1,1)];[bx2(m,'enamel',w-.03,.02,d-.02,0,y,d/2) for y in(0,.27,.52,h-.02)];bx2(m,'enamel',w,h,.012,0,0,.006);bx2(m,'enamel',w+.05,.035,d+.03,0,h,d/2+.01,r=.010)
    for s in(-1,1):
        W=w/2-.004;x=s*(W/2+.001);z=d;[bx2(m,'enamel',.05,h-.01,.020,x+q*(W/2-.025),.005,z) for q in(-1,1)];[bx2(m,'enamel',W-.09,.05,.020,x,y,z) for y in(.005,h-.055)];[bx2(m,'enamel',.014,h-.10,.012,x,.05,z)];[bx2(m,'enamel',W-.09,.014,.012,x,y,z) for y in(.27,.50)];BW(m,'clear',W-.09,h-.10,.003,(x,h/2,z-.003),(.93,.96,.95),r=.001);S(m,'gloss',.013,(s*.030,.34,z+.022),WH2,n=12)
    return m
def notubb():   # claw-foot tub with a curtain on an oval rail
    m=M();a=np.linspace(0,2*pi,49)[:-1];W,Lh=.38,.80;P=lambda kx,kz,y,dz=0:np.stack([kx*np.cos(a),0*a+y+.05*np.clip(-np.sin(a),0,1)**3*(y>.5),dz+kz*np.sin(a)],1);O_=[P(.17,.52,.17),P(.26,.64,.20),P(.33,.73,.30),P(.36,.77,.45),P(.375,.79,.57)];I_=[P(.35,.765,.57),P(.325,.735,.45),P(.29,.69,.32),P(.22,.58,.235),P(.10,.40,.215)]
    def skin(R,mat,C,inn):
        n=48;V=np.concatenate(R+[[[0,R[0][0,1] if not inn else R[-1][0,1]-.002,0]]]);j=np.arange(n);j2=(j+1)%n;F=[]
        for k in range(len(R)-1):F+=[np.c_[j+n*k,j2+n*k,j2+n*(k+1)],np.c_[j+n*k,j2+n*(k+1),j+n*(k+1)]]
        k=(len(R)-1)*n if inn else 0;F.append(np.c_[j+k,j2+k,np.full(n,len(R)*n)]);F=np.concatenate(F);e=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);c=V[F].mean(1)-[0,.42,0];out=(e*c).sum(1)>0;F=np.where((out==inn)[:,None],F[:,::-1],F);m.add(mat,V,F,V[:,[0,2]],C,smooth(V,F))
    skin(O_,'enamel',(1,1,1),False);skin(I_,'gloss',WH2,True);limb(m,'gloss',P(.366,.782,.578),.045,.032,WH2,up=(0,1,0),loop=True,k=0,n=12);[limb(m,'brass',[(s*.24,.24,q*.50),(s*.31,.20,q*.55),(s*.29,.08,q*.54),(s*.33,.02,q*.57)],[.07,.055,.035,.06],None,BR2,k=5) for s in(-1,1) for q in(-1,1)]
    T(m,'brass',[(-.10,.0,-.86),(-.10,.72,-.86),(-.10,.76,-.80),(-.10,.72,-.74)],.010,10,BR2,k=4);T(m,'brass',[(.10,0,-.86),(.10,.72,-.86),(.10,.76,-.80),(.10,.72,-.74)],.010,10,BR2,k=4);T(m,'brass',[(-.10,.70,-.86),(.10,.70,-.86)],.011,10,BR2);T(m,'brass',[(0,.70,-.86),(0,2.02,-.86),(0,2.10,-.78),(0,2.08,-.66)],.010,10,BR2,k=5);cy(m,'brass',.018,.045,(0,2.02,-.655),BR2,r2=.018,n=16);cy(m,'brass',.075,.018,(0,2.01,-.655),BR2,r2=.02,n=28);[BW(m,'gloss',.05,.012,.012,(s*.10,.73,-.895),WH2,r=.005) for s in(-1,1)]
    e=np.linspace(0,2*pi,41)[:-1];limb(m,'brass',np.c_[.40*np.cos(e),0*e+1.94,.76*np.sin(e)],.014,None,BR2,up=(0,1,0),loop=True,k=0,n=8);T(m,'brass',[(0,1.94,-.76),(0,1.94,-.86)],.006,8,BR2)
    for lo,hi in((pi*.72,pi*1.28),):   # the curtain, drawn back to one side
        n=140;q=np.linspace(lo,hi,n);R=1+.045*np.sin(np.linspace(0,2*pi*15,n));V=np.concatenate([np.c_[.40*np.cos(q)*R*k,np.full(n,y),.76*np.sin(q)*R*k] for y,k in((.30,1.04),(1.1,1.02),(1.92,1.))]);j=np.arange(n-1);F=np.concatenate([np.r_[np.c_[j+n*k,j+1+n*k,j+1+n*(k+1)],np.c_[j+n*k,j+1+n*(k+1),j+n*(k+1)]] for k in(0,1)]);N=smooth(V,F);m.add('cotton',V+N*.001,F,V[:,[2,1]],(.98,.97,.94),N);m.add('cotton',V-N*.001,F[:,::-1],V[:,[2,1]],(.95,.94,.91),-N)
    return m
# ---------- food and small things
def nogum():   # big pot of gumbo with a ladle
    m=M();E='enamel';L(m,E,[(0,0),(.13,0),(.145,.012),(.150,.06),(.150,.19),(.156,.195),(.150,.198),(.143,.19),(.142,.06),(.12,.02),(0,.018)],(0,0,0),n=44,fl=False);[T(m,E,[(s*.148,.155,-.04),(s*.19,.165,-.03),(s*.19,.165,.03),(s*.148,.155,.04)],.009,8,k=5) for s in(-1,1)];cy(m,'gloss',.1415,.004,(0,.155,0),(.30,.15,.06),n=40);R=np.random.RandomState(4)
    for i in range(26):
        a,r=R.rand()*2*pi,.125*np.sqrt(R.rand());x,z=r*np.cos(a),r*np.sin(a);k=i%4
        if k==0:cy(m,'matte',.017,.010,(x,.154,z),(.52,.17,.10),n=14,rx=R.rand()*.4)
        elif k==1:limb(m,'gloss',[(x-.018,.158,z),(x,.164,z+.016),(x+.018,.158,z)],[.011,.013,.006],None,(.96,.55,.38),k=4,n=8)
        elif k==2:cy(m,'matte',.009,.007,(x,.156,z),(.40,.50,.18),n=5,r2=.008)
        else:S(m,'matte',.006,(x,.160,z),(.96,.94,.86),n=7,sy=.6)
    T(m,'steel',[(.02,.16,.02),(.10,.23,.05),(.20,.34,.09),(.215,.345,.095)],.005,8,SV2,k=4);S(m,'steel',.034,(.005,.150,.012),SV2,n=16,sy=.6);return m
def nobeg():   # square fritters under a drift of sugar, with a cup of milk coffee
    m=M();L(m,'gloss',[(0,.004),(.07,.004),(.085,.0),(.12,.012),(.122,.014),(.085,.006),(0,.007)],(-.05,0,0),WH2,n=40,fl=False);R=np.random.RandomState(6)
    for x,y,z,a in((-.085,.026,-.020,.3),(-.015,.026,-.030,1.2),(-.05,.026,.038,.75),(-.052,.058,-.004,.15)):BW(m,'grain',.062,.034,.058,(x,y,z),(.80,.52,.26),r=.014,ry=a,puff=.006);BW(m,'matte',.050,.012,.046,(x,y+.015,z),(.99,.985,.97),r=.0058,ry=a,puff=.004)
    [S(m,'matte',.003+.004*R.rand(),(-.05+.10*np.cos(q)*r,.011,.10*np.sin(q)*r),(.99,.985,.97),sy=.35,n=6) for q,r in zip(R.rand(40)*6.28,np.sqrt(R.rand(40)))];x=.135;L(m,'gloss',[(0,.003),(.045,.003),(.068,.010),(.069,.012),(.04,.006),(0,.006)],(x,0,.02),WH2,n=32,fl=False);L(m,'gloss',[(.022,.006),(.036,.02),(.042,.055),(.043,.068),(.040,.068),(.038,.05),(.030,.02),(0,.014)],(x,0,.02),WH2,n=30,fl=False);cy(m,'gloss',.0395,.002,(x,.057,.02),(.62,.42,.27),n=28);T(m,'gloss',[(x+.041,.055,.02),(x+.066,.050,.02),(x+.062,.026,.02),(x+.036,.022,.02)],.004,8,WH2,k=5);return m
def nokng():   # ring cake with colored sugar
    m=M();cy(m,'gloss',.19,.008,(0,0,0),WH2,n=48);t=np.linspace(0,2*pi,31)[:-1];[limb(m,'grain',[((.115+.028*np.cos(3*q+f))*np.cos(q),.042+.012*np.sin(3*q+f),(.115+.028*np.cos(3*q+f))*np.sin(q)) for q in t],.058,None,(.76,.48,.25),up=(0,1,0),loop=True,k=2,n=10,sq=2) for f in(0,2*pi/3,4*pi/3)];R=np.random.RandomState(8)
    for i in range(9):
        q0=i*2*pi/9;C=((.46,.20,.60),(.20,.60,.32),(.98,.80,.24))[i%3];limb(m,'matte',[(.115*np.cos(q),.075,.115*np.sin(q)) for q in np.linspace(q0+.05,q0+.62,6)],[.03,.075,.082,.082,.075,.03],.024,(.985,.98,.96),up=(0,1,0),k=2,n=10,sq=2);[S(m,'matte',.0035,((.115+.034*u)*np.cos(q0+.08+.50*v),.0885-.012*u*u,(.115+.034*u)*np.sin(q0+.08+.50*v)),C,n=5) for u,v in zip(R.rand(38)*2-1,R.rand(38))]
    return m
def nocrw():   # basket of boiled crawfish with corn
    m=M();a=np.linspace(0,2*pi,41)[:-1]
    for i in range(7):y=.012+.017*i;R=.135+.012*i/1.5;limb(m,'rattan',[((R+.003*np.cos(q*20+pi*i))*np.cos(q),y,(R+.003*np.cos(q*20+pi*i))*np.sin(q)) for q in a],.016,None,(1,1,1),up=(0,1,0),loop=True,k=0,n=7)
    cy(m,'rattan',.14,.01,(0,0,0),n=36);cy(m,'paper',.142,.004,(0,.085,0),(.92,.90,.84),n=30);R=np.random.RandomState(3)
    for i in range(17):
        r=.115*np.sqrt((i+.5)/17);q=i*2.4;o=M();C=(.80+.1*R.rand(),.12+.05*R.rand(),.07);limb(o,'gloss',[(-.050,.0,0),(-.030,.010,0),(0,.012,0),(.026,.008,0),(.040,-.002,0),(.044,-.012,0)],[.007,.018,.022,.017,.012,.016],None,C,k=3,n=8,sq=2);[(T(o,'gloss',[(-.030,.006,s*.007),(-.050,.008,s*.022),(-.068,.006,s*.018)],.0032,5,C,k=3),S(o,'gloss',.0085,(-.076,.006,s*.016),C,sx=1.7,sy=.6,n=8),T(o,'gloss',[(-.05,.006,s*.002),(-.085,.022,s*.012)],.0007,4,C)) for s in(-1,1)];m.merge(o,(r*np.cos(q),.105+.022*(1-(r/.115)**2)+.006*(i%2),r*np.sin(q)),ry=R.rand()*6.28,rx=R.rand()*.3)
    [(lambda o:m.merge(o,(x,.125,z),ry=q,rx=.25))((lambda o:(cy(o,'matte',.021,.06,(-.03,0,0),(.98,.80,.30),n=16,rz=-pi/2),[S(o,'matte',.0052,(-.024+.0085*i,.0205*np.cos(t),.0205*np.sin(t)),(1,.84,.36),n=5) for i in range(7) for t in np.arange(10)*2*pi/10],o)[2])(M())) for x,z,q in((-.05,.06,.5),(.07,-.02,1.9))];return m
def nomag():   # magnolia blossoms in a blue-green jar
    m=M();L(m,'clear',[(0,.004),(.045,.0),(.050,.01),(.050,.12),(.036,.14),(.036,.165),(.033,.165),(.033,.14),(.046,.118),(.046,.012),(0,.010)],(0,0,0),(.55,.80,.78),n=30,fl=False)
    for x,z,h,k,t in((0,.01,.27,1.,.1),(-.085,-.02,.22,.80,.6),(.08,-.03,.235,.72,-.6)):
        T(m,'oak',[(x*.1,.03,z*.1),(x*.5,h*.6,z*.6),(x,h-.02,z)],.004,6,(.30,.24,.14),k=4);[leaf(m,(x,h-.02,z),q+.3*k,.10,.13*k,.050*k,(.10,.24,.08),droop=.5) for q in np.arange(6)*2*pi/6];[leaf(m,(x,h,z),q+j*.4,.35+.42*j,(.095-.012*j)*k,.070*k,(.98,.96,.88),droop=-.9,mat='petal',sh='oval') for j in range(3) for q in np.arange(5)*2*pi/5];cy(m,'matte',.011*k,.032*k,(x,h,z),(.86,.76,.38),r2=.005*k,n=10)
    return m
# ---------- garden
def nofrn():   # fern in a wire basket, hung on a chain
    m=M();T(m,'black',[(0,0,0),(0,-.10,0)],.004,6,IR2);[T(m,'black',[(0,-.10,0),(.16*np.cos(a),-.46,.16*np.sin(a))],.0028,5,IR2) for a in np.arange(3)*2*pi/3];[ring(m,'black',R,.005,(0,y,0),IR2,n=36) for R,y in((.165,-.46),(.145,-.53),(.095,-.60))];S(m,'matte',.150,(0,-.475,0),(.30,.24,.14),sy=.85,n=20);R=np.random.RandomState(7)
    for i in range(34):q=i*2.4;el=1.15-.034*i;leaf(m,(.05*np.cos(q),-.43,.05*np.sin(q)),q,el,.34+.10*R.rand(),.062,(.16+.06*R.rand(),.36+.08*R.rand(),.10),droop=2.0+.5*R.rand(),sh='lance',nt=8)
    return m
def nobtl():   # bottle tree: colored bottles on bare branches
    m=M();limb(m,'oak',[(0,0,0),(.02,.6,.01),(-.02,1.2,0),(.03,1.75,.02)],[.13,.10,.08,.045],None,(.34,.26,.20),k=5,n=12,sq=2);R=np.random.RandomState(5);Cs=[(.10,.22,.80),(.10,.22,.80),(.12,.50,.30),(.78,.45,.12),(.55,.80,.85)]
    for i in range(17):
        y=.70+.062*i;q=i*2.4;l=.52-.022*i;c,s=np.cos(q),np.sin(q);e=(l*c,y+l*.55,l*s);T(m,'oak',[(0,y,0),(l*.5*c,y+l*.20,l*.5*s),e],.011,7,(.34,.26,.20),k=3);o=M();L(o,'gloss',[(.012,0),(.012,.07),(.034,.12),(.037,.14),(.037,.27),(.030,.285),(0,.287)],(0,-.03,0),Cs[i%5],n=16,fl=False);d=np.array([.5*c,.62,.5*s]);d/=np.linalg.norm(d);m.merge(o,e,rx=np.arccos(d[1]),ry=np.arctan2(d[0],d[2]))
    return m
def nobnc():   # garden bench of iron lace
    m=M();w=1.20;J='enamel';h=.43;[bx2(m,J,w,.010,.030,0,h-.01,-.19+.055*i,r=.003) for i in range(8)];[limb(m,J,[(s*(w/2-.03),h-.02,z),(s*(w/2+.0),.25,z*1.06),(s*(w/2-.06),.10,z),(s*(w/2+.02),.012,z*1.18)],[.034,.028,.022,.036],None,k=5) for s in(-1,1) for z in(-.20,.20)];[T(m,J,[(-w/2+.02,y,z),(w/2-.02,y,z)],.010,8) for y,z in((h-.03,.20),(h-.03,-.20))]
    a=np.linspace(0,pi,17);T(m,J,[(-w/2+.02*0,h,-.21)]+[(-w/2*np.cos(q),h+.26+.17*np.sin(q),-.23-.03*np.sin(q)) for q in a]+[(w/2,h,-.21)],.013,8);T(m,J,[(-w/2,h+.05,-.212),(w/2,h+.05,-.212)],.009,8)
    for x in np.linspace(-w/2+.12,w/2-.12,7):
        for s in(-1,1):scr2(m,J,x-s*.001,h+.175,-.222,.068,s,.0062,(1,1,1));scr2(m,J,x-s*.001,h+.31,-.230,.046,s,.0055,(1,1,1),pi)
    for s in(-1,1):T(m,J,[(s*w/2,h+.26,-.225),(s*(w/2+.01),h+.27,0),(s*(w/2+.01),h+.22,.17),(s*w/2,h+.10,.22),(s*(w/2-.02),h-.02,.20)],.011,8,k=5);scr2(m,J,s*w/2,h+.12,.0,.0001,1,.0001,(1,1,1)) if 0 else None
    return m
def nolmp():   # gas lamp post for the walk
    m=M();J='black';cy(m,J,.13,.10,(0,0,0),IR2,r2=.11,n=8);cy(m,J,.09,.28,(0,.10,0),IR2,r2=.055,n=24);[ring(m,J,R,.012,(0,y,0),IR2,n=28) for R,y in((.062,.38),(.045,1.10),(.046,2.02))];cy(m,J,.042,1.72,(0,.36,0),IR2,r2=.034,n=20);T(m,J,[(-.24,1.90,0),(.24,1.90,0)],.012,8,IR2);[S(m,J,.022,(s*.24,1.90,0),IR2,n=10) for s in(-1,1)];lan2(m,2.06,1.25);return m
# ---------- the list
KM32={};DN='New Orleans'
add12(DN,'Music',[('no_tru','Trumpet on a peg','horn brass band jazz instrument',notru),('no_tro','Trombone on a stand','horn slide brass band jazz instrument',notro),('no_tub','Tuba','horn brass band parade instrument',notub),('no_cla','Clarinet on a peg','woodwind band jazz instrument',nocla),('no_sax','Saxophone on a stand','horn band jazz instrument',nosax),('no_ban','Banjo on a stand','strings band jazz folk instrument',noban),('no_gui','Parlor guitar on a stand','acoustic strings instrument',nogui),('no_bas','Standing bass','double bass upright strings jazz instrument',nobas),('no_acc','Button accordion','squeeze box zydeco cajun instrument',noacc,PT2),('no_drm','Parade drum, snare and cymbal','drums percussion band jazz instrument',nodrm,PT2),('no_wsh','Washboard','laundry rub percussion zydeco old',nowsh),('no_mus','Iron music stand','sheet notes practice',nomus)])
add12(DN,'Music',[('no_fid','Fiddle and bow','violin strings hanging instrument',nofid)],'w')
add12(DN,'Seating',[('no_rok','Painted porch rocker','rocking chair slat porch',norok,PT2),('no_set','Spindle settee','sofa bench couch cypress porch parlor',noset,FB2),('no_ice','Twisted-wire chair','cafe ice cream parlor kitchen iron heart',noice),('no_arm','Buttoned parlor chair','armchair easy tufted fringe',noarm,FB2),('no_sto','Iron-leg stool','bar counter kitchen',nosto)])
add12(DN,'Tables',[('no_ktb','Enamel-top kitchen table','dining work turned legs',noktb,PT2),('no_caf','Marble cafe table','bistro round iron small',nocaf),('no_pat','Scalloped parlor table','round side center turned legs',nopat),('no_nst','Marble-top washstand','nightstand bedside towel bar',nonst,WD2),('no_con','Iron lace hall table','console entry marble scroll',nocon),('no_cof','Shutter coffee table','living louver glass top',nocof,PT2)])
add12(DN,'Storage',[('no_pie','Pie safe with punched tin','kitchen cupboard pantry cabinet',nopie,WD2),('no_wdr','Tall cypress armoire','wardrobe closet bedroom doors',nowdr,WD2),('no_drs','Dresser with a swinging glass','chest drawers mirror bedroom vanity',nodrs,WD2),('no_trk','Steamer trunk','chest travel storage brass blanket',notrk,PT2),('no_bks','Shelves on turned posts','bookcase whatnot etagere display',nobks,WD2),('no_ibx','Oak icebox','kitchen refrigerator old brass',noibx,WD2),('no_med','Shutter-door TV stand','media console television louver',nomed,PT2)])
add12(DN,'Beds',[('no_bed','Iron bed with a mosquito net','queen canopy scroll brass',lambda:ibed(1.52,2.05,1.36,.92,1),['#f2efe6','#3a3a3a','#5f9a98','#8a5a3c']),('no_bd2','Iron scroll bed','full double brass balls',lambda:ibed(1.36,2.0,1.30,.88),['#f2efe6','#3a3a3a','#5f9a98','#8a5a3c'])])
add12(DN,'Heating and cooling',[('no_fir','Little coal fireplace','mantel hearth iron arch parlor',nofir,PT2),('no_htr','Gas heater with clay panels','space heater room warm',nohtr,PT2)])
add12(DN,'Lamps',[('no_gas','Hanging copper gas lantern','porch entry flame light ceiling',nogas),('no_chd','Three-bell chandelier','ceiling light gas glass shades brass',nochd),('no_bul','Milk-glass ball light','ceiling flush hall bathroom closet',nobul),('no_fan','Cane-blade fan with a light','ceiling fan rattan',nofan)],'c')
add12(DN,'Lamps',[('no_gaw','Copper gas lantern on an arm','porch entry flame wall light outdoor',nogaw),('no_sco','Brass wall jet','sconce wall light gas glass bell',nosco)],'w')
add12(DN,'Lamps',[('no_tbl','Two-ball parlor lamp','table lamp painted roses glass oil',notbl,PT2),('no_flo','Fringed standing lamp','floor lamp shade parlor',noflo)])
add12(DN,'Wall art',[('no_mir','Gilt mirror with an arched top','looking glass mantel parlor',nomir),('no_hok','Coat board with china knobs','hooks rack hall entry',nohok,WD2),('no_bds','Parade beads on a nail','necklace mardi gras strings purple gold green',nobds),('no_msk','Feathered party mask','mardi gras costume carnival',nomsk),('no_shl','Kitchen shelf with a lace edge','cup hooks rack',noshl,PT2),('no_clk','Schoolroom drop clock','time pendulum wall',noclk)],'w')
add12(DN,'Kitchen',[('no_sin','Iron sink with a skirt','kitchen basin faucet drainboard',nosin,FB2),('no_bs1','Beadboard base cabinet','lower counter doors',nobas_,PT2),('no_bs2','Drawer cabinet with cup pulls','lower base counter',lambda:nobas_(1),PT2)])
add12(DN,'Kitchen',[('no_upr','Glass-door wall cabinet','upper dishes',noupr,PT2)],'w')
add12(DN,'Bathroom',[('no_cft','Claw-foot tub with a curtain rail','bath bathtub shower brass',notubb,PT2)])
add12(DN,'Food',[('no_gum','Pot of gumbo','soup stew okra shrimp sausage dinner',nogum,PT2),('no_beg','Sugared fritters and coffee','beignets donut breakfast cafe',nobeg),('no_kng','Ring cake with colored sugar','king cake mardi gras party dessert',nokng),('no_crw','Basket of crawfish and corn','seafood boil dinner',nocrw)])
add12(DN,'Little things',[('no_mag','Magnolias in a jar','flowers vase bouquet white',nomag),('no_par','Parade umbrella','parasol fringe second line stand',nopar)])
add12(DN,'Plants',[('no_frn','Fern in a hanging basket','porch plant green',nofrn)],'c')
add12(DN,'Garden',[('no_btl','Bottle tree','yard art glass blue folk',nobtl),('no_bnc','Iron lace bench','garden porch seat scroll',nobnc,['#3a3a3a','#f2efe6','#5f9a98','#3f5a4a'])])
add12(DN,'Outdoor lights',[('no_lmp','Gas lamp post','street lantern copper walk',nolmp)])
_h=[('linen','set arm'),('oak','nst pie wdr drs bks ibx hok'),('enamel','acc drm rok ktb cof trk med fir htr shl bs1 bs2 upr cft gum bnc'),('gloss','bed bd2'),('ceramic','tbl'),('cotton','sin')]
for _m,_l in _h:KM32.update({'no_'+i:_m for i in _l.split()})
LAMP.update(no_gas=(0,1.0),no_chd=(0,2.1),no_bul=(0,1.5),no_fan=(1,1.6),no_gaw=(0,.8),no_sco=(0,.7),no_tbl=(0,.9),no_flo=(1,1.3),no_fir=(0,.9),no_htr=(0,.5),no_lmp=(0,1.2))
