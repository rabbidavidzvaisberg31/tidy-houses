"""For the Swiss chalet: a green tiled stove, a corner bench, carved chairs, bells, a kettle for cheese (kit2's namespace, after kit54). Our own designs in the manner of the region."""
PI5=(1.16,1.08,.92);PD5=(.62,.46,.34);HON=(1.0,.80,.56);REDC=(.62,.09,.07);CRE=(.93,.89,.80);IRN=(.10,.10,.105);COP=(1.05,.62,.42);BRS=(1.0,.80,.42)
heart5=lambda cx_,cy_,s:[(cx_+s*.0625*16*np.sin(t)**3/1.0*.5,cy_+s*.0625*.5*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))) for t in np.linspace(0,2*pi,30)[:-1]]
def disc5(m,mat,x,y,z,r,C,n=14):   # a flat round spot of paint facing the front
    a=np.arange(n)*2*pi/n;V=np.array([(x,y,z)]+[(x+r*np.cos(t),y+r*np.sin(t),z) for t in a]);m.add(mat,V,np.array([[0,i+1,(i+1)%n+1] for i in range(n)]),V[:,:2],C,np.tile((0,0,1.),(n+1,1)))
def flower5(m,x,y,z,r,C,n=6,mat='matte'):   # a painted flower, flat on a panel
    for i in range(n):a=2*pi*i/n;disc5(m,mat,x+r*.55*np.cos(a),y+r*.55*np.sin(a),z+.0006+.0001*i,r*.42,C)
    disc5(m,mat,x,y,z+.0016,r*.30,(.86,.66,.16))
def stem5(m,p,z,C=(.16,.30,.14),r=.004):T(m,'matte',[(x,y,z) for x,y in p],r,4,C,k=3)
def ch_stv():   # a stove built of glazed tiles, with a warm bench round two sides
    m=M();b0(m,'stonef',1.10,.10,1.00,0,.05,0,(.92,.90,.86),r=.012);G5=(1,1,1);W,D=.98,.88
    def tier(w,d,y0,ny,s):   # rows of square tiles with a raised middle, on all four sides
        b0(m,'gloss',w-.02,ny*s,d-.02,0,y0+ny*s/2,0,(.80,.80,.80),r=.004)
        for sd,L_,at,ry in((0,w,d/2,0),(1,d,w/2,pi/2),(2,w,-d/2,pi),(3,d,-w/2,-pi/2)):
            n=round(L_/s);u=L_/n;o=M()
            for i in range(n):
                for j in range(ny):x=-L_/2+u*(i+.5);y=y0+s*(j+.5);b0(o,'gloss',u-.006,s-.006,.018,x,y,0,G5,r=.005,rs=1);sd!=2 and b0(o,'gloss',u*.56,s*.56,.014,x,y,.012,G5,r=.003,rs=1)
            c,k=np.cos(ry),np.sin(ry);m.merge(o,(k*at,0,c*at),ry=ry)
    for w,d,y,h in((W+.06,D+.06,.10,.06),(W+.05,D+.05,1.02,.05),(W+.10,D+.10,1.07,.05),(.84,.74,1.70,.05),(.90,.80,1.75,.06)):b0(m,'gloss',w,h,d,0,y+h/2,0,G5,r=min(.02,h*.45))
    tier(W,D,.16,4,.215);tier(.78,.68,1.12,3,.193)
    b0(m,'steel',.30,.26,.02,0,.40,D/2+.022,IRN,r=.006);b0(m,'steel',.24,.20,.014,0,.40,D/2+.036,(.16,.16,.17),r=.004);b0(m,'brass',.05,.018,.03,.09,.40,D/2+.05,BRS,r=.004);b0(m,'glow',.18,.012,.004,0,.315,D/2+.040,(1.0,.42,.12),r=.001)
    b0(m,'pine',.34,.05,D+.10,W/2+.24,.44,0,PI5,r=.012);[limb(m,'pine',[(W/2+.33,.42,z),(W/2+.36,.0,z)],.055,.055,PI5,k=0) for z in(-.38,.38)]
    for z in(-.20,.20):T(m,'steel',[(-.20,1.95,z),(-.20,2.02,z),(.20,2.02,z),(.20,1.95,z)],.008,6,IRN) if 0 else None
    return m
def seat5(m,x0,x1,z,d,back=1,C=PI5):   # a stretch of bench with a panelled back and a chest below
    L_=x1-x0;c=(x0+x1)/2;b0(m,'pine',L_,.045,d,c,.445,z,C,r=.010);b0(m,'pine',L_-.02,.38,.03,c,.235,z+d/2-.07,C,r=.004);b0(m,'pine',L_,.05,d-.06,c,.025,z-.02,C,r=.004);n=max(1,round(L_/.55));[b0(m,'pine',.045,.38,.012,x0+L_*i/n if 0<i<n else (x0+.0225 if i==0 else x1-.0225),.235,z+d/2-.050,C,r=.003) for i in range(n+1)]
    if back:
        b0(m,'pine',L_,.56,.028,c,.74,z-d/2+.02,C,r=.004);b0(m,'pine',L_,.05,.055,c,1.035,z-d/2+.03,C,r=.010);b0(m,'pine',L_,.07,.014,c,.50,z-d/2+.041,C,r=.003);b0(m,'pine',L_,.05,.014,c,.985,z-d/2+.041,C,r=.003);[b0(m,'pine',.06,.44,.014,min(max(x0+L_*i/n,x0+.03),x1-.03),.745,z-d/2+.041,C,r=.003) for i in range(n+1)]
        for i in range(n):plt(m,'pine',heart5(x0+L_*(i+.5)/n,.755,.15),z-d/2+.034,.006,(PD5[0]*.9,PD5[1]*.9,PD5[2]*.9),r=.0006)
def ch_cor():   # corner bench: the long side along the back, the short one along the left
    m=M();W,D,d=2.10,1.70,.46;seat5(m,-W/2,W/2,-D/2+d/2,d);o=M();seat5(o,-(D-d)/2,(D-d)/2,0,d);m.merge(o,(-W/2+d/2,0,d/2),ry=pi/2)
    for x0,x1,z,ry in((-W/2+d+.02,W/2-.03,-D/2+d/2+.02,0),):BW(m,'linen',x1-x0,.05,d-.08,((x0+x1)/2,.492,z),(1,1,1),r=.022,puff=.008)
    BW(m,'linen',d-.08,.05,D-d-.04,(-W/2+d/2+.02,.492,d/2),(1,1,1),r=.022,puff=.008);[b0(m,'pine',.05,.66 if x>0 else .66,d,x,.70 if 0 else .33,z,PI5,r=.008) for x,z in((W/2-.012,-D/2+d/2),)];b0(m,'pine',d,.66,.05,-W/2+d/2,.33,D/2-.012,PI5,r=.008);return m
def ch_tab():   # a table with a slab of slate let into the top
    m=M();W,D=1.35,.92;b0(m,'pine',W,.045,D,0,.735,0,PI5,r=.012);b0(m,'rslate' if 0 else 'matte',W-.34,.006,D-.30,0,.7595,0,(.085,.092,.10),r=.002);[b0(m,'pine',W-.20 if al else .055,.11,.028 if al else D-.18,0 if al else s*(W/2-.13),.655,s*(D/2-.12) if al else 0,PI5,r=.004) for al in(1,0) for s in(-1,1)]
    for x in(-1,1):
        for z in(-1,1):limb(m,'pine',[(x*(W/2-.17),.70,z*(D/2-.15)),(x*(W/2-.07),.0,z*(D/2-.06))],[.075,.06],None,PI5,k=0,sq=5)
    for z in(-1,1):b0(m,'pine',W-.22,.055,.035,0,.13,z*(D/2-.078),PI5,r=.006)
    for x in(-1,1):b0(m,'pine',.035,.055,D-.18,x*(W/2-.09),.13,0,PI5,r=.006)
    return m
def ch_chr():   # board chair: four splayed legs, a carved back with a heart to hold it by
    m=M();y=.44;Q=[(-.19,-.18),(.19,-.18),(.215,.05),(.20,.20),(-.20,.20),(-.215,.05)];slab(m,'pine',Q,y-.032,.032,PI5,r=.010);[limb(m,'pine',[(x*.13,y-.03,z*.12),(x*.20,.0,z*.19)],[.040,.030],None,PI5,k=0,sq=2.6,n=12) for x in(-1,1) for z in(-1,1)]
    R=[(0,0),(.075,0),(.095,.05),(.070,.11),(.115,.17),(.165,.25),(.150,.33),(.170,.38),(.130,.45),(.075,.455),(.045,.49),(0,.50)];P=[(x,v) for x,v in R]+[(-x,v) for x,v in R[::-1][1:-1]];o=M()
    # the board with a heart cut through: built as two rings joined
    H=heart5(0,.33,.115);k=len(H);out=np.array(curve(np.array([(x,v,0) for x,v in P]+[(P[0][0],P[0][1],0)],float),5))[:,:2];ang=lambda q:np.arctan2(q[:,1]-.33,q[:,0]);H=np.array(H);th=np.linspace(-pi,pi,61)[:-1]
    def ray(poly,a):
        d=np.array([np.cos(a),np.sin(a)]);c=np.array([0,.33]);best=0
        for i in range(len(poly)):
            p,q=poly[i]-c,poly[(i+1)%len(poly)]-c;e=q-p;den=d[0]*e[1]-d[1]*e[0]
            if abs(den)<1e-9:continue
            t=(p[0]*e[1]-p[1]*e[0])/den;s=(p[0]*d[1]-p[1]*d[0])/den
            if t>0 and -1e-6<=s<=1+1e-6:best=max(best,t)
        return c+d*best
    I=np.array([ray(H,a) for a in th]);Or=np.array([ray(out,a) for a in th]);n=len(th);t_=.024;V=[];F=[];N=[]
    for zz,s in((t_,1),(0,-1)):
        b=len(V);V+=[(x,v,zz) for x,v in I]+[(x,v,zz) for x,v in Or];N+=[(0,0,s)]*(2*n)
        for i in range(n):j=(i+1)%n;f=[[b+i,b+n+i,b+n+j],[b+i,b+n+j,b+j]];F+=f if s>0 else [e[::-1] for e in f]
    for Rg,s in((I,-1),(Or,1)):
        for i in range(n):j=(i+1)%n;p,q=Rg[i],Rg[j];d=q-p;nn=np.array([d[1],-d[0],0])*s;nn=nn/(np.linalg.norm(nn)+1e-9);b=len(V);V+=[(*p,0),(*q,0),(*q,t_),(*p,t_)];N+=[nn]*4;f=[[b,b+1,b+2],[b,b+2,b+3]];F+=f if s>0 else [e[::-1] for e in f]
    V=np.array(V,float);o.add('pine',V,np.array(F),V[:,:2],PI5,np.array(N,float));m.merge(o,(0,y-.02,-.185),rx=-.14);return m
def ch_arm():   # painted armoire: blue-green boards with bunches of flowers on the doors
    m=M();W,H,D=1.20,1.98,.54;b0(m,'gloss' if 0 else 'white',W,H-.24,D,0,H/2+.0,0,(1,1,1),r=.008);b0(m,'white',W+.06,.12,D+.05,0,.06,.0,(1,1,1),r=.012);b0(m,'white',W+.10,.05,D+.08,0,H-.105,0,(1,1,1),r=.016);b0(m,'white',W+.16,.05,D+.12,0,H-.055,0,(1,1,1),r=.018);R=[(-W/2-.02,0),(W/2+.02,0),(W/2-.05,.05),(.34,.07),(.16,.16),(0,.19),(-.16,.16),(-.34,.07),(-W/2+.05,.05)];upr(m,'white',R,D/2-.03,.03,(1,1,1),r=.006,c=(0,H-.03,0))
    flower5(m,0,H+.07,D/2+.001,.05,(.72,.12,.10));[stem5(m,[(s*.05,H+.06),(s*.14,H+.055),(s*.24,H+.03)],D/2+.002) for s in(-1,1)]
    for s in(-1,1):
        x=s*(W/4-.005);b0(m,'white',W/2-.05,H-.42,.026,x,H/2,D/2+.010,(1,1,1),r=.006)
        for y,h in((.58,.58),(1.33,.72)):
            b0(m,'card',W/2-.19,h-.08,.006,x,y,D/2+.025,CRE,r=.002);[b0(m,'white',W/2-.16,.022,.014,x,y+q*(h/2-.045),D/2+.028,(.55,.55,.55),r=.004) for q in(-1,1)];[b0(m,'white',.022,h-.09,.014,x+q*(W/4-.09),y,D/2+.028,(.55,.55,.55),r=.004) for q in(-1,1)];z=D/2+.0285
            v=y-h/2+.12;plt(m,'matte',[(x-.055,v+.07),(x-.035,v),(x+.035,v),(x+.055,v+.07)],z,.002,(.12,.22,.36));
            for a,(dx,dy,C,r) in enumerate(((0,h*.50,(.66,.10,.09),.052),(-.085,h*.36,(.15,.26,.50),.040),(.085,h*.36,(.78,.42,.10),.040),(-.045,h*.24,(.80,.72,.62),.028),(.05,h*.23,(.66,.10,.09),.028))):stem5(m,[(x,v+.07),(x+dx*.6,v+.07+dy*.45),(x+dx,v+.06+dy)],z+.001);flower5(m,x+dx,v+.07+dy,z+.002,r,C)
        b0(m,'brass',.018,.09,.004,s*.045,H/2+.02,D/2+.026,BRS,r=.002);S(m,'brass',.013,(s*.045,H/2+.04,D/2+.040),BRS,n=14)
    [b0(m,'white',.10,.07,.10,x*(W/2-.03),.0+.035,z*(D/2-.04),(.5,.5,.5),r=.02) for x in(-1,1) for z in(-1,1)] if 0 else None
    return m
def ch_bed(w=1.52):   # high carved ends and a thick feather quilt in checks
    m=M();l=2.05;hh=1.28;y=.30
    def end(z,h,q):
        R=[(-w/2-.05,0),(w/2+.05,0),(w/2+.05,h-.22),(w/2-.08,h-.16),(w/2-.26,h-.13),(.20,h-.02),(0,h+.03),(-.20,h-.02),(-w/2+.26,h-.13),(-w/2+.08,h-.16),(-w/2-.05,h-.22)];upr(m,'pine',R,z-.02,.04,PI5,r=.010);[(b0(m,'pine',.075,h-.14,.075,x*(w/2+.045),(h-.14)/2,z,PI5,r=.010),S(m,'pine',.048,(x*(w/2+.045),h-.105,z),PI5,n=20)) for x in(-1,1)]
        zf=z+q*.021
        for x in(-w/3,0,w/3):b0(m,'pine',w/3-.10,h*.42,.012,x,h*.50+.03,zf+q*.004,PI5,r=.004);o=M();plt(o,'pine',heart5(0,0,.17),-.003,.006,(PD5[0],PD5[1],PD5[2]),r=.0006);m.merge(o,(x,h*.50+.04,zf+q*.012))
    end(-l/2+.02,hh,1);end(l/2-.02,.78,1);[b0(m,'pine',.035,.20,l-.06,x*(w/2+.02),.30,0,PI5,r=.008) for x in(-1,1)];b0(m,'pine',w,.03,l-.08,0,.24,0,PI5);BW(m,'cotton',w-.04,.22,l-.12,(0,.37,0),CRE,r=.07,puff=.012,seg=.10)
    BW(m,'gingm',w+.02,.20,l*.62,(0,.56,.32),(1,1,1),r=.095,puff=.055,wr=.010,seg=.06,seed=3)
    for x in(-w/4,w/4):BW(m,'gingm',w/2-.08,.17,.52,(x,.575,-l/2+.36),(1,1,1),r=.08,puff=.05,wr=.006,seg=.05,seed=5+(x>0))
    return m
def ch_clk():   # a house-shaped wall clock with a bird over the dial, two pine-cone weights and a leaf for a pendulum
    m=M();C=(.62,.40,.24);b0(m,'walnut',.20,.24,.11,0,0,.057,C,r=.006);a=.72
    for s in(-1,1):b0(m,'walnut',.215,.016,.165,s*.078,.168,.075,C,r=.004,rz=-s*a)
    plt(m,'walnut',[(-.10,.12),(.10,.12),(0,.205)],.095,.016,C)
    for i in range(7):   # a wreath of leaves round the front
        for s in(-1,1):t=i/6;x,y=s*(.105+.012*np.sin(t*pi)),-.12+.25*t;o=M();slab(o,'walnut',[(0,-.036),(.015,-.010),(.010,.014),(0,.034),(-.010,.014),(-.015,-.010)],0,.008,C,r=.003);m.merge(o,(x,y,.118),rx=pi/2,rz=s*(.8-t*.9))
    cZ(m,'walnut',.068,.012,0,-.022,.112,(.34,.21,.13),n=40);[b0(m,'card',.0045,.016,.002,.054*np.sin(k*pi/6),-.022+.054*np.cos(k*pi/6),.1245,(1,1,1),r=.0005,rz=-k*pi/6) for k in range(12)];b0(m,'card',.0055,.038,.002,-.011,-.008,.1255,(1,1,1),r=.001,rz=.62);b0(m,'card',.004,.052,.002,.010,.002,.1265,(1,1,1),r=.001,rz=-.42)
    b0(m,'walnut',.052,.056,.006,0,.088,.113,(.40,.25,.15),r=.004);o=M();S(o,'matte',.013,(0,0,0),(.45,.47,.50),sx=1.0,n=14);S(o,'matte',.009,(0,.013,.010),(.45,.47,.50),n=12);cZ(o,'matte',.0032,.010,0,.012,.019,(.85,.55,.10),r2=.0006,n=8);m.merge(o,(0,.080,.128))
    for x,y in((-.045,-.62),(.045,-.80)):T(m,'steel',[(x,-.12,.05),(x,y+.07,.05)],.0022,5,IRN);L(m,'steel',[(0,0),(.012,.008),(.021,.030),(.022,.055),(.014,.085),(0,.092)],(x,y-.02,.05),(.30,.24,.18),n=16,sm=2);[ring(m,'steel',.0225-abs(k-2.2)*.0028,.0016,(x,y-.008+.016*k,.05),(.22,.17,.13),n=16,q=5) for k in range(5)]
    T(m,'walnut',[(0,-.12,.075),(0,-.36,.075)],.003,6,C);o=M();slab(o,'walnut',[(0,-.045),(.020,-.020),(.028,.006),(.012,.030),(0,.040),(-.012,.030),(-.028,.006),(-.020,-.020)],0,.008,C,r=.003);m.merge(o,(0,-.39,.071),rx=pi/2);return m
def cbell5(m,x,y,z,s,C=BRS,st=(.30,.17,.10)):   # a bell on its broad strap, hung by the strap
    o=M();L(o,'brass',[(0,.0),(.052,.0),(.056,.004),(.050,.030),(.044,.070),(.034,.098),(.016,.110),(0,.112)],(0,0,0),C,n=32,sm=2);L(o,'brass',[(.050,.004),(.044,.028),(.036,.070),(0,.090)][::-1],(0,0,0),tuple(c*.35 for c in C),n=28);T(o,'steel',[(0,.09,0),(0,.008,0)],.003,6,IRN);S(o,'steel',.011,(0,.004,0),IRN,n=12);ring(o,'brass',.051,.0022,(0,.012,0),C,n=36,q=6);ring(o,'brass',.044,.0018,(0,.066,0),C,n=36,q=6)
    limb(o,'leather',[(-.022,.108,0),(-.066,.17,0),(-.074,.30,0),(0,.40,0),(.074,.30,0),(.066,.17,0),(.022,.108,0)],.050,.007,st,up=(0,0,1),k=6,sq=5);b0(o,'brass',.026,.050,.004,-.076,.24,0,C,r=.002,ry=pi/2);[cX(o,'brass',.004,.003,s_*.078,y_,0,C,n=10) for s_ in(-1,1) for y_ in(.19,.29)];m.merge(o,(x,y-.40*s,z),k=s)
def ch_bll():   # bells of three sizes on a peg board
    m=M();b0(m,'pine',1.16,.12,.026,0,-.06,.013,PI5,r=.008);sz=(1.0,.80,1.25,.72,.92);xs=(-.46,-.24,.02,.27,.47)
    for x,s,st in zip(xs,sz,((.30,.17,.10),(.42,.09,.07),(.22,.12,.08),(.10,.13,.10),(.36,.20,.11))):cZ(m,'pine',.013,.085,x,-.060,.02,PI5,n=16);S(m,'pine',.018,(x,-.060,.105),PI5,n=16);cbell5(m,x,-.048,.075,s,st=st)
    return m
def ch_alp():   # a horn as long as a room is high, on two small rests
    m=M();n=40;t=np.linspace(0,1,n);x=-1.62+3.02*t;y=.125+.0*t+np.where(t>.90,(t-.90)**2*9.5,0);r=.016+.030*t+.040*np.clip(t-.80,0,1)**1.2*3.2;P=np.stack([x,y,0*t],1);limb(m,'pine',P,2*r,2*r,HON,k=0,n=20,sq=2,cap=False);e=P[-1];d=P[-1]-P[-2];a=np.arctan2(d[1],d[0]);o=M();L(o,'pine',[(r[-1]-.012,0),(r[-1]+.002,.0),(r[-1]+.006,.014),(r[-1]-.006,.020),(r[-1]-.014,.012)],(0,0,0),(.50,.33,.20),n=28);L(o,'black',[(0,.002),(r[-1]-.008,.002)][::-1],(0,0,0),(.05,.04,.035),n=28) if 0 else cY(o,'black',r[-1]-.010,.004,0,.0,0,(.4,.35,.3),n=28);m.merge(o,tuple(e),rz=a-pi/2)
    for k in np.linspace(.10,.78,8):i=int(k*(n-1));o=M();cX(o,'rattan',r[i]+.0045,.055,0,0,0,(.55,.38,.22),n=20);m.merge(o,tuple(P[i]))
    limb(m,'pine',[(-1.62,.125,0),(-1.68,.125,0)],[.030,.044],None,(.50,.33,.20),k=0,n=16,sq=2)
    for x_ in(-.95,.75):
        i=int(np.interp(x_,x,np.arange(n)));q=r[i];b0(m,'pine',.05,.030,.26,x_,.015,0,PD5,r=.008);[limb(m,'pine',[(x_,.02,s*.09),(x_,.125,s*(q+.012)),(x_,.165,s*(q+.020))],.030,.022,PD5,k=4) for s in(-1,1)]
    return m
def ch_ket():   # a copper kettle for cheese, on a swinging arm beside its hearth of stones
    m=M();[lathe9(m,'stonef',[(0,-.05),(.085+.01*(i%3),-.03),(.10+.01*(i%2),.03),(.07,.085),(0,.10)],.40*np.cos(a),.05,.05+.40*np.sin(a),(.92,.90,.86),n=11) for i,a in enumerate(np.linspace(0,2*pi,12)[:-1])];[limb(m,'barks' if 0 else 'walnut',[(.24*np.cos(a),.03,.05+.24*np.sin(a)),(.02*np.cos(a),.13,.05+.02*np.sin(a))],.06,None,(.5,.4,.3),k=0,n=8) for a in(.3,1.6,2.7,3.9,5.2)];S(m,'glow',.045,(0,.09,.05),(1.0,.36,.08),n=12)
    y=.42;L(m,'copper' if 0 else 'brass',[(0,0),(.10,.008),(.20,.050),(.27,.130),(.295,.24),(.290,.34),(.310,.40),(.318,.41),(.300,.412),(.280,.34),(.285,.24),(.255,.135),(.19,.062),(.09,.022),(0,.014)],(0,y,.05),COP,n=48);ring(m,'steel',.312,.008,(0,y+.385,.05),IRN,n=48);cY(m,'plas',.277,.012,0,y+.27,.05,(.95,.92,.82),n=40);T(m,'steel',[(-.315,y+.38,.05),(-.26,y+.62,.05),(0,y+.76,.05),(.26,y+.62,.05),(.315,y+.38,.05)],.009,8,IRN,k=6)
    x=-.52;z=-.36;b0(m,'pine',.12,1.62,.12,x,.81,z,PD5,r=.010);b0(m,'pine',.44,.07,.44,x,.035,z,PD5,r=.010);yt=1.46;p=np.array([x,yt,z]);q=np.array([.03,yt,.07]);limb(m,'pine',[p,q],.075,.075,PD5,k=0,sq=5);limb(m,'pine',[(x,.98,z),tuple(p*.42+q*.58-[0,.03,0])],.055,.055,PD5,k=0,sq=5);T(m,'steel',[(0,yt-.02,.05),(0,y+.76,.05)],.007,6,IRN)
    limb(m,'pine',[(.10,y+.30,.08),(.34,y+.98,.20)],.022,None,PI5,k=0);return m
def ch_chz():   # wheels of cheese on boards
    m=M();W=1.10;[b0(m,'pine',.05,1.55,.34,x*(W/2-.025),.775,0,PI5,r=.008) for x in(-1,1)];[b0(m,'pine',W-.10,.032,.34,0,y,0,PI5,r=.006) for y in(.14,.52,.90,1.28)];b0(m,'pine',W+.06,.04,.38,0,1.55,0,PI5,r=.010);[b0(m,'pine',W-.10,.05,.02,0,y,-.16,PI5,r=.004) for y in(.36,1.10)]
    R=((.150,.085),(.135,.095),(.120,.075));C=((.80,.56,.24),(.72,.47,.20),(.86,.66,.34),(.66,.42,.20))
    for j,y in enumerate((.156,.536,.916,1.296)):
        for i,x in enumerate((-.32,.0,.32)):r,h=R[(i+j)%3];r=min(r,.150);h=min(h,.20);c=C[(i*2+j)%4];L(m,'matte',[(0,0),(r-.012,0),(r,.014),(r+.004,h*.5),(r,h-.014),(r-.012,h),(0,h)],(x,y,.0),c,n=36,sm=0);ring(m,'matte',r-.03,.0016,(x,y+h+.0005,0),tuple(q*.8 for q in c),n=30,q=5)
    return m
def ch_pnd():   # hanging lamp with a wide checked shade
    m=M();T(m,'black',[(0,0,0),(0,-.62,0)],.004,6);cY(m,'pine',.05,.03,0,-.03,0,PI5,n=24);a=np.linspace(0,2*pi,49);R0,R1,y0,y1=.09,.27,-.62,-.82
    for s in(1,-1):
        P=[];N=[];U=[]
        for y,r in((y0,R0),(y1,R1)):
            for t in a:P.append(((r-(.003 if s<0 else 0))*np.cos(t),y,(r-(.003 if s<0 else 0))*np.sin(t)));N.append((s*np.cos(t)*.74,s*.67,s*np.sin(t)*.74));U.append((t*.18,y))
        k=len(a);F=[]
        for i in range(k-1):F+=[[i,i+1,k+i+1],[i,k+i+1,k+i]] if s>0 else [[i,k+i+1,i+1],[i,k+i,k+i+1]]
        P=np.array(P);F=np.array(F);nn=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]]);F=F if nn@np.array(N[0])>0 else F[:,::-1];m.add('gingm' if s>0 else 'shade',P,F,np.array(U),(1,1,1),np.array(N,float))
    ring(m,'pine',R1,.006,(0,y1,0),PI5,n=48);ring(m,'pine',R0,.006,(0,y0,0),PI5,n=30);bulb(m,(0,-.75,0),.04);return m
def ch_chs():   # a dowry chest with carved hearts and wheels
    m=M();W,H,D=1.15,.62,.55;b0(m,'pine',W,H-.14,D,0,.07+(H-.14)/2,0,PI5,r=.006);b0(m,'pine',W+.05,.07,D+.04,0,.035,0,PI5,r=.012);b0(m,'pine',W+.07,.045,D+.06,0,H-.045,0,PI5,r=.014);z=D/2
    for x in(-.36,0,.36):
        b0(m,'pine',.30,.34,.010,x,.32,z+.004,PI5,r=.004);[ring(m,'pine',r,.004,(0,0,0),PD5,n=30,q=5) for r in()]
        if x:o=M();[ring(o,'pine',r,.0045,(0,0,0),PD5,n=32,q=5) for r in(.105,.030)];[b0(o,'pine',.012,.006,.080,.068*np.sin(k*pi/4),0,.068*np.cos(k*pi/4),PD5,r=.002,ry=k*pi/4) for k in range(8)];m.merge(o,(x,.32,z+.011),rx=pi/2)
        else:plt(m,'pine',heart5(0,.335,.23),z+.009,.007,PD5)
    [b0(m,'steel',.045,.20,.006,x*.46,H-.13,z+.004,IRN,r=.002) for x in(-1,1)] if 0 else None;b0(m,'steel',.07,.09,.006,0,H-.10,z+.004,IRN,r=.004);[T(m,'steel',[(x*(W/2+.004),.40,-.07),(x*(W/2+.030),.36,-.05),(x*(W/2+.030),.36,.05),(x*(W/2+.004),.40,.07)],.008,8,IRN,k=4) for x in(-1,1)];return m
def ch_sld():   # small wooden sled with runners of bent ash
    m=M()
    for s in(-1,1):limb(m,'pine',[(s*.17,.016,-.46),(s*.17,.016,.10),(s*.17,.030,.32),(s*.165,.14,.46),(s*.15,.27,.46),(s*.13,.30,.38)],.030,.026,HON,up=(1,0,0),k=6,sq=5);b0(m,'steel',.026,.005,.72,s*.17,.0025,-.10,STL,r=.001);[limb(m,'pine',[(s*.17,.03,z),(s*.145,.215,z)],.030,.035,HON,k=0,sq=5) for z in(-.34,-.02,.24)]
    [b0(m,'pine',.34,.028,.045,0,.215,z,HON,r=.006) for z in(-.34,-.02,.24)];[b0(m,'pine',.042,.014,.84,x,.237,-.04,HON,r=.005) for x in(-.144,-.072,0,.072,.144)];cX(m,'pine',.013,.30,0,.262,.455,HON,n=14);T(m,'cotton',[(-.13,.27,.46),(-.05,.10,.60),(.05,.06,.62),(.13,.27,.46)],.006,6,REDC,k=5);return m
def ch_pap():   # a picture cut from black paper: cows going up to the summer meadow under fir trees
    m=M();W,H=.80,.52;[b0(m,'pine',w,h,.026,x,y,.013,PI5,r=.006) for w,h,x,y in((W,.045,0,H/2-.0225),(W,.045,0,-H/2+.0225),(.045,H,-W/2+.0225,0),(.045,H,W/2-.0225,0))];b0(m,'card',W-.08,H-.08,.006,0,0,.006,CRE,r=.001);K9=(.028,.027,.026);z=.0095
    p=lambda Q:plt(m,'matte',Q,z,.0010,K9,r=.0002)
    b0(m,'matte',.66,.010,.0010,0,-.185,z+.0005,K9,r=.0002)
    def cow(x,y,s,f=1):
        q=lambda P:[(x+f*s*a,y+s*b) for a,b in P];p(q([(-.10,.060),(-.105,.105),(-.06,.118),(.05,.115),(.085,.125),(.082,.075),(.03,.055)]));p(q([(.07,.10),(.085,.135),(.13,.140),(.155,.110),(.150,.098),(.115,.098)]));[p(q([(a-.010,-.005),(a+.006,-.005),(a+.012,.075),(a-.014,.075)])) for a in(-.090,-.060,.045,.072)];T(m,'matte',[(*q([(-.10,.108)])[0],z),(*q([(-.125,.09)])[0],z),(*q([(-.122,.03)])[0],z)],.0016,4,K9,k=3);T(m,'matte',[(*q([(.098,.138)])[0],z),(*q([(.10,.160)])[0],z),(*q([(.112,.168)])[0],z)],.0013,4,K9,k=2);cZ(m,'matte',.010*s/1.,.0010,*q([(.105,.080)])[0],z,K9,n=12)
    def fir(x,y,h):
        b0(m,'matte',.006,h*.2,.001,x,y+h*.1,z+.0005,K9,r=.0002)
        for i in range(5):w=h*.26*(1-i*.17);v=y+h*(.12+.165*i);p([(x-w,v),(x+w,v),(x+w*.25,v+h*.23),(x-w*.25,v+h*.23)]) if i<4 else p([(x-w,v),(x+w,v),(x,v+h*.25)])
    [cow(-.24+.19*i,-.180+.034*i,.80) for i in range(3)];p([(-.33,-.185),(.33,-.185),(.33,-.02),(.22,-.080),(.10,-.128),(-.10,-.160)][:]) if 0 else None
    for x0,y0,x1,y1 in((-.33,-.186,-.14,-.180),(-.14,-.184,.05,-.150),(.05,-.152,.33,-.112)):p([(x0,-.19),(x1,-.19),(x1,y1),(x0,y0)])
    fir(-.29,-.185,.22);fir(.245,-.12,.25);fir(.305,-.115,.19);fir(-.225,-.182,.14)
    p([(.03,.02),(.17,.02),(.17,.075),(.03,.075)]);p([(.005,.072),(.195,.072),(.10,.122)]);p([(-.20,.09),(-.12,.17),(-.075,.13),(-.02,.195),(.03,.150),(.03,.142),(-.02,.184),(-.075,.120),(-.12,.158),(-.20,.084)]) if 0 else None;b0(m,'matte',.22,.005,.001,.10,.0195,z+.0005,K9,r=.0002)
    T(m,'matte',[(-.32,.06,z),(-.25,.13,z),(-.20,.105,z),(-.13,.185,z),(-.06,.12,z),(.0,.155,z),(.06,.13,z)],.0022,4,K9);[flower5(m,x,y,z,.012,K9,n=6,mat='matte') for x,y in((.25,.17),(-.28,.18),(.18,.18))] if 0 else None
    return m
K55=len(KIT12)
CH_=['#ffffff','#5f7f6a','#a8503f','#39465c','#d8c7a0'];FL5=['#a83a33','#3f6b4c','#39465c','#8a7a62','#d8c7a0']
add12('Alpine','Heating and cooling',[('ch_stv','Tiled stove with a warm bench','swiss chalet alpine kachelofen heater ceramic green',ch_stv,['=#4c7358','=#f1ead9','=#33506b','=#8a3b2c'])])
add12('Alpine','Seating',[('ch_cor','Corner bench with hearts','swiss chalet alpine dining nook banquette',ch_cor,FL5),('ch_chr','Board chair with a heart','swiss chalet alpine dining carved stabelle',ch_chr)])
add12('Alpine','Tables',[('ch_tab','Table with a slate top','swiss chalet alpine dining pine chalk',ch_tab)])
add12('Alpine','Storage',[('ch_arm','Armoire painted with flowers','swiss chalet alpine wardrobe closet folk painted',ch_arm,['=#4f7476','=#7a3a2e','=#4c6b4c','=#d9c79a']),('ch_chs','Carved dowry chest','swiss chalet alpine trunk blanket pine heart',ch_chs),('ch_chz','Cheeses on boards','swiss chalet alpine dairy rack wheels aging',ch_chz)])
add12('Alpine','Beds',[('ch_bed','Carved bed with a feather quilt','swiss chalet alpine double pine checked duvet',ch_bed),('ch_bd2','Narrow carved bed with a feather quilt','swiss chalet alpine single twin pine checked duvet',lambda:ch_bed(.95))])
add12('Alpine','Music',[('ch_alp','Long mountain horn','swiss chalet alpine alphorn music instrument',ch_alp)])
add12('Alpine','Little things',[('ch_ket','Copper cheese kettle on a swinging arm','swiss chalet alpine dairy hearth pot',ch_ket),('ch_sld','Small wooden sled','swiss chalet alpine winter snow toboggan',ch_sld)])
add12('Alpine','Wall art',[('ch_clk','Carved clock with a little bird','cuckoo chalet alpine black forest clock',ch_clk),('ch_bll','Row of cow bells','swiss chalet alpine brass leather straps',ch_bll),('ch_pap','Paper cut of cows going up the mountain','swiss chalet alpine picture art black silhouette',ch_pap)],'w')
add12('Alpine','Lamps',[('ch_pnd','Hanging lamp with a checked shade','swiss chalet alpine pendant gingham',ch_pnd)],'c')
LAMP.update(ch_pnd=(0,1.6))
KM55={**{i:'linen' for i in('ch_cor',)},'ch_stv':'gloss','ch_arm':'white','ch_pnd':'gingm','ch_bed':'gingm','ch_bd2':'gingm'}
KIT2+=KIT12[K55:]
