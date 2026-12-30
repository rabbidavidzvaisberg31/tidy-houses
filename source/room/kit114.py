"""A recreation center of today: the big gym, climbing walls, squash, bowling, gymnastics, a skate workshop, the front desk. Our own designs, no brands."""
from math import pi
K114=len(KIT12);_n='Recreation center';_h='gym sports rec center community '
WD=(.80,.62,.42);WDD=(.62,.45,.29);BK=(.075,.078,.085);GR=(.42,.44,.46);STL_=(.72,.73,.74);WH=(.93,.93,.91);BL=(.16,.34,.52);RE=(.70,.17,.14);YE=(.93,.70,.18);GN=(.24,.52,.36);TL=(.13,.46,.50);OR_=(.88,.42,.14)
HUE=[RE,YE,BL,GN,OR_,(.45,.26,.58),(.92,.90,.86),(.90,.45,.60)]
def pbx(m,mat,w,h,d,x,y,z,C=(1,1,1)):pb9(m,mat,w,h,d,x,y,z,C)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def strip(m,mat,P,w,C,y=0.,up=(0,1,0),close=False):   # a painted line of width w along points (x,z), or on a wall along (x,y)
    P=np.array(P,float);n=len(P);V=[];F=[];U=[];wall=up[1]==0
    for i in range(n):
        a=P[(i-1)%n] if(i or close) else P[0];b=P[(i+1)%n] if(i<n-1 or close) else P[-1];d=b-a;d=d/np.hypot(*d);q=np.array([-d[1],d[0]]);k=1.
        if 0<i<n-1 or close:
            e=P[i]-a;e=e/np.hypot(*e);k=1/max(.4,abs(e@d))
        for s in(-1,1):v=P[i]+q*s*w/2*k;V.append((v[0],v[1],y) if wall else (v[0],y,v[1]));U.append((v[0],v[1]))
    for i in range(n if close else n-1):a,b=2*i,2*((i+1)%n);F+=[(a,b,b+1),(a,b+1,a+1)]
    V=np.array(V);F=np.array(F);N=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]])
    if N@np.array(up)<0:F=F[:,::-1]
    m.add(mat,V,F,np.array(U),C,np.tile(np.array(up,float),(len(V),1)))
arc_=lambda cx,cz,r,a0,a1,n=28:[(cx+r*np.cos(t),cz+r*np.sin(t)) for t in np.linspace(a0,a1,n)]
def net_(m,rx,ry_,rz,r=.225,h=.42,k=12,C=WH):   # the cords of a hoop
    for i in range(k):
        t=2*pi*i/k
        for s in(-1,1):rod(m,'cotton',(rx+r*np.cos(t),ry_-.01,rz+r*np.sin(t)),(rx+r*.62*np.cos(t+s*.42),ry_-h,rz+r*.62*np.sin(t+s*.42)),.0032,C,4)
def ball_(m,r,c,C,mat='matte',seam=None):
    S(m,mat,r,c,C,1,n=16)
    if seam is not None:
        for e in(0,pi/2):ring(m,'black',r,.0022,c,seam,n=26,rx=e,q=4)
# ---- the big gym
def rchop():   # a glass backboard on two steel arms from the wall; its middle hangs 3.42 m up, the ring 3.05 m
    m=M();Z=2.40
    for s in(-1,1):
        b8(m,'enamel',.09,1.10,.05,s*.36,0,.025,BK,r=.004);rod(m,'enamel',(s*.36,.42,.05),(s*.36,.30,Z-.06),.030,BK,10);rod(m,'enamel',(s*.36,-.48,.05),(s*.36,-.32,Z-.06),.030,BK,10);rod(m,'enamel',(s*.36,-.48,.05),(s*.36,.32,Z-.10),.018,BK,8)
    for y in(-.32,.30):cX(m,'enamel',.026,.80,0,y,Z-.06,BK,n=10)
    pbx(m,'clear',1.79,1.03,.012,0,0,Z,(.88,.93,.93))
    for w,h,x,y in((1.83,.035,0,.518),(1.83,.035,0,-.518),(.035,1.07,-.90,0),(.035,1.07,.90,0)):b8(m,'enamel',w,h,.034,x,y,Z,WH,r=.004)
    for w,h,x,y in((.61,.05,0,.17),(.61,.05,0,-.26),(.05,.48,-.28,-.045),(.05,.48,.28,-.045)):pbx(m,'gloss',w,h,.004,x,y,Z+.008,WH)
    b8(m,'plas',1.87,.09,.075,0,-.55,Z,BL,r=.03);y=3.05-3.42;b8(m,'enamel',.16,.12,.07,0,y-.03,Z+.05,OR_,r=.006);ring(m,'enamel',.234,.010,(0,y,Z+.375),OR_,n=40,q=8)
    for s in(-1,1):rod(m,'enamel',(s*.06,y-.02,Z+.08),(s*.13,y-.004,Z+.19),.008,OR_,6)
    net_(m,0,y,Z+.375);return m
def rccrt():   # the lines of a high school basketball court: 84 by 50 feet, in white
    m=M();L_,W=25.60,15.24;a,b=L_/2,W/2;w=.05;C=(.95,.95,.93);l=lambda P,c=False:strip(m,'enamel',P,w,C,.003,close=c)
    l([(-a,-b),(a,-b),(a,b),(-a,b)],True);l([(0,-b),(0,b)]);l(arc_(0,0,1.83,0,2*pi,49)[:-1],True)
    for s in(-1,1):
        hx=s*(a-1.6);t=lambda P:[(x,z) for x,z in P];l([(s*a,-1.83),(s*(a-5.79),-1.83),(s*(a-5.79),1.83),(s*a,1.83)]);cx=s*(a-5.79);l(arc_(cx,0,1.83,pi/2,pi/2+(pi if s>0 else -pi)));R3=6.02
        l([(s*a,-R3),(hx,-R3)]+arc_(hx,0,R3,-pi/2,-pi/2-(pi if s>0 else -pi),36)[1:-1]+[(hx,R3),(s*a,R3)])
        for z in(-1.83,1.83):
            for k in(2.13,3.05,3.96,4.88):e=1 if z>0 else -1;l([(s*(a-k),z),(s*(a-k),z+e*.20)])
    return m
def rcvcr():   # volleyball lines: 18 by 9 m, the attack lines 3 m from the net
    m=M();C=(.93,.72,.20);w=.05;l=lambda P,c=False:strip(m,'enamel',P,w,C,.0045,close=c);l([(-9,-4.5),(9,-4.5),(9,4.5),(-9,4.5)],True);[l([(x,-4.5),(x,4.5)]) for x in(-3,0,3)];return m
def rcblc():   # folding bleachers: four rows with seats of molded plastic, an aisle with half steps and rails
    m=M();W=4.40;n=4;rs,dp=.255,.56
    for i in range(n):
        y=.40+rs*i;z=1.10-dp*i;b8(m,'oak',W,.028,dp+.02,0,y-.23,z-.28 if i else z-.26,WDD,r=.003) if 0 else None
        pbx(m,'steel',W,y-.16-.02,.014,0,(y-.16)/2,z-.20,GR);b8(m,'enamel',W,.024,dp-.10,0,y-.162,z-dp/2-.14,(.30,.31,.33),r=.003) if i<n-1 else None
        for x0,x1 in((-W/2,-.42),(.42,W/2)):
            k=round((x1-x0)/.457);s=(x1-x0)/k
            for j in range(k):b8(m,'plas',s-.012,.055,.29,x0+s*(j+.5),y-.02,z-.03,(1,1,1),r=.022)
        pbx(m,'enamel',.80,.16,.30,0,y-.24+.0,z-.03,(.30,.31,.33)) if i else None
        pbx(m,'gloss',.80,.006,.03,0,y-.157,z+.115,YE) if i else None
    for s in(-1,1):   # rails on both sides, two posts in the aisle
        x=s*(W/2-.02);P=[(x,.0,1.0),(x,.95,1.0),(x,1.95+.1,-1.12),(x,.0,-1.12)];T(m,'steel',P,.019,8,BK,k=0)
        for t in(.25,.5,.75):zz=1.0-2.12*t;rod(m,'steel',(x,.05,zz),(x,.95+1.10*t,zz),.010,BK,6)
        rod(m,'steel',(x,.50,1.0),(x,1.52,-1.12),.010,BK,6)
    for i in(1,3):y=.24+rs*i;z=1.10-dp*i;rod(m,'steel',(0,y-.18,z-.03),(0,y+.86,z-.03),.017,BK,8);cZ(m,'steel',.017,.30,0,y+.86,z-.18,BK,n=8)
    for y in(1.08,1.62):cX(m,'steel',.019,W-.04,0,y+.40,-1.13,BK,n=8)
    return m
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def digit(m,ch,x,y,z,h,C,mat='glow'):
    w=h*.52;t=h*.11
    for s,(a,b,c,d) in dict(a=(0,h/2,w,t),g=(0,0,w,t),d=(0,-h/2,w,t),b=(w/2,h/4,t,h/2),c=(w/2,-h/4,t,h/2),f=(-w/2,h/4,t,h/2),e=(-w/2,-h/4,t,h/2)).items():
        on=s in SEG[ch];pbx(m,mat if on else 'black',c*.86 if c>d else c,d*.86 if d>c else d,.004,x+a,y+b,z,C if on else (.5,.5,.5))
def rcscb():   # a scoreboard of lights
    m=M();b8(m,'enamel',2.60,1.40,.13,0,0,.065,BK,r=.012);z=.133
    for w,h,x,y in((2.56,.012,0,.66),(2.56,.012,0,-.66),(.012,1.32,-1.27,0),(.012,1.32,1.27,0)):pbx(m,'enamel',w,h,.004,x,y,z,WH)
    A=(1,.42,.08);R_=(1,.13,.08)
    for i,c in enumerate('0845'):digit(m,c,(-.40,-.18,.12,.34)[i],.36,z+.002,.30,A)
    for y in(.29,.43):b8(m,'glow',.028,.028,.004,-.03,y,z+.002,A,r=.002)
    for s,t in((-1,'42'),(1,'39')):
        for i,c in enumerate(t):digit(m,c,s*.88+(-.15,.15)[i],-.05,z+.002,.40,R_)
        for i in range(5):cZ(m,'glow' if i<3+(s>0) else 'black',.018,.004,s*.88+(i-2)*.10,-.42,z+.002,A if i<3+(s>0) else (.5,.5,.5),n=12)
        pbx(m,'enamel',.62,.05,.004,s*.88,.36,z,BL if s<0 else RE)
    digit(m,'3',0,-.18,z+.002,.24,A);return m
def rcpad():   # padding for a pier
    m=M();[b8(m,'leather',.276,1.80,.055,x,0,.040,(1,1,1),r=.020) for x in(-.28,0,.28)];pbx(m,'oak',.84,1.80,.012,0,0,.007,WDD);return m
def rcbal():   # a cage on wheels, full of balls
    m=M();g=rnd(4);W,D=1.05,.62
    for x in(-W/2,W/2):
        for z in(-D/2,D/2):rod(m,'steel',(x,.10,z),(x,1.02,z),.014,GR,8);S(m,'black',.045,(x,.045,z),(1,1,1),1,n=10)
    for y in(.14,.58,1.02):[cX(m,'steel',.010,W,0,y,z,GR,n=6) for z in(-D/2,D/2)];[cZ(m,'steel',.010,D,x,y,-D/2,GR,n=6) for x in(-W/2,W/2)]
    for i in range(1,11):x=-W/2+W*i/11;[rod(m,'steel',(x,.14,z),(x,1.02,z),.0035,GR,4) for z in(-D/2,D/2)]
    for i in range(1,7):z=-D/2+D*i/7;[rod(m,'steel',(x,.14,z),(x,1.02,z),.0035,GR,4) for x in(-W/2,W/2)]
    pbx(m,'steel',W,.01,D,0,.13,0,GR)
    for lv in range(4):
        for i in range(4):
            for j in range(2):
                k=(lv+i+j)%4;r=(.119,.105,.110,.119)[k];C=((.72,.33,.13),(.94,.93,.90),(.92,.90,.86),(.72,.33,.13))[k];c=(-.375+.25*i+g.uniform(-.01,.01),.255+.215*lv,-.145+.29*j+g.uniform(-.01,.01));ball_(m,r,c,C,'matte',(.4,.4,.4) if k in(0,3) else (BL if k==1 else None))
    return m
def rchib():   # a long light for a high hall, hung on two wires, behind a guard of wire
    m=M();b8(m,'enamel',1.20,.05,.34,0,-.62,0,WH,r=.006);[pbx(m,'glow',1.14,.004,.12,0,-.647,z,(1,.98,.94)) for z in(-.085,.085)];[rod(m,'steel',(x,0,0),(x,-.60,0),.0022,STL_,4) for x in(-.50,.50)];[b8(m,'enamel',.05,.02,.05,x,-.010,0,WH,r=.003) for x in(-.50,.50)]
    for z in(-.16,-.08,0,.08,.16):cX(m,'steel',.0022,1.20,0,-.690,z,STL_,n=4)
    for i in range(9):T(m,'steel',[(-.58+.145*i,-.645,-.165),(-.58+.145*i,-.690,-.16),(-.58+.145*i,-.690,.16),(-.58+.145*i,-.645,.165)],.0022,4,STL_,k=0)
    return m
# ---- climbing
def crag(W,H,seed,over=0.,col=(.62,.63,.64),routes=5,belay=2):   # a wall for climbers: flat facets leaning in and out, bolts, bright holds, a rope or two from the top
    m=M();g=rnd(seed);nx=max(3,round(W/1.0));ny=round(H/1.15);X=np.linspace(-W/2,W/2,nx+1);Y=np.linspace(-H/2,H/2,ny+1);Z=np.zeros((ny+1,nx+1))
    for j in range(ny+1):
        t=j/ny
        for i in range(nx+1):Z[j,i]=.20+.26*g.rand()+over*np.clip((t-.45)/.40,0,1)*(1 if t<.93 else .55)
    Z[0]=.16+.10*g.rand(nx+1);px=X[None,:]+np.where((np.arange(nx+1)==0)|(np.arange(nx+1)==nx),0,g.uniform(-.16,.16,(ny+1,nx+1)));py=Y[:,None]+np.where(((np.arange(ny+1)==0)|(np.arange(ny+1)==ny))[:,None],0,g.uniform(-.15,.15,(ny+1,nx+1)));V=[];F=[];U=[];N=[];TR=[]
    def tri(a,b,c):
        a,b,c=map(lambda q:np.array(q,float),(a,b,c));n=np.cross(b-a,c-a)
        if n[2]<0:b,c=c,b;n=-n
        n=n/np.linalg.norm(n);k=len(V);V.extend([a,b,c]);N.extend([n]*3);U.extend([(p[0],p[1]) for p in(a,b,c)]);F.append((k,k+1,k+2));TR.append((a,b,c,n))
    p=lambda j,i:(px[j,i],py[j,i],Z[j,i])
    for j in range(ny):
        for i in range(nx):
            if g.rand()<.5:tri(p(j,i),p(j,i+1),p(j+1,i+1));tri(p(j,i),p(j+1,i+1),p(j+1,i))
            else:tri(p(j,i),p(j,i+1),p(j+1,i));tri(p(j,i+1),p(j+1,i+1),p(j+1,i))
    m.add('matte',np.array(V),np.array(F),np.array(U),col,np.array(N))
    def edge(a,b,out):   # the sides back to the wall
        A=np.array([a,b,(b[0],b[1],.0),(a[0],a[1],.0)],float);f=np.array([(0,1,2),(0,2,3)]);n=np.cross(A[1]-A[0],A[2]-A[0])
        if n@np.array(out,float)<0:f=f[:,::-1]
        m.add('matte',A,f,A[:,1:]@np.array([[0,1],[1,0]]),tuple(np.array(col)*.55),np.tile(np.array(out,float),(4,1)))
    for j in range(ny):edge(p(j,0),p(j+1,0),(-1,0,0));edge(p(j,nx),p(j+1,nx),(1,0,0))
    for i in range(nx):edge(p(0,i),p(0,i+1),(0,-1,0));edge(p(ny,i),p(ny,i+1),(0,1,0))
    def at(x,y):
        for a,b,c,n in TR:
            d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);u=((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))/d;v=((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))/d
            if u>=-1e-6 and v>=-1e-6 and u+v<=1+1e-6:return a+(b-a)*u+(c-a)*v,n
        return None,None
    for r in range(routes):   # every way up has its own color
        C=HUE[(r+seed)%len(HUE)];x0=-W/2+W*(r+.5)/routes;y=-H/2+.42;s=1
        while y<H/2-.35:
            x=np.clip(x0+s*g.uniform(.06,.26),-W/2+.10,W/2-.10);s=-s;q,n=at(x,y)
            if q is not None:
                k=.065+.060*g.rand();o=M();S(o,"plas",k,(0,0,0),C,.55,n=7);o.merge(M(),(0,0,0));t=g.uniform(-.7,.7);m.merge(o,tuple(q+n*k*.25),rz=t,rx=pi/2*0);S(m,'steel',.008,tuple(q+n*(k*.95)),STL_,1,n=5)
            y+=g.uniform(.24,.40)
    top=H/2-.10
    for i in range(belay):
        x=-W/2+W*(i+.5)/belay+.12;q,n=at(x,top-.35);zt=q[2]+.16;b8(m,'enamel',.22,.30,.16,x,top-.12,zt-.02,(RE,BL,GN)[(i+seed)%3],r=.03);T(m,'cotton',[(x,top-.27,zt),(x+.01,0,max(zt,.75)),(x,-H/2+1.15,max(zt,.80))],.006,6,HUE[(i*3+seed)%8],k=5);ring(m,'steel',.035,.006,(x,-H/2+1.10,max(zt,.80)),STL_,n=14,rx=pi/2,q=6)
    return m
def rccrm():   # a thick mat to land on
    m=M();b8(m,'leather',3.0,.30,2.0,0,.15,0,(1,1,1),r=.04);[pbx(m,'black',.004,.006,2.0,x,.299,0,(.5,.5,.5)) for x in(-.75,0,.75)];pbx(m,'black',2.92,.05,.004,0,.15,1.0005,(.7,.7,.7));return m
def rchrn():   # harnesses, helmets and ropes on a board
    m=M();W=1.60;b8(m,'oak',W,.09,.024,0,.38,.012,WD,r=.004);b8(m,'oak',W,.09,.024,0,-.10,.012,WD,r=.004);
    for i in range(5):
        x=-.64+.32*i;cZ(m,'steel',.008,.12,x,.38,.075,STL_,n=8);C=HUE[(i*2+1)%8];o=M();L(o,'plas',[(.115,0),(.122,.012),(.118,.06),(.090,.105),(.045,.125),(0,.130)],(0,0,0),C=C,n=22,sm=1);pbx(o,'black',.05,.004,.16,0,.127,0,(1,1,1));m.merge(o,(x,.395,.125),rx=.35)
    for i in range(3):
        x=-.55+.36*i;cZ(m,'steel',.008,.12,x,-.10,.075,STL_,n=8);C=HUE[(i+2)%8];b8(m,'cotton',.21,.045,.05,x,-.20,.085,C,r=.015);ring(m,'steel',.022,.005,(x,-.235,.118),STL_,n=12,rx=pi/2,q=6)
        for s in(-1,1):T(m,'cotton',[(x+s*.09,-.21,.085),(x+s*.13,-.33,.10),(x+s*.09,-.44,.10),(x+s*.03,-.36,.115),(x+s*.02,-.235,.105)],.013,6,C,k=5);
        rod(m,'cotton',(x-.02,-.12,.085),(x-.09,-.19,.085),.006,BK,5);rod(m,'cotton',(x+.02,-.12,.085),(x+.09,-.19,.085),.006,BK,5)
    x=.55;cZ(m,'steel',.010,.16,x,-.10,.095,STL_,n=8)
    for i in range(7):o=M();ring(o,'cotton',.15,.0085,(0,0,0),(.85,.50,.16) if i%2 else (.90,.60,.24),n=30,rx=pi/2,q=6);m.merge(o,(x+.006*(i%3-1),-.26-.004*i,.045+.017*i),rz=.1*i)
    return m
def shoes_(m,W,H,rows,k,seed,z0,D,cols,sole=(.85,.84,.80)):   # pairs standing on sloping shelves
    g=rnd(seed)
    for j in range(rows):
        y=.16+(H-.30)*j/(rows-1) if rows>1 else .2
        for i in range(k):
            if g.rand()<.10:continue
            C=cols[int(g.randint(len(cols)))];x=-W/2+W*(i+.5)/k
            for s in(-.048,.048):b8(m,'black',.080,.018,.27,x+s,y+.024,z0,sole,r=.006);b8(m,'leather',.076,.052,.15,x+s,y+.055,z0+.055,C,r=.022);b8(m,'leather',.074,.085,.12,x+s,y+.070,z0-.070,C,r=.024);pbx(m,'cotton',.030,.004,.07,x+s,y+.083,z0+.035,WH)
def rcshr(H=1.50,W=1.60,rows=5,k=6,seed=3,cols=(BL,RE,GN,OR_,(.45,.26,.58))):   # borrowed climbing shoes on open shelves
    m=M();[b8(m,'oak',.028,H,.34,s*(W/2+.014),H/2,0,WD,r=.004) for s in(-1,1)]
    for j in range(rows):y=.16+(H-.30)*j/(rows-1);b8(m,'oak',W,.022,.33,0,y,0,WD,r=.003);pbx(m,'oak',W,.05,.014,0,y+.03,-.158,WDD)
    b8(m,'oak',W+.056,.028,.36,0,H+.014,0,WD,r=.004);shoes_(m,W-.06,H,rows,k,seed,0,.3,cols);return m
# ---- squash
def rcsqw():   # the front wall of a squash court: the out line, the service line, the tin along the floor
    m=M();W=6.36;H=4.62;y0=-H/2
    for y in(1.78+.025,4.57+.025):pbx(m,'enamel',W,.05,.002,0,y0+y,.0015,RE)
    b8(m,'alu',W,.455,.020,0,y0+.2275,.014,(.80,.80,.79),r=.002);b8(m,'enamel',W,.05,.045,0,y0+.455,.0225,RE,r=.012);return m
def rcsqf():   # squash lines on the floor
    m=M();l=lambda P,c=False:strip(m,'enamel',P,.05,RE,.003,close=c);W,L_=6.36,9.72;zs=-L_/2+5.44+.025;l([(-W/2,zs),(W/2,zs)]);l([(0,zs),(0,L_/2)])
    for s in(-1,1):l([(s*(W/2-1.6-.025),zs),(s*(W/2-1.6-.025),zs+1.6+.05),(s*W/2,zs+1.6+.05)])
    return m
def rcsqs():   # the slanting out line and service box height for a side wall
    m=M();L_=9.72;H=4.62;y0=-H/2;strip(m,'enamel',[(-L_/2,y0+4.57),(L_/2,y0+2.13)],.05,RE,.0015,up=(0,0,1));return m
def rackt(m,x,y,z,C,o=1):   # one squash racket hanging head up
    T(m,'gloss',[(x+.092*np.cos(t),y+.135*np.sin(t),z) for t in np.linspace(-pi/2+.0,pi*1.5,25)],.0065,6,C);[rod(m,'cotton',(x+a,y-.135*np.sqrt(max(0,1-(a/.092)**2)),z),(x+a,y+.135*np.sqrt(max(0,1-(a/.092)**2)),z),.0011,WH,3) for a in np.linspace(-.075,.075,8)]
    [rod(m,'cotton',(x-.092*np.sqrt(max(0,1-(b/.135)**2)),y+b,z),(x+.092*np.sqrt(max(0,1-(b/.135)**2)),y+b,z),.0011,WH,3) for b in np.linspace(-.115,.115,11)];rod(m,'gloss',(x,y-.135,z),(x,y-.34,z),.006,C,6);rod(m,'black',(x,y-.34,z),(x,y-.54,z),.0135,(1,1,1),8)
def rcsqr():   # rackets, eye guards and little rubber balls
    m=M();W=1.30;b8(m,'oak',W,.80,.018,0,0,.009,WD,r=.004)
    for i in range(5):x=-.50+.25*i;[cZ(m,'steel',.005,.05,x+s*.03,.07,.040,STL_,n=6) for s in(-1,1)];rackt(m,x,.20,.050,HUE[(i*3)%8])
    b8(m,'oak',W,.018,.13,0,-.375,.075,WD,r=.003);pbx(m,'oak',W,.05,.012,0,-.350,.137,WD)
    for i in range(3):x=-.42+.24*i;T(m,'clear',[(x-.075,-.335,.05),(x-.06,-.335,.10),(x,-.335,.115),(x+.06,-.335,.10),(x+.075,-.335,.05)],.020,8,(.8,.9,.95),k=5);T(m,'black',[(x-.075,-.335,.05),(x-.02,-.335,.032),(x+.02,-.335,.032),(x+.075,-.335,.05)],.004,5,(1,1,1),k=4)
    for i in range(6):S(m,'matte',.020,(.24+.052*i,-.346,.075),(.05,.05,.055),1,n=10);S(m,'gloss',.004,(.24+.052*i,-.330,.086),YE,1,n=5)
    return m
# ---- bowling
def pin_(m,x,y,z,n=16):   # a bowling pin, 38 cm tall
    L(m,'gloss',[(0,0),(.0258,0),(.0285,.006),(.0445,.060),(.0605,.115),(.0555,.165),(.0375,.215),(.0238,.255),(.0250,.290),(.0315,.330),(.0290,.360),(.017,.378),(0,.381)],(x,y,z),C=WH,n=n,sm=2);[L(m,'gloss',[(a,b),(c,d)],(x,y,z),C=RE,n=n) for a,b,c,d in((.0262,.235,.0247,.248),(.0247,.264,.0252,.276))]
TENS=[(0,0),(-.1524,-.264),(.1524,-.264),(-.3048,-.528),(0,-.528),(.3048,-.528),(-.4572,-.792),(-.1524,-.792),(.1524,-.792),(.4572,-.792)]
def rclan():   # one lane: 60 feet from the foul line to the first pin, 41 1/2 inches wide, a gutter on each side; arrows and dots, ten pins at the end
    m=M();L0=19.3;zf=L0/2;w=1.054;n=39;h=.052;bw=w/n;g=rnd(6)
    for i in range(n):
        c=(.86,.67,.44) if i%3 else (.78,.58,.36);c=tuple(np.array(c)*g.uniform(.93,1.05));pbx(m,'oak',bw,h,L0,-w/2+bw*(i+.5),h/2,0,c)
    pbx(m,'gloss',w,.002,.028,0,h+.0005,zf-.014,BK)
    for s in(-1,1):
        t=np.linspace(0,pi,9);r=.112;xc=s*(w/2+r+.004);V=[];U=[];F=[];N=[]
        for z in(zf,-zf):
            for q in t:V.append((xc+r*np.cos(q),h-.006-.046*np.sin(q),z));N.append((-np.cos(q)*.4,np.sin(q)+.2,0));U.append((q*r,z))
        for i in range(8):F+=[(i,i+1,i+10),(i,i+10,i+9)]
        V=np.array(V);F=np.array(F);nn=np.cross(V[F[3,1]]-V[F[3,0]],V[F[3,2]]-V[F[3,0]]);F=F if nn[1]>0 else F[:,::-1];m.add('plas',V,F,np.array(U),(.20,.21,.23),np.array(N));pbx(m,'plas',.018,h+.008,L0,xc+s*(r+.006),h/2,0,(.20,.21,.23))
    for k in range(-3,4):   # seven arrows, the middle one farthest
        x=k*bw*5;z=zf-4.57+abs(k)*.0-(3-abs(k))*.10;P=np.array([(x-.016,h+.0008,z+.075),(x+.016,h+.0008,z+.075),(x,h+.0008,z-.075)]);m.add('oak',P,np.array([(0,1,2)]),P[:,[0,2]],(.22,.12,.07),np.tile((0.,1,0),(3,1)))
    for k in(3,5,8,11,14):
        for s in(-1,1):cY(m,'oak',.0095,.0012,s*(w/2-bw*(k-.5)),h,zf-2.05,(.22,.12,.07),n=8)
    zp=zf-18.29
    for x,z in TENS:pin_(m,x,h,zp+z)
    return m
def rcmsk():   # the front of the pin machines over two lanes: a painted panel, a sweep bar, dark behind, lamps on the pins
    m=M();W=3.42;b8(m,'enamel',W,1.02,.05,0,1.37,.62,(1,1,1),r=.006);pbx(m,'black',W,1.88,.02,0,.94,-.62,(.5,.5,.5));[pbx(m,'black',.05,1.88,1.24,x,.94,0,(.6,.6,.6)) for x in(-W/2+.025,0,W/2-.025)];pbx(m,'black',W,.02,1.26,0,1.87,0,(.5,.5,.5))
    for s in(-1,1):
        x=s*W/4;b8(m,'enamel',1.40,.12,.05,x,.80,.50,(1,1,1),r=.01);[rod(m,'steel',(x+a,.80,.48),(x+a,1.30,.15),.012,GR,6) for a in(-.66,.66)];pbx(m,'glow',1.36,.03,.05,x,.90,.40,(1,.97,.90));pbx(m,'black',1.52,.40,.03,x,.24,-.55,(.8,.8,.8))
    for i,(x,y,r,C) in enumerate(((-1.18,1.42,.30,YE),(-.52,1.30,.20,RE),(.10,1.50,.24,WH),(.72,1.30,.32,TL),(1.36,1.52,.18,OR_))):cZ(m,'enamel',r,.004,x,y,.647,C,n=40);cZ(m,'enamel',r*.55,.004,x,y,.650,BK if i%2 else WH,n=32)
    return m
def bowl_(m,x,y,z,C,g):
    S(m,'gloss',.108,(x,y,z),C,1,n=20);q=g.uniform(0,6.28)
    for a in(0,.24,.12):b=(.04,.04,-.045)[int(a*8.4)%3];v=np.array([np.sin(a-.12)*.9,1.,b*4]);v/=np.linalg.norm(v);S(m,'black',.012,(x+v[0]*.099,y+v[1]*.099,z+v[2]*.099),(.6,.6,.6),1,n=8)
BWC=[(.10,.16,.42),(.50,.07,.10),(.08,.32,.24),(.32,.12,.42),(.78,.38,.08),(.06,.07,.09),(.10,.42,.52),(.66,.18,.38)]
def rcret():   # the ball return: balls come up out of the floor onto a round tray
    m=M();g=rnd(8);L(m,'enamel',[(0,0),(.20,0),(.24,.02),(.22,.40),(.30,.52)],(0,0,.0),C=GR,n=28,sm=1);b8(m,'enamel',.40,.16,1.55,0,.60,-.02,(1,1,1),r=.05);b8(m,'enamel',.44,.36,.42,0,.70,-.70,(1,1,1),r=.10);pbx(m,'black',.27,.24,.01,0,.70,-.488,(.6,.6,.6))
    for s in(-1,1):b8(m,'black',.035,.05,1.20,s*.17,.70,.12,(1,1,1),r=.015)
    for i in range(5):bowl_(m,.055*(1 if i%2 else -1)*.0,.79,-.33+.225*i,BWC[i],g)
    return m
def rcbls():   # a rack of house balls, two shelves
    m=M();g=rnd(2);W=1.90
    for s in(-1,1):b8(m,'enamel',.05,.86,.42,s*W/2,.43,0,GR,r=.01)
    for y,z in((.22,.03),(.60,-.03)):
        for e in(-.075,.075):cX(m,'steel',.013,W,0,y,z+e,STL_,n=8)
        for i in range(8):bowl_(m,-W/2+.13+.2345*i,y+.093,z,BWC[(i*3+int(y*10))%8],g)
    return m
def rcbst():   # a curved bench with a small table, where a team waits its turn
    m=M();n=22;R0,R1=.95,1.40;a0,a1=pi*1.02,pi*1.98
    def seat(r0,r1,y0,y1,C,mat='leather',lean=0.):
        t=np.linspace(a0,a1,n);V=[];U=[]
        for q in t:
            for r,y in((r0,y0),(r0,y1),(r1+lean,y1),(r1,y0)):V.append((r*np.cos(q),y,r*np.sin(q)));U.append((q*r,y+r))
        F=[]
        for i in range(n-1):
            for k in range(4):a,b=4*i+k,4*i+(k+1)%4;F+=[(a,b,b+4),(a,b+4,a+4)]
        F+=[(0,2,1),(0,3,2)];e=4*(n-1);F+=[(e,e+1,e+2),(e,e+2,e+3)];V=np.array(V);F=np.array(F);c=V[F].mean(1);nr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);mid=np.stack([(r0+r1)/2*np.cos(np.arctan2(c[:,2],c[:,0])),np.full(len(c),(y0+y1)/2),(r0+r1)/2*np.sin(np.arctan2(c[:,2],c[:,0]))],1);bad=((c-mid)*nr).sum(1)<0;tg=lambda q:np.array([-np.sin(q),0,np.cos(q)]);bad[-4:]=[(nr[-4+i]@tg(t[0] if i<2 else t[-1]))*(1 if i<2 else -1)>0 for i in range(4)];F[bad]=F[bad][:,::-1]
        P=V[F].reshape(-1,3);NN=np.repeat(np.cross(P[1::3]-P[0::3],P[2::3]-P[0::3]),3,0);NN/=np.linalg.norm(NN,axis=1,keepdims=True)+1e-9;m.add(mat,P,np.arange(len(P)).reshape(-1,3),np.array(U)[F].reshape(-1,2),C,NN)
    seat(R0,R1,.36,.46,(1,1,1));seat(R0+.05,R1-.06,.06,.36,WDD,'oak');seat(R0+.10,R1-.10,.0,.06,BK,'black');seat(R1-.045,R1+.05,.46,.88,(1,1,1),lean=.07);cY(m,'steel',.030,.70,0,0,.10,STL_,n=14);cY(m,'steel',.24,.018,0,0,.10,STL_,n=30);L(m,'oak',[(0,.70),(.42,.70),(.43,.715),(.42,.73),(0,.73)],(0,0,.10),C=WD,n=40);return m
def rcbsh():return rcshr(1.90,1.60,7,6,5,((.80,.22,.16),(.16,.34,.52),(.90,.86,.76)))
# ---- gymnastics
def rcbem():   # a balance beam, 5 m long and 10 cm wide, its top 1.25 m up, with mats
    m=M();b8(m,'pine',5.0,.13,.13,0,1.185,0,WD,r=.02);b8(m,'leather',5.0,.018,.10,0,1.245,0,(.80,.66,.48),r=.006)
    for s in(-1,1):b8(m,'enamel',.09,1.06,.06,s*1.75,.59,0,WH,r=.01);b8(m,'enamel',.10,.05,1.10,s*1.75,.075,0,WH,r=.01);[rod(m,'enamel',(s*1.75,.10,e*.50),(s*1.75,.78,0),.020,WH,8) for e in(-1,1)]
    for z in(-1.02,1.02):b8(m,'leather',5.0,.06,1.60,0,.03,z,(1,1,1),r=.012);[pbx(m,'black',.004,.004,1.60,x,.0605,z,(.6,.6,.6)) for x in(-1.25,0,1.25)]
    return m
def rchib2():   # the high bar
    m=M();W=2.40;H=2.60;cX(m,'steel',.014,W,0,H,0,STL_,n=12)
    for s in(-1,1):
        x=s*W/2;rod(m,'enamel',(x,.03,0),(x,H+.03,0),.028,WH,12);b8(m,'enamel',.30,.03,.30,x,.015,0,BK,r=.006)
        for z in(-1,1):rod(m,'steel',(x,H-.05,0),(x+s*.55,.03,z*1.10),.004,STL_,5);b8(m,'enamel',.10,.02,.10,x+s*.55,.010,z*1.10,BK,r=.004)
    b8(m,'leather',2.0,.10,3.0,0,.05,0,(1,1,1),r=.02);return m
def rcpom():   # the pommel horse
    m=M();b8(m,'leather',1.60,.28,.35,0,.96,0,(.62,.42,.25),r=.11);[b8(m,'enamel',.10,.72,.07,s*.42,.46,0,WH,r=.01) for s in(-1,1)];b8(m,'enamel',1.10,.06,.10,0,.79,0,WH,r=.01)
    for s in(-1,1):b8(m,'enamel',.08,.05,.86,s*.42,.10,0,WH,r=.01);T(m,'pine',[(s*.21,1.09,-.13),(s*.21,1.175,-.115),(s*.21,1.215,-.05),(s*.21,1.215,.05),(s*.21,1.175,.115),(s*.21,1.09,.13)],.017,10,WD,k=6)
    b8(m,'leather',2.60,.08,2.20,0,.04,0,(1,1,1),r=.018);return m
def rcttr():   # a long springy track of air for tumbling
    m=M();L_,W,H=6.0,1.70,.24;b8(m,'leather',W,H,L_,0,H/2,0,(1,1,1),r=.09);pbx(m,'cotton',W-.24,.004,L_-.20,0,H+.001,0,(.93,.94,.94));[pbx(m,'leather',.05,.003,L_-.20,x,H+.004,0,(1,1,1)) for x in(-.40,.40)]
    for i in range(1,20):pbx(m,'cotton',W-.24,.0015,.010,0,H+.004,-L_/2+L_*i/20,(.72,.76,.78))
    cY(m,'black',.045,.02,.60,H-.004,L_/2-.24,(1,1,1),n=14);return m
def rcpit():   # a padded box full of foam cubes
    m=M();g=rnd(12);W,D,H=2.60,2.00,.72;[b8(m,'leather',W,H,.20,0,H/2,s*(D/2-.10),(1,1,1),r=.05) for s in(-1,1)];[b8(m,'leather',.20,H,D-.40,s*(W/2-.10),H/2,0,(1,1,1),r=.05) for s in(-1,1)];pbx(m,'matte',W-.40,.02,D-.40,0,.36,0,BL)
    for j in range(2):
        for i in range(9):
            for k in range(6):o=M();b8(o,'matte',.215,.215,.215,0,0,0,HUE[int(g.randint(5))],r=.012);m.merge(o,(-W/2+.32+.245*i+g.uniform(-.02,.02),.44+.15*j+g.uniform(-.04,.05),-D/2+.33+.268*k+g.uniform(-.02,.02)),ry=g.uniform(0,1.5),rx=g.uniform(-.5,.5),rz=g.uniform(-.4,.4))
    return m
# ---- the lobby and the changing rooms
def rcdsk():   # the front desk: fir slats, a stone top; one part low enough to sit at in a wheelchair
    m=M();W=3.60;A=2.40;xa=-W/2+A/2;xb=W/2-(W-A)/2;H=1.05;HL=.84
    for x,w,h in((xa,A,H),(xb,W-A,HL)):
        pbx(m,'oak',w,h-.14,.50 if h==H else .10,x,.10+(h-.14)/2,0 if h==H else -.20,WDD);n=round(w/.05)
        for i in range(n):b8(m,'oak',.030,h-.15,.022,x-w/2+w*(i+.5)/n,.10+(h-.14)/2,.262 if h==H else -.138,WD,r=.004)
        b8(m,'stone',w+.02,.04,.66 if h==H else .82,x,h-.02,.03,(.90,.90,.88),r=.006)
    pbx(m,'black',A-.10,.10,.40,xa,.05,0,(.8,.8,.8));b8(m,'oak',.05,HL-.04,.60,W/2-.025,(HL-.04)/2,0,WD,r=.004);b8(m,'oak',.04,H-.04,.60,xa+A/2+.0,(H-.04)/2,0,WD,r=.004)
    for x,h in((xa-.35,H),(xb,HL)):b8(m,'black',.46,.29,.018,x,h+.27,-.10,(1,1,1),r=.006);pbx(m,'glow',.44,.27,.002,x,h+.27,-.111,(.30,.46,.55));cY(m,'alu',.014,.13,x,h,-.09,STL_,n=10);cY(m,'alu',.09,.010,x,h,-.09,STL_,n=20)
    x=xa+.55;L(m,'ceramic',[(0,H),(.055,H),(.07,H+.10),(.062,H+.10),(.05,H+.012),(0,H+.012)],(x,0,.02),C=WH,n=24)
    for i in range(9):a=2.4*i;T(m,'leafm',[(x,H+.05,.02),(x+.05*np.cos(a),H+.18,.02+.05*np.sin(a)),(x+.11*np.cos(a),H+.20+.03*(i%3),.02+.11*np.sin(a))],.006,5,(.42,.62,.36),k=4)
    [b8(m,'paper',.10,.004,.15,xa-.95+.02*i*0,H+.003+.0042*i,.12,(WH,YE,TL)[i%3],r=0) for i in range(6)];return m
def rcbot():   # two drinking fountains, one lower, and a spout for bottles
    m=M()
    for x,y in((-.23,-.12),(.23,.06)):b8(m,'alu',.42,.10,.40,x,y,.20,STL_,r=.03);b8(m,'alu',.36,.20,.24,x,y-.14,.12,STL_,r=.04);cY(m,'black',.022,.003,x,y+.049,.20,(1,1,1),n=14);T(m,'steel',[(x-.13,y+.04,.12),(x-.13,y+.085,.13),(x-.10,y+.092,.16)],.009,8,STL_,k=4);b8(m,'steel',.10,.03,.015,x,y-.01,.405,STL_,r=.004)
    b8(m,'alu',.42,.62,.07,.23,.46,.035,STL_,r=.012);b8(m,'black',.26,.34,.02,.23,.40,.066,(1,1,1),r=.01);cY(m,'steel',.012,.03,.23,.53,.085,STL_,n=10);pbx(m,'glow',.05,.016,.002,.23,.70,.0715,(.30,.85,.45));return m
def rclkr():   # lockers with wood-colored doors, three high, a sloping top so that nothing gathers dust
    m=M();W,H,D=1.20,1.83,.46;b8(m,'enamel',W,.10,D-.06,0,.05,-.02,BK,r=.004);pbx(m,'enamel',W,H-.10,D-.022,0,.10+(H-.10)/2,-.011,GR)
    for i in range(4):
        for j in range(3):x=-W/2+W*(i+.5)/4;y=.10+(H-.10)*(j+.5)/3;b8(m,'oak',W/4-.008,(H-.10)/3-.008,.020,x,y,D/2-.012,WD,r=.003);b8(m,'steel',.030,.055,.012,x+.11,y,D/2+.003,STL_,r=.004);cZ(m,'black',.008,.003,x+.11,y-.010,D/2+.010,(1,1,1),n=8);[cZ(m,'black',.006,.001,x-.03+.03*k,y+.22,D/2-.001,(1,1,1),n=8) for k in range(3)]
    n=np.array([0,np.cos(.5),np.sin(.5)]);a=D/2;o=M();b8(o,'enamel',W,.014,D/np.cos(.5)+.01,0,0,0,GR,r=.002);m.merge(o,(0,H+a*np.tan(.5),0),rx=.5)
    for s in(-1,1):
        P=np.array([(s*W/2,H,a),(s*W/2,H,-a),(s*W/2,H+2*a*np.tan(.5),-a)]);f=np.array([(0,1,2)]);nn=np.cross(P[1]-P[0],P[2]-P[0]);m.add('enamel',P,f if nn[0]*s>0 else f[:,::-1],P[:,1:],GR,np.tile((float(s),0,0),(3,1)))
    return m
def rclbn():m=M();[b8(m,'oak',1.50,.036,.115,0,.44,-.125+.125*i,WD,r=.008) for i in range(3)];[(b8(m,'enamel',.05,.40,.05,x,.21,0,BK,r=.006),b8(m,'enamel',.05,.03,.34,x,.412,0,BK,r=.006),b8(m,'enamel',.08,.015,.34,x,.008,0,BK,r=.004)) for x in(-.52,.52)];return m
def rccub(W=1.60,H=1.52,nx=4,ny=4):   # open shelves for shoes and bags
    m=M();D=.40;g=rnd(9);[b8(m,'oak',.022,H,D,-W/2+W*i/nx,H/2,0,WD,r=.003) for i in range(nx+1)];[b8(m,'oak',W+.022,.022,D,0,.05+(H-.06)*j/ny,0,WD,r=.003) for j in range(ny+1)];pbx(m,'oak',W,H-.05,.010,0,H/2+.02,-D/2+.005,WDD)
    for i in range(nx):
        for j in range(ny):
            x=-W/2+W*(i+.5)/nx;y=.062+(H-.06)*j/ny;C=HUE[int(g.randint(8))];k=g.rand()
            if k<.30:[(b8(m,'black',.080,.018,.26,x+s,y+.009,0,WH,r=.006),b8(m,'cotton',.074,.06,.15,x+s,y+.042,.05,C,r=.022),b8(m,'cotton',.074,.09,.11,x+s,y+.055,-.07,C,r=.026)) for s in(-.05,.05)]
            elif k<.55:b8(m,'cotton',.28,.20,.24,x,y+.10,-.02,C,r=.07);T(m,'cotton',[(x-.08,y+.18,.06),(x-.05,y+.27,.06),(x+.05,y+.27,.06),(x+.08,y+.18,.06)],.010,6,BK,k=4)
            elif k<.70:[b8(m,'cotton',.26,.035,.22,x,y+.018+.036*q,0,(WH,TL,WH)[q],r=.014) for q in range(3)]
            elif k<.80:S(m,'gloss',.105,(x,y+.105,0),C,1,n=16)
    return m
def rcaed():   # a cabinet with a heart starter
    m=M();b8(m,'enamel',.38,.38,.17,0,0,.085,WH,r=.012);pbx(m,'clear',.30,.30,.006,0,0,.172,(.90,.94,.94));b8(m,'plas',.24,.22,.03,0,-.02,.150,YE,r=.02);b8(m,'plas',.13,.05,.012,0,.005,.168,GN,r=.01)
    t=np.linspace(0,2*pi,30,endpoint=False);P=[(0,.112,.200)]+[(.0034*16*np.sin(q)**3*1.25,.112+.0034*(13*np.cos(q)-5*np.cos(2*q)-2*np.cos(3*q)-np.cos(4*q))*1.25,.200) for q in t];m.add('gloss',np.array(P),np.array([(0,1+(i+1)%30,1+i) for i in range(30)]),np.array(P)[:,:2],RE,np.tile((0.,0,1),(31,1)));b8(m,'enamel',.38,.012,.03,0,-.185,.17,RE,r=.004);b8(m,'plas',.05,.04,.03,0,.21,.05,RE,r=.01);return m
def cup_(m,x,y,z,h,C,g):
    L(m,'brass',[(0,.0),(.30,.0),(.30,.06),(.10,.12),(.075,.30),(.14,.36),(.34,.52),(.42,.78),(.44,1.0),(.40,1.0),(.36,.72),(0,.50)],(0,0,0),C=C,n=26) if 0 else None
    s=h*.44;pr=[(0,0),(.62*s,0),(.62*s,.05*h),(.24*s,.10*h),(.17*s,.28*h),(.30*s,.33*h),(.72*s,.46*h),(.93*s,.72*h),(1.0*s,1.0*h),(.94*s,1.0*h),(.80*s,.68*h),(0,.46*h)];b8(m,'black',1.36*s,.18*h,1.36*s,x,y+.09*h,z,(.6,.5,.45),r=.004);L(m,'brass',pr,(x,y+.18*h,z),C=C,n=26,sm=1)
    for e in(-1,1):T(m,'brass',[(x+e*.90*s,y+(.18+.90)*h,z),(x+e*1.38*s,y+(.18+.86)*h,z),(x+e*1.28*s,y+(.18+.62)*h,z),(x+e*.72*s,y+(.18+.50)*h,z)],.045*s+.002,8,C,k=5)
def rctro():   # a glass case of cups, medals and a signed ball
    m=M();W,H,D=1.60,2.00,.45;g=rnd(5);b8(m,'oak',W,.42,D,0,.21,0,WD,r=.006);b8(m,'oak',W,.10,D,0,H-.05,0,WD,r=.006);pbx(m,'oak',W-.02,H-.5,.014,0,.42+(H-.52)/2,-D/2+.008,WDD);[b8(m,'oak',.03,H-.52,.03,s*(W/2-.015),.42+(H-.52)/2,z,WD,r=.003) for s in(-1,1) for z in(-D/2+.015,D/2-.015)];pbx(m,'clear',W-.06,H-.53,.006,0,.42+(H-.52)/2,D/2-.012,(.92,.95,.95));[pbx(m,'clear',.006,H-.53,D-.06,s*(W/2-.012),.42+(H-.52)/2,0,(.92,.95,.95)) for s in(-1,1)];[pbx(m,'clear',W-.06,.008,D-.06,0,y,0,(.88,.94,.92)) for y in(.92,1.40)];pbx(m,'glow',W-.10,.006,.03,0,H-.104,.10,(1,.95,.86))
    GO,SI,BZ_=(.92,.70,.32),(.82,.83,.84),(.68,.43,.24)
    for i,(x,y,h,C) in enumerate(((-.52,.425,.36,GO),(0,.425,.30,SI),(.50,.425,.34,GO),(-.56,.925,.24,BZ_),(-.18,.925,.32,GO),(.56,.925,.26,SI),(-.50,1.405,.28,SI),(.44,1.405,.34,GO))):cup_(m,x,y,0,h,C,g)
    ball_(m,.119,(.20,1.055,0),(.72,.33,.13),'matte',(.4,.4,.4));cY(m,'black',.07,.018,.20,.925,0,(.6,.5,.45),n=20)
    for i in range(3):x=-.10+.13*i;b8(m,'cotton',.022,.16,.004,x,1.66,-.10,(BL,RE,GN)[i],r=.001);cZ(m,'brass',.034,.006,x,1.555,-.10,(GO,SI,BZ_)[i],n=22)
    return m
def rcpen():   # five felt pennants on a cord
    m=M()
    for i in range(5):
        x=-1.0+.5*i;y=-.05*(1-((i-2)/2)**2)-.02;C=HUE[(i*2+2)%8];P=np.array([(x-.17,y,.012),(x+.17,y,.012),(x,y-.62,.012)]);m.add('wool',P,np.array([(0,2,1)]),P[:,:2],C,np.tile((0.,0,1),(3,1)));P2=P.copy();P2[:,2]=.009;m.add('wool',P2,np.array([(0,1,2)]),P[:,:2],C,np.tile((0.,0,-1),(3,1)));b8(m,'wool',.34,.04,.006,x,y-.02,.012,WH,r=.001);cZ(m,'wool',.065,.003,x,y-.18,.014,WH,n=20)
    T(m,'cotton',[(-1.25,.03,.012),(-.6,-.035,.012),(0,-.06,.012),(.6,-.035,.012),(1.25,.03,.012)],.004,6,WH,k=6);return m
def fruit_(m,x,y,z,k,g):
    if k==0:S(m,'matte',.040,(x,y+.038,z),(.92,.50,.10),1,n=12)
    elif k==1:S(m,'gloss',.038,(x,y+.036,z),(.72,.10,.10),.95,n=12)
    elif k==2:T(m,'matte',[(x-.07,y+.03,z),(x-.03,y+.02,z+.02),(x+.03,y+.02,z+.02),(x+.07,y+.035,z)],.016,8,(.94,.78,.22),k=4)
    else:S(m,'gloss',.034,(x,y+.033,z),(.40,.62,.18),.95,n=12)
def rcjui():   # the juice bar: a counter with fruit behind glass, a juicer, a blender, glasses
    m=M();g=rnd(7);W=2.60;H=1.04;pbx(m,'oak',W,H-.14,.52,0,.10+(H-.14)/2,-.05,WDD);pbx(m,'black',W-.08,.10,.44,0,.05,-.05,(.7,.7,.7));n=52
    for i in range(n):b8(m,'oak',.030,H-.16,.020,-W/2+W*(i+.5)/n,.10+(H-.14)/2,.222,WD,r=.004)
    b8(m,'stone',W+.04,.04,.72,0,H-.02,0,(.90,.90,.88),r=.006)
    for x in(-.90,-.30):   # two bins of fruit under a glass cover
        b8(m,'oak',.52,.08,.34,x,H+.04,.08,WD,r=.004)
        for i in range(5):
            for j in range(3):fruit_(m,x-.19+.095*i,H+.062,-.02+.10*j,(0 if x<-.5 else 1) if (i+j)%4 else (3 if x>-.5 else 2),g)
    pbx(m,'clear',1.20,.30,.008,-.60,H+.18,.27,(.92,.95,.95));pbx(m,'clear',1.20,.008,.30,-.60,H+.33,.12,(.92,.95,.95));[pbx(m,'clear',.008,.30,.30,-.60+s*.60,H+.18,.12,(.92,.95,.95)) for s in(-1,1)]
    x=.36;b8(m,'plas',.20,.20,.22,x,H+.10,-.04,BK,r=.03);L(m,'clear',[(.060,H+.21),(.085,H+.46),(.082,H+.46),(.056,H+.22),(0,H+.22)],(x,0,-.04),C=(.92,.95,.95),n=22);L(m,'gloss',[(0,H+.222),(.057,H+.222),(.073,H+.36),(0,H+.36)],(x,0,-.04),C=(.93,.55,.16),n=20);cY(m,'black',.088,.03,x,H+.46,-.04,(1,1,1),n=20)
    x=.74;b8(m,'steel',.20,.30,.26,x,H+.15,-.06,STL_,r=.03);cY(m,'steel',.045,.16,x,H+.30,-.06,STL_,n=16);T(m,'steel',[(x,H+.18,.06),(x,H+.17,.12),(x,H+.13,.13)],.012,8,STL_,k=3)
    for i in range(6):q=1.02+.085*(i%3),-.10+.10*(i//3);L(m,'clear',[(0,H),(.028,H),(.036,H+.12),(.034,H+.12),(.026,H+.008),(0,H+.008)],(q[0],0,q[1]),C=(.92,.95,.95),n=16);L(m,'gloss',[(0,H+.009),(.0262,H+.009),(.0325,H+.09),(0,H+.09)],(q[0],0,q[1]),C=((.93,.55,.16),(.80,.18,.26),(.46,.66,.24))[i%3],n=14)
    return m
# ---- children, skaters, bicycles, outdoors
def wedge_(m,mat,x0,x1,y,z0,z1,C,steps=0):
    P=[(x0,0),(x1,0),(x1,y)] if not steps else None
    if steps:
        for i in range(steps):a=x0+(x1-x0)*i/steps;b8(m,mat,(x1-x0)/steps,y*(i+1)/steps,z1-z0,a+(x1-x0)/steps/2,y*(i+1)/steps/2,(z0+z1)/2,C if i%2 else tuple(np.array(C)*.9),r=.02)
        return
    V=[];F=[];N=[]
    for z,s in((z0,-1),(z1,1)):k=len(V);V+=[(a,b,z) for a,b in P];N+=[(0,0,s)]*3;F.append((k,k+1,k+2) if (s>0)==((x1-x0)*y>0) else (k,k+2,k+1))
    for (a,b),(c,d) in((P[0],P[2]),(P[1],P[2])):
        k=len(V);n=np.array([-(d-b),c-a,0.]);n=n/np.linalg.norm(n);cx=(x0+x1*2)/3
        if n@np.array([(a+c)/2-cx,(b+d)/2-y/3,0])<0:n=-n
        V+=[(a,b,z0),(c,d,z0),(c,d,z1),(a,b,z1)];N+=[tuple(n)]*4;q=np.cross(np.array(V[k+1])-V[k],np.array(V[k+2])-V[k]);F+=[(k,k+1,k+2),(k,k+2,k+3)] if q@n>0 else [(k,k+2,k+1),(k,k+3,k+2)]
    V=np.array(V,float);m.add(mat,V,np.array(F),V[:,[0,1]]+V[:,[2,2]]*.0,C,np.array(N,float))
def rcsof():   # soft blocks to climb: steps, a bridge with a tunnel, a slide
    m=M();wedge_(m,'leather',-1.55,-.75,.60,-.40,.40,TL,3);[b8(m,'leather',.22,.42,.80,s*.44+.0,.21,0,YE,r=.02) for s in(-1,1)];b8(m,'leather',1.50,.18,.80,0,.51,0,RE,r=.03);wedge_(m,'leather',1.85,.75,.60,-.40,.40,BL);cX(m,'leather',.17,.90,-.10,.17,1.0,GN,n=30);ring(m,'leather',.30,.11,(1.25,.11,1.05),OR_,n=34,q=14)
    b8(m,'leather',3.60,.045,2.50,.10,.0225,.40,(.62,.70,.74),r=.012);[S(m,'leather',.13,(-1.2,.17,1.05),(.45,.26,.58),1,n=18)];return m
def rcair():   # an air hockey table
    m=M();W,D,H=1.10,2.10,.80;b8(m,'enamel',W,.20,D,0,H-.10,0,BK,r=.03);pbx(m,'gloss',W-.14,.004,D-.14,0,H+.002,0,WH)
    for a in((W,.05,.07,0,D/2-.035),(W,.05,.07,0,-D/2+.035)):b8(m,'enamel',a[0],a[1]+.02,a[2],a[3],H+.020,a[4],BL,r=.012)
    for s in(-1,1):b8(m,'enamel',.07,.07,D-.14,s*(W/2-.035),H+.020,0,BL,r=.012);b8(m,'black',.34,.045,.075,0,H-.004,s*(D/2-.035),(.5,.5,.5),r=.002)
    pbx(m,'gloss',W-.14,.001,.02,0,H+.0048,0,RE);strip(m,'gloss',arc_(0,0,.16,0,2*pi,33)[:-1],.014,RE,H+.0056,close=True);[strip(m,'gloss',arc_(0,s*(D/2-.07),.24,pi if s>0 else 0,2*pi if s>0 else pi,20),.012,BL,H+.0056) for s in(-1,1)]
    for z in(-.70,.62):L(m,'plas',[(0,0),(.048,0),(.050,.010),(.040,.018),(.018,.022),(.016,.060),(.020,.068),(0,.072)],(.10*(1 if z>0 else -1.4),H+.005,z),C=RE,n=24)
    cY(m,'plas',.038,.006,.12,H+.005,.10,YE,n=24);[b8(m,'enamel',.12,H-.20,.12,x*(W/2-.14),(H-.20)/2,z*(D/2-.24),BK,r=.015) for x in(-1,1) for z in(-1,1)];return m
def skbd(m,C,**k):   # one skateboard, wheels down, along x
    o=M();X=np.r_[-.40,-.394,-.38,-.36,-.335,-.30,-.15,.15,.30,.335,.36,.38,.394,.40];n=len(X)-1;Y=.105+.055*np.clip((abs(X)-.26)/.14,0,1)**1.6;w=lambda x:.100*np.sqrt(np.clip(1-np.clip((abs(x)-.30)/.1001,0,1)**2,.0,1))
    for mt,dy,c,s in(('black',.006,(.9,.9,.9),1),('oak',-.006,C,-1)):
        V=[];F=[];N=[]
        for x,y in zip(X,Y):V+=[(x,y+dy,-w(x)),(x,y+dy,w(x))];N+=[(0,s,0)]*2
        for i in range(n):a=2*i;q=[(a,a+1,a+3),(a,a+3,a+2)];F+=q if s>0 else [t[::-1] for t in q]
        o.add(mt,np.array(V),np.array(F),np.array(V)[:,[0,2]],c,np.array(N,float))
    for z in(-1,1):T(o,'oak',[(x,y,z*w(x)) for x,y in zip(X,Y)],.0062,5,WD)
    for x in(-.215,.215):b8(o,'steel',.06,.035,.05,x,.078,0,STL_,r=.004);cZ(o,'steel',.005,.18,x,.052,0,STL_,n=6);[cZ(o,'plas',.026,.034,x,.026+.0,z*.078+0,WH,n=14) for z in(-1,1)]
    m.merge(o,**k) if k else m.merge(o,(0,0,0))
def rcskb():   # boards and helmets to borrow, on the wall
    m=M();W=1.70;b8(m,'oak',W,1.10,.018,0,0,.009,WD,r=.004)
    for i in range(4):
        x=-.60+.30*i;o=M();skbd(o,HUE[(i*2)%8]);p=M();p.merge(o,(0,0,0),rz=pi/2);q=M();q.merge(p,(0,0,0),ry=-pi/2);zl=min(float(g[0][:,2].min()) for l in q.p.values() for g in l);m.merge(q,(x,-.02,.022-zl));[cZ(m,'steel',.006,.11,x+s*.06,.20,.070,STL_,n=6) for s in(-1,1)]
    for i in range(3):o=M();L(o,'plas',[(.118,0),(.125,.012),(.122,.07),(.094,.118),(.045,.140),(0,.144)],(0,0,0),C=HUE[(i*3+2)%8],n=22,sm=1);x=.62;cZ(m,'steel',.008,.10,x,.36-.33*i,.065,STL_,n=8);m.merge(o,(x,.36-.33*i,.13),rx=.5)
    return m
def rcbks():   # a stand that holds a bicycle for repair, with a tray of tools
    m=M();cY(m,'enamel',.22,.02,0,0,0,BK,n=28);cY(m,'steel',.024,1.42,0,.02,0,STL_,n=14);b8(m,'enamel',.10,.12,.09,0,1.40,0,RE,r=.02);cX(m,'steel',.018,.34,.18,1.40,0,STL_,n=10);[b8(m,'plas',.09,.045,.07,.38,1.40+s*.032,0,BK,r=.012) for s in(-1,1)]
    b8(m,'enamel',.42,.025,.26,0,.92,.17,RE,r=.006);[b8(m,'enamel',.42,.05,.010,0,.94,.17+s*.125,RE,r=.003) for s in(-1,1)];[b8(m,'steel',.014,.008,.17,-.15+.055*i,.938,.17,STL_,r=.002) for i in range(4)];[cZ(m,'plas',.012,.09,.10+.05*i,.945,.17,(YE,BL)[i],n=10) for i in range(2)];return m
def rcbrk():   # hoops of steel for five bicycles, with two bicycles' worth of room between
    m=M();[b8(m,'steel',2.60,.02,.06,0,.010,z,GR,r=.004) for z in(-.30,.30)];[T(m,'steel',[(-1.12+.56*i,.02,-.30),(-1.12+.56*i,.62,-.30),(-1.12+.56*i,.80,-.19),(-1.12+.56*i,.86,0),(-1.12+.56*i,.80,.19),(-1.12+.56*i,.62,.30),(-1.12+.56*i,.02,.30)],.024,10,(1,1,1),k=6) for i in range(5)];return m
def rcoft():   # outdoor exercise: a frame with a chest press for two
    m=M();rod(m,'enamel',(0,0,0),(0,1.95,0),.055,(1,1,1),16);S(m,'enamel',.056,(0,1.95,0),(1,1,1),1,n=14);cY(m,'enamel',.16,.02,0,0,0,GR,n=24)
    for s in(-1,1):
        b8(m,'plas',.36,.045,.36,s*.62,.46,0,BK,r=.018);o=M();b8(o,'plas',.045,.46,.36,0,.23,0,BK,r=.018);m.merge(o,(s*.44,.50,0),rz=s*.12);rod(m,'enamel',(s*.05,.44,0),(s*.62,.43,0),.028,(1,1,1),10)
        for z in(-1,1):T(m,'enamel',[(s*.04,1.50,z*.06),(s*.30,1.48,z*.30),(s*.62,1.10,z*.30),(s*.66,.98,z*.30)],.019,8,(1,1,1),k=5);cX(m,'black',.021,.13,s*.70,.97,z*.30,(1,1,1),n=10)
    return m
# ---- a glass door with a bar to push, stalls, showers and sinks, the lines of the track, a slow giant fan, a duct of cloth
def psdoor(n=0,op=False):
    FR=(1,1,1)
    def lf(o,s,g,c,H):
        W=g-.004;t=.095
        for x,w,y,h in((-W/2+t/2,t,H/2,H-.008),(W/2-t/2,t,H/2,H-.008),(0,W-2*t,.13,.252),(0,W-2*t,H-.004-t/2,t)):BW(o,'enamel',w,h,.045,(c+x,y,0),FR,r=.003)
        pb9(o,'clear',W-2*t,H-.004-t-.256,.008,c,(.256+H-.004-t)/2,0,(.90,.95,.95));z=-.040;b8(o,'steel',W-.10,.070,.028,c,1.00,z,(.66,.67,.68),r=.006);b8(o,'black',W-.30,.044,.030,c+s*.04,1.00,z-.022,(1,1,1),r=.010)
        X_=c+s*(W/2-t/2);T(o,'steel',[(X_,.86,.024),(X_,.88,.062),(X_,1.20,.062),(X_,1.22,.024)],.011,8,(.72,.73,.74),k=0);x=c-s*(W/2-.17);b8(o,'steel',.24,.06,.050,x,H-.085,.049,(.30,.31,.33),r=.010);T(o,'steel',[(x,H-.040,.049),(x+s*.09,H-.036,.085),(x+s*.20,H-.034,.060)],.008,7,(.66,.67,.68),k=0)
        [cy(o,'steel',.009,.10,(c-s*(g/2-.001),y,.024),(.30,.31,.33),n=8) for y in(.22,1.05,H-.24)]
    return lvdoor(n,op,lf)
for _n_,_x in((0,''),(1,'w'),(2,'q')):
    for _o in(0,1):KIT2.append(('drpsh'+_x+('_o' if _o else ''),'Glass door with a bar to push' if not(_n_ or _o) else '','exit panic hardware public school gym store entrance doorway door' if not(_n_ or _o) else '','d','Doors',OO(psdoor,_n_,bool(_o)),['#2b2d30','#c9ccce','#ffffff','#5a4a3c','#2f4a5e','#2f5a44']))
def rcstl(op=False):   # one stall: panels that hang from the wall and stand on a slim leg, open below for the mop
    m=M();W,D=1.0,1.56;C=(1,1,1);y0,y1=.25,2.05;h=y1-y0;yc=(y0+y1)/2
    for s in(-1,1):b8(m,'oak',.022,h,D,s*(W/2-.011),yc,0,C,r=.003)
    dw=.66;x0=-W/2+.022;[b8(m,'oak',(W-.044-dw)/2,h,.024,s*(W/2-.022-(W-.044-dw)/4),yc,D/2-.012,C,r=.003) for s in(-1,1)]
    o=M();b8(o,'oak',dw-.008,h,.022,dw/2,0,0,C,r=.003);cZ(o,'steel',.013,.045,dw-.07,.02,.010,STL_,n=10);cZ(o,'steel',.024,.006,dw-.07,.02,.011,STL_,n=14);cZ(o,'steel',.010,.06,dw/2,.62,-.07,STL_,n=8);m.merge(o,(-dw/2,yc,D/2-.012),ry=1.25 if op else 0)
    for s in(-1,1):rod(m,'steel',(s*(W/2-.06),0,D/2-.012),(s*(W/2-.06),y0+.02,D/2-.012),.014,STL_,10)
    cX(m,'steel',.014,W,0,y1+.012,D/2-.012,STL_,n=8);return m
def rcshw(op=False):   # a shower for changing rooms: tile walls, a drain, a cloth across the front
    m=M();W,D,H=.92,.96,2.10;TI=(.78,.84,.85);pbx(m,'ceramic',W,.03,D,0,.015,0,(.60,.64,.66));cY(m,'steel',.06,.004,0,.030,-.05,STL_,n=20)
    pbx(m,'ceramic',W,H-.03,.03,0,.03+(H-.03)/2,-D/2+.015,TI);[pbx(m,'ceramic',.03,H-.03,D-.03,s*(W/2-.015),.03+(H-.03)/2,.015,TI) for s in(-1,1)]
    for i in range(1,20):pbx(m,'stone',W-.06,.003,.001,0,.03+.105*i,-D/2+.0305,(.62,.67,.68));[pbx(m,'stone',.001,.003,D-.04,s*(W/2-.0305),.03+.105*i,.015,(.62,.67,.68)) for s in(-1,1)]
    T(m,'steel',[(0,1.98,-D/2+.03),(0,2.0,-D/2+.12),(0,1.97,-D/2+.20)],.011,8,STL_,k=4);cY(m,'steel',.065,.014,0,1.945,-D/2+.21,STL_,n=22);cZ(m,'steel',.055,.012,0,1.10,-D/2+.030,STL_,n=22);cZ(m,'steel',.018,.04,0,1.10,-D/2+.040,STL_,n=12)
    b8(m,'plas',.12,.20,.08,.26,1.20,-D/2+.07,WH,r=.01);cX(m,'steel',.012,W-.06,0,2.02,D/2-.03,STL_,n=8);n=40;xa,xb=(-W/2+.04,W/2-.04) if not op else (-W/2+.04,-W/2+.24);V=[];F=[]
    for i in range(n+1):
        x=xa+(xb-xa)*i/n;z=D/2-.03+.020*np.sin(i*1.25)
        for y in(.10,2.0):V.append((x,y,z))
    for i in range(n):a=2*i;F+=[(a,a+2,a+3),(a,a+3,a+1)]
    V=np.array(V);F=np.array(F);U=np.c_[np.arange(len(V))//2*.03,V[:,1]];N=np.tile((0.,0,1),(len(V),1));m.add('cotton',V,F,U,(1,1,1),N);m.add('cotton',V-np.array([0,0,.002]),F[:,::-1],U,(1,1,1),-N);return m
def rcsnk():   # three basins in one white slab, taps that turn themselves on
    m=M();W,D=2.10,.54;top=.84;Z0=-D/2;bs=[-.68,0,.68]
    def slab_(x0,x1,z0,z1,y0,y1,C=WH):b8(m,'ceramic',x1-x0,y1-y0,z1-z0,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,C,r=.004)
    bw,z0,z1=.23,Z0+.13,D/2-.06;xs=[-W/2]+[q for b in bs for q in(b-bw,b+bw)]+[W/2]
    for i in range(0,8,2):slab_(xs[i],xs[i+1],Z0,D/2,top-.05,top)
    for b in bs:
        slab_(b-bw,b+bw,Z0,z0,top-.05,top);slab_(b-bw,b+bw,z1,D/2,top-.05,top);y=top-.135
        P=np.array([(b-bw,top-.01,z0),(b+bw,top-.01,z0),(b+bw,top-.01,z1),(b-bw,top-.01,z1),(b-bw+.05,y,z0+.05),(b+bw-.05,y,z0+.05),(b+bw-.05,y,z1-.05),(b-bw+.05,y,z1-.05)]);c=np.array([b,top+.1,(z0+z1)/2])
        for q in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)):
            a=P[list(q)];n=np.cross(a[1]-a[0],a[2]-a[0]);n/=np.linalg.norm(n);f=np.array([(0,1,2),(0,2,3)])
            if n@(c-a.mean(0))<0:n=-n;f=f[:,::-1]
            m.add('ceramic',a,f,a[:,[0,2]],(.90,.91,.90),np.tile(n,(4,1)))
        cY(m,'steel',.022,.004,b,y+.0008,(z0+z1)/2,(.55,.56,.57),n=16);T(m,'steel',[(b,top,Z0+.07),(b,top+.13,Z0+.07),(b,top+.165,Z0+.11),(b,top+.155,Z0+.19)],.013,10,STL_,k=5);cY(m,'black',.006,.004,b,top+.055,Z0+.083,(1,1,1),n=8);cY(m,'steel',.018,.02,b+.16,top,Z0+.07,STL_,n=12);T(m,'steel',[(b+.16,top+.02,Z0+.07),(b+.16,top+.08,Z0+.07),(b+.16,top+.085,Z0+.12)],.008,8,STL_,k=3)
    b8(m,'ceramic',W,top-.05,.03,0,(top-.05)/2,Z0+.015,(.88,.89,.88),r=.003);pbx(m,'ceramic',W,.16,.02,0,top-.13,D/2-.012,(1,1,1));[b8(m,'steel',.05,.24,.34,x,top-.19,Z0+.17,STL_,r=.006) for x in(-W/2+.10,-.34,.34,W/2-.10)];[T(m,'steel',[(b,top-.14,(z0+z1)/2),(b,top-.30,(z0+z1)/2),(b,top-.33,(z0+z1)/2-.05),(b,top-.30,Z0+.10),(b,top-.30,Z0)],.017,8,STL_,k=4) for b in bs];return m
def rcchg():   # a table for changing babies that folds down from the wall
    m=M();b8(m,'plas',.86,.50,.10,0,.12,.05,(.86,.86,.84),r=.03);b8(m,'plas',.84,.06,.46,0,-.13,.32,(.86,.86,.84),r=.025);b8(m,'plas',.70,.035,.34,0,-.105,.33,(.74,.80,.80),r=.016);[b8(m,'plas',.05,.07,.44,s*.395,-.085,.32,(.86,.86,.84),r=.02) for s in(-1,1)];b8(m,'cotton',.05,.006,.34,0,-.083,.33,(.25,.30,.34),r=.002);[rod(m,'steel',(s*.36,.02,.10),(s*.36,-.12,.40),.008,STL_,8) for s in(-1,1)];return m
def rctoi():   # a toilet hung on the wall, flushed by a sensor
    m=M();b8(m,'ceramic',.56,1.02,.05,0,.51,-.365,(.90,.91,.90),r=.006);n=30;t=np.linspace(0,2*pi,n,endpoint=False);z0=-.02;R_=[(.10,.10,.10,-.12),(.13,.17,.20,-.06),(.175,.235,.36,.0),(.185,.25,.40,.0),(.180,.245,.415,.0)];V=[];F=[]
    for a,b,y,dz in R_:V+=[(a*np.cos(q),y,z0+dz+b*np.sin(q)*(1.0 if np.sin(q)>0 else .86)) for q in t]
    for j in range(len(R_)-1):
        for i in range(n):k=(i+1)%n;a,b,c,d=j*n+i,j*n+k,(j+1)*n+i,(j+1)*n+k;F+=[(a,c,d),(a,d,b)]
    V=np.array(V);m.add('ceramic',V,np.array(F),V[:,[0,1]],WH);b8(m,'ceramic',.26,.30,.16,0,.26,-.27,WH,r=.05)
    for r0,r1,y in((1.0,.66,.418),):
        W_=[];G=[]
        for s in(1.0,.66):W_+=[(.187*s*np.cos(q),y+.012,z0+.252*s*np.sin(q)*(1.0 if np.sin(q)>0 else .86)) for q in t]
        for i in range(n):k=(i+1)%n;G+=[(i,n+i,n+k),(i,n+k,k)]
        W_=np.array(W_);G=np.array(G);nn=np.cross(W_[G[0,1]]-W_[G[0,0]],W_[G[0,2]]-W_[G[0,0]]);G=G if nn[1]>0 else G[:,::-1];m.add('gloss',W_,G,W_[:,[0,2]],(.16,.16,.17),np.tile((0.,1,0),(len(W_),1)));H_=W_.copy();H_[:,1]=y;E=[]
        for i in range(n):k=(i+1)%n;E+=[(i,2*n+i,2*n+k),(i,2*n+k,k),(n+i,n+k,3*n+k),(n+i,3*n+k,3*n+i)]
        m.add('gloss',np.r_[W_,H_],np.array(E),np.r_[W_,H_][:,[0,2]],(.16,.16,.17))
    c=V[-n:].copy();c=c*np.array([.62,0,.62])+np.array([0,.30,z0*.38]);m.add('ceramic',np.r_[[(0,.27,0)],c],np.array([(0,1+(i+1)%n,1+i) for i in range(n)]),np.r_[[(0,0)],c[:,[0,2]]],(.86,.88,.89),np.tile((0.,1,0),(n+1,1)));T(m,'steel',[(0,.62,-.345),(0,.62,-.31),(0,.42,-.30)],.016,10,STL_,k=0);b8(m,'steel',.09,.14,.07,0,.70,-.305,STL_,r=.02);cZ(m,'black',.012,.003,0,.71,-.271,(1,1,1),n=10);return m
def rcsqt():
    m=M();L_=9.72;y0=-2.31;strip(m,'enamel',[(-L_/2,y0+2.13),(L_/2,y0+4.57)],.05,RE,.0015,up=(0,0,1));return m
TRK=(.90,.90,.88)
def rctrs(L_):m=M();[strip(m,'enamel',[(-L_/2,z),(L_/2,z)],.05,TRK,.003) for z in(-1.08,-.02,1.04)];return m
def rctrc():   # a corner of the track; its inside corner at the lower left
    m=M();[strip(m,'enamel',arc_(-1.19,-1.25,r,0,pi/2,22),.05,TRK,.003) for r in(.17,1.23,2.29)];return m
def rclgt():   # a slim light for halls and rooms
    m=M();b8(m,'enamel',1.50,.045,.09,0,-.0225,0,(1,1,1),r=.005);pbx(m,'glow',1.47,.003,.066,0,-.0465,0,(1,.98,.94));return m
def rcfan():   # a fan nearly five meters across that turns slowly
    m=M();cY(m,'enamel',.10,.05,0,-.05,0,GR,n=24);cY(m,'steel',.035,1.10,0,-1.15,0,GR,n=14);cY(m,'enamel',.20,.22,0,-1.36,0,GR,n=30);cY(m,'enamel',.26,.05,0,-1.42,0,STL_,n=34)
    for i in range(6):o=M();b8(o,'alu',2.18,.022,.17,1.30,0,0,(.82,.83,.84),r=.009);b8(o,'plas',.03,.09,.20,2.40,.02,0,YE,r=.008);p=M();p.merge(o,(0,0,0),rx=.14);m.merge(p,(0,-1.395,0),ry=2*pi*i/6)
    [rod(m,'steel',(.03*np.cos(a),-.06,.03*np.sin(a)),(.62*np.cos(a),-.02,.62*np.sin(a)),.004,STL_,5) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)];return m
def rcdct(L_=6.0):   # a round duct of cloth that lets the air out gently along its whole length
    m=M();r=.32;n=36;t=np.linspace(0,2*pi,n+1);X=np.linspace(-L_/2,L_/2,13);V=[];N=[];U=[];F=[];y=-.62
    for x in X:
        for q in t:V.append((x,y+r*np.cos(q),r*np.sin(q)));N.append((0,np.cos(q),np.sin(q)));U.append((x,q*r))
    for j in range(len(X)-1):
        for i in range(n):a,b,c,d=j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1;F+=[(a,b,d),(a,d,c)]
    m.add('cotton',np.array(V),np.array(F),np.array(U),(1,1,1),np.array(N,float));[(ring(o:=M(),'cotton',r+.002,.008,(0,0,0),(.8,.8,.8),n=36,rx=0,q=5),m.merge(o,(x,y,0),rz=pi/2),rod(m,'steel',(x,0,0),(x,y+r,0),.003,STL_,5)) for x in(-2.7,-.9,.9,2.7)]
    for s in(-1,1):S(m,'cotton',r,(s*L_/2,y,0),(1,1,1),1,n=20) if 0 else cX(m,'cotton',r*.998,.02,s*(L_/2-.01),y,0,(.92,.92,.92),n=36)
    for q in(2.4,3.9):[cX(m,'black',.006,.05,x,y+r*np.cos(q),r*np.sin(q),(.9,.9,.9),n=5) for x in np.arange(-2.8,2.81,.28)]
    return m
TNT=['#ffffff','#2c5b85','#8e2a2e','#2f6148','#c98a2e','#5f4a7a','#33363a'];TN2=['#2c5b85','#8e2a2e','#2f6148','#c98a2e','#5f4a7a','#33363a','#1f7680']
add12(_n,'Gym',[('rc_crm','Thick crash mat',_h+'climbing landing soft foam',rccrm,TN2),('rc_bem','Balance beam with mats',_h+'gymnastics',rcbem,TN2),('rc_hbr','High bar with a mat',_h+'gymnastics horizontal',rchib2,TN2),('rc_pom','Pommel horse',_h+'gymnastics',rcpom,TN2),('rc_ttr','Air track for tumbling',_h+'gymnastics springy inflatable',rcttr,TN2),('rc_pit','Foam pit',_h+'gymnastics cubes soft',rcpit,TN2),('rc_blc','Folding bleachers',_h+'seats stands rows spectators',rcblc,TN2),('rc_crt','Basketball court lines',_h+'floor markings paint',rccrt),('rc_vcr','Volleyball court lines',_h+'floor markings paint',rcvcr),('rc_sqf','Squash court lines for the floor',_h+'markings paint',rcsqf),('rc_bal','Cage full of balls',_h+'basketball volleyball storage wheels',rcbal)])
add12(_n,'Gym',[('rc_hop','Glass backboard on steel arms',_h+'basketball hoop',rchop),('rc_pad','Padding for a gym wall',_h+'safety',rcpad,TN2),('rc_scb','Scoreboard',_h+'lights score clock',rcscb),('rc_cw1','Tall climbing wall',_h+'rope holds rock',lambda:crag(3.6,9.4,3)),('rc_cw2','Tall climbing wall that leans out',_h+'rope holds overhang rock',lambda:crag(3.6,9.4,8,over=.75,col=(.36,.46,.52))),('rc_cw3','Low climbing wall for bouldering',_h+'holds rock',lambda:crag(3.0,3.4,5,over=.55,col=(.78,.62,.42),routes=6,belay=0)),('rc_hrn','Climbing harnesses, helmets and rope',_h+'gear safety',rchrn),('rc_sqw','Squash court front wall lines',_h+'markings paint tin',rcsqw),('rc_sqs','Squash court side wall line',_h+'markings paint',rcsqs),('rc_sqr','Squash rackets and eye guards',_h+'balls gear',rcsqr)],'w')
add12(_n,'Play',[('rc_lan','Bowling lane with ten pins',_h+'alley',rclan),('rc_msk','Front of the pin machines',_h+'bowling alley pinsetter',rcmsk,TNT),('rc_ret','Bowling ball return',_h+'alley',rcret,TNT),('rc_bls','Rack of bowling balls',_h+'alley',rcbls),('rc_sof','Soft climbing blocks with a tunnel',_h+'kids toddler play foam',rcsof),('rc_air','Air hockey table',_h+'games room puck',rcair)])
add12(_n,'Storage',[('rc_shr','Shelf of climbing shoes',_h+'rental borrow',rcshr),('rc_bsh','Shelf of bowling shoes',_h+'rental borrow alley',rcbsh),('rc_lkr','Lockers with wooden doors',_h+'changing room',rclkr),('rc_cub','Open cubbies with bags and shoes',_h+'changing studio',rccub),('rc_tro','Glass case of trophies',_h+'cups medals awards',rctro)])
add12(_n,'Seating',[('rc_bst','Curved bench with a small table',_h+'bowling alley team',rcbst,TN2),('rc_lbn','Changing room bench',_h+'locker',rclbn)])
add12(_n,'Tables',[('rc_dsk','Front desk with a low part',_h+'reception counter lobby',rcdsk)])
add12(_n,'Kitchen',[('rc_jui','Juice bar counter',_h+'fruit smoothie cafe',rcjui)])
add12(_n,'Bathroom',[('rc_bot','Drinking fountains with a bottle spout',_h+'water',rcbot)],'w')
add12(_n,'Little things',[('rc_aed','Heart starter in a cabinet',_h+'defibrillator first aid emergency',rcaed)],'w')
add12(_n,'Wall art',[('rc_pen','Felt pennants on a cord',_h+'flags banner team',rcpen)],'w')
add12(_n,'Outdoor sports',[('rc_skb','Skateboards and helmets on a board',_h+'skate wheels borrow',rcskb)],'w')
add12(_n,'Outdoor sports',[('rc_brk','Rack for five bicycles',_h+'bike parking hoops',rcbrk,TN2),('rc_oft','Outdoor chest press for two',_h+'exercise fitness park',rcoft,TN2)])
add12(_n,'Workshop',[('rc_bks','Bicycle repair stand',_h+'bike tools',rcbks)])
add12(_n,'Lamps',[('rc_hib','Long light for a high hall',_h+'ceiling guard',rchib),('rc_lgt','Slim ceiling light',_h+'ceiling hall office strip line',rclgt,['#ffffff','#2b2d30','#c9a36b'])],'c')
add12(_n,'Bathroom',[('rc_stl','Bathroom stall of laminate',_h+'toilet partition cubicle public',rcstl,['#ffffff','#5f7f86','#c9b28a','#3f5f50','#b9bcbd']),('rc_stl_o','','',lambda:rcstl(True)),('rc_shw','Tiled shower with a curtain',_h+'changing room',rcshw,['#ffffff','#7fa6b0','#d8c9a6','#4f6f64']),('rc_shw_o','','',lambda:rcshw(True)),('rc_snk','Three basins in one slab',_h+'sink taps sensor public',rcsnk),('rc_toi','Wall-hung toilet with a sensor',_h+'public flush',rctoi)])
add12(_n,'Bathroom',[('rc_chg','Fold-down baby changing table',_h+'family public',rcchg)],'w')
add12(_n,'Gym',[('rc_sqt','Squash court other side wall line',_h+'markings paint',rcsqt)],'w')
add12(_n,'Gym',[('rc_tr1','Running track lines, long straight',_h+'lanes markings paint',lambda:rctrs(14.12)),('rc_tr2','Running track lines, short straight',_h+'lanes markings paint',lambda:rctrs(9.46)),('rc_tr3','Running track lines, corner',_h+'lanes markings paint curve',rctrc)])
add12(_n,'Heating and cooling',[('rc_fan','Giant slow fan',_h+'ceiling air high hall',rcfan),('rc_dct','Round duct of cloth',_h+'ceiling air vent high hall',rcdct,['#ffffff','#c2412f','#2c5b85','#6f7376','#d9a23a'])],'c')
LAMP.update(rc_lgt=(1,1.9),rc_hib=(1,3.2),rc_scb=(0,.5),rc_msk=(0,.6),rc_tro=(0,.4))
KIT2+=KIT12[K114:]
