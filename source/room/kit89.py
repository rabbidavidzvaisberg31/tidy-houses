"""The Bavarian farmhouse's own things: painted cupboard and bed, a zither, pretzels, lidded mugs, a barrel on a stand, a garden table with folding benches, a maypole."""
K89=len(KIT12);_k='bavarian farmhouse alpine german'
_PN=(1.0,.80,.56);_CR=(.93,.89,.80);_RD=(.64,.11,.09);_BL=(.17,.30,.52);_GR=(.20,.34,.17);_OC=(.80,.56,.20);_PW=(.62,.63,.65);_ST=(.62,.60,.56)
def bunch9(m,x,y,z,s=1.):   # a painted vase with a bunch of flowers, about .5 s tall
    plt(m,'matte',[(x-.060*s,y+.12*s),(x-.070*s,y+.06*s),(x-.035*s,y),(x+.035*s,y),(x+.070*s,y+.06*s),(x+.060*s,y+.12*s)],z,.002,_BL)
    for dx,dy,C,r in((0,.40,_RD,.060),(-.11,.30,_OC,.046),(.11,.30,_OC,.046),(-.055,.20,(.86,.80,.72),.034),(.06,.19,_RD,.034)):stem5(m,[(x,y+.12*s),(x+dx*.5*s,y+(.12+dy*.45)*s),(x+dx*s,y+(.10+dy)*s)],z+.001,_GR,.0045*s);flower5(m,x+dx*s,y+(.12+dy)*s,z+.002,r*s,C)
def cup9():   # two-door cupboard, blue boards, cream panels with flowers, a curved top
    m=M();W,H,D=1.30,1.92,.54;w=(1,1,1);b0(m,'white',W,H-.22,D,0,.11+(H-.22)/2,0,w,r=.010);b0(m,'white',W+.08,.11,D+.05,0,.055,0,w,r=.014);b0(m,'white',W+.14,.07,D+.10,0,H-.075,0,w,r=.020)
    R=[(-W/2-.05,0),(W/2+.05,0)]+[((W/2+.05)*np.cos(t),.24*np.sin(t)**.8) for t in np.linspace(0.05,pi-.05,18)];upr(m,'white',R,D/2-.02,.035,w,r=.006,c=(0,H-.045,0));flower5(m,0,H+.075,D/2+.001,.062,_RD);[stem5(m,[(s*.07,H+.07),(s*.20,H+.10),(s*.34,H+.05)],D/2+.002,_GR,.006) for s in(-1,1)];[flower5(m,s*.36,H+.045,D/2+.001,.032,_OC) for s in(-1,1)]
    for s in(-1,1):
        x=s*(W/4-.004);b0(m,'white',W/2-.05,H-.40,.026,x,H/2-.01,D/2+.010,w,r=.006)
        for y,h in((.50,.52),(1.20,.76)):
            b0(m,'card',W/2-.19,h-.06,.006,x,y,D/2+.025,_CR,r=.002);[b0(m,'white',W/2-.15,.026,.016,x,y+q*(h/2-.03),D/2+.028,(.72,.30,.20),r=.005) for q in(-1,1)];[b0(m,'white',.026,h-.05,.016,x+q*(W/4-.085),y,D/2+.028,(.72,.30,.20),r=.005) for q in(-1,1)];bunch9(m,x,y-h*.36,D/2+.0325,.92 if h>.6 else .64)
        S(m,'brass',.014,(s*.045,H/2+.02,D/2+.036),BRS,n=14);b0(m,'brass',.018,.10,.004,s*.045,H/2,D/2+.026,BRS,r=.002)
    return m
def bed9():   # a painted double bed: high curved ends, a red checked feather quilt
    m=M();w=1.62;l=2.05
    def end(z,h,q):
        R=[(-w/2-.05,0),(w/2+.05,0),(w/2+.05,h-.22)]+[((w/2+.02)*np.cos(t),h-.22+.24*np.sin(t)) for t in np.linspace(.08,pi-.08,18)]+[(-w/2-.05,h-.22)];upr(m,'white',R,z,.05,(1,1,1),r=.010,c=(0,.10,0))
        f=z+.054;o=M()
        for s in(-1,0,1):b0(o,'card',.42,h-.50,.006,s*.50,.10+(h-.10)/2+.06,.003,_CR,r=.002);[b0(o,'white',.46,.024,.014,s*.50,.10+(h-.10)/2+.06+k*(h/2-.25),.005,(.72,.30,.20),r=.004) for k in(-1,1)];bunch9(o,s*.50,.10+(h-.10)/2-(h-.50)*.34,.0100,min(1.,(h-.50)/.66))
        flower5(o,0,h+.02,.002,.055,_RD)
        m.merge(o,(0,0,f))
        for s in(-1,1):cy(m,'white',.045,h-.08,(s*(w/2+.05),0,z+.025),(.72,.30,.20),n=18);S(m,'white',.055,(s*(w/2+.05),h-.04,z+.025),(.72,.30,.20),n=18)
    end(-l/2-.03,1.36,1);end(l/2-.02,.78,1)
    for s in(-1,1):b0(m,'white',.035,.26,l,s*(w/2+.02),.34,0,(1,1,1),r=.008)
    b0(m,'linen',w-.03,.24,l-.08,0,.46,0,(.95,.93,.88),r=.05,seg=.08)
    P=[];n=30;k=22   # the quilt, thick and soft
    U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,k));hgt=.16*(1-np.abs(U)**8)*(1-np.abs(2*V-1)**10)+.018*np.sin(U*7+1)*np.sin(V*9);X_=U*(w/2+.02);Z_=-.42+V*(l/2+.38);Y_=.575+hgt-.05*(np.abs(U)>.985);P=np.stack([X_,Y_,Z_],-1).reshape(-1,3);F=np.array([[i*n+j,(i+1)*n+j,i*n+j+1] for i in range(k-1) for j in range(n-1)]+[[i*n+j+1,(i+1)*n+j,(i+1)*n+j+1] for i in range(k-1) for j in range(n-1)]);m.add('gingham' if False else 'linen',P,F,P[:,[0,2]],(.80,.22,.18))
    for s in(-1,1):o=M();b0(o,'linen',.62,.17,.42,0,0,0,(.97,.95,.91),r=.080,seg=.05);m.merge(o,(s*.38,.68,-.74),rx=.24)
    return m
def zit9():   # a zither on its table: strings over a black-edged board, the curved side away from the player
    m=M();b0(m,'oak',.92,.030,.52,0,.735,0,(.62,.40,.25),r=.010)
    for x in(-.40,.40):
        for z in(-.20,.20):o=M();L(o,'oak',[(0,0),(.022,0),(.026,.10),(.018,.30),(.030,.52),(.026,.70),(.030,.722),(0,.722)],(0,0,0),(.56,.35,.21),n=14);m.merge(o,(x,0,z))
    b0(m,'oak',.80,.07,.40,0,.690,0,(.56,.35,.21),r=.008)
    y=.752;Q=[(-.33,.14),(.24,.14),(.34,.06),(.34,-.04),(.20,-.07),(.04,-.145),(-.14,-.165),(-.33,-.12)];slab(m,'gloss',ccw([(a,-b) for a,b in Q]) if False else np.array(Q),y,.034,(.70,.42,.20),.006);slab(m,'gloss',np.array([(-.30,.125),(.22,.125),(.22,.060),(-.30,.060)]),y+.034,.004,(.10,.07,.05),.001)
    disc=lambda x,z,r,C:cy(m,'matte',r,.0016,(x,y+.0345,z),C,n=26);disc(-.02,-.035,.046,(.07,.05,.04));disc(-.02,-.035,.0,(0,0,0)) if 0 else None
    for i in range(5):K.tube(m,'brass',np.array([(-.315,y+.043,.118-.012*i),(.30,y+.043,.118-.012*i)]),.0009,3,_PW)
    for i in range(16):z=.045-.0112*i;K.tube(m,'brass',np.array([(-.315,y+.041,z),(.30-.012*max(0,i-6),y+.041,z*.86)]),.0008,3,_BR if '_BR' in globals() else BRS)
    for i in range(12):b0(m,'brass',.002,.003,.064,-.26+.040*i*(1-.018*i),y+.039,.0925,BRS,r=.0005)
    b0(m,'oak',.014,.012,.27,-.318,y+.040,-.015,(.30,.18,.10),r=.003);[cy(m,'steel',.0028,.016,(.318-.010*(i%2),y+.034,.11-.0125*i),_PW,n=8) for i in range(13)]
    return m
def prz1(m,x,y,z,s,ry=0,rx=0):   # one pretzel: a rope of dough crossed over itself, coarse salt on top
    o=M();t=np.linspace(0,1,44);P=[]
    K_=[(-.050,-.052),(-.012,-.010),(.030,.030),(.072,.034),(.088,-.004),(.066,-.050),(.030,-.072),(0,-.078),(-.030,-.072),(-.066,-.050),(-.088,-.004),(-.072,.034),(-.030,.030),(.012,-.010),(.050,-.052)]
    Y_=[.016,.022,.018,.012,.012,.012,.014,.016,.014,.012,.012,.012,.018,.032,.022]
    q=np.array([(a,h,b) for (a,b),h in zip(K_,Y_)]);e=np.linspace(0,len(q)-1,45);i0=np.clip(e.astype(int),0,len(q)-2);f=(e-i0)[:,None];g_=np.gradient(q,axis=0);p0,p1,g0,g1=q[i0],q[i0+1],g_[i0],g_[i0+1];K.tube(o,'matte',(2*f**3-3*f**2+1)*p0+(f**3-2*f**2+f)*g0+(3*f**2-2*f**3)*p1+(f**3-f**2)*g1,.0125,8,(.50,.24,.09));S(o,'matte',.0125,tuple(q[0]),(.50,.24,.09),n=8);S(o,'matte',.0125,tuple(q[-1]),(.50,.24,.09),n=8)
    r=np.random.default_rng(3)
    for i in range(16):a,b=K_[3+i%9];b0(o,'matte',.004,.003,.004,a+r.uniform(-.008,.008),.0255,b+r.uniform(-.008,.008),(.96,.95,.92),r=.001)
    m.merge(o,(x,y,z),ry=ry,rx=rx)
def prz9():   # a wooden stand with pretzels hung on its pegs, and two on the foot
    m=M();w=(.70,.48,.30);L(m,'oak',[(0,0),(.150,0),(.155,.010),(.150,.022),(0,.022)],(0,0,0),w,n=40);cy(m,'oak',.011,.42,(0,.02,0),w,n=16);S(m,'oak',.020,(0,.45,0),w,n=16)
    for i in range(4):
        a=i*pi/2+.3;y=.38 if i%2==0 else .27;d=np.array([np.sin(a),0,np.cos(a)]);T(m,'oak',[(0,y,0),tuple(d*.05+[0,y+.004,0]),tuple(d*.105+[0,y+.022,0])],.0055,6,w,k=8);prz1(m,*(d*.075+[0,y-.062,0]),1,ry=a,rx=pi/2)
    prz1(m,.07,.022,.05,1,ry=.6);prz1(m,-.06,.022,-.07,1,ry=2.3);return m
def mug9():   # a gray stoneware mug with a blue painted band and a pewter lid
    m=M();L(m,'ceramic',[(0,0),(.050,0),(.054,.008),(.050,.020),(.053,.060),(.052,.120),(.047,.150),(.046,.158),(.042,.158),(.040,.020),(0,.018)],(0,0,0),_ST,n=34)
    for y,r,h in((.026,.0515,.006),(.134,.0508,.006)):L(m,'ceramic',[(r-.001,y),(r+.0012,y),(r+.0012,y+h),(r-.001,y+h)],(0,0,0),_BL,n=34)
    for i in range(7):a=i*2*pi/7;o=M();flower5(o,0,0,0,.017,_BL,mat='ceramic');m.merge(o,(.0555*np.sin(a),.082,.0555*np.cos(a)),ry=a)
    T(m,'ceramic',[(.050,.132,0),(.082,.128,0),(.092,.092,0),(.080,.050,0),(.052,.040,0)],.0075,14,_ST,k=10)
    L(m,'steel',[(0,.160),(.048,.160),(.049,.165),(.034,.176),(.014,.186),(.007,.194),(.010,.202),(0,.208)],(0,0,0),_PW,n=30);T(m,'steel',[(.046,.163,0),(.060,.168,0),(.062,.150,0)],.004,6,_PW,k=6);T(m,'steel',[(.058,.166,0),(.064,.184,0),(.056,.196,0)],.0045,6,_PW,k=6);return m
def keg9():   # a small oak barrel on a cradle, with a wooden tap
    m=M();o=M();w=(.66,.45,.28);n=28;L_=.62;prof=lambda u:.185+.050*np.cos(u*pi/2)**1.0
    U=np.linspace(-1,1,13);P=[(0,-L_/2+.018)]+[(prof(-1)-.014,-L_/2+.018),(prof(-1)-.014,-L_/2)]+[(prof(u),u*L_/2) for u in U]+[(prof(1)-.014,L_/2),(prof(1)-.014,L_/2-.018),(0,L_/2-.018)];L(o,'oak',P,(0,0,0),w,n=n)
    for u in(-.90,-.52,.52,.90):r=prof(u)+.002;L(o,'steel',[(r-.004,u*L_/2-.016),(r+.0025,u*L_/2-.016),(r+.0025,u*L_/2+.016),(r-.004,u*L_/2+.016)],(0,0,0),(.24,.24,.25),n=n)
    m.merge(o,(0,.50,0),rx=pi/2)
    for z in(-.19,.19):b0(m,'oak',.50,.09,.05,0,.245,z,w,r=.008);[b0(m,'oak',.10,.10,.05,s*.18,.325,z,w,r=.010) for s in(-1,1)];[b0(m,'oak',.055,.21,.05,s*.21,.105,z,w,r=.006) for s in(-1,1)]
    for s in(-1,1):b0(m,'oak',.045,.045,.36,s*.21,.10,0,w,r=.006)
    o=M();cy(o,'oak',.013,.10,(0,0,0),(.52,.33,.18),n=14);m.merge(o,(0,.375,.29),rx=pi/2);cy(m,'oak',.016,.055,(0,.365,.365),(.52,.33,.18),n=14);b0(m,'oak',.060,.014,.014,0,.425,.365,(.52,.33,.18),r=.004);return m
def gar9():   # a long folding table and two benches, as in a beer garden
    m=M();w=(1,1,1);wd=(.86,.52,.22);ir=(.14,.24,.17)
    for x,y,W in((0,.77,.50),(-.66,.47,.25),(.66,.47,.25)):
        n=2 if W<.3 else 4
        for i in range(n):b0(m,'oak',W/n-.004,.028,2.20,x-W/2+W/n*(i+.5),y-.014,0,wd,r=.005,seg=.3)
        for z in(-.80,.80):
            b0(m,'enamel',W-.05,.030,.030,x,y-.045,z,ir,r=.004)
            for s in(-1,1):T(m,'enamel',[(x+s*(W/2-.05),y-.04,z),(x+s*(W/2-.03),.02,z)],.013,3,ir,k=8)
            T(m,'enamel',[(x-(W/2-.035),.10,z),(x+(W/2-.035),.10,z)],.010,3,ir,k=6);T(m,'enamel',[(x,y-.05,z*.55),(x,.12,z)],.008,3,ir,k=6)
    return m
def may9():   # a tall pole wound with blue and white, wreaths, and small painted boards for the village trades
    m=M();H=8.6;n=26;k=64;P=[];C=[]
    y=np.linspace(0,1,k);r=.105-.045*y
    for a0,c in((0,(.93,.93,.91)),(1,(.24,.46,.74))):   # two ribbons side by side, winding up together
        V=[];N=[];q=8
        for i in range(k):
            for j in range(q+1):t=a0*pi+pi*j/q+y[i]*H*1.5;V.append((r[i]*np.cos(t),.30+y[i]*(H-.3),r[i]*np.sin(t)));N.append((np.cos(t),0,np.sin(t)))
        F=[f for i in range(k-1) for j in range(q) for f in((i*(q+1)+j,(i+1)*(q+1)+j,i*(q+1)+j+1),(i*(q+1)+j+1,(i+1)*(q+1)+j,(i+1)*(q+1)+j+1))];V=np.array(V);m.add('white',V,np.array(F),V[:,[0,1]],c,np.array(N))
    b0(m,'oak',.42,.55,.10,0,.275,.13,(.45,.30,.20),r=.02);b0(m,'oak',.42,.55,.10,0,.275,-.13,(.45,.30,.20),r=.02);L(m,'stonef',[(0,0),(.46,0),(.46,.16),(.40,.20),(0,.20)],(0,0,0),(.8,.78,.74),n=20)
    S(m,'brass',.075,(0,H+.05,0),BRS,n=16)
    def wreath(y_,R,b):
        o=M();G_=(.14,.27,.11);T(o,'matte',[(R*np.cos(t),0,R*np.sin(t)) for t in np.linspace(0,2*pi,26)],.050,30,G_,k=5)
        for i in range(int(R*18)):t=i*2*pi/int(R*18);S(o,'matte',.066,(R*np.cos(t),.028*(1 if i%2 else -1),R*np.sin(t)),((.18,.34,.14),(.11,.23,.09))[i%2],n=5)
        for i in range(4):t=i*pi/2+.4;T(o,'matte',[(R*np.cos(t),0,R*np.sin(t)),(.05*np.cos(t),R*.9,.05*np.sin(t))],.008,3,(.9,.9,.88),k=4)
        for i in range(8):t=i*pi/4;c=((.93,.93,.91),(.24,.46,.74))[i%2];b0(o,'matte',.05,.34,.006,R*np.cos(t)*1.12,-.18,R*np.sin(t)*1.12,c,r=.002,ry=-t+pi/2)
        m.merge(o,(0,y_,0))
    wreath(7.3,.34,1);wreath(5.75,.56,1)
    IC=[('saw',_OC),('pot',_RD),('key',_BL),('loaf',(.62,.34,.14)),('boot',(.34,.20,.12)),('hammer',(.40,.40,.42))]
    for i in range(3):   # crossbars with a small board at each end
        y_=4.75-.80*i;b0(m,'oak',1.62,.06,.05,0,y_-.03,.0,(.45,.30,.20),r=.008)
        for s in(-1,1):
            x=s*.58;b0(m,'white',.44,.46,.024,x,y_+.24,0,(.95,.94,.90),r=.006);b0(m,'white',.50,.04,.05,x,y_+.485,0,(.24,.46,.74),r=.008)
            nm,c=IC[i*2+(s>0)]
            for f in(1,-1):
                o=M();z=.013
                if nm=='saw':plt(o,'matte',[(-.15,-.02),(.10,.05),(.10,-.05),(-.15,-.04)],z,.004,(.60,.61,.63));plt(o,'matte',[(.09,-.06),(.16,-.05),(.16,.05),(.09,.06)],z,.006,c)
                if nm=='pot':plt(o,'matte',[(-.09,.09),(-.11,-.01),(-.06,-.11),(.06,-.11),(.11,-.01),(.09,.09)],z,.005,c)
                if nm=='key':disc5(o,'matte',-.09,0,z+.004,.055,c);disc5(o,'matte',-.09,0,z+.006,.024,(.95,.94,.90));plt(o,'matte',[(-.04,-.012),(.14,-.012),(.14,.012),(-.04,.012)],z,.004,c);plt(o,'matte',[(.09,-.05),(.13,-.05),(.13,0),(.09,0)],z,.004,c)
                if nm=='loaf':plt(o,'matte',[(.15*np.cos(t),.085*np.sin(t)) for t in np.linspace(0,2*pi,20)[:-1]],z,.005,c);[plt(o,'matte',[(q-.006,-.05),(q+.006,-.05),(q+.03,.05),(q+.018,.05)],z+.004,.003,(.86,.66,.40)) for q in(-.07,0,.05)]
                if nm=='boot':plt(o,'matte',[(-.08,.12),(-.09,-.11),(.12,-.11),(.12,-.06),(.02,-.03),(.01,.12)],z,.005,c)
                if nm=='hammer':plt(o,'matte',[(-.11,.05),(.08,.05),(.11,.09),(-.11,.10)],z,.005,c);plt(o,'matte',[(-.018,-.13),(.018,-.13),(.018,.06),(-.018,.06)],z,.004,(.60,.38,.20))
                m.merge(o,(x,y_+.23,0),ry=0 if f>0 else pi)
    return m
_s='Bavarian';_f=['#ffffff','#4f7088','#56744f','#8f4a36','#caa35a','#e8dfca']
add12(_s,'Storage',[('by_cup','Cupboard painted with flowers','wardrobe armoire folk painted closet '+_k,cup9,['#4f7088','#56744f','#8f4a36','#caa35a','#e8dfca'])])
add12(_s,'Beds',[('by_bed','Painted bed with a thick quilt','double folk painted feather '+_k,bed9,['#4f7088','#56744f','#8f4a36','#caa35a','#e8dfca'])])
add12(_s,'Music',[('by_zit','Zither on a small table','strings instrument folk music '+_k,zit9,None)])
add12(_s,'Little things',[('by_prz','Pretzels on a wooden stand','bread bakery food snack salt '+_k,prz9,None),('by_mug','Stoneware mug with a pewter lid','stein drink cup '+_k,mug9,['#ffffff','#d9c7a0','#9fb4c4'])],'d')
add12(_s,'Little things',[('by_keg','Oak barrel on a stand','keg cellar cider tap '+_k,keg9,None)])
add12(_s,'Seating',[('by_gar','Long garden table with folding benches','outdoor picnic party beer garden '+_k,gar9,['#ffffff','#7a9a6a','#b06a4a'])])
add12(_s,'Little things',[('by_may','Maypole with wreaths and trade signs','spring village yard outdoor pole '+_k,may9,None)])
KIT2+=KIT12[K89:]
