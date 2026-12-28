"""A cabin in the woods: a brick hearth up to the ceiling, a plain cot, a writing desk, a small table, rows of beans, a flute."""
K85=len(KIT12)
PN5=(.66,.50,.33);BC5=(.86,.78,.72)
def whrt():   # chimney breast, plain shelf, logs on andirons
    m=M();H=2.44;w,d=1.42,.62;o=.80;h=.84;s=(w-o)/2
    for q in(-1,1):BW(m,'brick',s,h,d,(q*(o/2+s/2),h/2,0),BC5,r=.004,uvrot=False)
    BW(m,'brick',w,.62,d,(0,h+.31,0),BC5,r=.004,uvrot=False);BW(m,'brick',w-.22,H-1.46-.0,d-.14,(0,(H+1.46)/2,-.07),BC5,r=.004,uvrot=False);X(m,'black',o+.02,h+.02,.02,(0,h/2,-d/2+.02));X(m,'stone',o,.03,d-.03,(0,.015,0),(.5,.48,.45))
    BW(m,'brick',w+.20,.05,.34,(0,.025,d/2+.17),BC5,r=.004,uvrot=False);X(m,'pine',w+.18,.055,.24,(0,1.50,d/2-.04),PN5,r=.008);[X(m,'pine',.06,.12,.12,(q*.56,1.41,d/2+.03),PN5) for q in(-1,1)]
    for q in(-1,1):bar7(m,'black',(q*.22,.10,-.20),(q*.22,.10,.24),.012);bar7(m,'black',(q*.22,.03,.24),(q*.22,.36,.24),.013);S(m,'black',.026,(q*.22,.38,.24),n=10);bar7(m,'black',(q*.22,.03,-.2),(q*.22,.10,-.2),.012)
    for i,(y,z,r) in enumerate(((.17,.02,.065),(.17,-.12,.06),(.28,-.05,.055))):bar7(m,'bark',(-.33+.02*i,y,z),(.33,y+.01,z+.02),r,n=9);[cy(m,'oak',r*.9,.004,(0,0,0),n=9) if 0 else None]
    [X(m,'glow',.16,.13,.12,(x,.17,.0),(1.,.55,.18),r=.03) for x in(-.18,.0,.18)]
    bar7(m,'black',(-.36,.70,-.05),(.36,.70,-.05),.010);T(m,'black',[(.12,.70,-.05),(.12,.62,-.05),(.135,.58,-.05),(.15,.60,-.05)],.005,6,k=6)
    return m
def wcot():   # posts, a web of cord, a straw tick and a wool blanket
    m=M();W,L_=.92,1.98
    for x in(-W/2,W/2):
        for z,h in((-L_/2,.88),(L_/2,.52)):X(m,'pine',.065,h,.065,(x,h/2,z),PN5,r=.010)
        X(m,'pine',.04,.13,L_-.05,(x,.33,0),PN5,r=.006)
    for z,y in((-L_/2,.33),(L_/2,.33),(-L_/2,.62),(-L_/2,.79)):X(m,'pine',W-.05,.11,.032,(0,y,z),PN5,r=.006)
    m.merge(_bx5(W-.06,.15,L_-.09,'linen',(.90,.86,.76)),(0,.40,0))
    q=_bx5(W+.03,.05,1.34,'wool',(1,1,1));m.merge(q,(0,.535,.27));[X(m,'wool',.022,.26,1.34,(s*(W/2+.036),.42,.27),r=.008) for s in(-1,1)];X(m,'wool',W+.05,.012,.09,(0,.565,-.28),(.86,.80,.66),r=.004);X(m,'wool',W+.05,.012,.09,(0,.565,.72),(.86,.80,.66),r=.004)
    m.merge(_bx5(.62,.12,.38,'cotton',(.95,.93,.88),.05),(0,.60,-.74));return m
def _bx5(w,h,d,mat,C,r=.022):o=M();X(o,mat,w,h,d,(0,0,0),C,r=r,seg=.08);return o
def wdsk():   # small slope-top desk on four legs, painted
    m=M();W,D_=.78,.58
    for x in(-1,1):
        for z in(-1,1):X(m,'gloss',.045,.72,.045,(x*(W/2-.04),.36,z*(D_/2-.04)),r=.006)
        X(m,'gloss',.03,.05,D_-.12,(x*(W/2-.04),.16,0));o=M();P=[(-D_/2,0),(D_/2,0),(D_/2,.09),(-D_/2+.14,.21),(-D_/2,.21)];upr(o,'gloss',np.array([(a,b) for a,b in P]),0,.022,(1,1,1),.002);m.merge(o,(x*(W/2-.011),.70,0),ry=-pi/2)
    X(m,'gloss',W,.02,D_,(0,.71,0));X(m,'gloss',W,.20,.02,(0,.80,-D_/2+.01));X(m,'gloss',W,.085,.02,(0,.745,D_/2-.01));X(m,'gloss',W+.03,.02,.17,(0,.915,-D_/2+.075));a=np.arctan2(.12,.44);X(m,'gloss',W+.03,.02,.47,(0,.86,.075),rx=a);X(m,'gloss',W-.1,.016,.02,(0,.822,.285),rx=a)
    cy(m,'brass',.012,.006,(0,.74,D_/2),n=12);return m
def wtab():
    m=M();[X(m,'pine',.155,.028,.80,(-.31+.157*i,.735,0),PN5,r=.005) for i in range(5)]
    for x in(-1,1):
        for z in(-1,1):X(m,'pine',.055,.72,.055,(x*.32,.36,z*.32),PN5,r=.008)
        X(m,'pine',.022,.09,.60,(x*.32,.67,0),PN5);X(m,'pine',.022,.04,.60,(x*.32,.18,0),PN5)
    [X(m,'pine',.60,.09,.022,(0,.67,z*.32),PN5) for z in(-1,1)];return m
def wflu():m=M();bar7(m,'walnut',(-.32,.012,0),(.32,.012,0),.0115,(.62,.40,.24),12);[cy(m,'cream',.0135,.004,(0,0,0),n=12) if 0 else bar7(m,'cream',(x-.006,.012,0),(x+.006,.012,0),.0135,n=12) for x in(-.31,-.13,.10,.26)];[S(m,'black',.0045,(x,.0232,0),sy=.25,n=8) for x in(-.22,-.05,-.02,.02,.05,.15,.18)];return m
def wbea():   # a mounded row with poles tied at the top and beans climbing them
    m=M();n=6;L_=3.0;u,v,F=grid(26,10);x=-L_/2-.1+u*(L_+.2);z=(v-.5)*.80;y=.15*np.cos(np.pi*(v-.5))**1.2+.012*np.sin(u*47+v*9)+.004;smooth(m,'soil',np.stack([x,y,z],1),F,np.stack([u*4,v],1)) if 0 else None
    P=[(a,b) for a,b in((-.40,0),(-.26,.10),(-.10,.15),(.10,.15),(.26,.10),(.40,0))];o=M();upr(o,'soil',np.array(P),0,L_+.2,(1,1,1),.01);m.merge(o,(-L_/2-.1,0,0),ry=pi/2);R_=np.random.RandomState(5)
    for i in range(n):
        x=-L_/2+.25+(L_-.5)*i/(n-1)
        for s in(-1,1):
            a,b=(x,.10,s*.24),(x,1.86,-s*.05);bar7(m,'bark',a,b,.011,n=6)
            for k in range(13):
                t=.08+.86*k/13;c=[a[j]+(b[j]-a[j])*t for j in range(3)];w=R_.uniform(0,6.28);leaf(m,(c[0]+.02*np.cos(w),c[1],c[2]+.02*np.sin(w)),w,.35,R_.uniform(.13,.19),.10,(.30+.08*R_.rand(),.46+.08*R_.rand(),.20),nt=4,ns=2)
                if k%4==2:bar7(m,'matte',(c[0]+.05*np.cos(w+1),c[1],c[2]+.05*np.sin(w+1)),(c[0]+.06*np.cos(w+1),c[1]-.13,c[2]+.06*np.sin(w+1)),.006,(.42,.58,.24),5)
    bar7(m,'bark',(-L_/2+.1,1.80,0),(L_/2-.1,1.80,0),.012,n=6);return m
def wpeg():   # a board with pegs, a coat and a satchel on it
    m=M();X(m,'pine',.92,.10,.022,(0,0,.011),PN5,r=.006);[bar7(m,'pine',(x,0,.02),(x,.025,.10),.011,PN5) for x in(-.36,-.12,.12,.36)];X(m,'pine',.98,.02,.13,(0,.06,.065),PN5,r=.005);return m
GN5=['#4f6b52','#2f4a66','#7a3b30','#efe8d8','#2c2c2a']
add12('Cabin','Heating and cooling',[('wd_hrt','Brick hearth with a plain shelf','fireplace chimney logs andirons cabin woods cottage',whrt)])
add12('Cabin','Beds',[('wd_cot','Plain pine cot with a wool blanket','single bed cabin woods simple',wcot,['#5f6f58','#7a3b30','#34465c','#8a8172','#efe6d4'])])
add12('Cabin','Tables',[('wd_dsk','Small slope-top writing desk','cabin school desk painted green',wdsk,GN5),('wd_tab','Small pine table','cabin kitchen dining plain square',wtab)])
add12('Cabin','Little things',[('wd_flu','Wooden flute','music instrument cabin',wflu)],'d')
add12('Cabin','Garden',[('wd_bea','Row of climbing beans','vegetable garden poles yard farm',wbea)])
add12('Cabin','Storage',[('wd_peg','Peg rail with a narrow shelf','coat hooks hall cabin',wpeg)],'w')
LAMP.update(wd_hrt=(0,1.2))
KIT2+=KIT12[K85:]
