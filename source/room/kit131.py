"""For the earthen oasis house: things of palm ribs, palm wood and woven palm leaf, clay, brass, small mirrors, tea in three glasses. Our own designs; plain bands and steps only, no signs of any people."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K131=len(KIT12);_k='sahara desert oasis palm '
RB=(.74,.58,.34);RD_=(.62,.45,.25);PW=(.50,.36,.21);PD=(.32,.22,.13);WN=(.92,.92,.90);CR=(.90,.84,.72);RC=(.58,.15,.08);BR=(.94,.74,.38);CL=(.72,.44,.28);LF=(.80,.68,.42);LG=(.62,.60,.32);DK=(.10,.08,.07)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def rib(m,a,b,r=.011,C=RB,k=0):   # one rib of a palm leaf, not quite the same color as the next
    j=.90+.16*((k*7)%5)/4;rod(m,'oak',a,b,r,tuple(v*j for v in C),7)
def fence(m,x0,x1,y0,y1,z,p=.045,r=.010,al=True):   # ribs side by side, tied by two cross ribs
    n=max(2,round((x1-x0)/p));f=(lambda x,y,o=0:(x,y,z+o)) if al else (lambda x,y,o=0:(z+o,y,x))
    for i in range(n+1):x=x0+(x1-x0)*i/n;rib(m,f(x,y0),f(x,y1),r,RB,i)
    for y in(y0+(y1-y0)*.18,y0+(y1-y0)*.82):rib(m,f(x0-.01,y,r*1.6),f(x1+.01,y,r*1.6),r*.9,RD_,3)
def seat(w):   # a low bench of palm ribs with a firm mattress and round pillows along the wall
    m=M();d=.80;h=.20
    for s in(-1,1):
        for z in(-1,1):cy(m,'oak',.030,h+.02,(s*(w/2-.04),(h+.02)/2,z*(d/2-.05)),PW,12)
    for z in(-1,1):[rib(m,(-w/2+.01,y,z*(d/2-.05)),(w/2-.01,y,z*(d/2-.05)),.017,PW,2) for y in(.055,h)]
    for s in(-1,1):[rib(m,(s*(w/2-.04),y,-d/2+.03),(s*(w/2-.04),y,d/2-.03),.017,PW,2) for y in(.055,h)]
    fence(m,-w/2+.07,w/2-.07,.055,h,d/2-.05,.05);n=round(w/.09)
    for i in range(n):x=-w/2+.07+(w-.14)*i/(n-1);rib(m,(x,h+.018,-d/2+.02),(x,h+.018,d/2-.02),.013,RB,i)
    BW(m,'canvas',w-.02,.16,d-.02,(0,h+.112,0),WN,r=.045,seg=16,puff=.018);k=max(2,round(w/.68))
    for z in(.18,.23,.30):b_(m,'canvas',w-.03,.006,.022,0,h+.1955,z,CR if z!=.23 else RC,.002)
    for i in range(k):x=-w/2+w*(i+.5)/k;o=M();BW(o,'canvas',w/k-.03,.36,.17,(0,0,0),WN,r=.06,seg=10,puff=.04);b_(o,'canvas',.030,.33,.176,0,0,0,CR,.010);m.merge(o,(x,h+.365,-d/2+.13),0,1.,-.14)
    for s in(-1,1):o=M();cy(o,'canvas',.095,.46,(0,0,0),WN,22,rx=pi/2);[cy(o,'canvas',.097,.020,(0,0,z),CR,22,rx=pi/2) for z in(-.16,.16)];m.merge(o,(s*(w/2-.11),h+.285,.10),0,1.)
    return m
def chair():   # an armchair built like a palm rib crate, with two cushions
    m=M();w,d=.66,.66;ys=.33
    for s in(-1,1):
        for z,h in((-d/2+.03,.86),(d/2-.03,.60)):cy(m,'oak',.024,h,(s*(w/2-.03),h/2,z),RD_,10)
        for y in(.10,ys,.585):rib(m,(s*(w/2-.03),y,-d/2),(s*(w/2-.03),y,d/2),.016,RB,1)
        fence(m,-d/2+.08,d/2-.08,.10,.585,s*(w/2-.03),.075,.009,False)
    for z in(-1,1):[rib(m,(-w/2,y,z*(d/2-.03)),(w/2,y,z*(d/2-.03)),.016,RB,2) for y in(.10,ys)]
    rib(m,(-w/2,.845,-d/2+.03),(w/2,.845,-d/2+.03),.017,RB,3);fence(m,-w/2+.09,w/2-.09,ys,.845,-d/2+.03,.07,.009);[rib(m,(-w/2+.08+(w-.16)*i/8,ys+.02,-d/2+.02),(-w/2+.08+(w-.16)*i/8,ys+.02,d/2-.02),.011,RB,i) for i in range(9)]
    BW(m,'canvas',w-.13,.11,d-.08,(0,ys+.085,.02),WN,r=.04,seg=12,puff=.02);o=M();BW(o,'canvas',w-.14,.40,.12,(0,0,0),WN,r=.05,seg=12,puff=.035);m.merge(o,(0,ys+.33,-d/2+.14),0,1.,-.12);return m
def low():   # a low round table of palm wood boards on three thick legs
    m=M();R_=.46;h=.34;n=7;w=2*R_/n
    for i in range(n):
        x=-R_+w*(i+.5);l=2*np.sqrt(R_*R_-x*x*.96);j=.90+.18*((i*3)%4)/3;b_(m,'oak',w-.006,.045,l,x,h-.0225,0,tuple(v*j for v in PW),.008)
    for z in(-.20,.20):b_(m,'oak',.74,.05,.06,0,h-.07,z,PD,.008)
    for a in(.4,.4+pi/2,.4+pi,.4+3*pi/2):T(m,'oak',[(.24*cos(a),h-.09,.24*sin(a)),(.27*cos(a),h*.45,.27*sin(a)),(.33*cos(a),0,.33*sin(a))],.036,10,PW)
    return m
def table():   # a long table: boards of palm wood on trestles of round trunk
    m=M();w,d,h=1.80,.86,.75
    for i in range(5):b_(m,'oak',w-.03*(i%2),.05,d/5-.005,.006*(i%3-1),h-.025,-d/2+d*(i+.5)/5,tuple(v*(.90+.18*((i*3)%4)/3) for v in PW),.008)
    for s in(-1,1):
        x=s*(w/2-.24);cy(m,'oak',.045,d-.10,(x,h-.095,0),PD,14,rx=pi/2);cy(m,'oak',.038,d-.16,(x,.12,0),PD,14,rx=pi/2);[cy(m,'oak',.042,h-.12,(x,(h-.12)/2,z*(d/2-.13)),PW,14) for z in(-1,1)]
        for z in(-1,1):[ring(m,'rattan',.044,.006,(x,h-.16-.016*i,z*(d/2-.13)),LF,16) for i in range(4)]
    rod(m,'oak',(-w/2+.24,.30,0),(w/2-.24,.30,0),.026,PW,12);return m
def bed(w):   # a bed of palm ribs: a tall woven head, a low foot, striped cotton
    m=M();L_=2.04;z0=-L_/2+.03
    for z,h in((z0,1.10),(-z0,.56)):
        [cy(m,'oak',.034,h,(s*(w/2-.0),h/2,z),PW,14) for s in(-1,1)];[S(m,'oak',.036,(s*(w/2),h,z),PW,sy=.6,n=12) for s in(-1,1)]
        for y in(h-.06,.32):rib(m,(-w/2,y,z),(w/2,y,z),.020,PW,1)
        fence(m,-w/2+.07,w/2-.07,.32,h-.06,z,.052,.011)
    for s in(-1,1):rib(m,(s*(w/2-.0),.30,z0),(s*(w/2-.0),.30,-z0),.024,PW,1)
    k=16;[rib(m,(-w/2+.02,.325,z0+.08+(L_-.22)*i/k),(w/2-.02,.325,z0+.08+(L_-.22)*i/k),.012,RB,i) for i in range(k+1)]
    BW(m,'cotton',w-.07,.19,L_-.15,(0,.435,0),WN,r=.06,seg=14,puff=.02);BW(m,'linen',w-.01,.07,L_*.62,(0,.530,L_*.135),WN,r=.03,seg=14,puff=.02);BW(m,'cotton',w,.05,.30,(0,.565,-L_*.165),CR,r=.02,seg=12,puff=.012)
    for z,c in((.10,CR),(.16,RC),(.22,CR),(.74,CR),(.80,RC),(.86,CR)):b_(m,'cotton',w+.004,.03,.026,0,.5605,z,c,.010)
    n=2 if w>1.3 else 1
    for i in range(n):x=(i-(n-1)/2)*w*.47;BW(m,'cotton',w*.44 if n>1 else w*.72,.15,.40,(x,.60,-L_/2+.33),WN,r=.06,seg=10,puff=.07)
    return m
def chest():   # a chest of thick palm wood with rows of brass nails
    m=M();w,h,d=1.12,.54,.50;[b_(m,'oak',.09,.10,.09,s*(w/2-.07),.05,q*(d/2-.07),PD,.010) for s in(-1,1) for q in(-1,1)];b_(m,'oak',w,h-.14,d,0,.10+(h-.14)/2,0,PW,.012);b_(m,'oak',w+.03,.055,d+.03,0,h-.012,0,PW,.014);z=d/2
    for x in(-.44,0,.44):b_(m,'oak',.085,h-.16,.016,x,.10+(h-.14)/2,z+.006,PD,.004);[S(m,'brass',.012,(x+u,.145+.062*i,z+.0145),BR,sy=1.,n=8) for u in(-.026,.026) for i in range(6)]
    for s in(-1,1):
        for i in range(3):b_(m,'gloss',.20-.06*i,.034,.010,s*.22,.22+.034*i,z+.003,RC,0);b_(m,'gloss',.20-.06*i,.034,.010,s*.22,.186-.034*i,z+.003,RC,0) if i else None
    b_(m,'black',.075,.085,.014,0,h-.075,z+.020,DK,.004);ring(m,'black',.026,.006,(0,h-.105,z+.040),DK,18,pi/2);return m
def cupb():   # a tall cupboard with doors of palm rib
    m=M();w,h,d=1.06,1.92,.46;z=d/2;b_(m,'oak',w,h-.10,d,0,.08+(h-.10)/2,0,PD,.010);[b_(m,'oak',.09,.10,.09,s*(w/2-.06),.05,q*(d/2-.06),PD,.010) for s in(-1,1) for q in(-1,1)];b_(m,'oak',w+.06,.06,d+.05,0,h,0,PW,.012)
    for s in(-1,1):
        x=s*(w/4-.006);W_=w/2-.05
        b_(m,'oak',W_,h-.225,.020,x,(h+.06)/2,z+.010,PD,.004)
        for y in(.18,.80,h-.12):b_(m,'oak',W_-.004,.070,.010,x,y,z+.023,PW,.003)
        for u in(-1,1):b_(m,'oak',.060,h-.23,.010,x+u*(W_/2-.032),(h+.06)/2,z+.0235,PW,.003)
        for y0,y1 in((.215,.765),(.835,h-.155)):
            for i in range(9):xx=x-W_/2+.085+(W_-.17)*i/8;j=.90+.16*((i*7)%5)/4;b_(m,'oak',.024,y1-y0,.007,xx,(y0+y1)/2,z+.0225,tuple(v*j for v in RB),.002)
        b_(m,'black',.018,.16,.018,s*.045,1.10,z+.046,DK,.006);[b_(m,'black',.018,.018,.024,s*.045,y,z+.036,DK,.002) for y in(1.03,1.17)]
    return m
def shelf():   # open shelves of palm rib, the way crates are made
    m=M();w,h,d=.92,1.62,.34
    for s in(-1,1):
        for q in(-1,1):cy(m,'oak',.018,h,(s*(w/2-.02),h/2,q*(d/2-.02)),RD_,10)
        fence(m,-d/2+.06,d/2-.06,.10,h-.03,s*(w/2-.02),.075,.008,False)
    for y in(.10,.60,1.10,1.58):
        for q in(-1,1):rib(m,(-w/2,y,q*(d/2-.02)),(w/2,y,q*(d/2-.02)),.015,RB,1)
        for i in range(8):b_(m,'oak',w-.05,.012,.034,0,y+.018,-d/2+.035+(d-.07)*i/7,tuple(v*(.9+.16*((i*3)%4)/3) for v in RB),.004)
    for x0,x1 in((-w/2+.02,w/2-.02),(w/2-.02,-w/2+.02)):rib(m,(x0,.10,-d/2+.004),(x1,1.58,-d/2+.004),.009,RD_,2)
    return m
def weave(m,P,c,cols,n=40):   # a coiled basket: the outline P in fine ridges
    Q=[]
    for (r0,y0),(r1,y1) in zip(P,P[1:]):
        k=max(1,round(np.hypot(r1-r0,y1-y0)/.018))
        for i in range(k):t=i/k;Q.append((r0+(r1-r0)*t,y0+(y1-y0)*t))
    Q.append(P[-1])
    for i in range(len(Q)-1):
        (r0,y0),(r1,y1)=Q[i],Q[i+1];l=np.hypot(r1-r0,y1-y0) or 1;nx,ny=(y1-y0)/l,-(r1-r0)/l;L(m,'rattan',[(r0,y0),((r0+r1)/2+nx*.0045,(y0+y1)/2+ny*.0045),(r1,y1)],c,cols(i,len(Q)),n)
def baskets():   # two lidded baskets of coiled palm leaf
    m=M();f=lambda i,n:RC if i in(6,7,n-6) else LF if i%7 else LG
    for x,z,k in((-.20,0,1.),(.22,.05,.74)):
        weave(m,[(0,.004),(.12*k,.004),(.19*k,.06*k),(.205*k,.20*k),(.175*k,.34*k),(.165*k,.36*k)],(x,0,z),f);weave(m,[(.182*k,.352*k),(.182*k,.375*k),(.13*k,.45*k),(.05*k,.52*k),(.012,.545*k)],(x,0,z),lambda i,n:RC if i==4 else LF);S(m,'rattan',.020*k,(x,.555*k,z),LF,n=12)
    return m
def dates():   # a flat basket of dates
    m=M();r=rnd(5);weave(m,[(0,.004),(.12,.004),(.165,.030),(.185,.070)],(0,0,0),lambda i,n:RC if i==n-3 else LF);L(m,'rattan',[(.185,.070),(.172,.066),(.150,.030),(.0,.016)],(0,0,0),LF,40)
    for l,(q,n) in enumerate(((.135,20),(.115,18),(.085,13),(.045,7))):
        for i in range(n):
            a=2*pi*i/n+l*.7;rr=q*np.sqrt(r.uniform(.12,1));o=M();S(o,'gloss',.0135,(0,0,0),tuple(v*r.uniform(.7,1.3) for v in (.24,.095,.035)),sy=.88,n=9);V=M();V.merge(o,(0,0,0),0,1.);m.merge(o,(rr*cos(a),.030+.018*l,rr*sin(a)),0,1.);m.merge(o,(rr*cos(a)+.014*cos(a*3),.031+.018*l,rr*sin(a)+.014*sin(a*3)),0,1.)
    return m
def tea():   # a small enamel pot on glowing charcoal, a tray with three glasses, mint and sugar
    m=M();x=-.24;L(m,'terra',[(0,0),(.075,0),(.085,.012),(.060,.045),(.062,.060),(.105,.115),(.112,.135),(.102,.135),(.070,.100),(0,.095)],(x,0,0),CL,30)
    r=rnd(2)
    for i in range(11):a=i*2.4;q=.022*np.sqrt(i);S(m,'glow' if i%3 else 'black',.016,(x+q*cos(a),.108+r.uniform(0,.006),q*sin(a)),(1.,.22,.04) if i%3 else DK,sy=.7,n=8)
    L(m,'enamel',[(0,0),(.052,0),(.062,.015),(.064,.050),(.050,.088),(.036,.100),(.036,.106)],(x,.128,0),(.12,.26,.52),30);L(m,'enamel',[(.040,.104),(.034,.118),(.012,.128),(0,.130)],(x,.128,0),(.12,.26,.52),26);S(m,'black',.009,(x,.264,0),DK,n=8)
    T(m,'enamel',[(x+.055,.170,0),(x+.092,.190,0),(x+.112,.232,0),(x+.130,.240,0)],.0095,10,(.12,.26,.52));T(m,'enamel',[(x-.058,.215,0),(x-.098,.212,0),(x-.106,.180,0),(x-.090,.152,0),(x-.062,.148,0)],.0065,8,(.12,.26,.52))
    X_=.13;L(m,'steel',[(0,.004),(.165,.004),(.185,.018),(.190,.018),(.168,0),(0,0)],(X_,0,0),(.86,.86,.84),48)
    for i,(a,z) in enumerate(((-.07,-.055),(.0,-.085),(.075,-.055))):
        L(m,'clear',[(0,0),(.018,0),(.021,.004),(.022,.072),(.0205,.072),(.019,.008),(0,.007)],(X_+a,.0045,z),(1,1,1),20);L(m,'gloss',[(0,.009),(.0188,.009),(.0198,.050),(0,.050)],(X_+a,.0045,z),(.42,.17,.03),18);L(m,'matte',[(.0198,.0505),(.0198,.064),(.010,.067),(0,.068)],(X_+a,.0045,z),(.93,.86,.68),18)
    L(m,'ceramic',[(0,0),(.030,0),(.046,.030),(.043,.030),(.028,.006),(0,.006)],(X_-.05,.0045,.06),WN,24);[b_(m,'matte',.013,.013,.013,X_-.05+.016*cos(i*2.2),.018+.010*(i//4),.06+.016*sin(i*2.2),(.96,.95,.92),.002) for i in range(8)]
    for i in range(12):
        a=i*2.4;p=(X_+.065+.022*cos(a),.012+.004*(i%4),.06+.026*sin(a));S(m,'matte',.012,p,(.10,.34,.08) if i%2 else (.16,.44,.12),sy=.35,n=7)
    T(m,'matte',[(X_+.06,.010,.10),(X_+.07,.012,.06),(X_+.06,.012,.02)],.0025,6,(.18,.34,.10));return m
def pend(D=.30):   # a hanging lamp woven of palm leaf, like a basket turned over
    M_=M();cy(M_,'black',.045,.022,(0,-.011,0),DK,20);cy(M_,'black',.004,.54-D,(0,-(.54-D)/2-.01,0),DK,8);m=M();weave(m,[(.270,-.92),(.275,-.86),(.250,-.74),(.180,-.62),(.070,-.545),(.022,-.535)],(0,0,0),lambda i,n:RC if i in(5,6) else LF if i%6 else LG,44);L(m,'rattan',[(.262,-.92),(.267,-.86),(.242,-.745),(.173,-.63),(.065,-.555),(.0,-.550)][::-1],(0,0,0),CR,40);cy(m,'black',.022,.07,(0,-.585,0),DK,14);S(m,'glow',.050,(0,-.665,0),(1,.86,.62),n=16);M_.merge(m,(0,D,0),0,1.);return M_
def tlamp():   # a lamp of clay with rows of small openings
    m=M();P=[(0,0),(.085,0),(.092,.012),(.120,.09),(.115,.17),(.070,.245),(.045,.265),(.045,.290),(.052,.300),(.040,.300),(.0,.285)];L(m,'terra',P,(0,0,0),CL,36)
    for j,(y,r_) in enumerate(((.085,.1195),(.125,.1185),(.165,.1165))):
        for i in range(12):
            a=2*pi*(i+.5*(j%2))/12
            for t in range(3):X_=M();b_(X_,'glow',.017-.005*t,.0085,.004,0,0,0,(1,.80,.50),0);m.merge(X_,((r_+.0005)*sin(a),y+.0085*t,(r_+.0005)*cos(a)),a,1.)
    ring(m,'terra',.113,.004,(0,.052,0),RC,36);return m
def bowls():   # seven polished brass bowls on a white wall, to pass the light on
    m=M()
    for i,(x,y,r_) in enumerate(((0,0,.20),(-.40,.13,.14),(.40,.13,.14),(-.36,-.24,.115),(.36,-.24,.115),(-.68,-.06,.095),(.68,-.06,.095))):
        o=M();L(o,'brass',[(0,.012),(r_*.45,.014),(r_*.80,.030),(r_*.97,.060),(r_,.062),(r_,.056),(r_*.84,.020),(r_*.5,.002),(0,0)],(0,0,0),BR,44);[ring(o,'brass',r_*q,.0022,(0,.0135+(.004 if q>.5 else 0),0),(.70,.48,.20),36) for q in(.30,.56)]
        for k in range(12):a=k*pi/6;S(o,'brass',r_*.028,(r_*.43*cos(a),.0145,r_*.43*sin(a)),(.72,.50,.22),sy=.3,n=6)
        m.merge(o,(x,y,.0),0,1.,pi/2)
    return m
def mirrs():   # five small mirrors in white stepped frames
    m=M()
    for x,y,k in((0,0,1.),(-.42,.03,.76),(.42,.03,.76),(-.76,-.05,.58),(.76,-.05,.58)):
        w,h=.26*k,.36*k;b_(m,'plas',w+.11*k,h+.11*k,.022,x,y,.011,(.93,.91,.86),.006)
        for i in range(3):b_(m,'plas',(w+.11*k)*(.74-.24*i),.042*k,.020,x,y+h/2+.055*k+.021*k+.040*k*i,.010,(.93,.91,.86),.003)
        b_(m,'gloss',w+.03*k,h+.03*k,.006,x,y,.024,RC,.002);b_(m,'mirror',w,h,.004,x,y,.0285,(1,1,1),0)
    return m
_n='Sahara oasis';_1=['#ffffff'];_c=['#b5533a','#c98a3a','#e9dcc0','#5f7a5a','#466a80','#8a4a5c']
add12(_n,'Seating',[('oa_mat','Long floor bench of palm ribs','couch sofa low seat cushion mattress '+_k,lambda:seat(2.04),_c),('oa_mt2','Short floor bench of palm ribs','couch sofa low seat cushion mattress '+_k,lambda:seat(1.36),_c),('oa_cha','Palm rib armchair','chair crate cushion '+_k,chair,_c)])
add12(_n,'Tables',[('oa_low','Low round table of palm wood','coffee table '+_k,low,_1),('oa_din','Long table of palm wood','dining kitchen table '+_k,table,_1)])
add12(_n,'Beds',[('oa_bed','Bed of palm ribs','double bed bedroom '+_k,lambda:bed(1.62),_c),('oa_be1','Single bed of palm ribs','bed bedroom '+_k,lambda:bed(1.02),_c)])
add12(_n,'Storage',[('oa_che','Palm wood chest with brass nails','trunk box blanket '+_k,chest,_1),('oa_cup','Cupboard with palm rib doors','cabinet wardrobe closet armoire '+_k,cupb,_1),('oa_shl','Shelves of palm ribs','bookcase bookshelf rack '+_k,shelf,_1),('oa_bas','Two coiled baskets with lids','basket storage woven '+_k,baskets,_1)])
add12(_n,'Lamps',[('oa_pen','Hanging lamp of woven palm leaf','ceiling lamp pendant basket '+_k,lambda:pend(0),_1),('oa_pn2','Woven palm leaf lamp for a low ceiling','ceiling lamp pendant basket '+_k,lambda:pend(.36),_1)],'c')
add12(_n,'Lamps',[('oa_tlm','Clay lamp with small openings','table lamp light '+_k,tlamp,_1)])
add12(_n,'Little things',[('oa_tea','Tea for the desert: pot, embers and three glasses','mint tea glasses tray '+_k,tea,_1)])
add12(_n,'Food',[('oa_dat','Basket of dates','fruit snack '+_k,dates,_1)])
add12(_n,'Wall art',[('oa_bow','Seven brass bowls for the wall','plates dishes hanging '+_k,bowls,_1),('oa_mir','Five small mirrors in stepped frames','mirror looking glass '+_k,mirrs,_1)],'w')
LAMP.update(oa_pen=(-.67,1.2),oa_pn2=(-.31,1.1),oa_tlm=(.17,.5))
KIT2+=KIT12[K131:]
