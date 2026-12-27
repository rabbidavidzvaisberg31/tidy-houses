"""For the mobile home of 1972: porch, yard and paneled living room (kit2's namespace, after kit61). Our own designs."""
K62=len(KIT12);TOR,TGO,TBR,TGN,TCR=(.62,.20,.05),(.72,.46,.09),(.20,.11,.055),(.17,.23,.09),(.80,.74,.62)
def plaid(m,w,h,d,x,y,z,base=TGO,bars=(TBR,TOR,TCR),top=True,**k):   # a padded block with woven stripes laid over it both ways
    BW(m,'wool',w,h,d,(x,y,z),base,r=min(.05,h*.4,d*.4),puff=.012,seg=.12);n=max(2,round(w/.17))
    for i in range(n):
        u=x-w/2+w*(i+.5)/n;c=bars[i%3];s=.034 if i%3 else .05
        pb9(m,'wool',s,.003,d-.10,u,y+h/2+.011,z,c) if top else pb9(m,'wool',s,h-.10,.003,u,y,z+d/2+.011,c)
    q=max(1,round((d if top else h)/.17))
    for i in range(q):
        v=(i+.5)/q;c=bars[(i+1)%3];s=.030 if i%2 else .045
        pb9(m,'wool',w-.10,.0032,s,x,y+h/2+.0115,z-d/2+d*v,c) if top else pb9(m,'wool',w-.10,s,.0032,x,y-h/2+h*v,z+d/2+.0115,c)
def tr_sof():   # plaid sofa with wagon-wheel-plain wooden arms
    m=M();W,D=1.96,.86
    for s in(-1,1):
        x=s*(W/2-.05);[b0(m,'oak',.075,.60,.075,x,.30,z,(.50,.30,.16),r=.012) for z in(-D/2+.08,D/2-.08)];b0(m,'oak',.12,.045,D-.02,x,.612,0,(.50,.30,.16),r=.016);b0(m,'oak',.045,.075,D-.16,x,.20,0,(.50,.30,.16),r=.01);[b0(m,'oak',.030,.36,.045,x,.41,-.20+.20*i,(.50,.30,.16),r=.008) for i in range(3)]
    b0(m,'oak',W-.14,.09,.04,0,.22,D/2-.06,(.50,.30,.16),r=.01);b0(m,'wool',W-.18,.10,D-.14,0,.26,0,TBR,r=.03)
    for i in range(3):
        x=(i-1)*.598;plaid(m,.588,.17,.66,x,.385,.06);o=M();plaid(o,.588,.44,.17,0,0,0,top=False);m.merge(o,(x,.64,-.27),rx=-.20)
    return m
def tr_rec():   # recliner with its footrest up
    m=M();C=(.27,.145,.07);b0(m,'leather',.62,.24,.62,0,.24,.0,C,r=.05);b0(m,'black',.60,.10,.60,0,.06,0,(.03,.03,.03),r=.01)
    for s in(-1,1):BW(m,'leather',.17,.50,.82,(s*.385,.33,.02),C,r=.075,puff=.02,seg=.09)
    BW(m,'leather',.60,.18,.62,(0,.43,.06),C,r=.07,puff=.03,seg=.09)
    for k,(h,y) in enumerate(((.26,.58),(.26,.80),(.22,1.01))):o=M();BW(o,'leather',.66,h,.22,(0,0,0),C,r=.085,puff=.03,seg=.09);m.merge(o,(0,y,-.33-.105*k),rx=-.42)
    o=M();BW(o,'leather',.58,.13,.36,(0,0,0),C,r=.055,puff=.025,seg=.08);m.merge(o,(0,.39,.60),rx=.10);[T(m,'steel',[(s*.20,.22,.25),(s*.20,.33,.56)],.011,8,(.7,.7,.7)) for s in(-1,1)];b0(m,'oak',.022,.16,.030,.485,.36,.20,(.42,.25,.13),r=.006);return m
def tr_din():   # dinette: table on one leg, two padded benches
    m=M();b0(m,'gloss',1.02,.030,.70,0,.735,0,(.75,.70,.58),r=.012);b0(m,'alu',1.03,.022,.71,0,.735,0,(.75,.75,.77),r=.004);cY(m,'steel',.035,.70,0,.02,0,(.8,.8,.82),n=18);cY(m,'black',.20,.022,0,0,0,(.04,.04,.04),n=28)
    for s in(-1,1):
        x=s*.80;b0(m,'walnut',.46,.36,.98,x,.18,0,(.62,.46,.32),r=.006);BW(m,'leather',.48,.10,1.0,(x,.415,0),TOR,r=.035,puff=.015,seg=.12);BW(m,'leather',.12,.44,1.0,(s*1.01,.70,0),TOR,r=.045,puff=.015,seg=.12);[cord9(m,[(s*(.948-.006),.50,z),(s*(.942-.006),.90,z)],.006,(.42,.12,.03)) if 0 else pb9(m,'leather',.006,.40,.010,s*.938,.70,z,(.40,.12,.03)) for z in(-.33,-.11,.11,.33)]
    return m
def tr_fla():   # a pair of pink plastic flamingos on wire legs
    m=M();C=(.95,.23,.36)
    def bird(x,z,ry,up):
        o=M();limb9=[(-.16,.60,0),(-.05,.63,0),(.06,.62,0),(.14,.58,0)];o2=M();S(o,'gloss',.115,(0,.60,0),C,sy=.80,sx=1.55,n=22);cZ(o,'gloss',.001,.001,0,.6,0,C,n=6)
        P=[(.12,.62,0),(.19,.72,0),(.15,.84,0),(.17,.93,0),(.24,.96,0)] if up else [(.12,.60,0),(.24,.62,0),(.29,.50,0),(.26,.38,0),(.30,.30,0)]
        T(o,'gloss',P,.026,12,C,k=5);e=P[-1];S(o,'gloss',.040,e,C,sy=.85,sx=1.2,n=14);T(o,'gloss',[(e[0]+.03,e[1],0),(e[0]+.085,e[1]-.012,0)],.016,9,(.88,.74,.66));T(o,'gloss',[(e[0]+.082,e[1]-.010,0),(e[0]+.105,e[1]-.040,0)],.013,9,(.05,.05,.05));[S(o,'gloss',.0065,(e[0]+.018,e[1]+.012,s*.034),(.03,.03,.03),n=8) for s in(-1,1)]
        for s in(-1,1):
            for k in range(3):q=M();S(q,'gloss',.075,(0,0,0),tuple(v*(1-.10*k) for v in C),sy=.42,sx=1.4,n=14);o.merge(q,(-.05-.055*k,.625-.022*k,s*(.070-.012*k)),rz=.32)
            T(o,'steel',[(-.01,.52,s*.025),(-.02,.26,s*.028),(-.01,-.0,s*.03)],.0045,7,(.55,.55,.55))
        m.merge(o,(x,0,z),ry=ry)
    bird(-.22,.0,.25,True);bird(.34,.14,2.5,False);return m
def tr_gli():   # porch glider: a metal bench with pressed squares
    m=M();W=1.34;C=(.24,.42,.36)
    for s in(-1,1):
        x=s*W/2;T(m,'gloss',rnd0([(x,.02,-.32),(x,.02,.32),(x,.62,.30),(x,.62,-.24)],.09),.016,10,TCR,k=1);cX(m,'gloss',.014,.02,x,.02,0,TCR,n=8)
        b0(m,'gloss',.05,.022,.48,x,.632,.02,TCR,r=.01);[T(m,'steel',[(x*.97,.34,z),(x*.97,.12,z+.03)],.007,7,(.7,.7,.7)) for z in(-.18,.18)]
    [T(m,'gloss',[(-W/2,.04,z),(W/2,.04,z)],.012,8,TCR) for z in(-.32,.32)];b0(m,'gloss',W-.06,.018,.50,0,.39,.0,C,r=.006);b0(m,'gloss',W-.06,.05,.018,0,.37,.25,C,r=.006);o=M();b0(o,'gloss',W-.06,.48,.016,0,0,0,C,r=.006)
    for i in range(8):
        for j in range(3):b0(o,'gloss',.118,.118,.012,-.546+.156*i,-.155+.155*j,.011,tuple(v*1.25 for v in C),r=.02);[b0(m,'gloss',.118,.010,.118,-.546+.156*i,.402,-.155+.155*j,tuple(v*1.25 for v in C),r=.02) if j<3 else None]
    m.merge(o,(0,.66,-.29),rx=-.20);return m
def tr_trs():   # four folding trays on a stand
    m=M();T(m,'brass',rnd0([(-.24,.02,-.12),(-.24,.74,-.02),(.24,.74,-.02),(.24,.02,-.12)],.05),.010,9,(.9,.8,.5),k=1);T(m,'brass',rnd0([(-.24,.02,.14),(-.24,.70,.0),(.24,.70,.0),(.24,.02,.14)],.05),.010,9,(.9,.8,.5),k=1)
    for k in range(4):
        z=.035+.028*k;o=M();b0(o,'gloss',.54,.36,.012,0,0,0,(TGO,TOR,TGN,TGO)[k],r=.03);b0(o,'gloss',.50,.32,.006,0,0,.006,TCR,r=.02)
        if k==3:
            for (x,y,c,r) in((-.10,.02,TOR,.075),(.06,-.05,TGO,.085),(.13,.07,TOR,.055),(-.02,.09,TGO,.04)):
                [S(o,'gloss',r*.34,(x+np.cos(a)*r*.62,y+np.sin(a)*r*.62,.008),c,n=10,sy=1) if 0 else cZ(o,'gloss',r*.36,.004,x+np.cos(a)*r*.62,y+np.sin(a)*r*.62,.0085,c,n=12) for a in np.arange(8)*pi/4];cZ(o,'gloss',r*.34,.005,x,y,.009,TBR,n=14)
        m.merge(o,(0,.48,z),rx=-.06)
    return m
def tr_chm():   # wind chimes of metal pipes under a wooden disc
    m=M();T(m,'cord',[(0,0,0),(0,-.10,0)],.002,6,TCR);cY(m,'oak',.065,.016,0,-.166,0,(.50,.30,.16),n=24);[T(m,'cord',[(0,-.08,0),(.045*np.cos(a),-.15,.045*np.sin(a))],.0015,5,TCR) for a in np.arange(3)*2*pi/3]
    for i in range(6):a=i*pi/3;x,z=.048*np.cos(a),.048*np.sin(a);l=.22+.035*i;cY(m,'steel',.0085,l,x,-.22-l,z,(.80,.81,.84),n=12);T(m,'cord',[(x,-.165,z),(x,-.225,z)],.0012,5,TCR)
    T(m,'cord',[(0,-.165,0),(0,-.60,0)],.0015,5,TCR);cY(m,'oak',.028,.012,0,-.36,0,(.50,.30,.16),n=18);b0(m,'oak',.055,.10,.005,0,-.64,0,(.50,.30,.16),r=.002);return m
def tr_str():   # a string of little paper-lantern lights, for a porch edge
    m=M();W=2.6;f=lambda x:.10*(np.cos((x/W*4%1-.5)*2*pi)*-.5-.5) ;xs=np.linspace(-W/2,W/2,49);T(m,'cord',[(x,.10-.10*(1-((x/W+.5)*3%1*2-1)**2),.03) for x in xs],.003,6,(.05,.14,.06))
    for i in range(11):
        x=-W/2+.12+i*(W-.24)/10;y=.10-.10*(1-((x/W+.5)*3%1*2-1)**2);c=((1.,.30,.10),(1.,.72,.12),(.25,.80,.45),(1.,.25,.45),(.30,.55,1.))[i%5];cY(m,'gloss',.013,.020,x,y-.022,.03,(.05,.05,.05),n=10);S(m,'neon',.040,(x,y-.062,.03),tuple(.75*v for v in c),sy=.88,n=14);cY(m,'gloss',.012,.006,x,y-.104,.03,(.05,.05,.05),n=10)
    return m
def tr_pin():   # three spinning daisies on sticks
    m=M()
    for x,z,h,c,r in((-.22,0,.88,(.85,.10,.06),.15),(.05,.10,.66,(.90,.62,.06),.12),(.27,-.04,1.02,(.10,.25,.55),.16)):
        T(m,'gloss',[(x,0,z),(x,h,z)],.009,8,TCR);o=M()
        for i in range(8):q=M();S(q,'gloss',r*.32,(0,r*.62,0),c if i%2 else TCR,sy=1.25,n=12);P=q;o.merge(P,(0,0,0),rz=i*pi/4)
        S(o,'gloss',r*.24,(0,0,.018),TGO,n=14);m.merge(o,(x,h,z+.035),ry=.1)
    return m
def tr_dsh():   # the big satellite dish that every back yard wanted
    m=M();cY(m,'steel',.055,1.45,0,0,0,(.55,.55,.56),n=16);cY(m,'conc' if 0 else 'concr',.24,.06,0,0,0,(.7,.7,.7),n=24);o=M();R_=1.12;L(o,'gloss',[(0,.0),(.30,.018),(.60,.075),(.90,.17),(R_,.265),(R_+.02,.262),(.90,.155),(.60,.060),(.30,.003),(0,-.015)][::-1],(0,0,0),(.62,.63,.62),n=44)
    for a in np.arange(12)*pi/6:T(o,'gloss',[(r*np.cos(a),y-.018,r*np.sin(a)) for r,y in((.08,-.0),(.45,.035),(.80,.13),(1.11,.258))],.009,6,(.40,.41,.41))
    ring(o,'gloss',.55,.008,(0,.052,0),(.40,.41,.41),n=40,q=6);[T(o,'steel',[(.92*np.cos(a),.18,.92*np.sin(a)),(.05*np.cos(a),.86,.05*np.sin(a))],.010,7,(.6,.6,.62)) for a in np.arange(3)*2*pi/3+.4];cY(o,'gloss',.07,.13,0,.80,0,(.75,.74,.70),n=18)
    m.merge(o,(0,1.52,.10),rx=.80);b0(m,'steel',.18,.20,.20,0,1.45,0,(.45,.45,.46),r=.01);return m
def tr_ptg():   # print in a carved-look frame: a lake at sunset with pines and a cabin
    m=M();W,H_=1.06,.70;CF=(.55,.38,.14)
    for s in(-1,1):b0(m,'gloss',.075,H_,.035,s*(W/2-.0375),0,.0175,CF,r=.014);b0(m,'gloss',W,.075,.035,0,s*(H_/2-.0375),.0175,CF,r=.014)
    w,h=W-.14,H_-.14
    for i in range(10):t=i/9;pb9(m,'gloss',w,h*.6/10+.0006,.001,0,-h*.1+h*.6*(i+.5)/10,.012,tuple(np.array((.92,.42,.10))*(1-t)+np.array((.20,.15,.32))*t))
    for i in range(8):t=i/7;pb9(m,'gloss',w,h*.4/8+.0006,.001,0,-h/2+h*.4*(i+.5)/8,.012,tuple(np.array((.10,.08,.14))*(1-t)+np.array((.72,.32,.10))*t))
    cZ(m,'gloss',.050,.0012,.10,-h*.1+.055,.0122,(1.,.78,.30),n=28);hill=lambda f,c,z:fan7(m,'gloss',[(-w/2,-h*.1)]+[(x,-h*.1+f(x)) for x in np.linspace(-w/2,w/2,26)]+[(w/2,-h*.1)],z,.0008,c)
    hill(lambda x:.055+.035*np.sin(x*7+1)+.02*np.sin(x*17),(.17,.10,.20),.0132);hill(lambda x:.020+.012*np.sin(x*11),(.07,.055,.08),.0140);[pb9(m,'gloss',.05*k+.03,.004,.0006,.10+.012*(k%2),-h*.1-.014*k-.01,.0132,(1.,.72,.26)) for k in range(6)]
    for x,b in((-.40,.0),(-.34,-.03),(-.28,.01),(.36,-.02),(.42,.01)):
        for k in range(5):fan7(m,'gloss',[(x-.052+.009*k,-h*.17+b+.052*k),(x+.052-.009*k,-h*.17+b+.052*k),(x,-h*.17+b+.052*k+.085)],.0150+.0003*k,.0004,(.022,.035,.026))
        pb9(m,'gloss',.010,.05,.0006,x,-h*.17+b-.02,.0148,(.05,.03,.02))
    pb9(m,'gloss',.10,.05,.0006,-.12,-h*.1+.012,.0152,(.10,.055,.03));fan7(m,'gloss',[(-.185,-h*.1+.036),(-.055,-h*.1+.036),(-.12,-h*.1+.080)],.0152,.0008,(.05,.03,.025));pb9(m,'gloss',.018,.018,.0005,-.105,-h*.1+.014,.0160,(1.,.75,.25));return m
_k='1970s retro trailer';_s='Mobile home'
add12(_s,'Seating',[('tr_sof','Plaid sofa with wooden arms','couch three seat living '+_k,tr_sof),('tr_rec','Brown recliner with the footrest up','armchair lounge '+_k,tr_rec,['#ffffff','#7d9a8c','#c98a5a','#8a96b8']),('tr_gli','Metal porch glider','bench swing outdoor yard '+_k,tr_gli,['#ffffff','#e08a8a','#8ab0e0','#e8c860'])])
add12(_s,'Tables',[('tr_din','Dinette with two padded benches','booth breakfast kitchen table '+_k,tr_din),('tr_trs','Four folding trays on a stand','television dinner snack '+_k,tr_trs)])
add12(_s,'Garden',[('tr_fla','Two plastic flamingos','lawn ornament pink bird yard '+_k,tr_fla),('tr_pin','Three daisies that spin in the wind','pinwheel whirligig yard ornament '+_k,tr_pin),('tr_dsh','Big satellite dish','backyard television antenna '+_k,tr_dsh)])
add12(_s,'Garden',[('tr_chm','Wind chimes','hanging porch bells '+_k,tr_chm)],'c')
add12(_s,'Outdoor lights',[('tr_str','String of small colored lanterns','porch party patio awning lights '+_k,tr_str)],'w')
add12(_s,'Wall art',[('tr_ptg','Print of a lake at sunset','picture cabin pines landscape '+_k,tr_ptg)],'w')
LAMP.update(tr_str=(.04,.5));KM62={};KIT2+=KIT12[K62:]
