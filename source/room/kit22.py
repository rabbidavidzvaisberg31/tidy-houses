"""Made for the tiny house (runs in kit2's namespace, after kit21): cottage pieces that fold, stack and hide things; pale pine, milk paint, enamel"""
PIN=(1.02,.84,.60);BUT=(.86,.62,.38);MLK=(.96,.94,.88);IR2=(.10,.10,.105);ENA=(.95,.94,.90)
CFA=['#7f9a86','#5d7f93','#c9775a','#d8b45f','#ece5d6','#8c6f8a','#50545a'];CPT=['#8fa897','#6f93a5','#ece7da','#c98a6b','#d9bd74','#3f4a4f','#b5534a'];CWD=['#ffffff','#e2c49a','#a87f55','#6a4d38','#4a4a48']
def bead(m,w,h,c,mat='enamel',C=(1,1,1),t=.014,ax=0,k=.07):   # a panel of narrow grooved boards facing z (ax 0) or x (ax 1)
    n=max(2,round(w/k));s=w/n
    for i in range(n):u=-w/2+s*(i+.5);BW(m,mat,*((s-.003,h,t) if ax==0 else (t,h,s-.003)),(c[0]+(u if ax==0 else 0),c[1],c[2]+(0 if ax==0 else u)),C,r=.003)
    BW(m,mat,*((w,h,t*.55) if ax==0 else (t*.55,h,w)),(c[0]-(0 if ax==0 else t*.2),c[1],c[2]-(t*.2 if ax==0 else 0)),tuple(np.array(C)*.8),r=.001)
def cdoor(m,w,h,c,knob=1,C=(1,1,1)):   # framed door of narrow boards with a china knob
    x,y,z=c;f=.045;bead(m,w-.07,h-.07,(x,y,z-.004),C=C,k=.05);[BW(m,'enamel',f,h,.02,(x+s*(w/2-f/2),y,z),C,r=.003) for s in(-1,1)];[BW(m,'enamel',w,f,.02,(x,y+s*(h/2-f/2),z),C,r=.003) for s in(-1,1)];S(m,'ceramic',.014,(x+knob*(w/2-.024),y+h*.18,z+.024),n=12)
def cdraw(m,w,h,c,C=(1,1,1),mat='enamel'):x,y,z=c;BW(m,mat,w,h,.02,(x,y,z),C,r=.005,uvrot=mat=='oak');BW(m,'black',.09,.022,.012,(x,y+h*.10,z+.016),(1.6,1.6,1.6),r=.005,rs=3)
def ctsofa(w=1.75):   # a daybed on a box of drawers; the back cushions come away and it is a bed
    m=M();D=.82;h=.34;BW(m,'oak',w,h-.05,D-.02,(0,(h+.05)/2,-.01),PIN,r=.006,uvrot=True);BW(m,'black',w-.06,.05,D-.08,(0,.025,0),IR2);n=3;k=(w-.03)/n
    for i in range(n):x=(i-1)*k;cdraw(m,k-.012,h-.10,(x,(h+.05)/2,D/2-.012),PIN,'oak')
    cush(m,w-.09,.15,D-.03,(0,h+.075,0),puff=.015);BW(m,'oak',w,.36,.022,(0,h+.18,-D/2+.011),PIN,r=.005,uvrot=True)
    for s in(-1,1):
        [BW(m,'oak',.028,.40,.05,(s*(w/2-.014),h+.20,z),PIN,r=.005) for z in(-D/2+.05,D/2-.07)];BW(m,'oak',.034,.045,D-.04,(s*(w/2-.014),h+.40,0),PIN,r=.010);[BW(m,'oak',.018,.035,D-.12,(s*(w/2-.014),h+y,0),PIN,r=.004) for y in(.20,.30)]
    for i in range(3):o=M();cush(o,(w-.12)/3-.01,.40,.15,(0,0,0),puff=.045);m.merge(o,((i-1)*(w-.10)/3,h+.33,-D/2+.13),rx=-.14)
    return m
def ctbnch(w=1.0):   # window bench: open cubbies with a cushion on top
    m=M();D=.40;h=.42;C=(1,1,1);BW(m,'enamel',w,.025,D,(0,h-.0125,0),C,r=.004);BW(m,'enamel',w,.025,D,(0,.0625,0),C,r=.004);n=max(2,round(w/.45));[BW(m,'enamel',.022,h-.05,D-.01,(-w/2+.011+(w-.022)*i/n,(h)/2+.005,0),C,r=.003) for i in range(n+1)];BW(m,'enamel',w-.02,h-.06,.01,(0,h/2,-D/2+.012),C);BW(m,'enamel',w-.02,.05,D-.05,(0,.025,-.015),(.8,.8,.8));cush(m,w-.02,.06,D-.02,(0,h+.03,0),mat='linen',puff=.012);return m
def ctfold():   # drop-leaf table, one leaf up and one down
    m=M();C=PIN;W_=.74;BW(m,'oak',.40,.024,W_,(0,.733,0),C,r=.004,uvrot=False);BW(m,'oak',.34,.022,W_,(.373,.733,0),C,r=.005);BW(m,'oak',.022,.34,W_,(-.213,.555,0),C,r=.005)
    for x in(-.16,.16):
        for z in(-.30,.30):L(m,'enamel',[(0,0),(.013,0),(.016,.10),(.021,.52),(.026,.55),(.026,.70),(0,.70)],(x,0,z),n=18)
    [BW(m,'enamel',.32,.09,.018,(0,.665,s*.30)) for s in(-1,1)];[BW(m,'enamel',.018,.09,.58,(s*.16,.665,0)) for s in(-1,1)];BW(m,'enamel',.34,.03,.022,(.33,.705,.04),r=.004);cdraw(m,.20,.065,(0,.668,.316));return m
def ctstol(h=.44):   # three-legged milking stool with a hand hole
    m=M();L(m,'oak',[(.0,h-.034),(.155,h-.034),(.165,h-.022),(.160,h-.004),(.12,h-.006),(.02,h-.010),(0,h-.010)],C=PIN,n=40,sm=2);BW(m,'black',.075,.003,.022,(0,h-.0085,0),IR2,r=.001)
    for i in range(3):a=i*2.0944+.5;c,s=np.cos(a),np.sin(a);bar7(m,'enamel',(.095*c,h-.03,.095*s),(.165*c,0,.165*s),.0155,n=12)
    return m
def ctchr():   # folding slat chair
    m=M();C=(1,1,1)
    for s in(-1,1):T(m,'enamel',[(s*.20,0,.20),(s*.20,.42,-.08),(s*.20,.82,-.27)],.013,8,C);bar7(m,'enamel',(s*.175,0,-.24),(s*.175,.435,.17),.012,C);S(m,'alu',.010,(s*.188,.27,.018),n=8)
    [BW(m,'enamel',.38,.014,.046,(0,.44,-.15+.056*i),C,r=.005) for i in range(7)];[BW(m,'enamel',.40,.052,.012,(0,y,-.185-(y-.60)*.475-.004),C,r=.005,rx=-.44) for y in(.60,.69,.78)];[bar7(m,'enamel',(-.20,y,z),(.20,y,z),.009,C) for y,z in((.12,.12),(.10,-.15))];return m
def ctwall():   # a desk that folds down from a shallow wall cabinet
    m=M();w,h=.80,.62;D=.16;C=(1,1,1);[BW(m,'enamel',.018,h,D,(s*(w/2-.009),0,D/2),C,r=.003) for s in(-1,1)];[BW(m,'enamel',w,.018,D,(0,y,D/2),C,r=.003) for y in(-h/2+.009,.03,h/2-.009)];BW(m,'enamel',w,h,.008,(0,0,.004),(.92,.92,.92));BW(m,'oak',w-.02,.020,.46,(0,-h/2+.030,D+.225),PIN,r=.004,uvrot=True)
    [bar7(m,'black',(s*(w/2-.03),.02,D-.01),(s*(w/2-.03),-h/2+.045,D+.34),.004,IR2,7) for s in(-1,1)];[BW(m,'enamel',.012,h/2-.04,D-.02,(x,-.15,D/2),C,r=.002) for x in(-.14,.14)];K.book(m,.10,.17,.026,(-.32,.040,.07),(.35,.48,.42));K.book(m,.11,.19,.032,(-.285,.040,.07),(.72,.38,.26));K.book(m,.10,.16,.022,(-.252,.040,.07),(.82,.72,.50));cy(m,'enamel',.030,.075,(.25,.042,.08),(.45,.60,.68),n=22);[bar7(m,'oak',(.25+.01*i,.05,.08),(.25+.018*i,.17,.08+.01*(i%2)),.0033,((.85,.6,.2),(.7,.25,.2),(.3,.4,.6))[i%3],6) for i in(-1,0,1)];return m
def ctbed(w=1.40,l=1.95):   # low loft bed: a mattress on a slatted pine frame with a shelf at the head
    m=M();C=PIN;[BW(m,'oak',.045,.13,l+.04,(s*(w/2+.02),.115,0),C,r=.006) for s in(-1,1)];BW(m,'oak',w+.085,.13,.04,(0,.115,l/2+.02),C,r=.006);[BW(m,'oak',w,.018,.08,(0,.11,-l/2+.12+i*(l-.2)/11),C,r=.003) for i in range(12)];z=-l/2-.09
    BW(m,'oak',w+.085,.46,.02,(0,.23,z-.09),C,r=.005,uvrot=True);BW(m,'oak',w+.085,.022,.20,(0,.47,z),C,r=.005,uvrot=True);[BW(m,'oak',.022,.46,.18,(s*(w/2+.03),.23,z),C,r=.004) for s in(-1,1)];[BW(m,'enamel',.09,.05,.09,(s*(w/2-.06),.025,q*(l/2-.10)),IR2) for s in(-1,1) for q in(-1,1)]
    b=K.bed(w-.02,l-.03);q=M()
    for mat,v in b.p.items():
        for P in v:
            if mat not in('oak','walnut') and P[0][:,1].min()>.2 and not(P[0][:,1].max()>.6 and np.ptp(P[0][:,2])<.22 and np.ptp(P[0][:,1])>.3):q.p.setdefault(mat,[]).append(P)
    return m.merge(q,(0,-.115,.01))
def crate22(m,w,h,d,c,C=PIN,open_=1):   # a slatted box lying on its side, open to the front
    x,y,z=c;t=.012
    for s in(-1,1):[BW(m,'oak',t,.075,d,(x+s*(w/2-t/2),y-h/2+.045+j*(h-.09)/2,z),C,r=.002) for j in range(3)];[BW(m,'oak',w,t,.075,(x,y+s*(h/2-t/2),z-d/2+.045+j*(d-.09)/2),C,r=.002) for j in range(3)]
    [BW(m,'oak',w-.03,.075,t*.8,(x,y-h/2+.05+j*(h-.1)/2,z-d/2+.006),tuple(np.array(C)*.9),r=.002) for j in range(3)];[BW(m,'oak',.022,.022,d-.02,(x+a*(w/2-.024),y+b*(h/2-.024),z),C,r=.002) for a in(-1,1) for b in(-1,1)]
def ctcrat():m=M();crate22(m,.50,.32,.30,(-.13,.16,0));crate22(m,.32,.42,.30,(.29,.21,.0),BUT);crate22(m,.50,.32,.30,(-.10,.485,.0),BUT);crate22(m,.36,.30,.30,(-.02,.80,0));return m
def ctshlf(w=.46,h=1.62):   # tall narrow shelves with a boarded back
    m=M();D=.24;[BW(m,'enamel',.02,h,D,(s*(w/2-.01),h/2,0),r=.004) for s in(-1,1)];[BW(m,'oak',w-.04,.02,D-.02,(0,y,.005),PIN,r=.003,uvrot=True) for y in np.linspace(.08,h-.03,6)];bead(m,w-.03,h-.06,(0,h/2+.02,-D/2+.014),k=.06);BW(m,'enamel',w+.03,.025,D+.03,(0,h,0),r=.006);return m
def ctladd():   # leaning ladder with blankets over the rungs
    m=M();h=1.55;a=-.17;p=lambda x,y,z=0:(x,y*np.cos(a),y*np.sin(a)+.14+z);[bar7(m,'oak',p(s*.21,0),p(s*.18,h),.0165,PIN,10) for s in(-1,1)]
    for i in range(5):y=.22+.29*i;bar7(m,'oak',p(-.205+.02*y/h,y),p(.205-.02*y/h,y),.012,PIN,9)
    for i,(c,l,b) in(1,((.50,.62,.54),.36,.24)),(3,((.86,.62,.42),.40,.30)),(4,((.90,.87,.78),.30,.24)):
        y=.22+.29*i;n=6;q=np.array(p(0,y));P=[]
        for sgn,L_ in((1,l),(-1,b)):
            o=M();cush(o,.30,L_,.020,(0,-L_/2,0),mat='cotton',puff=.004,C=c);m.merge(o,(0,q[1]+.008,q[2]+sgn*.017))
        T(m,'cotton',[(-.148,q[1]+.012,q[2]),(.148,q[1]+.012,q[2])],.023,10,c)
    return m
def ctpegr(w=.95):   # shelf with a row of pegs below
    m=M();BW(m,'enamel',w,.11,.018,(0,0,.009),r=.004);BW(m,'enamel',w+.04,.02,.15,(0,.065,.075),r=.005);n=6
    for i in range(n):x=(i-(n-1)/2)*w/n;o=M();L(o,'oak',[(0,0),(.008,0),(.007,.045),(.013,.055),(.013,.064),(.007,.070),(0,.070)],C=PIN,n=14);m.merge(o,(x,-.015,.016),rx=pi/2-.22)
    return m
def ctplat(w=.72):   # plate rack: a rail of dowels, plates on edge, cups on hooks
    m=M();D=.22;h=.56;C=(1,1,1);[BW(m,'enamel',.02,h,D,(s*(w/2-.01),0,D/2),C,r=.004) for s in(-1,1)];[BW(m,'enamel',w,.018,D,(0,y,D/2),C,r=.003) for y in(-h/2+.10,h/2-.01,.10)];bead(m,w-.03,h-.10,(0,.04,.012),k=.06);n=13
    for i in range(n):x=(i-(n-1)/2)*(w-.10)/(n-1);bar7(m,'oak',(x,-h/2+.11,D-.035),(x,.09,D-.035),.004,PIN,6)
    for i in range(n-1):
        x=(i-(n-2)/2)*(w-.10)/(n-1)
        if i%5==4:continue
        o=M();L(o,'ceramic',[(0,0),(.05,.001),(.085,.010),(.098,.013),(.099,.016),(.085,.014),(.05,.006),(0,.005)],C=((.96,.95,.92),(.62,.74,.78),(.93,.86,.70))[i%3],n=30,sm=1);m.merge(o,(x,-h/2+.21,D/2),rz=pi/2-.10)
    for i in range(4):x=(i-1.5)*.16;T(m,'brass',[(x,-h/2+.09,D/2),(x,-h/2+.066,D/2),(x+.010,-h/2+.058,D/2+.006),(x+.016,-h/2+.070,D/2+.010)],.002,6,k=4);o=M();L(o,'enamel',[(0,-.075),(.030,-.075),(.036,-.068),(.038,0),(.035,0),(.032,-.066),(0,-.068)],C=ENA,n=22);ring(o,'black',.0365,.0016,(0,0,0),IR2,n=22);T(o,'enamel',[(0,-.015,.036),(0,-.012,.062),(0,-.045,.064),(0,-.055,.037)],.004,6,ENA,k=5);m.merge(o,(x+.012,-h/2+.040,D/2+.0),rx=0)
    [cy(m,'clear',.032,.11,(x,.112,D/2),n=20) for x in(-.27,-.19)];[cy(m,'matte',.029,y,(x,.115,D/2),c,n=18) for x,y,c in((-.27,.075,(.80,.62,.36)),(-.19,.06,(.45,.26,.16)))];[L(m,'oak',[(0,0),(.034,0),(.034,.014),(0,.016)],(x,.222,D/2),PIN,n=18) for x in(-.27,-.19)];return m
def ctfrig():   # small refrigerator that goes under a counter
    m=M();w,h,d=.52,.84,.54;BW(m,'enamel',w,h-.05,d-.05,(0,h/2+.02,-.025),r=.045,rs=4);BW(m,'enamel',w-.012,h-.08,.05,(0,h/2+.02,d/2-.035),r=.035,rs=4);T(m,'alu',[(.19,.58,d/2-.012),(.19,.585,d/2+.028),(.19,.73,d/2+.028),(.19,.735,d/2-.012)],.010,9,(1.1,1.1,1.1),k=4);BW(m,'alu',.12,.028,.006,(-.13,.74,d/2-.008),(1.1,1.1,1.1),r=.003);[cy(m,'black',.018,.05,(x,0,z),IR2,n=12) for x in(-.2,.2) for z in(-.2,.16)];return m
def ctrang():   # compact stove, two burners and an oven
    m=M();w,h,d=.50,.90,.56;BW(m,'enamel',w,h-.06,d-.02,(0,h/2+.02,0),r=.016,rs=3);BW(m,'black',w-.06,.05,d-.08,(0,.03,0),IR2);BW(m,'alu',w-.02,.010,d-.05,(0,h-.004,0),(1.05,1.05,1.05),r=.003);BW(m,'enamel',w,.12,.02,(0,h+.045,-d/2+.02),r=.006)
    for z in(-.12,.12):cy(m,'black',.034,.014,(0,h+.001,z),IR2,n=22);[bar7(m,'black',(.0+.03*np.cos(a),h+.026,z+.03*np.sin(a)),(.105*np.cos(a),h+.026,z+.105*np.sin(a)),.005,IR2,6) for a in np.arange(4)*pi/2+.785];ring(m,'black',.105,.005,(0,h+.012,z),IR2,n=30);[bar7(m,'black',(.105*np.cos(a),h+.012,z+.105*np.sin(a)),(.105*np.cos(a),h+.026,z+.105*np.sin(a)),.005,IR2,6) for a in np.arange(4)*pi/2+.785]
    z=d/2;BW(m,'enamel',w-.05,.46,.022,(0,.47,z),r=.010);BW(m,'black',.26,.17,.004,(0,.50,z+.012),(1.0,1.0,1.0),r=.006);T(m,'alu',[(-.17,.665,z+.008),(-.17,.665,z+.045),(.17,.665,z+.045),(.17,.665,z+.008)],.008,8,(1.1,1.1,1.1));BW(m,'enamel',w-.05,.13,.018,(0,.155,z),r=.006);BW(m,'alu',.12,.012,.016,(0,.175,z+.014),(1.1,1.1,1.1),r=.004);[cy(m,'ceramic',.019,.022,(x,.795,z-.008),n=18,rx=pi/2) for x in(-.13,0,.13)];return m
def cbody(m,mat,w,top,d,z,snk):   # the body of a floor cabinet from .10 up; under a sink it stops below the bowl, with only its sides and back above
    y1=.62 if snk else top;BW(m,mat,w,y1-.10,d,(0,(y1+.10)/2,z),r=.003)
    if snk:[BW(m,mat,.018,top-.60,d,(s*(w/2-.009),(top+.60)/2,z),r=.002) for s in(-1,1)];BW(m,mat,w-.02,top-.60,.018,(0,(top+.60)/2,z-d/2+.009),r=.002)
def ctbase(w=.60,k='door'):   # kitchen cabinet: boarded doors under a butcher block
    m=M();h=.90;D=.58;z=D/2-.02;cbody(m,'enamel',w,h-.04,D-.05,-.025,k=='sink');BW(m,'black',w-.02,.10,D-.12,(0,.05,-.03),IR2);n=max(1,round(w/.09))
    if k!='sink':[BW(m,'oak',w/n-.001,.038,D+.01,(-w/2+w/n*(i+.5),h-.019,0),tuple(np.array(BUT)*(.90+.05*((i*7)%5))),r=.003) for i in range(n)]
    if k=='door':q=w/2 if w>.5 else w;[cdoor(m,q-.008,h-.17,((i-.5)*q if w>.5 else 0,h/2+.032,z),1 if (i==0) else -1) for i in range(2 if w>.5 else 1)]
    elif k=='draw':H=h-.16;[cdraw(m,w-.012,H*f-.008,(0,.115+H*(o+f/2),z)) for f,o in((.42,0),(.32,.42),(.26,.74))]
    elif k=='shelf':pass
    else:   # a deep white sink that shows its front
        q=w/2;[cdoor(m,q-.008,.50,((i-.5)*q,.362,z),1 if i==0 else -1) for i in range(2)];sw=w-.10
        for s in(-1,1):BW(m,'oak',.05,.038,D+.01,(s*(w/2-.025),h-.019,0),BUT,r=.003)
        BW(m,'oak',w,.038,.09,(0,h-.019,-D/2+.04),BUT,r=.003);G=(1.05,1.05,1.03);BW(m,'ceramic',sw,.24,.03,(0,h-.13,D/2+.012),G,r=.012);BW(m,'ceramic',sw,.24,.02,(0,h-.13,-D/2+.09),G,r=.006);[BW(m,'ceramic',.02,.24,D-.09,(s*(sw/2-.01),h-.13,.05),G,r=.006) for s in(-1,1)];BW(m,'ceramic',sw,.02,D-.09,(0,h-.24,.05),G,r=.004);cy(m,'alu',.022,.004,(0,h-.232,.05),(.9,.9,.9),n=22)
        T(m,'brass',[(0,h,-D/2+.045),(0,h+.20,-D/2+.045),(0,h+.285,-D/2+.09),(0,h+.27,-D/2+.18),(0,h+.21,-D/2+.195)],.010,10,k=7);[(cy(m,'brass',.013,.04,(s*.09,h,-D/2+.045),n=16),[bar7(m,'brass',(s*.09+.026*np.cos(a),h+.045,-D/2+.045+.026*np.sin(a)),(s*.09-.026*np.cos(a),h+.045,-D/2+.045-.026*np.sin(a)),.0045,n=7) for a in(.5,.5+pi/2)]) for s in(-1,1)]
    return m
def ctstov():   # a very small cast-iron stove; the pipe turns back to the wall
    m=M();C=IR2;w,d=.36,.34;BW(m,'black',w,.36,d,(0,.42,0),C,r=.018,rs=3);BW(m,'black',w+.06,.022,d+.06,(0,.612,0),C,r=.008);BW(m,'black',w+.05,.025,d+.07,(0,.235,.01),C,r=.008);[T(m,'black',[(a*.13,.225,b*.11),(a*.165,.12,b*.145),(a*.17,0,b*.15)],.014,8,C,k=4) for a in(-1,1) for b in(-1,1)]
    BW(m,'black',.27,.23,.022,(0,.43,d/2+.006),(.15,.15,.155),r=.008);BW(m,'glow',.19,.13,.004,(0,.445,d/2+.018),(.95,.36,.07),r=.004);[B(m,'black',.006,.13,.006,(x,.445,d/2+.021),C) for x in(-.05,.05)];S(m,'brass',.013,(.115,.43,d/2+.038),n=12);[cy(m,'brass',.010,.012,(x,.285,d/2+.0),n=12,rx=pi/2) for x in(-.06,0,.06)]
    cy(m,'black',.056,.86,(0,.62,-.05),C,n=28);T(m,'black',[(0,1.46,-.05),(0,1.55,-.055),(0,1.60,-.10),(0,1.61,-.19)],.056,18,C,k=6);[ring(m,'black',.058,.005,(0,y,-.05),(.2,.2,.2),n=28) for y in(.66,1.02,1.40)];cy(m,'black',.095,.014,(0,1.61,-.196),C,n=30,rx=pi/2);BW(m,'black',.05,.012,.05,(0,.628,.10),C,r=.004);return m
def ctshwr(w=.80):   # corner shower: a tray, a riser and a curtain on a hoop
    m=M();BW(m,'ceramic',w,.09,w,(0,.045,0),(1.05,1.05,1.04),r=.03,rs=4);BW(m,'ceramic',w-.12,.012,w-.12,(0,.088,0),(.86,.87,.87),r=.05,rs=4);cy(m,'alu',.035,.006,(0,.094,0),(1,1,1),n=22);z=-w/2+.045
    T(m,'brass',[(0,.98,z),(0,1.98,z),(0,2.06,z+.03),(0,2.09,z+.12),(0,2.06,z+.22)],.010,9,k=6);L(m,'brass',[(0,.03),(.02,.02),(.095,0),(.095,-.012),(0,-.012)],(0,2.03,z+.22),n=36);BW(m,'brass',.20,.032,.032,(0,1.0,z),r=.012);[cy(m,'brass',.022,.03,(s*.10+s*.012-.015,1.0,z),n=16) for s in(-1,1)]
    ring(m,'brass',w/2-.03,.009,(0,2.0,.0),n=56);[bar7(m,'brass',(q*(w/2-.03),2.0,0),(q*(w/2-.03),2.0,-w/2+.01),.007) for q in(-1,1)];n=110;P=[];U=[];R=w/2-.03
    for i in range(n):
        a=-1.15+2.75*i/(n-1);b=.018*np.sin(i*1.1)
        for y,k in((1.99,.5),(1.4,.9),(.7,1.1),(.12,1.25)):P.append(((R+b*k)*np.sin(a),y,(R+b*k)*np.cos(a)));U.append((a*R,y))
    P=np.array(P);F=np.array([[i*4+j,i*4+j+1,(i+1)*4+j] for i in range(n-1) for j in range(3)]+[[(i+1)*4+j,i*4+j+1,(i+1)*4+j+1] for i in range(n-1) for j in range(3)]);N=smooth(P,F)
    if (N*(P*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
    m.add('linen',P,F,np.array(U),(1,1,1),N).add('linen',P-N*.003,F[:,::-1],np.array(U),(.93,.93,.93),-N);return m
def cttoil():   # composting toilet: a wooden box with a seat and a scoop of shavings beside it
    m=M();w,h,d=.50,.42,.52;bead(m,w,h-.03,(0,h/2-.01,d/2-.01),'oak',PIN,k=.10);[bead(m,d-.02,h-.03,(s*(w/2-.007),h/2-.01,0),'oak',PIN,ax=1,k=.10) for s in(-1,1)];BW(m,'oak',w,h-.03,.014,(0,h/2-.01,-d/2+.01),PIN);BW(m,'oak',w+.03,.024,d+.03,(0,h-.012,0),PIN,r=.006,uvrot=True)
    A=np.arange(37)*2*pi/36;f=lambda r:[(r*.88*np.cos(a),0,r*1.08*np.sin(a)+.03) for a in A];P=np.array(f(.205)+f(.125));T(m,'white',[(x,h+.012,z) for x,_,z in f(.165)],.026,10,(1.05,1.05,1.03));gon(m,'black',np.array([(x,z) for x,_,z in f(.15)])[::-1][:-1],h+.001,h+.003,IR2);o=M();gon(o,'white',np.array([(.205*.88*np.cos(a),.205*1.08*np.sin(a)) for a in A[:-1]])[::-1],0,.018,(1.05,1.05,1.03));m.merge(o,(0,h+.235,-.225),rx=-pi/2+.16) if 0 else m.merge(o,(0,h+.24,-.215),rx=pi/2-.14)
    cy(m,'alu',.012,.35,(-.15,h+.015,-.24),n=10) if 0 else None;return m
def ctbasn():   # wash stand: a bowl on a small pine cabinet
    m=M();w,h,d=.46,.74,.36;BW(m,'enamel',w,h-.13,d-.03,(0,h/2+.04,-.015),r=.003);[BW(m,'enamel',.035,.12,.035,(a*(w/2-.02),.06,b*(d/2-.03)),r=.004) for a in(-1,1) for b in(-1,1)];BW(m,'oak',w+.03,.03,d+.02,(0,h-.015,0),BUT,r=.005,uvrot=True);cdoor(m,w-.02,h-.17,(0,h/2+.035,d/2-.022))
    L(m,'ceramic',[(0,0),(.07,0),(.13,.045),(.158,.115),(.162,.12),(.152,.12),(.122,.055),(.05,.016),(0,.014)],(0,h,.02),(1.05,1.05,1.04),n=48,sm=2);T(m,'brass',[(0,h,-.145),(0,h+.19,-.145),(0,h+.225,-.11),(0,h+.21,-.05),(0,h+.19,-.045)],.009,9,k=6);bar7(m,'brass',(.0,h+.12,-.145),(.05,h+.14,-.145),.005);return m
def ctlant():   # wall lantern
    m=M();BW(m,'black',.07,.15,.012,(0,.05,.006),IR2,r=.004);T(m,'black',[(0,.07,.01),(0,.12,.05),(0,.12,.10),(0,.095,.11)],.006,7,IR2,k=5);L(m,'black',[(.052,0),(.030,.045),(.012,.055),(0,.056)],(0,.035,.11),IR2,n=26);L(m,'black',[(0,0),(.048,0),(.048,.014),(0,.014)],(0,-.10,.11),IR2,n=26);cy(m,'clear',.040,.12,(0,-.086,.11),n=24);[bar7(m,'black',(.045*np.cos(a),-.09,.11+.045*np.sin(a)),(.045*np.cos(a),.036,.11+.045*np.sin(a)),.0025,IR2,5) for a in np.arange(4)*pi/2+.785];S(m,'glow',.020,(0,-.03,.11),sy=1.5,n=12);cy(m,'brass',.010,.03,(0,-.086,.11));return m
def ctenam():   # enamel barn pendant
    m=M();cy(m,'black',.045,.02,(0,-.02,0),IR2);cy(m,'black',.003,.55,(0,-.56,0),IR2);L(m,'enamel',[(.035,-.62),(.06,-.66),(.15,-.72),(.165,-.745),(.170,-.745),(.155,-.712),(.066,-.65),(.045,-.60),(.028,-.57),(.0,-.57)],n=44,sm=1);L(m,'white',[(.032,-.622),(.056,-.662),(.146,-.722),(.163,-.744)],C=(1.1,1.1,1.08),n=44);ring(m,'black',.168,.004,(0,-.745,0),IR2,n=44);bulb(m,(0,-.68,0),.034);return m
def ctstrg(w=1.9,n=11):   # small bulbs along a sagging wire
    m=M();y=lambda x:-.16*(1-(2*x/w)**2);X=np.linspace(-w/2,w/2,25);T(m,'black',[(x,y(x),.02) for x in X],.0028,6,IR2);[cy(m,'brass',.007,.03,(s*w/2,.0,.012),n=10,rx=pi/2) for s in(-1,1)]
    for i in range(n):x=-w/2+w*(i+.5)/n;cy(m,'black',.008,.024,(x,y(x)-.028,.02),IR2,n=9);S(m,'glow',.0145,(x,y(x)-.046,.02),sy=1.25,n=10)
    return m
def ctlamp():m=M();L(m,'gloss',[(0,0),(.055,0),(.062,.012),(.075,.07),(.062,.13),(.030,.165),(.022,.185),(0,.185)],n=40,sm=3);cy(m,'brass',.007,.09,(0,.18,0));K.shade(m,.075,.125,.15,.24);bulb(m,(0,.30,0),.026);return m
def ctrug(a=.80,b=.52):   # braided oval rug
    m=M();g=[(.36,.46,.50),(.86,.80,.68),(.70,.40,.30),(.86,.80,.68),(.50,.60,.50)];n=int(b/.030);f=a-b
    for i in range(n):
        r=.015+i*.030;q=60;t=np.arange(q+1)*2*pi/q;P=[(np.cos(k)*r+(f if np.cos(k)>1e-9 else -f if np.cos(k)<-1e-9 else 0),.006,np.sin(k)*r) for k in t];c=np.array(g[(i//2)%5]);T(m,'jute',P,.0165,6,tuple(c*(1+.05*(i%2))))
    o=M()
    for mat,v in m.p.items():
        for P in v:P=(P[0]*[1,.42,1],)+tuple(P[1:]);o.p.setdefault(mat,[]).append(P)
    return o
def ctquil():   # folded patchwork quilts
    m=M();g=rnd(4);PAL=[(.42,.55,.60),(.82,.46,.34),(.90,.80,.55),(.55,.64,.52),(.93,.90,.82),(.62,.44,.52)]
    for j in range(2):
        h=.085;y=.0+j*(h+.004);w,d=.42-.03*j,.34-.02*j;[cush(m,w-.006*q,h/3,d-.006*q,(0,y+h/6+h/3*q,0),mat='cotton',puff=.003,C=PAL[(4,1,4)[q]] if j else PAL[(0,4,3)[q]]) for q in range(3)];nx,nz=6,5
        [BW(m,'cotton',w/nx-.008,.006,d/nz-.008,((a-(nx-1)/2)*w/nx*.93,y+h+.0065,(b-(nz-1)/2)*d/nz*.93),PAL[int((a*2+b*3+j)%6)],r=.0025) for a in range(nx) for b in range(nz)] if j==1 else None
    return m
def ctbred():m=M();w,h,d=.40,.20,.24;BW(m,'enamel',w,h,d,(0,h/2,0),r=.030,rs=4);BW(m,'oak',w+.015,.016,d+.015,(0,h+.004,0),BUT,r=.004,uvrot=True);[ring(m,'black',.021,.0025,(s*(w/2+.004),h*.62,0),IR2,n=20) for s in(-1,1)] if 0 else None;BW(m,'black',w-.10,.003,.002,(0,.045,d/2+.001),IR2);BW(m,'black',.20,.045,.002,(0,.11,d/2+.0012),(.9,.9,.9),r=.001) if 0 else [S(m,'brass',.010,(0,.125,d/2+.012),n=12)];return m
def ctcrok():   # crock of wooden spoons
    m=M();L(m,'ceramic',[(0,0),(.055,0),(.062,.010),(.064,.12),(.068,.13),(.066,.138),(.058,.136),(.056,.02),(0,.015)],n=36);ring(m,'enamel',.0645,.0025,(0,.095,0),(.32,.45,.56),n=36)
    for i in range(6):a=i*1.05;c,s=np.cos(a),np.sin(a);b=(.02*c,.02,.02*s);e=(.055*c,.27+.02*(i%3),.055*s);bar7(m,'oak',b,e,.0045,BUT if i%2 else PIN,7);o=M();S(o,'oak' if i!=2 else 'alu',.021,(0,.022,0),BUT if i%2 else PIN,sy=1.35,sx=1,n=12);o2=M();o2.merge(o,(0,0,0));m.merge(o2,e,rz=-.18*c,rx=.18*s)
    return m
def ctjarf(seed=2):   # meadow flowers in a glass jar
    m=M();g=rnd(seed);cy(m,'clear',.045,.13,(0,0,0),n=26);ring(m,'clear',.040,.004,(0,.132,0),n=26);cy(m,'clear',.040,.07,(0,.004,0),(.86,.94,.96),n=24)
    for i in range(15):
        a=i*2.4;r=.02+.085*(i%5)/4;h=.22+.13*((i*7)%6)/6;e=(r*np.cos(a),h,r*np.sin(a));T(m,'leafm',[(.012*np.cos(a),.01,.012*np.sin(a)),(.025*np.cos(a),.13,.025*np.sin(a)),e],.0016,5,(.28,.42,.18),k=4);c=((.96,.95,.90),(.36,.40,.82),(.92,.66,.16),(.82,.24,.20))[i%4];n=9;[leaf(m,e,k*2*pi/n+a,.18,.034,.019,c,droop=.2,nt=3,ns=2,mat='petal') for k in range(n)];S(m,'petal',.008,(e[0],e[1]+.003,e[2]),(.90,.62,.12),n=8)
        if i%2:leaf(m,(.025*np.cos(a),.13,.025*np.sin(a)),a,.9,.09,.012,(.30,.46,.20),nt=3,ns=2)
    return m
def ctwbox(w=.95):   # window box full of flowers
    m=M();D=.19;h=.17;bead(m,w,h,(0,-.06,D),k=.09);[bead(m,D,h,(s*(w/2-.007),-.06,D/2),ax=1,k=.09) for s in(-1,1)];BW(m,'enamel',w,.014,D,(0,-.14,D/2));BW(m,'enamel',w,h,.012,(0,-.06,.008));BW(m,'soil',w-.03,.02,D-.02,(0,.0,D/2),(1.5,1.2,1.0));g=rnd(6)
    for i in range(34):
        x=g.uniform(-w/2+.04,w/2-.04);z=g.uniform(.04,D-.02);a=g.uniform(0,2*pi);[leaf(m,(x,.01,z),a+k*2.1,g.uniform(.5,1.2),g.uniform(.07,.13),.035,(.25,.42,.18),nt=3,ns=2) for k in range(3)]
        if i%5!=4:
            c=((.86,.26,.30),(.95,.93,.88),(.92,.55,.62),(.50,.36,.70))[i%4];e=(x+g.uniform(-.02,.02),.07+g.uniform(0,.08),z+g.uniform(0,.03));bar7(m,'leafm',(x,.01,z),e,.0018,(.28,.42,.18),5);[S(m,'petal',.012,(e[0]+.015*np.cos(k*1.256),e[1]+.003,e[2]+.015*np.sin(k*1.256)),c,sy=.5,n=7) for k in range(5)]
    for i in range(8):x=-w/2+w*(i+.5)/8;[leaf(m,(x+.008*k,-.02-.05*k,D+.012),pi/2-pi/2+(k%2)*pi,-.9,.05,.028,(.34,.52,.26),nt=2,ns=2) for k in range(3)]
    return m
def ctcamp():   # canvas camp chair on crossed wooden legs
    m=M();C=BUT
    for s in(-1,1):bar7(m,'oak',(s*.27,0,.24),(s*.27,.40,-.26),.014,C,9);bar7(m,'oak',(s*.24,0,-.28),(s*.24,.46,.24),.014,C,9);bar7(m,'oak',(s*.255,.22,-.04),(s*.255,.88,-.40),.014,C,9);S(m,'brass',.010,(s*.258,.22,-.03),n=9)
    [bar7(m,'oak',(-.27,y,z),(.27,y,z),.014,C,9) for y,z in((.46,.24),(.38,-.24),(.88,-.40),(.10,.12))];n=9;pr=[(.462,.255),(.42,.12),(.375,-.02),(.40,-.16),(.52,-.235),(.70,-.315),(.885,-.395)];X=np.linspace(-.225,.225,n);c=curve([(0,y,z) for y,z in pr],5);P=np.array([(x,y-.018*(1-(x/.225)**2),z) for _,y,z in c for x in X]);k=len(c);F=np.array([[i*n+j,i*n+j+1,(i+1)*n+j] for i in range(k-1) for j in range(n-1)]+[[(i+1)*n+j,i*n+j+1,(i+1)*n+j+1] for i in range(k-1) for j in range(n-1)]);N=smooth(P,F)
    if N[:,1].mean()<0:F=F[:,::-1];N=-N
    U=np.stack([P[:,0],np.repeat(np.linspace(0,1.0,k),n)],1);m.add('linen',P,F,U,(1,1,1),N).add('linen',P-N*.004,F[:,::-1],U,(.95,.95,.95),-N);return m
def ctwood():   # iron hoop with split logs
    m=M();[ring(m,'black',.23,.009,(0,.27,z),IR2,n=44,rx=pi/2) for z in(-.12,.12)];[bar7(m,'black',(s*.12,.07,-.12),(s*.12,.07,.12),.007,IR2) for s in(-1,1)];[T(m,'black',[(s*.10,.065,z),(s*.17,.0,z)],.009,7,IR2) for s in(-1,1) for z in(-.12,.12)];g=rnd(3)
    for x,y in((-.11,.12),(0,.105),(.11,.12),(-.155,.20),(-.05,.205),(.06,.205),(.155,.205),(-.10,.295),(.005,.30),(.11,.295),(-.045,.385),(.055,.385)):r=g.uniform(.043,.052);o=M();cy(o,'matte',r,.34,(0,-.17,0),(.34,.24,.17),n=11);[cy(o,'oak',r*.93,.003,(0,q,0),(1.0,.80,.55),n=11) for q in(-.1715,.1685)];m.merge(o,(x,y,g.uniform(-.01,.01)),rx=pi/2,rz=0)
    return m
def ctmatb():m=M();BW(m,'oak',.30,.018,.20,(0,.009,0),BUT,r=.006,uvrot=True);[T(m,'black',[(s*.15,.018,-.05),(s*.175,.045,-.05),(s*.175,.045,.05),(s*.15,.018,.05)],.004,6,IR2,k=4) for s in(-1,1)];L(m,'enamel',[(0,0),(.040,0),(.044,.006),(.046,.085),(.042,.085),(.040,.01),(0,.008)],(-.07,.018,.02),ENA,n=28);ring(m,'black',.044,.0018,(-.07,.103,.02),IR2,n=28);T(m,'enamel',[(-.07,.085,.064),(-.07,.09,.092),(-.07,.05,.092),(-.07,.04,.065)],.005,6,ENA,k=5);cy(m,'coffee' if 0 else 'matte',.040,.003,(-.07,.090,.02),(.22,.12,.07),n=24);K.book(m,.11,.15,.022,(.06,.018,0),(.62,.34,.26)) if 0 else BW(m,'cotton',.12,.022,.16,(.075,.03,0),(.62,.36,.28),r=.004);return m
DT='Cottage'
add12(DT,'Seating',[('ct_sofa','Daybed with drawers','sofa couch bed storage pine cottage small living',ctsofa,CFA),('ct_bnch','Window bench with cubbies','storage seat entry cottage small',ctbnch,CPT),('ct_stol','Milking stool','three-legged seat step cottage kitchen',ctstol,CPT),('ct_chr','Folding slat chair','dining painted cottage small',ctchr,CPT),('ct_camp','Canvas camp chair','folding outdoor fire porch camping',ctcamp,CFA)])
add12(DT,'Tables',[('ct_fold','Drop-leaf table','folding dining small cottage kitchen',ctfold,CPT)])
add12(DT,'Tables',[('ct_wall','Fold-down wall desk','desk office study shelf cabinet small',ctwall,CPT)],'w')
add12(DT,'Storage',[('ct_crat','Stacked wooden crates','shelf bookcase boxes cottage',ctcrat,CWD),('ct_shlf','Narrow boarded shelves','bookcase tall pantry cottage small',ctshlf,CPT),('ct_ladd','Blanket ladder','leaning throws quilts cottage living bedroom',ctladd),('ct_wood','Firewood hoop','logs holder fire stove cottage',ctwood)])
add12(DT,'Storage',[('ct_pegr','Peg rail with a shelf','hooks coats entry hallway kitchen cottage',ctpegr,CPT),('ct_plat','Plate rack with cups','dishes shelf kitchen cottage',ctplat,CPT)],'w')
add12(DT,'Beds',[('ct_bed','Low loft bed','pine platform slats bedroom sleep cottage',ctbed,CFA)])
add12(DT,'Kitchen',[('ct_frig','Under-counter refrigerator','fridge mini small kitchen',ctfrig,CPT),('ct_rang','Two-burner stove','range oven compact small kitchen',ctrang,CPT),('ct_sink','Farm sink cabinet','apron basin butcher block kitchen cottage',O(ctbase,w=.75,k='sink'),CPT),('ct_base','Boarded base cabinet','counter butcher block kitchen cottage',ctbase,CPT),('ct_drw','Drawer base cabinet','counter butcher block kitchen cottage',O(ctbase,w=.45,k='draw'),CPT),('ct_bred','Enamel bread box','kitchen counter cottage',ctbred,CPT),('ct_crok','Crock of wooden spoons','utensils kitchen counter cottage',ctcrok)])
add12(DT,'Bathroom',[('ct_shwr','Hoop-curtain shower','bathroom corner small round curtain',ctshwr,CFA),('ct_toil','Composting toilet','bathroom wooden box off grid small',cttoil),('ct_basn','Bowl wash stand','vanity sink bathroom small cottage',ctbasn,CPT)])
add12(DT,'Lamps',[('ct_lamp','Little clay lamp','light table bedside small cottage',ctlamp,CFA)])
add12(DT,'Lamps',[('ct_enam','Enamel barn pendant','light ceiling kitchen farmhouse cottage',ctenam,CPT)],'c')
add12(DT,'Lamps',[('ct_lant','Porch lantern','wall light sconce outdoor cottage loft',ctlant),('ct_strg','Strand of small bulbs','string fairy lights wall loft bedroom cottage',ctstrg)],'w')
add12(DT,'Heating and cooling',[('ct_stov','Tiny cast-iron stove','wood stove fire small cottage',ctstov)])
add12(DT,'Rugs',[('ct_rug','Braided oval rug','floor cottage small',ctrug),('ct_rugl','Braided oval rug, large','floor cottage',O(ctrug,a=1.15,b=.76))])
add12(DT,'Soft things',[('ct_quil','Folded patchwork quilts','blankets bedding stack bedroom cottage',ctquil)])
add12(DT,'Little things',[('ct_jarf','Meadow flowers in a jar','wildflowers bouquet vase table cottage',ctjarf),('ct_matb','Tray with a mug and a book','coffee tea bed breakfast cottage',ctmatb)])
add12(DT,'Plants',[('ct_wbox','Window box of flowers','planter geranium outdoor porch cottage',ctwbox,CPT)],'w')
KM22={i:'linen' for i in 'ct_sofa ct_camp ct_bed ct_shwr'.split()};KM22.update({i:'enamel' for i in 'ct_bnch ct_stol ct_chr ct_fold ct_wall ct_shlf ct_pegr ct_plat ct_frig ct_rang ct_sink ct_base ct_drw ct_bred ct_basn ct_enam ct_wbox'.split()});KM22.update(ct_crat='oak',ct_lamp='gloss')
LAMP.update(ct_lamp=(2,.8),ct_enam=(2,1.6),ct_lant=(2,.8),ct_strg=(2,.9),ct_stov=(0,1.2))
