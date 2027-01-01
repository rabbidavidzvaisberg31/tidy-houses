"""Made for the old school (runs in kit2's namespace, after kit24): golden oak, slate boards, cast iron, white glass globes, enamel, card drawers"""
GOK=(.88,.62,.37);SIR=(.075,.078,.08);SLT=(.09,.095,.10);SBR=(.70,.52,.28);LFB=['#5b2f22','#2f3b33','#7a2f2b','#33435a','#8a6a45','#2e2b29'];SWD=['#ffffff','#c9a27a','#7a5a40','#3a3230'];SPT=['#3f5b4c','#8a2f2b','#33475c','#c79a3c','#d9d2c0','#4a4c4e','#6f8f8a'];WGL=(.92,.92,.90)
def Ld(m,mat,pr,*a,**k):return L(m,mat,pr[::-1],*a,**k)   # an outline given from the top down
def tleg5(m,x,z,h,w=.07,C=GOK):   # a turned leg on a square top
    BW(m,'oak',w,.13,w,(x,h-.065,z),C,r=.004);L(m,'oak',[(0,0),(w*.30,0),(w*.36,.03),(w*.26,.05),(w*.34,.10),(w*.46,h*.55),(w*.42,h-.20),(w*.32,h-.165),(w*.48,h-.15),(w*.48,h-.13),(0,h-.13)],(x,0,z),C,n=20,sm=2)
def lplt(m,x,y,z,w=.07,h=.034,ry=0):o=M();BW(o,'brass',w,h,.004,(0,0,0),SBR,r=.0015);quad(o,'paper',w*.72,h*.62,(0,.002,.0026),(1.05,1.0,.86));BW(o,'brass',w*.55,.008,.014,(0,-h*.62,.005),SBR,r=.002);m.merge(o,(x,y,z),ry=ry)   # a label holder with a finger pull
def scsof(w=1.95,n=3):   # reading-room sofa: slatted oak ends, buttoned leather
    m=M();D=.84
    for s in(-1,1):
        x=s*(w/2-.035);[BW(m,'oak',.07,h,.07,(x,h/2,z),GOK,r=.005) for z,h in((D/2-.04,.62),(-D/2+.04,.86))];BW(m,'oak',.10,.03,D+.02,(x,.635,0),GOK,r=.008);BW(m,'oak',.035,.07,D-.12,(x,.17,0),GOK,r=.004);[BW(m,'oak',.022,.40,.045,(x,.41,z),GOK,r=.003) for z in np.linspace(-.27,.27,6)]
    for y,z in((.23,D/2-.045),(.80,-D/2+.04)):BW(m,'oak',w-.14,.09,.03,(0,y,z),GOK,r=.005)
    BW(m,'oak',w-.14,.02,D-.12,(0,.27,0),GOK);k=(w-.17)/n
    for i in range(n):
        x=(i-(n-1)/2)*k;cush(m,k-.01,.17,D-.19,(x,.365,.035),'leather',puff=.02);o=M();cush(o,k-.01,.50,.15,(0,0,0),'leather',puff=.022);[S(o,'leather',.011,(a*(k*.24),b,.094),(.7,.7,.7),n=10) for a in(-1,1) for b in(-.10,.10)];m.merge(o,(x,.655,-D/2+.165),rx=-.17)
    return m
def scarm():return scsof(.80,1)
def scdin():   # a hoop-backed teacher's chair
    m=M();[lgk5(m,(s*.16,.44,z*.15),(s*.21,0,z*.20)) for s in(-1,1) for z in(-1,1)];[lgk5(m,(s*.192,.17,.18),(s*.192,.17,-.18),.010) for s in(-1,1)];lgk5(m,(-.19,.17,0),(.19,.17,0),.010)
    a=np.arange(28)*2*pi/28;gon(m,'oak',np.stack([.215*np.sign(np.cos(a))*abs(np.cos(a))**.8,-.21*np.sign(np.sin(a))*abs(np.sin(a))**.8],1),.435,.468,GOK);T(m,'oak',[(-.195,.46,-.13),(-.215,.70,-.20),(-.17,.88,-.255),(0,.945,-.275),(.17,.88,-.255),(.215,.70,-.20),(.195,.46,-.13)],.0135,10,GOK,k=6)
    for x in np.linspace(-.13,.13,5):T(m,'oak',[(x*.85,.46,-.165),(x*.95,.70,-.215),(x,.925-abs(x)*.42,-.27+abs(x)*.07)],.0075,8,GOK,k=4)
    return m
def lgk5(m,a,b,r=.016,C=GOK):a,b=np.array(a),np.array(b);p=[tuple(a+(b-a)*t) for t in np.linspace(0,1,7)];tube(m,'oak',p,r*1.0,10,C)
def scstl(h=.62):   # laboratory stool that screws up and down
    m=M();cy(m,'oak',.17,.034,(0,h-.034,0),GOK,n=40);cy(m,'steel',.013,h-.26,(0,.24,0),(.6,.6,.62));cy(m,'black',.045,.05,(0,.40,0),SIR);ring(m,'black',.172,.008,(0,.18,0),SIR)
    for i in range(4):a=i*pi/2+pi/4;c,s=np.cos(a),np.sin(a);T(m,'black',[(.03*c,.42,.03*s),(.13*c,.36,.13*s),(.165*c,.20,.165*s),(.205*c,.008,.205*s)],.010,9,SIR,k=6);cy(m,'black',.017,.008,(.205*c,0,.205*s),SIR,n=14)
    return m
def scbnc(w=1.5):   # corridor bench with a curved slatted seat, iron ends
    m=M();P=[(.21,.415),(.13,.435),(.04,.425),(-.05,.405),(-.13,.405),(-.185,.46),(-.215,.55),(-.24,.64),(-.262,.73),(-.28,.82)]
    for i,(z,y) in enumerate(P):q=P[min(i+1,len(P)-1)];p=P[max(i-1,0)];t=np.arctan2(q[1]-p[1],-(q[0]-p[0]));BW(m,'oak',w,.020,.070,(0,y,z),GOK,r=.005,rx=t,uvrot=True)
    for x in(-w/2+.16,0,w/2-.16):T(m,'black',[(x,y-.018,z) for z,y in P],.012,8,SIR,k=3);T(m,'black',[(x,.40,.17),(x,.20,.13),(x,.012,.23)],.014,9,SIR,k=6);T(m,'black',[(x,.40,-.12),(x,.20,-.10),(x,.012,-.25)],.014,9,SIR,k=6);T(m,'black',[(x,.20,.13),(x,.24,.02),(x,.20,-.10)],.009,8,SIR,k=6)
    return m
def scdsk():   # a pupil's desk: iron sides, lid, inkwell, the seat of the next row
    m=M();w=.60
    for s in(-1,1):
        x=s*(w/2-.04);T(m,'black',[(x,.01,.24),(x,.03,.10),(x,.30,.02),(x,.56,.10),(x,.62,.14)],.013,9,SIR,k=7);T(m,'black',[(x,.01,-.20),(x,.03,-.06),(x,.30,.02),(x,.58,-.10),(x,.62,-.16)],.013,9,SIR,k=7);T(m,'black',[(x,.30,.02),(x,.22,-.24),(x,.36,-.42)],.013,9,SIR,k=6);ring(m,'black',.055,.007,(x,.40,.02),SIR,n=24,rx=0) if 0 else None
        BW(m,'black',.024,.012,.56,(x,.008,.02),SIR,r=.004)
    for a,y in((0,.64),):
        o=M();BW(o,'oak',w,.10,.40,(0,-.055,0),GOK,r=.004);BW(o,'black',w-.05,.055,.02,(0,-.062,-.194),SLT);BW(o,'oak',w+.02,.022,.43,(0,.006,0),GOK,r=.006,uvrot=True);BW(o,'black',w-.12,.003,.012,(0,.0175,.165),(.2,.13,.08));m.merge(o,(0,.68,.0),rx=-.10)
    cy(m,'brass',.022,.006,(w/2-.09,.705,.17),SBR,n=20);cy(m,'black',.014,.007,(w/2-.09,.706,.17),SLT,n=16)
    BW(m,'oak',w-.04,.02,.30,(0,.385,-.36),GOK,r=.006,uvrot=True,rx=.05);[BW(m,'oak',w-.04,.09,.016,(0,y,-.505-.05*k),GOK,r=.005,uvrot=True) for k,y in((-1,.48),(0,.60),(1,.72))];[T(m,'black',[(s*.24,.37,-.40),(s*.24,.42,-.475),(s*.24,.78,-.575)],.010,8,SIR,k=5) for s in(-1,1)]
    o=M();o.merge(m,(0,0,.12),ry=pi);return o
def sctab(w=2.2,d=1.0,h=.76):   # long library table
    m=M();[BW(m,'oak',w,.036,d/5-.001,(0,h-.018,(i-2)*d/5),tuple(np.array(GOK)*(.94+.04*(i%3))),r=.003,uvrot=True) for i in range(5)];BW(m,'oak',w-.03,.012,d-.03,(0,h-.040,0),GOK);[tleg5(m,x*(w/2-.10),z*(d/2-.10),h-.036,.085) for x in(-1,1) for z in(-1,1)]
    for z in(-1,1):BW(m,'oak',w-.28,.095,.022,(0,h-.085,z*(d/2-.10)),GOK,r=.003);[lplt(m,x,h-.085,z*(d/2-.088),ry=0 if z>0 else pi) for x in((-.5,.5) if w>1.6 else (0,))]
    for x in(-1,1):BW(m,'oak',.022,.095,d-.28,(x*(w/2-.10),h-.085,0),GOK,r=.003)
    return m
def sctdk():   # teacher's desk, two banks of drawers
    m=M();w,d,h=1.52,.78,.76
    for s in(-1,1):
        x=s*(w/2-.22);BW(m,'oak',.40,h-.12,d-.08,(x,(h-.12)/2+.08,0),GOK,r=.004);BW(m,'oak',.42,.06,d-.05,(x,.045,0),GOK,r=.004);H=h-.17
        for i in range(3):y=.115+H*(i+.5)/3;BW(m,'oak',.35,H/3-.014,.018,(x,y,d/2-.038),GOK,r=.004,uvrot=True);lplt(m,x,y+.03,d/2-.026,.085,.036)
        BW(m,'oak',.30,h-.26,.012,(x,h/2+.02,-d/2+.038),GOK,r=.004)
    BW(m,'oak',w-.80,.10,.018,(0,h-.10,d/2-.06),GOK,r=.004,uvrot=True);lplt(m,0,h-.09,d/2-.048,.085,.036);BW(m,'oak',w-.80,h-.22,.018,(0,h/2+.04,-d/2+.10),GOK,r=.004);BW(m,'oak',w,.034,d,(0,h-.017,0),GOK,r=.007,uvrot=True);BW(m,'leather',w-.30,.004,d-.24,(0,h+.0012,0),(.32,.42,.34),r=.001);return m
def sccof():   # a gym mat table: a low vaulting box, leather on top
    m=M();w,d=1.15,.52
    for i in range(3):k=1-.045*i;BW(m,'oak',w*k,.115,d*k,(0,.062+.120*i,0),GOK,r=.005,uvrot=True);[BW(m,'black',.13,.034,.004,(0,.072+.120*i,s*(d*k/2+.0015)),SLT,r=.012) for s in(-1,1)];[BW(m,'black',.008,.10,.05,(s*(w*k/2+.001),.062+.120*i,0),SIR,r=.002) for s in(-1,1)]
    cush(m,w*.905,.10,d*.905,(0,.405,0),'leather',puff=.012);[S(m,'brass',.006,(x,.372,s*(d*.905/2+.002)),SBR,n=8) for x in np.linspace(-w*.42,w*.42,15) for s in(-1,1)];return m
def scsid():   # an old encyclopedia crate: a card-drawer cube on legs
    m=M();w,d,h=.46,.42,.60;BW(m,'oak',w,.36,d,(0,h-.20,0),GOK,r=.005);BW(m,'oak',w+.03,.024,d+.03,(0,h-.012,0),GOK,r=.006,uvrot=True);[BW(m,'oak',.038,h-.36,.038,(x*(w/2-.03),(h-.36)/2,z*(d/2-.03)),GOK,r=.004) for x in(-1,1) for z in(-1,1)]
    for i in range(2):
        for j in range(2):x=(i-.5)*.205;y=h-.115-.155*j;BW(m,'oak',.195,.142,.014,(x,y,d/2+.004),GOK,r=.004,uvrot=True);lplt(m,x,y+.012,d/2+.013,.075,.036)
    return m
def sccrd(nx=6,ny=6):   # library card catalog
    m=M();cw,ch=.158,.125;w=nx*cw+.05;H=ny*ch+.05;y0=.52;D=.44;BW(m,'oak',w,H,D-.01,(0,y0+H/2,-.005),GOK,r=.005);BW(m,'oak',w+.05,.03,D+.04,(0,y0+H+.015,0),GOK,r=.007,uvrot=True);BW(m,'oak',w+.03,.05,D+.02,(0,y0-.02,0),GOK,r=.006)
    for i in range(nx):
        for j in range(ny):x=(i-(nx-1)/2)*cw;y=y0+.025+ch*(j+.5);BW(m,'oak',cw-.010,ch-.010,.012,(x,y,D/2-.002),tuple(np.array(GOK)*(.93+.05*((i*5+j*3)%4)/2)),r=.003,uvrot=True);lplt(m,x,y+.012,D/2+.006,.072,.034);S(m,'brass',.0052,(x,y-.036,D/2+.007),SBR,n=8)
    [tleg5(m,x*(w/2-.045),z*(D/2-.045),y0-.04,.06) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.10,.022,.022,(0,.13,-D/2+.045),GOK,r=.003);return m
def sclkr(n=3,h=1.80):   # hall lockers
    m=M();k=.305;D=.38;w=k*n
    BW(m,'enamel',w,h-.10,D-.02,(0,(h-.10)/2+.10,-.01),r=.004);BW(m,'enamel',w,.012,D,(0,h-.006,0),r=.003)
    for i in range(n+1):[BW(m,'black',.022,.10,.03,(min(max(-w/2+k*i,-w/2+.015),w/2-.015),.05,z),SIR,r=.003) for z in(-D/2+.03,D/2-.03)]
    for i in range(n):
        x=(i-(n-1)/2)*k;z=D/2-.012;BW(m,'enamel',k-.016,h-.135,.018,(x,(h-.10)/2+.10,z),r=.004)
        for y in(h-.16,.24):
            for j in range(5):BW(m,'black',.16,.006,.004,(x,y-j*.022,z+.0085),SLT,r=.001);BW(m,'enamel',.17,.012,.010,(x,y+.007-j*.022,z+.011),r=.003,rx=.6)
        BW(m,'steel',.030,.135,.006,(x+k/2-.052,h*.52,z+.011),(.75,.75,.77),r=.004);BW(m,'steel',.014,.050,.022,(x+k/2-.052,h*.52-.01,z+.022),(.75,.75,.77),r=.004);BW(m,'steel',.055,.026,.003,(x,h-.29,z+.010),(.8,.8,.82),r=.002);seg7(m,str(107+i),.014,(x-.0,h-.29,z+.0125),(.1,.1,.1))
    return m
def sccub(nx=4):   # cloakroom cubbies: a bench, hooks, shelves above
    m=M();k=.36;w=nx*k+.04;D=.38;h=1.72;[BW(m,'oak',.022,h,D,(-w/2+.011+(w-.022)*i/nx,h/2,0),GOK,r=.003) for i in range(nx+1)];[BW(m,'oak',w,.024,D+(.03 if y==.45 else 0),(0,y,.015 if y==.45 else 0),GOK,r=.004,uvrot=True) for y in(.05,.45,1.38,h-.012)];BW(m,'oak',w-.02,h-.02,.010,(0,h/2,-D/2+.006),tuple(np.array(GOK)*.9),r=.002)
    for i in range(nx):x=(i-(nx-1)/2)*(w-.022)/nx;[(T(m,'black',[(x+s*.07,1.24,-D/2+.012),(x+s*.07,1.22,-D/2+.06),(x+s*.07,1.27,-D/2+.075)],.005,7,SIR,k=5),S(m,'black',.008,(x+s*.07,1.275,-D/2+.075),SIR,n=10)) for s in(-1,1)];lplt(m,x,1.38,D/2+.002,.075,.022)
    return m
def scshl(w=.96,h=2.05,o_=1):   # glazed library bookcase
    m=M();D=.36;[BW(m,'oak',.028,h-.08,D-.02,(s*(w/2-.014),(h-.08)/2+.06,-.01),GOK,r=.004) for s in(-1,1)];BW(m,'oak',w-.03,h-.08,.012,(0,h/2,-D/2+.008),tuple(np.array(GOK)*.85));BW(m,'oak',w+.05,.05,D+.03,(0,h-.025,0),GOK,r=.010,uvrot=True);BW(m,'oak',w+.02,.09,D,(0,.045,0),GOK,r=.006,uvrot=True);[BW(m,'oak',w-.05,.022,D-.05,(0,y,-.01),GOK,r=.003,uvrot=True) for y in(.10,.475,.84,1.205,1.57)]
    for s in(-1,1):   # doors stand folded back at the sides, so things go straight on the shelves
        o=M();dw=w/2-.02;dh=h-.20;[BW(o,'oak',.045,dh,.02,(x,0,0),GOK,r=.003) for x in(.0225,dw-.0225)];[BW(o,'oak',dw,.05,.02,(dw/2,y,0),GOK,r=.003,uvrot=True) for y in(-dh/2+.025,dh/2-.025)];[BW(o,'oak',dw-.08,.014,.014,(dw/2,y,0),GOK,r=.002) for y in(-dh/6,dh/6)];BW(o,'clear',dw-.08,dh-.09,.004,(dw/2,0,0));S(o,'brass',.011,(dw-.022,0,.018),SBR,n=12);q=M();q.merge(o,(0,0,0),ry=-pi/2 if s>0 else -pi/2);m.merge(q,(s*(w/2+.012),h/2+.02,D/2-.02),ry=s*.10) if o_ else m.merge(o,(s*(w/2-.005),h/2+.01,D/2-.008),ry=0 if s<0 else pi)
    return m
def scmap():   # flat file for maps
    m=M();w,d,h=1.08,.76,.86;BW(m,'oak',w,h-.12,d,(0,h/2+.04,0),GOK,r=.005);BW(m,'oak',w+.04,.03,d+.03,(0,h-.015,0),GOK,r=.007,uvrot=True);BW(m,'oak',w+.02,.10,d+.01,(0,.05,0),GOK,r=.006,uvrot=True);n=8;k=(h-.16)/n
    for i in range(n):y=.115+k*(i+.5);BW(m,'oak',w-.05,k-.010,.014,(0,y,d/2+.004),tuple(np.array(GOK)*(.94+.03*(i%3))),r=.003,uvrot=True);[lplt(m,s*.30,y+.004,d/2+.013,.095,.034) for s in(-1,1)]
    return m
def scbed(w=1.60,l=2.05):   # dormitory bed: iron hoops and an oak rail
    m=M()
    for z,h,r in((-l/2,1.18,.016),(l/2,.74,.016)):
        T(m,'enamel',[(-w/2,0,z),(-w/2,h*.75,z),(-w/2+.10,h*.96,z),(-w/2+.26,h,z),(w/2-.26,h,z),(w/2-.10,h*.96,z),(w/2,h*.75,z),(w/2,0,z)],r,12,k=7);T(m,'enamel',[(-w/2,h*.62,z),(w/2,h*.62,z)],.010,9);T(m,'enamel',[(-w/2,.30,z),(w/2,.30,z)],.010,9);[cy(m,'enamel',.0065,h*(.99 if abs(x)<w/2-.25 else .93)-.30,(x,.30,z),n=9) for x in np.linspace(-w/2,w/2,10)[1:-1]];[S(m,'brass',.024,(s*w/2,h*.62,z),SBR,n=14) for s in(-1,1)]
    [BW(m,'enamel',.03,.05,l,(s*(w/2-.01),.30,0),r=.004) for s in(-1,1)];BW(m,'white',w-.06,.20,l-.08,(0,.44,0),r=.05,rs=4);cush(m,w+.03,.09,l*.72,(0,.545,l*.13),'wool',puff=.012);cush(m,w-.0,.05,.22,(0,.600,-l*.20),'cotton',puff=.010);[m.merge(pil(.62,.16,3+i),(s*.38,.60,-l/2+.26),rx=0) for i,s in enumerate((-1,1))];return m
def scdrs():   # wide oak dresser with label pulls
    m=M();w,d,h=1.35,.50,.88;BW(m,'oak',w,h-.14,d-.02,(0,h/2+.045,-.01),GOK,r=.004);BW(m,'oak',w+.04,.03,d+.03,(0,h-.015,0),GOK,r=.007,uvrot=True);[BW(m,'oak',.05,h-.03,.05,(x*(w/2-.02),(h-.03)/2,z*(d/2-.03)),GOK,r=.004) for x in(-1,1) for z in(-1,1)];k=(h-.18)/3
    for j in range(3):
        for i in range(3 if j==2 else 2):n=3 if j==2 else 2;W=(w-.10)/n;x=(i-(n-1)/2)*W;y=.135+k*(j+.5);BW(m,'oak',W-.014,k-.014,.018,(x,y,d/2-.016),GOK,r=.004,uvrot=True);lplt(m,x,y+.015,d/2-.004,.095,.038)
    return m
def scnig():m=M();w,d,h=.44,.40,.62;[BW(m,'oak',.036,h-.02,.036,(x*(w/2-.02),(h-.02)/2,z*(d/2-.02)),GOK,r=.004) for x in(-1,1) for z in(-1,1)];BW(m,'oak',w-.02,.15,d-.03,(0,h-.105,0),GOK,r=.004);BW(m,'oak',w-.05,.115,.016,(0,h-.105,d/2-.010),GOK,r=.004,uvrot=True);lplt(m,0,h-.095,d/2+.0,.085,.036);BW(m,'oak',w+.03,.024,d+.03,(0,h-.012,0),GOK,r=.007,uvrot=True);BW(m,'oak',w-.02,.018,d-.03,(0,.18,0),GOK,r=.003,uvrot=True);return m
def scwar():   # wardrobe with paneled doors, like the old supply cupboard
    m=M();w,d,h=1.10,.60,2.0;BW(m,'oak',w,h-.12,d-.03,(0,h/2+.03,-.015),GOK,r=.004);BW(m,'oak',w+.05,.05,d+.04,(0,h-.025,0),GOK,r=.010,uvrot=True);BW(m,'oak',w+.02,.09,d,(0,.045,0),GOK,r=.006,uvrot=True)
    for s in(-1,1):
        x=s*(w/4);z=d/2-.022;BW(m,'oak',w/2-.02,h-.20,.022,(x,h/2+.03,z),GOK,r=.004)
        for y0,y1 in((.17,.82),(.90,1.84)):BW(m,'oak',w/2-.16,y1-y0,.010,(x,(y0+y1)/2,z+.007),tuple(np.array(GOK)*.86),r=.004);[BW(m,'oak',w/2-.13,.014,.014,(x,y,z+.012),GOK,r=.004) for y in(y0,y1)];[BW(m,'oak',.014,y1-y0,.014,(x+q*(w/4-.072),(y0+y1)/2,z+.012),GOK,r=.004) for q in(-1,1)]
        cy(m,'brass',.013,.030,(s*.035,1.02,z+.01),SBR,n=16,rx=pi/2);S(m,'brass',.016,(s*.035,1.02,z+.045),SBR,n=16)
    return m
def ofr(m,w,h,t=.05,d=.030,C=GOK):[BW(m,'oak',w+2*t,t,d,(0,s*(h/2+t/2),d/2),C,r=.005,uvrot=True) for s in(-1,1)];[BW(m,'oak',t,h,d,(s*(w/2+t/2),0,d/2),C,r=.005) for s in(-1,1)]
def scbrd(w=2.4,h=1.2,plain=0):   # the chalkboard, with a tray for the chalk
    m=M();ofr(m,w,h);quad(m,'pic_chalk',w,h,(0,0,.012),uv=1) if not plain else quad(m,'matte',w,h,(0,0,.012),(.075,.105,.09));BW(m,'black',w+.02,h+.02,.008,(0,0,.005),SLT);BW(m,'oak',w+.06,.016,.085,(0,-h/2-.045,.050),GOK,r=.004,uvrot=True);BW(m,'oak',w+.06,.020,.010,(0,-h/2-.035,.090),GOK,r=.003,uvrot=True)
    for x,l,c in((-.5,.07,(1.1,1.1,1.06)),(-.38,.05,(1.1,1.1,1.06)),(-.27,.06,(1.1,.95,.5)),(.55,.05,(.65,.85,1.05))):cy(m,'paper',.005,l,(x*w/2.4,-h/2-.032,.052),c,n=9,rz=pi/2)
    BW(m,'wool',.13,.030,.05,(w*.30,-h/2-.022,.052),(.30,.30,.32),r=.006);BW(m,'oak',.13,.018,.05,(w*.30,.002-h/2,.052),GOK,r=.005);return m
def scrol(pic,w,h):   # a chart that hangs from a roller
    m=M();quad(m,pic,w,h,(0,0,.018),uv=1);BW(m,'paper',w,h,.002,(0,0,.0162),(1.0,.96,.86),r=.0008);cy(m,'oak',.017,w+.10,(w/2+.05,h/2+.008,.020),GOK,n=16,rz=pi/2);cy(m,'oak',.012,w+.05,(w/2+.025,-h/2-.004,.018),GOK,n=14,rz=pi/2);[S(m,'black',.019,(s*(w/2+.055),h/2+.008,.020),SIR,n=12) for s in(-1,1)];[S(m,'black',.015,(s*(w/2+.028),-h/2-.004,.018),SIR,n=12) for s in(-1,1)]
    T(m,'jute',[(-w*.30,h/2+.02,.018),(0,h/2+.15,.010),(w*.30,h/2+.02,.018)],.0028,6);S(m,'black',.010,(0,h/2+.150,.012),SIR,n=10);T(m,'jute',[(0,-h/2-.01,.020),(0,-h/2-.10,.020)],.002,5);ring(m,'brass',.011,.002,(0,-h/2-.112,.020),SBR,n=16,rx=pi/2);return m
def scclk():   # drop-front schoolhouse clock
    m=M();a=np.arange(8)*pi/4+pi/8;R=.205;gon(o:=M(),'oak',np.stack([R*np.cos(a),-R*np.sin(a)],1),0,.075,GOK);m.merge(o,(0,.09,0),rx=pi/2);BW(m,'oak',.20,.30,.070,(0,-.17,.036),GOK,r=.006);BW(m,'oak',.24,.022,.080,(0,-.325,.040),GOK,r=.005);ring(m,'brass',.150,.008,(0,.09,.078),SBR,rx=pi/2,n=48);cy(m,'paper',.148,.004,(0,.09,.074),(1.08,1.04,.94),n=48,rx=pi/2)
    for i in range(12):t=i*pi/6;o=M();BW(o,'black',.006 if i%3 else .010,.022 if i%3 else .030,.002,(0,.126,0),SLT,r=.0006);m.merge(o,(0,.09,.0795),rz=-t)
    for l,t,w in((.080,-.92,.009),(.118,1.05,.006)):o=M();BW(o,'black',w,l,.002,(0,l/2-.012,0),SLT,r=.0006);m.merge(o,(0,.09,.0815),rz=-t)
    cy(m,'black',.007,.006,(0,.09,.080),SLT,n=14,rx=pi/2);BW(m,'black',.145,.205,.003,(0,-.180,.0715),(.10,.07,.05));cy(m,'brass',.030,.006,(0,-.225,.074),SBR,n=28,rx=pi/2);BW(m,'brass',.005,.12,.004,(0,-.145,.074),SBR,r=.001);ofr2=[(BW(m,'oak',.165,.014,.012,(0,y,.074),GOK,r=.003),0) for y in(-.075,-.285)];[BW(m,'oak',.014,.21,.012,(s*.079,-.180,.074),GOK,r=.003) for s in(-1,1)];return m
def scblw():   # the bell that ended recess
    m=M();BW(m,'black',.15,.24,.012,(0,-.02,.006),SIR,r=.005);Ld(o:=M(),'steel',[(0,.060),(.045,.057),(.080,.040),(.098,.010),(.100,0),(.094,0),(.076,.034),(0,.050)],C=(.72,.72,.74),n=44,sm=2);m.merge(o,(0,.03,.030),rx=pi/2);S(m,'steel',.010,(0,.03,.092),(.6,.6,.62),n=12);BW(m,'enamel',.085,.085,.045,(0,-.115,.030),(.35,.40,.38),r=.006);T(m,'steel',[(.02,-.075,.04),(.03,-.066,.05)],.004,7);S(m,'steel',.011,(.032,-.072,.052),(.7,.7,.72),n=12);return m
def schok(n=6,w=1.2):   # iron double hooks on a rail
    m=M();BW(m,'oak',w,.11,.022,(0,0,.011),GOK,r=.006,uvrot=True);BW(m,'oak',w+.02,.018,.05,(0,.062,.025),GOK,r=.005,uvrot=True)
    for i in range(n):
        x=(i-(n-1)/2)*w/n;BW(m,'black',.026,.075,.005,(x,-.004,.024),SIR,r=.002);T(m,'black',[(x,.018,.026),(x,.022,.075),(x,.052,.098)],.0048,8,SIR,k=6);S(m,'black',.0085,(x,.056,.099),SIR,n=11)
        for s in(-1,1):T(m,'black',[(x,-.018,.026),(x+s*.012,-.050,.040),(x+s*.022,-.052,.062),(x+s*.026,-.030,.068)],.0042,8,SIR,k=6);S(m,'black',.007,(x+s*.026,-.027,.068),SIR,n=10)
    return m
def scpen(drop=.62,R=.17):   # white glass schoolhouse globe
    m=M();Ld(m,'brass',[(0,0),(.062,0),(.062,-.012),(.040,-.030),(.012,-.040),(0,-.040)],C=SBR,n=36);cy(m,'brass',.0065,drop,(0,-drop-.03,0),SBR,n=12);y=-drop-.03;Ld(m,'brass',[(0,y+.03),(.012,y+.03),(.030,y+.018),(.060,y),(.066,y-.022),(.060,y-.024),(0,y-.02)],C=SBR,n=36);[cy(m,'brass',.004,.014,(.064*np.cos(a)+.006*np.cos(a),y-.012,.064*np.sin(a)),SBR,n=8) for a in np.arange(3)*2.094]
    Ld(m,'glow',[(.056,y-.014),(.058,y-.036),(.090,y-.050),(R*.90,y-.085),(R,y-.135),(R*.93,y-.185),(R*.66,y-.222),(R*.25,y-.240),(0,y-.243)],C=(.90,.90,.88),n=52,sm=3);[ring(m,'matte',R*k,.0022,(0,y-q,0),(.20,.30,.26),n=52,q=6) for k,q in((.985,.112),(.995,.150))];return m
def scflu():return scpen(.04,.18)
def scscn():   # globe on a bent arm
    m=M();cy(m,'brass',.050,.012,(0,-.05,.0),SBR,n=32,rx=pi/2);T(m,'brass',[(0,-.05,.01),(0,-.06,.09),(0,.0,.15),(0,.045,.15)],.008,10,SBR,k=8);o=M();y=0;L(o,'brass',[(0,-.012),(.050,-.004),(.056,.018),(.050,.020),(0,.012)],C=SBR,n=32);L(o,'glow',[(.046,.012),(.048,.030),(.072,.042),(.108,.072),(.114,.105),(.100,.142),(.066,.166),(.02,.176),(0,.177)],C=(.90,.90,.88),n=44,sm=3);m.merge(o,(0,.050,.15));return m
def sctlp():   # teacher's bent-neck desk lamp
    m=M();cy(m,'enamel',.082,.018,(0,0,0),n=40);L(m,'enamel',[(0,.018),(.062,.018),(.045,.034),(.016,.044),(0,.044)],n=36);T(m,'brass',[(0,.03,0),(0,.20,-.01),(0,.33,.0),(0,.405,.07),(0,.390,.145)],.0075,12,SBR,k=9);o=M();Ld(o,'enamel',[(0,.052),(.018,.052),(.026,.040),(.052,.022),(.085,-.018),(.092,-.040),(.088,-.040),(.050,.016),(0,.034)],n=44,sm=1);L(o,'white',[(.048,.014),(.086,-.039)],n=40);bulb(o,(0,-.002,0),.024);m.merge(o,(0,.360,.158),rx=.28);cy(m,'brass',.007,.012,(0,.030,.045),SBR,n=12);return m
def scflo():   # stage light on a wooden tripod
    m=M();[(beam(m,'oak',(.05*np.cos(a),1.18,.05*np.sin(a)),(.36*np.cos(a),.0,.36*np.sin(a)),.036,.022,GOK),0) for a in np.arange(3)*2.0944+pi/2];cy(m,'black',.055,.05,(0,1.17,0),SIR,n=26);cy(m,'steel',.014,.17,(0,1.22,0),(.6,.6,.62));T(m,'black',[(-.155,1.55,0),(-.155,1.42,0),(0,1.385,0),(.155,1.42,0),(.155,1.55,0)],.009,9,SIR,k=6);[S(m,'brass',.017,(s*.160,1.55,0),SBR,n=12) for s in(-1,1)]
    o=M();L(o,'enamel',[(0,-.17),(.075,-.17),(.105,-.14),(.115,-.04),(.140,.05),(.143,.10),(.137,.10),(.132,.052),(.10,-.02),(0,-.03)],n=44,sm=1);cy(o,'glow',.100,.004,(0,.045,0),(.9,.9,.85),n=36);[ring(o,'black',.139,.004,(0,y,0),SIR,n=40) for y in(.055,.098)];m.merge(o,(0,1.55,0),rx=pi/2+.18);return m
def scbas(w=.60,k='door'):   # laboratory cabinet: framed oak below, a black stone top
    m=M();h=.90;D=.58;z=D/2-.02;sw=w-.16;BW(m,'black',w-.02,.10,D-.12,(0,.05,-.03),SIR)
    if k=='sink':BW(m,'enamel',w,h-.36,D-.05,(0,(h-.36)/2+.10,-.025),r=.003);[BW(m,'enamel',.02,.26,D-.05,(s*(w/2-.01),h-.16,-.025),r=.003) for s in(-1,1)];BW(m,'enamel',w,.26,.02,(0,h-.16,-D/2+.01),r=.003)
    else:BW(m,'enamel',w,h-.14,D-.05,(0,h/2+.03,-.025),r=.003)
    if k!='sink':BW(m,'gloss',w,.036,D+.02,(0,h-.018,0),(.055,.058,.062),r=.004)
    q=w/2 if w>.5 else w
    if k in('door','sink'):
        for i in range(2 if w>.5 else 1):
            x=(i-.5)*q if w>.5 else 0;hh=h-.17-(.0 if k=='door' else .0);BW(m,'enamel',q-.008,hh,.020,(x,h/2+.032,z),r=.004);BW(m,'enamel',q-.10,hh-.12,.006,(x,h/2+.032,z+.006),(.86,.86,.86),r=.003);[BW(m,'enamel',.050,hh,.012,(x+s*(q/2-.029),h/2+.032,z+.010),r=.004) for s in(-1,1)];[BW(m,'enamel',q-.10,.055,.012,(x,h/2+.032+s*(hh/2-.0275),z+.010),r=.004) for s in(-1,1)];BW(m,'brass',.05,.022,.020,(x+(q/2-.055)*(1 if i==0 else -1),h-.20,z+.024),SBR,r=.005)
    else:H=h-.16;[(BW(m,'enamel',w-.012,H*f-.008,.020,(0,.115+H*(o+f/2),z),r=.004),lplt(m,0,.115+H*(o+f/2)+.02,z+.012,.095,.038)) for f,o in((.42,0),(.32,.42),(.26,.74))]
    if k=='sink':   # a deep stone trough with a tall bent tap
        C=(.055,.058,.062);[BW(m,'gloss',.08,.036,D+.02,(s*(w/2-.04),h-.018,0),C,r=.004) for s in(-1,1)];BW(m,'gloss',sw,.036,.12,(0,h-.018,-D/2+.05),C,r=.004);BW(m,'gloss',sw,.036,.06,(0,h-.018,D/2-.02),C,r=.004)
        for p in((sw,.22,.018,0,-D/2+.118),(sw,.22,.018,0,D/2-.058),(.018,.22,D-.17,-sw/2+.009,.03),(.018,.22,D-.17,sw/2-.009,.03)):BW(m,'gloss',*p[:3],(p[3],h-.12,p[4]),C,r=.004)
        BW(m,'gloss',sw,.018,D-.17,(0,h-.225,.03),C,r=.003);cy(m,'alu',.024,.004,(0,h-.216,.03),(.9,.9,.9),n=22);z0=-D/2+.055;cy(m,'brass',.024,.02,(0,h,z0),SBR,n=20);T(m,'brass',[(0,h,z0),(0,h+.27,z0),(0,h+.37,z0+.05),(0,h+.36,z0+.15),(0,h+.29,z0+.175)],.010,11,SBR,k=8);[(T(m,'brass',[(0,h+.09,z0),(s*.05,h+.09,z0),(s*.075,h+.09,z0+.01)],.007,8,SBR,k=4),S(m,'enamel',.013,(s*.082,h+.092,z0+.012),(1.1,1.1,1.05),n=12)) for s in(-1,1)]
    return m
def scwst(w=1.20):   # the long bathroom trough, two taps
    m=M();h=.84;D=.46;C=(1.05,1.05,1.03);[BW(m,'ceramic',w,.19,.024,(0,h-.095,z),C,r=.010) for z in(D/2-.012,-D/2+.030)];[BW(m,'ceramic',.024,.19,D-.02,(s*(w/2-.012),h-.095,.005),C,r=.010) for s in(-1,1)];BW(m,'ceramic',w-.03,.024,D-.04,(0,h-.178,.005),C,r=.006);BW(m,'ceramic',w,.24,.022,(0,h+.10,-D/2+.011),C,r=.010);[BW(m,'enamel',w+.012,.016,.040,(0,h-.004,z),(.16,.20,.30),r=.007) for z in(D/2-.010,)];cy(m,'alu',.022,.004,(0,h-.165,.0),(.9,.9,.9),n=20)
    for x in(-w*.25,w*.25):cy(m,'brass',.021,.012,(x,h+.12,-D/2+.022),SBR,n=18,rx=pi/2);T(m,'brass',[(x,h+.12,-D/2+.03),(x,h+.13,-D/2+.10),(x,h+.11,-D/2+.16),(x,h+.075,-D/2+.168)],.010,10,SBR,k=7);cy(m,'brass',.009,.035,(x,h+.125,-D/2+.085),SBR,n=12);[S(m,'brass',.0085,(x+s*.024,h+.165,-D/2+.085),SBR,n=10) for s in(-1,1)];T(m,'brass',[(x-.024,h+.165,-D/2+.085),(x+.024,h+.165,-D/2+.085)],.005,8,SBR)
    [(T(m,'black',[(s*(w/2-.12),h-.19,-.14),(s*(w/2-.12),.0,-.16)],.018,10,SIR),T(m,'black',[(s*(w/2-.12),h-.19,.16),(s*(w/2-.12),.0,.17)],.018,10,SIR),[cy(m,'black',.030,.012,(s*(w/2-.12),0,z),SIR,n=16) for z in(-.16,.17)]) for s in(-1,1)];BW(m,'black',w-.22,.022,.022,(0,.30,-.15),SIR,r=.004);T(m,'brass',[(0,h-.19,0),(0,h-.34,0),(0,h-.40,-.05),(0,h-.36,-.12),(0,h-.36,-.22)],.016,10,SBR,k=6);return m
def scorr():   # orrery: planets on brass arms
    m=M();cy(m,'oak',.115,.030,(0,0,0),GOK,n=44);L(m,'brass',[(0,.03),(.050,.03),(.030,.05),(.012,.07),(.010,.20),(.018,.22),(.010,.24),(0,.24)],C=SBR,n=28,sm=2);S(m,'gloss',.052,(0,.300,0),(.95,.58,.14),n=28);P=[(.095,.011,(.45,.38,.32),0),(.135,.016,(.80,.62,.36),2.2),(.180,.018,(.16,.34,.58),4.0),(.225,.014,(.62,.24,.13),5.6),(.300,.036,(.66,.46,.30),1.1),(.375,.030,(.76,.62,.38),3.2),(.430,.021,(.42,.64,.68),5.0)]
    for i,(r,s,C,a) in enumerate(P):
        y=.085+.016*i;c,q=np.cos(a),np.sin(a);T(m,'brass',[(0,y,0),(r*.85*c,y,r*.85*q),(r*c,y+.03,r*q),(r*c,.295-s*.6,r*q)],.0032,7,SBR,k=5);S(m,'gloss',s,(r*c,.300,r*q),C,n=20);cy(m,'brass',.016,.010,(0,y-.005,0),SBR,n=16)
        if i==5:[ring(m,'brass',s*k,.0022,(r*c,.300,r*q),SBR,n=32,rx=.35) for k in(1.45,1.65)]
        if i==2:S(m,'gloss',.006,(r*c+.028,.312,r*q),(.6,.6,.58),n=10)
    return m
def scaba():   # bead frame
    m=M();w,h=.36,.32;[BW(m,'oak',.022,h,.030,(s*w/2,h/2,0),GOK,r=.004) for s in(-1,1)];[BW(m,'oak',w+.02,.022,.032,(0,y,0),GOK,r=.004,uvrot=True) for y in(.045,h-.011)];[BW(m,'oak',.026,.022,.14,(s*w/2,.011,0),GOK,r=.004) for s in(-1,1)];Q=((.62,.10,.08),(.80,.44,.07),(.78,.62,.12),(.14,.40,.20),(.10,.24,.52),(.36,.16,.42))
    for i in range(6):y=.082+.038*i;T(m,'steel',[(-w/2,y,0),(w/2,y,0)],.0022,6,(.7,.7,.72));n=(3,6,4,8,2,5)[i];[S(m,'gloss',.0155,(((-w/2+.030+.0275*j) if j<n else (w/2-.030-.0275*(9-j))),y,0),Q[i],sx=.84,n=14) for j in range(10)]
    return m
def scapl():   # an apple for the teacher, on three books
    m=M();y=0
    for w,d,t,C,a in((.25,.18,.038,(.12,.22,.30),.06),(.23,.165,.030,(.48,.10,.08),-.10),(.21,.15,.026,(.62,.44,.16),.14)):o=M();BW(o,'paper',w-.010,t-.008,d-.008,(-.003,t/2,0),(1.02,.96,.84),r=.002);[BW(o,'cotton',w,.0035,d,(0,q,0),C,r=.0015) for q in(.002,t-.002)];BW(o,'cotton',.004,t,d,(-w/2+.002,t/2,0),C,r=.0015);[BW(o,'brass',.0045,.0025,d*.98,(-w/2+.0012,t*k,0),SBR,r=.0006) for k in(.25,.75)];m.merge(o,(0,y,0),ry=a);y+=t
    L(m,'gloss',[(0,.010),(.012,.004),(.024,.0),(.036,.016),(.042,.042),(.036,.068),(.020,.078),(.008,.070),(0,.066)],(.01,y,.0),(.62,.05,.05),n=30,sm=3);T(m,'oak',[(.01,y+.066,0),(.012,y+.085,0),(.018,y+.096,0)],.0022,6,(.35,.22,.12),k=3);leaf(m,(.012,y+.082,0),.5,.5,.045,.024,(.16,.34,.10),.5,nt=5,ns=2);return m
def scbel():   # brass handbell
    m=M();Ld(m,'brass',[(.0,.085),(.018,.083),(.028,.070),(.034,.045),(.045,.018),(.062,.004),(.064,0),(.058,0),(.040,.020),(.028,.050),(.020,.074),(0,.076)],C=SBR,n=44,sm=3);L(m,'oak',[(0,.083),(.010,.083),(.013,.092),(.009,.104),(.014,.135),(.017,.170),(.012,.192),(.015,.200),(.008,.210),(0,.211)],C=(.34,.20,.11),n=26,sm=3);S(m,'brass',.011,(.0,.012,0),SBR,n=14);cy(m,'brass',.0025,.06,(0,.015,0),SBR,n=8);return m
def scflg(h=5.2):   # flagpole with a plain flag that takes any color
    m=M();cy(m,'concr',.24,.10,(0,0,0),(1.2,1.2,1.15),n=36);cy(m,'white',.045,h,(0,.08,0),(1.05,1.05,1.05),r2=.026,n=20);S(m,'brass',.058,(0,h+.12,0),SBR,n=20);T(m,'jute',[(.05,1.1,0),(.045,h-.05,0)],.004,5,(1.1,1.1,1.1));BW(m,'steel',.02,.09,.02,(.05,1.1,0),r=.004);nu,nv=26,10;u,v,F=grid(nu,nv);W,H=1.35,.85;x=.05+u*W;z=.10*np.sin(u*8.0+v*.8)*u**.7;y=h-.08-v*H-.05*u*u;P=np.stack([x,y,z],1);N=smooth(P,F);m.add('cotton',np.concatenate([P+N*.001,P-N*.001]),np.concatenate([F,F[:,::-1]+len(P)]),np.concatenate([np.stack([x,y],1)]*2),(1,1,1),np.concatenate([N,-N]));return m
def schop():   # hopscotch, painted; lies on the ground
    m=M();Q=[(0,0),(0,1),(-.5,2),(.5,2),(0,3),(-.5,4),(.5,4),(0,5)];s=.42;y=.003
    for i,(x,z) in enumerate(Q):
        c=(x*s,(2.5-z)*s)
        for dx,dz,w,d in((0,s/2,s+.03,.03),(0,-s/2,s+.03,.03),(s/2,0,.03,s),(-s/2,0,.03,s)):BW(m,'enamel',w,.004,d,(c[0]+dx,y,c[1]+dz),r=.001)
        o=M();seg7(o,str(i+1),.17,(0,0,0),(1,1,1),mat='enamel') if 0 else hopn(o,i+1);m.merge(o,(c[0],y+.001,c[1]),rx=-pi/2)
    return m
def hopn(m,n):   # painted numerals of straight strokes
    G={1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg'}[n];w,h,t=.085,.10,.022;P=dict(a=(0,h,w+t,t),g=(0,0,w+t,t),d=(0,-h,w+t,t),b=(w/2,h/2,t,h),c=(w/2,-h/2,t,h),f=(-w/2,h/2,t,h),e=(-w/2,-h/2,t,h));[BW(m,'enamel',P[k][2],P[k][3],.004,(P[k][0],P[k][1],0),r=.001) for k in G]
DS='Schoolhouse'
add12(DS,'Seating',[('sc_sof','Reading-room sofa','couch three seat leather oak library living',scsof,LFB),('sc_sf2','Reading-room loveseat','sofa couch two seat leather oak library living',O(scsof,w=1.38,n=2),LFB),('sc_arm','Reading-room armchair','chair leather oak library living study',scarm,LFB),('sc_din','Hoop-back teacher’s chair','dining desk chair oak',scdin,SWD),('sc_stl','Screw-top lab stool','bar counter stool iron oak kitchen science',scstl),('sc_bnc','Corridor bench','slatted seat entry hallway oak iron',scbnc,SWD),('sc_dsk','Iron and oak pupil’s desk','school desk seat kids antique study',scdsk)])
add12(DS,'Tables',[('sc_tab','Long library table','dining desk oak reading',sctab,SWD),('sc_tb2','Small library table','dining kitchen desk oak square',O(sctab,w=1.2,d=.85),SWD),('sc_tdk','Teacher’s desk','office study oak drawers leather top',sctdk,SWD),('sc_cof','Vaulting-box coffee table','gym table bench ottoman leather oak living',sccof,LFB),('sc_sid','Card-drawer side table','end table oak library living',scsid,SWD),('sc_nig','Night table with a label pull','nightstand bedside oak bedroom',scnig,SWD)])
add12(DS,'Storage',[('sc_crd','Library card catalog','cabinet small drawers oak brass organizer entry study',sccrd,SWD),('sc_lkr','Hall lockers','metal cabinet storage entry kids closet gym',sclkr,SPT),('sc_cub','Cloakroom cubbies','coat hooks bench shelves entry mud room kids oak',sccub,SWD),('sc_shl','Glass-door library bookcase','shelves oak study living',lambda:scshl(o_=0),SWD),('sc_map','Map cabinet','flat file shallow drawers oak study art',scmap,SWD),('sc_drs','Six-over dresser with label pulls','drawers chest oak bedroom',scdrs,SWD),('sc_war','Supply cupboard','wardrobe armoire closet oak bedroom',scwar,SWD)])
add12(DS,'Storage',[('sc_hok','Cloakroom hook rail','coat rack iron double hooks wall entry hallway',schok,SWD)],'w')
add12(DS,'Beds',[('sc_bed','Iron dormitory bed','queen bedroom sleep metal hoop',scbed,SPT)])
add12(DS,'Lamps',[('sc_pen','White glass schoolhouse pendant','light ceiling globe opal brass kitchen hallway dining',scpen),('sc_flu','Schoolhouse globe, close to the ceiling','light ceiling opal brass bathroom hallway bedroom',scflu)],'c')
add12(DS,'Lamps',[('sc_scn','White globe on a brass arm','sconce wall light opal bathroom hallway',scscn)],'w')
add12(DS,'Lamps',[('sc_tlp','Bent-neck desk lamp','table light enamel brass study bedroom',sctlp,SPT),('sc_flo','Stage light on a tripod','floor light theater living study',scflo,SPT)])
add12(DS,'Wall art',[('sc_brd','Chalkboard with a lesson','blackboard oak frame chalk kids kitchen study',scbrd),('sc_br2','Clean chalkboard','blackboard oak frame chalk kids kitchen study',O(scbrd,plain=1)),('sc_wmp','Roll-down world map','chart geography study kids living',O(scrol,pic='pic_wmap',w=1.92,h=1.20)),('sc_sol','Roll-down solar system chart','planets space science kids bedroom study',O(scrol,pic='pic_solar',w=1.35,h=.90)),('sc_lev','Roll-down chart of leaves','botany trees science kitchen study living',O(scrol,pic='pic_leaves',w=.88,h=1.20))],'w')
add12(DS,'Little things',[('sc_orr','Model of the planets','orrery solar system brass desk study science',scorr),('sc_aba','Bead frame','abacus counting kids desk study',scaba),('sc_apl','Books with an apple','teacher desk study',scapl),('sc_hbl','Brass handbell','teacher bell desk',scbel)])
add12(DS,'Little things',[('sc_clk','Schoolhouse wall clock','pendulum oak hallway kitchen study',scclk,SWD),('sc_blw','Recess bell','wall bell hallway entry',scblw)],'w')
add12(DS,'Kitchen',[('sc_bas','Science-room base cabinet','counter black stone top kitchen lab',scbas,SPT),('sc_drw','Science-room drawer cabinet','counter drawers black stone kitchen lab',O(scbas,w=.50,k='draw'),SPT),('sc_snk','Science-room sink','basin counter black stone tall tap kitchen lab',O(scbas,w=.90,k='sink'),SPT)])
add12(DS,'Bathroom',[('sc_wst','Bathroom trough sink','long basin two taps enamel bathroom laundry',scwst)])
add12(DS,'Play',[('sc_hop','Painted hopscotch','playground recess ground driveway yard',schop,['#f1efe6','#e8c24a','#7fb4d6','#e58a7a'])])
add12(DS,'Garden',[('sc_flg','Flagpole','flag yard outdoors front',scflg,['#33475c','#8a2f2b','#2f5d46','#c79a3c','#e8e4da'])])
KM25={i:'leather' for i in 'sc_sof sc_sf2 sc_arm sc_cof'.split()};KM25.update({i:'oak' for i in 'sc_din sc_bnc sc_tab sc_tb2 sc_tdk sc_sid sc_nig sc_crd sc_cub sc_shl sc_map sc_drs sc_war sc_hok sc_clk'.split()});KM25.update({i:'enamel' for i in 'sc_lkr sc_bed sc_tlp sc_flo sc_bas sc_drw sc_snk sc_hop'.split()});KM25['sc_flg']='cotton'
LAMP.update(sc_pen=(2,2.2),sc_flu=(2,2.0),sc_scn=(2,.9),sc_tlp=(0,.8),sc_flo=(0,1.6))

import opener;opener.OWN['sc_shl']=scshl
