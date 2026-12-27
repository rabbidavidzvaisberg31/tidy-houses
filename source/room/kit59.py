"""For the coral-stone town house of the Swahili coast: niches, a tall carved bed, corded chairs and beds, a studded chest, coffee on coals, a dhow, a bao board, palm mats, spices (kit2's namespace, after kit58). Our own designs of everyday things of the coast."""
K59=len(KIT12);EB,BON,LMW,CRD,PLM=(.115,.075,.055),(.86,.80,.66),(.86,.84,.78),(.72,.60,.40),(.80,.67,.42);INK,MAD,TUR=(.06,.11,.26),(.46,.07,.08),(.10,.33,.33)
def pb9(m,mat,w,h,d,x,y,z,C=(1,1,1),r=0,under=False):   # a plain box, no eased edges and nothing below
    P=[];G=[];N=[]
    for ax,sg in((0,1),(0,-1),(1,1),(2,1),(2,-1))+(((1,-1),) if under else ()):
        u,v=[(1,2),(2,0),(0,1)][ax];hh=np.array([w/2,h/2,d/2]);k=len(P)
        for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):q=np.zeros(3);q[ax]=sg*hh[ax];q[u]=a*hh[u];q[v]=b*hh[v];P.append(q+(x,y,z));n=np.zeros(3);n[ax]=sg;N.append(n)
        G+=[[k,k+1,k+2],[k,k+2,k+3]] if sg>0 else [[k,k+2,k+1],[k,k+3,k+2]]
    P=np.array(P);m.add(mat,P,np.array(G),P[:,[0,2]] if h<max(w,d) else P[:,:2],C,np.array(N))
def lob9(a,b,y1,rise):   # the three-curved arch of the coast
    c=(a+b)/2;r=(b-a)/2;y0=y1-rise
    def f(u):
        t=min(1,abs(u-c)/r);return y0+rise*(np.sqrt(max(0,1-(t/.52)**2))*.42+.58 if t<.52 else .58*np.sqrt(max(0,1-((t-.52)/.48)**2)))
    return f
def nich9(W,H,D,cols,rows,mat='matte'):   # a plaster wall of niches; things can stand in every one
    m=M();b0(m,mat,W,H,.02,0,H/2,-D/2+.01,[q*.80 for q in LMW]);mg=.10;cw=(W-2*mg)/cols;ys=[0]+list(np.cumsum(rows));F_=.035
    for i in range(cols+1):pb9(m,mat,.055,H,D,-W/2+mg+cw*i,H/2,0,LMW)
    for e in(-1,1):b0(m,mat,mg-.02,H,D+.02,e*(W/2-mg/2+.01),H/2,0,LMW,r=.006)
    for y in ys:pb9(m,mat,W,.055,D+.012,0,y+.0275,0,LMW)
    b0(m,mat,W+.10,.09,D+.06,0,H-.045,.0,LMW,r=.012);b0(m,mat,W+.05,.05,D+.03,0,H-.115,.0,LMW,r=.008)
    for j,h in enumerate(rows):
        for i in range(cols):
            x0,x1=-W/2+mg+cw*i+.0275,-W/2+mg+cw*(i+1)-.0275;y1=ys[j]+h;f=lob9(x0,x1,y1-.035,min(.16,h*.42));xs=np.linspace(x0,x1,17);z=D/2-.012
            for z_,nz in((z,1.),):
                P=[];G=[]
                for k,u in enumerate(xs):P+=[(u,f(u),z_),(u,y1+.0,z_)]
                for k in range(16):G+=[[2*k,2*k+2,2*k+3],[2*k,2*k+3,2*k+1]]
                m.add(mat,np.array(P),np.array(G),np.array(P)[:,:2],LMW,np.tile((0,0,1.),(len(P),1)))
            P=[];G=[];N=[]
            for k,u in enumerate(xs):du=1e-3;s_=(f(min(x1,u+du))-f(max(x0,u-du)))/(2*du);n_=np.array([s_,-1.,0]);n_/=np.linalg.norm(n_);P+=[(u,f(u),z),(u,f(u),z-.05)];N+=[n_,n_]
            for k in range(16):G+=[[2*k,2*k+1,2*k+3],[2*k,2*k+3,2*k+2]]
            m.add(mat,np.array(P),np.array(G),np.array(P)[:,:2],LMW,np.array(N))
            if h>.34:   # a little carved star at each side of the arch
                for e in(-1,1):o=M();[fan7(o,mat,[(.030*np.cos(t+r_),.030*np.sin(t+r_)) for t in np.arange(4)*pi/2],0,.007+.001*(r_>0),LMW) for r_ in(0,pi/4)];m.merge(o,((x0+x1)/2+e*(x1-x0)*.40,y1-.045,z))
    return m
def sw_nic():return nich9(2.40,2.34,.30,5,[.55,.45,.45,.45,.34])
def sw_nc2():
    m=nich9(1.10,1.02,.22,3,[.36,.34,.23]);o=M();o.merge(m,(0,-.51,.11));return o
def sw_bar():   # bench of plastered stone with a rounded edge
    m=M();b0(m,'matte',1.70,.40,.52,0,.20,0,LMW,r=.02);b0(m,'matte',1.76,.07,.58,0,.435,.0,LMW,r=.03);b0(m,'matte',.30,.24,.50,-.70,.56,0,LMW,r=.05);[b0(m,'matte',.34,.012,.012,x,.20,.263,[q*.86 for q in LMW],r=.004) for x in(-.55,0,.55)];mt=M();BW(mt,'linen',1.30,.04,.46,(0,0,0),TUR,r=.015,puff=.006,seg=.08);[b0(mt,'linen',.035,.012,.462,x,.021,0,CRE,r=.003) for x in(-.60,-.52,.52,.60)];m.merge(mt,(.14,.492,0));return m
def turn9(m,mat,x,z,y0,h,r,C,ban=None):   # turned post: rings, balls and long swells, with painted bands
    q=[(0,0)];n=max(2,round(h/.24))
    for i in range(n):a=h*i/n;l=h/n;q+=[(r*.95,a),(r*.95,a+l*.06),(r*.62,a+l*.12),(r*.90,a+l*.22),(r*1.05,a+l*.38),(r*.80,a+l*.62),(r*.58,a+l*.80),(r*.98,a+l*.88),(r*.70,a+l*.96)]
    L(m,mat,q+[(r*.9,h),(0,h)],(x,y0,z),C,n=9 if r<.03 else 12,sm=1)
    if ban:[ring(m,'matte',r*.98,r*.12,(x,y0+h*i/n+.88*h/n,z),ban[i%len(ban)],n=12,q=4) for i in range(n)]
def cord9(m,x0,x1,z0,z1,y,C=CRD,k=.022,dz=.010):   # a seat or bed of plaited cord
    nx,nz=int((x1-x0)/k),int((z1-z0)/k);pb9(m,'rattan',x1-x0,.008,z1-z0,(x0+x1)/2,y-.006,(z0+z1)/2,[q*.62 for q in C])
    for i in range(nx//2):x=x0+(i+.5)*(x1-x0)/(nx//2);pb9(m,'rattan',k*1.25,.008,z1-z0,x,y,(z0+z1)/2,[q*(.94+.1*(i%2)) for q in C])
    for i in range(nz//2):z=z0+(i+.5)*(z1-z0)/(nz//2);pb9(m,'rattan',x1-x0,.007,k*.8,(x0+x1)/2,y+.0035,z,[q*(1.05-.1*(i%2)) for q in C])
def sw_bed():   # tall bed on turned legs, with a carved head and a cotton canopy, and a stool to climb by
    m=M();W,Lh=1.62,2.10;y=.66
    for sx in(-1,1):
        for sz in(-1,1):turn9(m,'walnut',sx*(W/2-.05),sz*(Lh/2-.05),0,2.18,.050,(1,1,1),(MAD,BON));S(m,'walnut',.045,(sx*(W/2-.05),2.21,sz*(Lh/2-.05)),(1,1,1),n=12)
    for s in(-1,1):b0(m,'walnut',.07,.13,Lh-.12,s*(W/2-.05),y,0,(1,1,1),r=.012);b0(m,'walnut',W-.12,.13,.07,0,y,s*(Lh/2-.05),(1,1,1),r=.012);b0(m,'walnut',.035,.05,Lh-.1,s*(W/2-.05),2.10,0,(1,1,1),r=.01);b0(m,'walnut',W-.1,.05,.035,0,2.10,s*(Lh/2-.05),(1,1,1),r=.01)
    z=-(Lh/2-.05);[b0(m,'walnut',W-.14,.06,.05,0,y_,z,(1,1,1),r=.01) for y_ in(1.02,1.42)]
    for i in range(9):turn9(m,'walnut',-W/2+.16+(W-.32)*i/8,z,1.04,.36,.020,(1,1,1))
    pts=[(-W/2+.07,1.45)]+[(u,1.45+lob9(-W/2+.07,W/2-.07,.26,.24)(u)) for u in np.linspace(-W/2+.07,W/2-.07,31)]+[(W/2-.07,1.45)];fan7(m,'walnut',pts,z-.018,.036,(1,1,1))
    for u,q_,r_ in((0,1.575,.075),(-.30,1.53,.050),(.30,1.53,.050),(-.54,1.50,.034),(.54,1.50,.034)):
        for a in range(8):t=a*pi/4;o=M();S(o,'oak',r_*.32,(0,0,0),(1,1,1),n=5,sy=1.,sx=1.7);m.merge(o,(u+r_*.62*np.cos(t),q_+r_*.62*np.sin(t),z+.020),rz=t)
        S(m,'brass',r_*.24,(u,q_,z+.024),(1,1,1),n=8)
    BW(m,'linen',W-.16,.17,Lh-.16,(0,y+.13,0),CRE,r=.05,puff=.02,seg=.16);BW(m,'linen',W-.12,.05,1.25,(0,y+.225,.33),TUR,r=.022,puff=.012,seg=.14);[b0(m,'linen',W-.115,.054,.05,0,y+.226,z_,CRE,r=.015) for z_ in(-.20,-.08,.80)];[BW(m,'linen',.62,.13,.38,(s*.38,y+.29,-.76),CRE,r=.055,puff=.04,seg=.08) for s in(-1,1)]
    g=15;Uu=np.linspace(-1,1,g);sheet7(m,'linen',[[(a*(W/2-.03),2.135-.045*(1-a*a)*(1-b*b)+0*b,b*(Lh/2-.03)) for b in Uu] for a in Uu],CRE,.004)
    for s in(-1,1):   # the curtain is tied back at the four posts
        for q in(-1,1):A_=np.linspace(0,2*pi,17);sheet7(m,'linen',[[(s*(W/2-.05)+(.030+.055*w)*np.cos(t)*(1+.18*np.sin(6*t)),2.12-1.55*v,q*(Lh/2-.05)+(.030+.055*w)*np.sin(t)*(1+.18*np.sin(6*t))) for t in A_] for v,w in((0,1.2),(.2,.95),(.42,.55),(.50,.42),(.58,.55),(.8,.8),(1,.95))],CRE,.003);ring(m,'linen',.058,.012,(s*(W/2-.05),1.345,q*(Lh/2-.05)),MAD,n=16,q=6)
    st=M();b0(st,'walnut',.42,.03,.26,0,.24,0,(1,1,1),r=.008);[turn9(st,'walnut',x,z_,0,.23,.022,(1,1,1)) for x in(-.17,.17) for z_ in(-.09,.09)];m.merge(st,(W/2+.20,0,.35),ry=pi/2);return m
def sw_bd2():   # low bed of turned legs and plaited cord
    m=M();W,Lh=.95,1.95;[turn9(m,'walnut',sx*(W/2-.05),sz*(Lh/2-.05),0,.50,.045,(1,1,1),(MAD,TUR)) for sx in(-1,1) for sz in(-1,1)]
    for s in(-1,1):cZ(m,'walnut',.030,Lh-.14,s*(W/2-.05),.38,-Lh/2+.07,(1,1,1),n=12);cX(m,'walnut',.030,W-.14,0,.38,s*(Lh/2-.05),(1,1,1),n=12)
    cord9(m,-W/2+.07,W/2-.07,-Lh/2+.07,Lh/2-.07,.405,k=.030);BW(m,'linen',.60,.11,.24,(0,.465,-.76),INK,r=.05,puff=.03,seg=.05);BW(m,'linen',W-.10,.035,.62,(0,.428,.62),INK,r=.015,puff=.008,seg=.07);[b0(m,'linen',W-.095,.038,.028,0,.428,z,CRE,r=.01) for z in(.38,.48,.76,.86)];return m
def sw_chr():   # chair of honor: dark wood, straight lines, panels of cord edged with small bone squares
    m=M();W,D=.66,.60
    for s in(-1,1):b0(m,'gloss',.055,1.22,.055,s*(W/2-.03),.61,-D/2+.03,EB,r=.006);b0(m,'gloss',.055,.66,.055,s*(W/2-.03),.33,D/2-.03,EB,r=.006);b0(m,'gloss',.075,.035,D+.06,s*(W/2-.03),.675,.02,EB,r=.010);[b0(m,'gloss',.03,.045,D-.08,s*(W/2-.03),y,0,EB,r=.005) for y in(.18,.50)];b0(m,'gloss',.06,.06,.06,s*(W/2-.03),1.25,-D/2+.03,EB,r=.012);[b0(m,'gloss',.018,.17,.018,s*(W/2-.03),.585,z,EB,r=.003) for z in(-.16,-.08,0,.08,.16)]
    for z in(-D/2+.03,D/2-.03):b0(m,'gloss',W-.08,.06,.04,0,.43,z,EB,r=.006);b0(m,'gloss',W-.08,.04,.03,0,.18,z,EB,r=.005)
    for s in(-1,1):b0(m,'gloss',.04,.05,D-.08,s*(W/2-.03),.43,0,EB,r=.005)
    cord9(m,-W/2+.06,W/2-.06,-D/2+.06,D/2-.05,.458,k=.020);z=-D/2+.03;[b0(m,'gloss',W-.08,.045,.035,0,y,z,EB,r=.005) for y in(.56,.88,1.17)];[b0(m,'gloss',.03,.62,.03,x,.87,z,EB,r=.004) for x in(-.11,.11)]
    for x0,x1,y0,y1 in((-.27,-.125,.585,.855),(-.095,.095,.585,.855),(.125,.27,.585,.855),(-.27,-.125,.905,1.145),(-.095,.095,.905,1.145),(.125,.27,.905,1.145)):o=M();cord9(o,x0,x1,-y1,-y0,0,k=.018);m.merge(o,(0,0,z),rx=pi/2)
    for x in(-.11,.11):[pb9(m,'gloss',.013,.013,.006,x,.60+.052*i,z+.017,BON,r=.0) for i in range(11)]
    for y in(.56,.88,1.17):[pb9(m,'gloss',.013,.013,.006,-.26+.052*i,y,z+.020,BON,r=.0) for i in range(11)]
    [pb9(m,'gloss',.013,.013,.006,-.26+.052*i,.43,D/2-.008,BON,r=.0) for i in range(11)];o=M();[turn9(o,'gloss',x,0,0,.13,.014,EB) for x in(-.21,-.07,.07,.21)];b0(o,'gloss',W-.10,.035,.035,0,.145,0,EB,r=.006);m.merge(o,(0,1.19,z));b0(m,'gloss',.40,.035,.24,0,.13,.42,EB,r=.008);[b0(m,'gloss',.035,.115,.20,x,.057,.42,EB,r=.004) for x in(-.16,.16)];return m
def sw_chs():   # travelling chest of dark teak with patterns of brass studs, on its own base with drawers
    m=M();W,D=1.18,.56;b0(m,'walnut',W+.06,.09,D+.05,0,.045,0,(1,1,1),r=.012);b0(m,'walnut',W,.56,D,0,.37,0,(1,1,1),r=.010);b0(m,'walnut',W+.05,.07,D+.04,0,.685,0,(1,1,1),r=.016);z=D/2+.002
    for x in(-.38,0,.38):b0(m,'walnut',.35,.12,.016,x,.18,z,(1,1,1),r=.005);S(m,'brass',.014,(x,.18,z+.018),(1,1,1),n=10)
    st=lambda x,y,r=.0085:S(m,'brass',r,(x,y,z+.0005),(1,1,1),n=5,sy=1)
    for x in np.linspace(-W/2+.03,W/2-.03,33):st(x,.27);st(x,.63)
    for y in np.linspace(.295,.605,9):st(-W/2+.03,y);st(W/2-.03,y)
    for cx_ in(-.36,.36):
        for k,(n,r) in enumerate(((1,0),(8,.045),(12,.080),(20,.120))):[st(cx_+r*np.cos(a),.45+r*np.sin(a),.010 if k==0 else .0085) for a in np.arange(n)*2*pi/n]
        for q in(-1,1):
            for p in(-1,1):[st(cx_+q*(.115+.016*i),.45+p*(.10+.012*i)) for i in range(4)]
    b0(m,'brass',.13,.22,.008,0,.47,z+.002,(1,1,1),r=.004);fan7(m,'brass',[(-.05,.56),(.05,.56),(.05,.61),(.03,.665),(0,.69),(-.03,.665),(-.05,.61)],z+.004,.008,(1,1,1));b0(m,'black',.012,.045,.006,0,.45,z+.008,(.05,.05,.05));[b0(m,'brass',.05,.10,.008,s*(W/2-.025),y,z,(1,1,1),r=.003) for s in(-1,1) for y in(.31,.59)]
    for s in(-1,1):T(m,'brass',[(s*(W/2+.005),.50,-.09),(s*(W/2+.035),.46,-.08),(s*(W/2+.045),.43,0),(s*(W/2+.035),.46,.08),(s*(W/2+.005),.50,.09)],.010,7,(1,1,1),k=4)
    return m
def pot9(m,x,y,z,k=1.,q=0):   # tall brass coffee pot with a long curved spout
    o=M();L(o,'brass',[(0,0),(.075,0),(.085,.012),(.088,.05),(.070,.11),(.038,.17),(.034,.20),(.050,.235),(.053,.25),(.0,.25)],(0,0,0),(1,1,1),n=26,sm=2);L(o,'brass',[(.053,.25),(.045,.27),(.022,.295),(.012,.31),(.016,.325),(.008,.345),(0,.352)],(0,0,0),(1,1,1),n=20,sm=2);T(o,'brass',[(.07,.06,0),(.115,.085,0),(.125,.14,0),(.15,.205,0),(.19,.225,0)],.012,9,(1,1,1),k=6);T(o,'brass',[(-.036,.215,0),(-.095,.225,0),(-.115,.17,0),(-.105,.10,0),(-.082,.065,0)],.0085,7,(1,1,1),k=6);[ring(o,'brass',r_,.004,(0,y_,0),(1,1,1),n=24,q=5) for r_,y_ in((.0885,.045),(.040,.165))];m.merge(o,(x,y,z),ry=q,k=k)
def sw_cof():   # coffee kept hot over coals, with small cups on a tray
    m=M();L(m,'brass',[(0,.0),(.095,0),(.10,.012),(.045,.04),(.04,.07),(.085,.10),(.125,.15),(.13,.185),(.118,.185),(.10,.15),(0,.14)],(-.16,0,0),(1,1,1),n=26,sm=0);R=np.random.default_rng(3);[S(m,'black' if i%3 else 'glow',.022,(-.16+.08*np.sqrt(i/18)*np.cos(i*2.4),.165,.08*np.sqrt(i/18)*np.sin(i*2.4)),(.07,.06,.06) if i%3 else (1.,.30,.06),n=6) for i in range(18)];[b0(m,'black',.22,.008,.010,-.16,.188,z,(.1,.1,.1)) for z in(-.045,.045)];pot9(m,-.16,.192,0,1.,.4)
    L(m,'brass',[(0,0),(.165,0),(.185,.018),(.180,.018),(.160,.006),(0,.006)],(.20,0,.06),(1,1,1),n=32)
    for i in range(5):a=i*2*pi/5;x,z=.20+.10*np.cos(a),.06+.10*np.sin(a);L(m,'gloss',[(0,.006),(.016,.006),(.030,.045),(.0275,.045),(.015,.012),(0,.012)],(x,0,z),(.92,.90,.85),n=16);disc5(m,'gloss',.027,x,.041,z,(.07,.035,.02)) if 'disc5' in globals() and 0 else S(m,'gloss',.026,(x,.036,z),(.07,.035,.02),n=10,sy=.12);ring(m,'gloss',.029,.0022,(x,.036,z),TUR,n=16,q=4)
    return m
def sw_lan():   # hanging brass lantern of pierced sheet, eight-sided
    m=M();n=8;P8=lambda r,y,a0=pi/8:[(r*np.cos(a0+i*2*pi/n),y,r*np.sin(a0+i*2*pi/n)) for i in range(n)];T(m,'brass',[(0,0,0),(0,-.55,0)],.005,6,(1,1,1));L(m,'brass',[(0,0),(.055,0),(.05,-.022),(0,-.03)][::-1],(0,0,0),(1,1,1),n=20)
    L(m,'brass',[(0,-.53),(.02,-.55),(.012,-.57),(.055,-.62),(.115,-.67),(.150,-.70),(.158,-.715),(0,-.712)][::-1],(0,0,0),(1,1,1),n=8,sm=0)
    a,b=P8(.150,-.72),P8(.105,-1.06)
    for i in range(n):
        j=(i+1)%n;T(m,'brass',[a[i],b[i]],.006,6,(1,1,1));T(m,'brass',[a[i],a[j]],.006,6,(1,1,1));T(m,'brass',[b[i],b[j]],.006,6,(1,1,1));A_,B_,C_,D_=map(np.array,(a[i],a[j],b[j],b[i]));nn=np.cross(B_-A_,D_-A_);nn/=np.linalg.norm(nn);nn=nn if nn@((A_+C_)/2*[1,0,1])>0 else -nn;F=[[0,1,2],[0,2,3],[0,2,1],[0,3,2]];m.add('shade',np.array([A_,B_,C_,D_])*[.93,1,.93],np.array(F[:2] if np.dot(np.cross(B_-A_,C_-A_),nn)>0 else F[2:]),np.array([(0,0),(1,0),(1,1),(0,1.)]),((1.,.78,.42),(.95,.40,.20),(1.,.78,.42),(.30,.62,.66))[i%4],np.tile(nn,(4,1)))
        c=(A_+B_+C_+D_)/4;u=(B_-A_)/np.linalg.norm(B_-A_);v=np.cross(nn,u);[T(m,'brass',[tuple(c+u*r*np.cos(t)+v*r*np.sin(t)) for t in np.linspace(0,2*pi,9)],.0032,4,(1,1,1),k=1) for r in(.036,)];[T(m,'brass',[tuple(c+u*.036*np.cos(t)+v*.036*np.sin(t)),tuple(c+(u*np.cos(t)*.055+v*np.sin(t)*.15))],.003,4,(1,1,1)) for t in(0,pi/2,pi,3*pi/2)]
    L(m,'brass',[(.108,-1.06),(.09,-1.085),(.03,-1.11),(.022,-1.13),(.03,-1.15),(0,-1.175)][::-1],(0,0,0),(1,1,1),n=8,sm=0);bulb(m,(0,-.88,0),.030) if 0 else S(m,'glow',.030,(0,-.88,0),(1.,.86,.6),n=10);return m
def sw_dho():   # model of a sailing dhow on a stand: raked stem, one great slanting sail
    m=M();Ls=.74;U_=np.linspace(0,1,21);hw=lambda t:.105*np.sin(pi*min(1,.10+.86*t)**.85)**.8 if t<.75 else .105*np.sin(pi*(.10+.86*.75)**.85)**.8*(1-((t-.75)/.25)**2)**.7+.002;sh=lambda t:.105+.07*(1-t)**3+.06*max(0,t-.55)**1.6*4;x_=lambda t,b:(t-.5)*Ls+(.10*b*max(0,(t-.72)/.28)**1.3)-(.03*b*(1-t)**6);kl=lambda t:.03*max(0,(t-.7)/.3)**2
    G=[(0,0),(.42,.10),(.78,.34),(.96,.66),(1,1)]
    H=[[(x_(t,b),kl(t)+(sh(t)-kl(t))*b,s*max(.003,hw(t))*a) for s,(a,b) in[(-1,g) for g in G[::-1]]+[(1,g) for g in G[1:]]] for t in U_];sheet7(m,'walnut',H,(1,1,1),.006);[T(m,'oak',[H[i][j] for i in range(21)],.0045,5,(1,1,1),k=1) for j in(0,8)];[T(m,'matte',[(p[0],p[1],p[2]*1.02) for p in(H[i][j] for i in range(1,20))],.003,4,c,k=1) for j,c in((1,MAD),(7,MAD))]
    b0(m,'walnut',Ls*.62,.004,.15,-.04,.085,0,(.9,.9,.9));fan7(m,'walnut',[(-.05,-.09),(.05,-.09),(.05,.03),(-.05,.03)],0,.001,(1,1,1)) if 0 else None;b0(m,'oak',.12,.05,.13,-.27,.125,0,(1,1,1),r=.006)
    T(m,'oak',[(.02,.05,0),(.09,.62,0)],.0075,8,(1,1,1));a,b,c=np.array([-.30,.80,.012]),np.array([.44,.27,.012]),np.array([-.27,.20,.05]);T(m,'oak',[tuple(a),tuple(b)],.006,7,(1,1,1));g=13;P=[]
    for i in range(g):
        u=i/(g-1);r=[]
        for j in range(g):v=j/(g-1);top=a+(b-a)*(.03+.94*u);bot=c+(b*.98+np.array([-.02,.0,.02])-c)*u;p=top+(bot-top)*v;p=p+np.array([0,0,.075*np.sin(pi*u)**.8*np.sin(pi*min(1,v*.92+.04))]);r.append(tuple(p))
        P.append(r)
    sheet7(m,'linen',P,CRE,.002);[T(m,'black',[p,q],.0014,4,(.25,.2,.15)) for p,q in(((.09,.61,0),(.44,.20,0)),((.09,.61,0),(-.33,.17,.07)),((.09,.61,0),(-.33,.17,-.07)),(tuple(c),(-.30,.17,.03)))]
    for x in(-.17,.17):b0(m,'walnut',.025,.10,.16,x,-.005,0,(1,1,1),r=.005)
    b0(m,'walnut',.52,.022,.19,0,-.066,0,(1,1,1),r=.006);o=M();o.merge(m,(0,.077,0));return o
def sw_bao():   # bao board: four rows of eight pits and a pile of seeds, on a low stand
    m=M();W,D=.86,.40;b0(m,'oak',W,.050,D,0,.235,0,(.80,.68,.58),r=.014);[b0(m,'oak',.05,.21,D-.06,x,.105,0,(.80,.68,.58),r=.012) for x in(-.33,.33)];R=np.random.default_rng(12);y=.2605
    for j in range(4):
        for i in range(8):
            x,z=-.335+.0957*i,-.138+.092*j;q=.030
            if j in(1,2) and i==(4 if j==1 else 3):o=M();b0(o,'black',.058,.001,.058,0,0,0,(.09,.05,.03));[b0(o,'oak',.066 if k%2==0 else .006,.008,.006 if k%2==0 else .066,(0,.031,0,-.031)[k],.002,(.031,0,-.031,0)[k],(.70,.58,.48),r=.001) for k in range(4)];m.merge(o,(x,y,z))
            else:L(m,'black',[(0,0),(.034,0),(.034,.0008),(0,.0008)],(x,y,z),(.10,.055,.035),n=18);ring(m,'oak',.035,.0035,(x,y,z),(.72,.60,.50),n=18,q=4)
            for k in range(int(R.integers(0,5))):a=R.uniform(0,6.3);r=R.uniform(.004,.020);S(m,'gloss',.0068,(x+r*np.cos(a),y+.005,z+r*np.sin(a)),(.36,.37,.35),n=6,sy=.85)
    b0(m,'black',W-.10,.002,.004,0,y,0,(.10,.055,.035));return m
def mat9(W,Lh,cs,seed=2):   # plaited palm mat: strips sewn side by side, each with its own colored steps
    m=M();n=9;w=W/n;R=np.random.default_rng(seed);pb9(m,'rattan',W,.006,Lh,0,.003,0,PLM,r=.001)
    for i in range(n):
        x=-W/2+w*(i+.5);pb9(m,'rattan',.004,.0015,Lh,x+w/2,.0065,0,[q*.72 for q in PLM]);c=cs[i%len(cs)];k=int(round(Lh/(w*1.0)));l=Lh/k
        if i%2==1:
            for j in range(k):
                z=-Lh/2+l*(j+.5);Q=[(x-w*.40,z-l*.18),(x,z-l*.46),(x+w*.40,z-l*.18),(x+w*.40,z+l*.10),(x,z-l*.16),(x-w*.40,z+l*.10)]
                for tri in((0,1,4),(0,4,5),(1,2,3),(1,3,4)):m.add('rattan',np.array([(Q[t][0],.0072,Q[t][1]) for t in tri]),np.array([[0,2,1]]) if 1 else 0,np.array([Q[t] for t in tri]),c,np.tile((0,1.,0),(3,1)))
        elif i%4==2:
            for e in(-1,1):pb9(m,'rattan',w*.10,.0012,Lh-.02,x+e*w*.25,.0066,0,c)
    for s in(-1,1):b0(m,'linen',W+.01,.010,.022,0,.005,s*(Lh/2-.005),MAD,r=.003)
    return m
def sw_mat():return mat9(1.35,2.2,(MAD,TUR,(.22,.10,.26)))
def sw_mt2():return mat9(1.0,1.5,(INK,(.70,.32,.08)),5)
def sw_gra():   # folding stool with an iron tongue for grating coconut
    m=M();b0(m,'oak',.13,.028,.56,0,.20,-.02,(.9,.75,.6),r=.012);o=M();[b0(o,'oak',.10,.026,.44,0,0,0,(.82,.66,.5),r=.008)];m.merge(o,(0,.10,-.13),rx=.50);o=M();b0(o,'oak',.10,.026,.42,0,0,0,(.82,.66,.5),r=.008);m.merge(o,(0,.10,.10),rx=-.50);T(m,'steel',[(0,.205,.24),(0,.225,.32),(0,.262,.39)],.009,6,(.55,.55,.55),k=4);fan7(m,'steel',[(-.012,.255),(.012,.255),(.030,.285),(.022,.300),(.010,.294),(0,.306),(-.010,.294),(-.022,.300),(-.030,.285)],.385,.004,(.75,.75,.75))
    L(m,'rattan',[(0,0),(.10,0),(.15,.03),(.17,.055),(.16,.055),(.13,.025),(0,.012)],(0,0,.44),PLM,n=26);[S(m,'matte',.022,(.08*np.sqrt(i/14)*np.cos(i*2.4),.035+.010*(1-i/14),.44+.08*np.sqrt(i/14)*np.sin(i*2.4)),(.93,.92,.88),n=7,sy=.5) for i in range(14)]
    for x,z,q in((.24,.30,.3),(.27,.12,1.2)):o=M();P=[(.068*np.sin(t),.066-.066*np.cos(t)) for t in np.linspace(0,pi/2+.1,9)];L(o,'matte',P,(0,0,0),(.20,.12,.07),n=20,sm=1);L(o,'matte',[(a*.86,b+.009) for a,b in P][::-1],(0,0,0),(.92,.91,.86),n=20,sm=1);L(o,'matte',[(P[-1][0]*.86,P[-1][1]),(P[-1][0],P[-1][1])][::-1],(0,.0005,0),(.45,.30,.2),n=20);m.merge(o,(x,.0,z),ry=q,rx=.12)
    return m
def sw_spi():   # round tray of spices in small heaps
    m=M();L(m,'rattan',[(0,0),(.24,0),(.27,.03),(.275,.045),(.262,.045),(.235,.012),(0,.010)],(0,0,0),PLM,n=36);ring(m,'rattan',.269,.008,(0,.044,0),MAD,n=36,q=6);R=np.random.default_rng(5)
    for i,(c,k) in enumerate(((((.62,.33,.03)),0),((.35,.10,.03),0),((.30,.20,.11),1),((.13,.07,.045),2),((.50,.40,.20),3),((.60,.12,.03),0),((.28,.24,.14),1))):
        a=i*2*pi/6;r=.155 if i<6 else 0;x,z=r*np.cos(a),r*np.sin(a);L(m,'matte',[(.062,.010),(.050,.022),(.026,.050),(.008,.066),(0,.068)],(x,0,z),c,n=16,sm=2)
        if k:
            for q in range(26):t=q*2.4;d=.058*np.sqrt((q+.5)/26);y=.068-.95*d+.002;o=M();S(o,'matte',.0052 if k!=3 else .0062,(0,0,0),[v*R.uniform(.8,1.3) for v in c],n=5,sx=(1.,1.,2.0,1.6)[k]);m.merge(o,(x+d*np.cos(t),max(.014,y),z+d*np.sin(t)),ry=R.uniform(0,3),rz=R.uniform(-.5,.5))
    for i in range(6):cZ(m,'matte',.006,.12,.0+.012*(i-2.5),.075 if i%2 else .068,-.215+.0*i,(.42,.20,.09),n=7) if 0 else None
    return m
def sw_jar():   # big clay jar of drinking water on a turned stand, with a coconut-shell dipper
    m=M();[turn9(m,'walnut',.20*np.cos(a),.20*np.sin(a),0,.42,.026,(1,1,1)) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)];ring(m,'walnut',.225,.026,(0,.42,0),(1,1,1),n=30,q=8);ring(m,'walnut',.200,.014,(0,.12,0),(1,1,1),n=30,q=6);CL=(.62,.34,.20);L(m,'matte',[(0,.28),(.10,.29),(.19,.36),(.245,.48),(.25,.58),(.21,.70),(.13,.78),(.10,.81),(.105,.85),(.135,.875),(.128,.882),(.095,.86),(0,.85)],(0,0,0),CL,n=36,sm=2)
    for y,c in((.60,(.80,.74,.62)),(.66,(.30,.13,.08))):r=np.interp(y,[.58,.70],[.25,.21]);ring(m,'matte',r+.001,.0045,(0,y,0),c,n=36,q=5)
    [fan7(m,'matte',[(-.02,0),(.02,0),(0,.035)],0,.001,CL) for i in range(0)];L(m,'walnut',[(.145,0),(.15,.014),(.03,.022),(.018,.05),(0,.055)],(0,.882,0),(1,1,1),n=26,sm=0);o=M();L(o,'matte',[(0,0),(.030,.006),(.045,.028),(.046,.045),(.041,.045),(.038,.025),(0,.012)],(0,0,0),(.24,.14,.08),n=18,sm=2);T(o,'oak',[(.040,.035,0),(.20,.07,0),(.30,.10,0)],.007,6,(.9,.75,.6),k=3);m.merge(o,(-.02,.905,.05),ry=.6);return m
def sw_kan():   # printed cotton cloths hung over a rail: a border, dots, and a figure in the middle
    m=M();[turn9(m,'walnut',s*.52,0,0,1.12,.024,(1,1,1)) for s in(-1,1)];[b0(m,'walnut',.05,.045,.40,s*.52,.022,0,(1,1,1),r=.012) for s in(-1,1)];cX(m,'walnut',.017,1.12,0,1.10,0,(1,1,1),n=12);cX(m,'walnut',.013,1.04,0,.30,0,(1,1,1),n=10)
    for k,(c0,c1,c2,x) in enumerate((((.72,.10,.08),(.05,.05,.06),(.92,.88,.78),-.27),((.93,.60,.08),(.36,.05,.20),(.94,.90,.80),.02),((.08,.20,.42),(.92,.86,.70),(.75,.16,.10),.30))):
        w=.27;hg=.80-.05*k;z=.020+.004*k;yt=1.122+.004*k
        for s in(-1,1):b0(m,'linen',w,hg if s>0 else hg*.8,.006,x,yt-(hg if s>0 else hg*.8)/2,s*z,c1,r=.002)
        b0(m,'linen',w,.006,2*z,x,yt,0,c1,r=.002);f=z+.0035;fan7(m,'linen',[(x-w/2+.03,yt-hg+.05),(x+w/2-.03,yt-hg+.05),(x+w/2-.03,yt-.06),(x-w/2+.03,yt-.06)],f,.0008,c0)
        for i in range(7):[fan7(m,'linen',[(x-w/2+.015+.04*i+.008*np.cos(t),y_+.008*np.sin(t)) for t in np.arange(6)*pi/3],f,.0008,c2) for y_ in(yt-hg+.025,yt-.03)]
        for i in range(17):[fan7(m,'linen',[(u+.007*np.cos(t),yt-hg+.05+(hg-.11)*(i+.5)/17+.007*np.sin(t)) for t in np.arange(4)*pi/2],f,.0008,c2) for u in(x-w/2+.015,x+w/2-.015)]
        for j in range(5):
            y=yt-hg+.05+(hg-.11)*(j+.5)/5
            for a in range(6):t=a*pi/3+.5*(j%2);fan7(m,'linen',[(x+.012*np.cos(t),y+.012*np.sin(t)),(x+.034*np.cos(t-.30),y+.034*np.sin(t-.30)),(x+.050*np.cos(t),y+.050*np.sin(t)),(x+.034*np.cos(t+.30),y+.034*np.sin(t+.30))],f+.0008,.0008,(c2,c1)[a%2])
    return m
def sw_plt():   # five blue and white plates set in a plaster panel
    m=M();b0(m,'matte',.92,.92,.03,0,0,.015,LMW,r=.012);[b0(m,'matte',*((.92,.035,.02) if h else (.035,.92,.02)),*((0,s*.44) if h else (s*.44,0)),.036,LMW,r=.006) for h in(0,1) for s in(-1,1)];WH_,BL,B2=(.88,.90,.90),(.05,.12,.42),(.20,.32,.62)
    for x,y,r,k in((0,0,.175,8),(-.27,.27,.115,6),(.27,.27,.115,6),(-.27,-.27,.115,6),(.27,-.27,.115,6)):
        o=M();L(o,'gloss',[(r*.7,.002),(r,.022),(r,.030),(r*.72,.012),(r*.62,.006),(0,.006)],(0,0,0),WH_,n=36,sm=0)
        for a in range(k*2):t=a*pi/k;c,s=np.cos(t),np.sin(t);p=lambda d,e:(d*c-e*s,d*s+e*c);q=[p(r*.76,0),p(r*.84,r*.055),p(r*.93,0),p(r*.84,-r*.055)];y_=lambda d:.0132+(.030-.012)*(d-r*.72)/(r*.28);V=np.array([(q[i][0],y_((.76,.84,.93,.84)[i]*r),q[i][1]) for i in range(4)]);o.add('gloss',V,np.array([[0,2,1],[0,3,2]]) if np.cross(V[2]-V[0],V[1]-V[0])[1]>0 else np.array([[0,1,2],[0,2,3]]),V[:,[0,2]],BL if a%2 else B2,np.tile((0,1.,0),(4,1)))
        for a in range(k):
            t=a*2*pi/k;c,s=np.cos(t),np.sin(t);p=lambda d,e:(d*c-e*s,d*s+e*c);V=np.array([(u,.0072,v) for u,v in(p(r*.10,0),p(r*.32,r*.10),p(r*.52,0),p(r*.32,-r*.10))]);o.add('gloss',V,np.array([[0,2,1],[0,3,2]]) if np.cross(V[2]-V[0],V[1]-V[0])[1]>0 else np.array([[0,1,2],[0,2,3]]),V[:,[0,2]],BL if a%2==0 else B2,np.tile((0,1.,0),(4,1)))
        ring(o,'gloss',r*.62,.0016,(0,.007,0),BL,n=36,q=4);ring(o,'gloss',r*.995,.0025,(0,.029,0),BL,n=36,q=4);S(o,'gloss',r*.08,(0,.006,0),BL,n=8,sy=.2);m.merge(o,(x,y,.030),rx=pi/2);ring(m,'matte',r+.012,.012,(x,y,.034),LMW,n=36,q=6,rx=pi/2)
    return m
_k='swahili lamu zanzibar kenya tanzania africa coast'
_s='Swahili coast'
add12(_s,'Storage',[('sw_nic','Wall of plaster niches','shelves display lime alcoves '+_k,sw_nic,['#ffffff','#e8d8c0','#cfdcd8']),('sw_chs','Chest with brass studs','trunk teak coffer drawers '+_k,sw_chs)])
add12(_s,'Beds',[('sw_bed','Tall carved bed with a cotton canopy','queen four poster turned '+_k,sw_bed),('sw_bd2','Low bed of plaited cord','twin single daybed rope turned legs '+_k,sw_bd2)])
add12(_s,'Seating',[('sw_chr','Chair of honor with a footrest','armchair throne ebony cord inlay '+_k,sw_chr),('sw_bar','White stone porch bench','plaster veranda seat '+_k,sw_bar)])
add12(_s,'Kitchen',[('sw_cof','Brass coffee pot over coals, with cups','serving hospitality '+_k,sw_cof),('sw_gra','Folding stool for grating coconut','grater tool '+_k,sw_gra),('sw_jar','Clay water jar on a stand','pot dipper cool '+_k,sw_jar)])
add12(_s,'Food',[('sw_spi','Tray of spices','cloves cinnamon turmeric cardamom '+_k,sw_spi)])
add12(_s,'Little things',[('sw_dho','Model of a sailing dhow','boat ship lateen sail '+_k,sw_dho),('sw_bao','Bao board with seeds','mancala board game strategy '+_k,sw_bao),('sw_kan','Printed cotton cloths on a rail','fabric textile stand '+_k,sw_kan)])
add12(_s,'Rugs',[('sw_mat','Plaited palm mat','rug runner woven floor '+_k,sw_mat),('sw_mt2','Small plaited palm mat','rug woven floor '+_k,sw_mt2)])
add12(_s,'Wall art',[('sw_nc2','Small panel of niches','shelf display alcoves lime '+_k,sw_nc2,['#ffffff','#e8d8c0','#cfdcd8']),('sw_plt','Blue and white plates set in plaster','porcelain display '+_k,sw_plt)],'w')
add12(_s,'Lamps',[('sw_lan','Brass lantern with colored glass','hanging pendant ceiling lamp '+_k,sw_lan)],'c')
LAMP.update(sw_lan=(-.88,1.1),sw_cof=(.17,.12));KM59={'sw_nic':'matte','sw_nc2':'matte'};KIT2+=KIT12[K59:]
