"""For the Persian courtyard house: everyday things of an Iranian town house of the late 1800s. Our own designs and patterns in the manner of the region; nothing ceremonial, no writing."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit122.py')).read();_v=_t;_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def legs(')])
_a=_v[_v.index('O=(1.0'):_v.index("_n='Old Tashkent'")];exec(_a);K123=len(KIT12);_k='persian persia iran iranian '
TQ=(.045,.40,.42);TL=(.10,.55,.55);SG=(.40,.47,.30);SA=(.80,.70,.52);RO=(.70,.36,.27);NV=(.035,.075,.19);HO=(.80,.48,.13);IV=(.92,.86,.72);WN=(.20,.10,.055);R_=(.045,.40,.42);G_=NV;Y_=HO;B_=TQ;PMC=(.52,.045,.05);PG=(.62,.17,.09)
def lift_(o,h):m=M();m.merge(o,(0,h,0));return m
def disc(m,mat,x,y,z,r,C,n=24):m.add(mat,np.array([(x,y,z)]+[(x+r*cos(t),y,z+r*sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]),np.array([(0,1+(i+1)%n,1+i) for i in range(n)]),np.array([(x,z)]+[(x+r*cos(t),z+r*sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]),C,np.tile((0,1.,0),(n+1,1)))
def fpoly(m,mat,P,C,y):   # a flat shape lying down, seen from above
    P=np.array([(x,y,z) for x,z in P],float);c=P.mean(0);V=np.vstack([P,c]);k=len(P);F=np.array([(i,(i+1)%k,k) for i in range(k)]);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,1].sum();m.add(mat,V,F if n>0 else F[:,::-1],V[:,[0,2]],C,np.tile((0,1.,0),(k+1,1)))
star=lambda x,z,r,q=.70,n=8,a=0:[(x+(r if i%2==0 else r*q)*cos(a+i*pi/n),z+(r if i%2==0 else r*q)*sin(a+i*pi/n)) for i in range(2*n)]
def wat(m,w,l,y,r=0):   # water in a tiled basin, seen through to a pattern of tiles
    fpoly(m,'gloss',[(-w/2,-l/2),(w/2,-l/2),(w/2,l/2),(-w/2,l/2)],TQ,y-.10);k=max(1,round(l/.55));[fpoly(m,'gloss',star(0,-l/2+l*(i+.5)/k,min(w*.34,.24)),(.70,.80,.74),y-.096) for i in range(k)];[fpoly(m,'gloss',star(0,-l/2+l*(i+.5)/k,min(w*.16,.11)),NV,y-.092) for i in range(k)]
    nx,nz=max(4,round(w/.12)),max(4,round(l/.12));P=[(-w/2+w*i/nx,y+.0025*sin(9*i/nx+1.7*j)*cos(3.1*j/nz*5),-l/2+l*j/nz) for i in range(nx+1) for j in range(nz+1)];F=[];n1=nz+1
    for i in range(nx):
        for j in range(nz):a=i*n1+j;F+=[(a,a+1,a+n1),(a+1,a+n1+1,a+n1)]
    m.add('water',np.array(P),np.array(F),np.array([(p[0],p[2]) for p in P]),(1,1,1),np.tile((0,1.,0),(len(P),1)))
def pool(w=1.9,l=4.7):   # a long court pool: a broad brick rim with a tiled edge, four small jets
    m=M();h=.34;t=.26
    for s in(-1,1):BW(m,'brick',t,h,l,(s*(w-t)/2,h/2,0),(1.10,.98,.80),r=.008,seg=.5);BW(m,'brick',w-2*t,h,t,(0,h/2,s*(l-t)/2),(1.10,.98,.80),r=.008,seg=.5);BW(m,'stonef',t+.05,.05,l+.05,(s*(w-t)/2,h+.02,0),(.93,.86,.72),r=.012,seg=.5);BW(m,'stonef',w-2*t-.04,.05,t+.05,(0,h+.02,s*(l-t)/2),(.93,.86,.72),r=.012,seg=.5)
    for s in(-1,1):   # a band of tiles inside, above the water, and on the outside
        k=round((l-2*t)/.16)
        for i in range(k):z=-(l-2*t)/2+(l-2*t)*(i+.5)/k;b_(m,'gloss',.010,.13,(l-2*t)/k-.006,s*(w/2-t-.004),h-.075,z,(TL,NV)[i%2],.001);
        k=round((w-2*t)/.16)
        for i in range(k):x=-(w-2*t)/2+(w-2*t)*(i+.5)/k;b_(m,'gloss',(w-2*t)/k-.006,.13,.010,x,h-.075,s*(l/2-t-.004),(TL,NV)[i%2],.001)
        k=round(l/.30)
        for i in range(k):o=M();b_(o,'gloss',.010,.115,.115,0,0,0,(TL,NV)[i%2],.001);m.merge(o,(s*(w/2+.002),h*.52,-l/2+l*(i+.5)/k),rx=pi/4)
        k=round(w/.30)
        for i in range(k):o=M();b_(o,'gloss',.115,.115,.010,0,0,0,(TL,NV)[i%2],.001);m.merge(o,(-w/2+w*(i+.5)/k,h*.52,s*(l/2+.002)),rz=pi/4)
    wat(m,w-2*t,l-2*t,h-.09)
    for z in(-l*.30,-l*.10,l*.10,l*.30):jet(m,0,h-.09,z,.42)
    return m
def jet(m,x,y,z,h):   # a small brass spout and its arc of drops
    L(m,'brass',[(0,-.05),(.030,-.05),(.030,.0),(.014,.02),(.018,.05),(.008,.07),(0,.07)],(x,y,z),(1,.80,.42),12);T(m,'water',[(x,y+.06,z),(x,y+h,z)],.007,6)
    for i in range(5):a=i*2*pi/5;T(m,'water',[(x,y+h*.97,z),(x+.05*cos(a),y+h*1.02,z+.05*sin(a)),(x+.13*cos(a),y+h*.70,z+.13*sin(a)),(x+.17*cos(a),y+.01,z+.17*sin(a))],.0045,5)
def ring_(m,n,r,y0,y1,mat,C,t):   # a many-sided wall, t thick
    for i in range(n):
        a=2*pi*(i+.5)/n;w=2*r*np.tan(pi/n);o=M();b_(o,mat,w-.002,y1-y0,t,0,(y0+y1)/2,r-t/2,C,.004);m.merge(o,(0,0,0),ry=a)
def hos(r=.88):   # a small eight-sided pool for a cool room, a fountain bowl in its middle
    m=M();h=.30;ring_(m,8,r,0,h,'gloss',TL,.12);ring_(m,8,r+.03,h,h+.05,'stonef',(.93,.86,.72),.20)
    for i in range(8):
        a=2*pi*(i+.5)/8
        for x in(-.22,0,.22):o=M();oo=M();b_(oo,'gloss',.10,.10,.008,0,0,0,(IV,NV,IV)[(x>0)+(x>=0)],.001);o.merge(oo,(x,h*.5,r+.003),rz=pi/4);m.merge(o,(0,0,0),ry=a)
    ap=(r-.12)/cos(pi/8);fpoly(m,'gloss',[(ap*cos(pi/8+i*pi/4),ap*sin(pi/8+i*pi/4)) for i in range(8)],TQ,.10);fpoly(m,'gloss',star(0,0,.52),(.74,.80,.74),.104);fpoly(m,'gloss',star(0,0,.30),NV,.108)
    P=[(0,.235,0)]+[(q*ap*cos(pi/8+i*pi/4),.235,q*ap*sin(pi/8+i*pi/4)) for q in(.5,1) for i in range(8)];F=[(0,1+(i+1)%8,1+i) for i in range(8)];F+=[f for i in range(8) for f in((1+i,1+(i+1)%8,9+i),(1+(i+1)%8,9+(i+1)%8,9+i))];m.add('water',np.array(P),np.array(F),np.array([(p[0],p[2]) for p in P]),(1,1,1),np.tile((0,1.,0),(17,1)))
    L(m,'stonef',[(0,.60),(.24,.62),(.27,.66),(.29,.66),(.27,.60),(.12,.54),(.055,.48),(.05,.22),(.10,.10),(0,.10)],(0,0,0),(.95,.90,.80),28,2);disc(m,'water',0,.645,0,.262,(1,1,1));jet(m,0,.65,0,.26)
    for i in range(6):a=i*pi/3+.3;T(m,'water',[(.285*cos(a),.655,.285*sin(a)),(.33*cos(a),.60,.33*sin(a)),(.345*cos(a),.24,.345*sin(a))],.006,5)
    return m
def curb(m,w,d):
    b_(m,'soil',w-.12,.12,d-.12,0,.06,0,(1,1,1),.01);n=round(w/.115);k=round(d/.115)
    for s in(-1,1):
        for i in range(n):m.merge(BKT,(-w/2+w*(i+.5)/n,.10,s*(d/2-.03)),rz=pi/4)
        for i in range(1,k-1):m.merge(BKT,(s*(w/2-.03),.10,-d/2+d*(i+.5)/k),ry=pi/2)
    b_(m,'brick',w,.07,.08,0,.035,d/2-.04,(1,1,1),.004);b_(m,'brick',w,.07,.08,0,.035,-d/2+.04,(1,1,1),.004);[b_(m,'brick',.08,.07,d,s*(w/2-.04),.035,0,(1,1,1),.004) for s in(-1,1)]
def figt(w=1.5,d=.82):   # a fig in a brick-edged bed: several pale stems, broad leaves cut into five lobes, small ripe fruit
    m=M();g=rnd(11);curb(m,w,d);tips=[]
    for i in range(5):
        a=i*2*pi/5+.4;r=.28+.18*g.rand();H=1.55+.5*g.rand();p=[(.05*cos(a),.10,.03*sin(a)),(.12*cos(a),.7,.10*sin(a)),(r*1.15*cos(a),1.25,r*.7*sin(a)),(r*1.6*cos(a),H+.2,r*.85*sin(a))];T(m,'bark',p,.028,8,(1.15,1.08,.98));tips+=[p[3],p[2],tuple((np.array(p[3])+p[2])/2)]
        for k in range(2):b=a+(-1)**k*.8;q=(p[2][0]+.32*cos(b),p[2][1]+.35+.2*k,p[2][2]+.18*sin(b));T(m,'bark',[p[2],q],.014,6,(1.15,1.08,.98));tips.append(q)
    P=[];F=[];N=[];K=[];out=[(0,0),(-.30,.10),(-.62,.30),(-.34,.42),(-.52,.78),(-.18,.66),(0,1.08),(.18,.66),(.52,.78),(.34,.42),(.62,.30),(.30,.10)]
    for t_ in tips:
        for _ in range(19):
            u=g.randn(3);u/=np.linalg.norm(u);p=np.array(t_)+u*np.array((.24,.24,.19))*g.uniform(.4,1.15);p[2]=np.clip(p[2],-d/2-.05,d/2+.05);dr=u*np.array((1,.2,1))+np.array((0,-.55*g.rand(),0));dr/=np.linalg.norm(dr);sd=np.cross(dr,(0,1,0));sd/=np.linalg.norm(sd)+1e-6;up=np.cross(sd,dr);s=.105*g.uniform(.7,1.25);b=len(P);c=np.array((.105,.235,.060))*g.uniform(.75,1.35);cen=p+dr*s*.5+up*s*.10;P.append(cen);P+=[p+dr*s*y+sd*s*x-up*s*.14*abs(x) for x,y in out];N+=[up if up[1]>0 else -up]*13;K+=[c*1.1]+[c]*12
            for i in range(12):F+=[(b,b+1+i,b+1+(i+1)%12),(b,b+1+(i+1)%12,b+1+i)] if 0 else [(b,b+1+i,b+1+(i+1)%12)]
    m.add('leafm',np.array(P),np.array(F)[:,::-1],np.array(P)[:,:2],np.array(K),np.array(N));m.add('leafm',np.array(P)-np.array(N)*.002,np.array(F),np.array(P)[:,:2],np.array(K)*.8,-np.array(N))   # both faces of every leaf
    for t_ in tips[::2]:q=np.array(t_)+g.uniform(-.12,.12,3);L(m,'matte',[(0,.0),(.018,.006),(.024,.022),(.014,.044),(.004,.056),(0,.056)],tuple(q-np.array((0,.10,0))),(.16,.05,.13),10)
    return m
def pomt(w=1.5,d=.82):   # a pomegranate: a small twiggy tree, narrow shiny leaves, red fruit with little crowns, a few flowers
    m=M();g=rnd(5);curb(m,w,d);T(m,'bark',[(0,.10,0),(.04,.5,.02),(-.02,.95,0)],.045,9,(.85,.70,.55));cs=[]
    for i in range(7):a=i*2*pi/7+.2;r=.30+.22*g.rand();p=(r*1.3*cos(a),1.35+.65*g.rand(),r*.72*sin(a));T(m,'bark',[(0,.70+.05*(i%4),0),(p[0]*.5,(1.0+p[1])/2+.05,p[2]*.5),p],.018,6,(.85,.70,.55));cs.append(p)
    cs+=[(0,2.05,0),(.05,1.6,.02)]
    for p in cs:
        leafs(m,p,(.34,.30,.25),215,.060,g,C=(.17,.30,.07) if 0 else LF)
        for k in range(2):
            u=g.randn(3);u/=np.linalg.norm(u);q=np.array(p)+u*np.array((.33,.26,.26));q[1]-=.06;C=tuple(np.array((.66,.10,.06) if k else (.72,.25,.10))*g.uniform(.85,1.1));S(m,'gloss',.041,tuple(q),C,sy=.93,n=14)
            for j in range(5):a=j*2*pi/5;m.add('gloss',np.array([q+(.013*cos(a),-.036,.013*sin(a)),q+(.013*cos(a+1.1),-.036,.013*sin(a+1.1)),q+(.019*cos(a+.55),-.056,.019*sin(a+.55))]),np.array([(0,2,1)]),np.zeros((3,2)),C,np.tile((cos(a+.55),0,sin(a+.55)),(3,1)))
        u=g.randn(3);u/=np.linalg.norm(u);q=np.array(p)+u*np.array((.36,.32,.27))
        for j in range(5):a=j*2*pi/5;S(m,'petal',.013,tuple(q+np.array((.014*cos(a),.004,.014*sin(a)))),(.95,.16,.05),sy=.55,n=7)
    return m
# ---- carpets: a plan of a walled garden with water, beds and trees; everything flat, in quiet colors
def garden(w=2.0,l=3.0,pal=((.66,.52,.31),IV,SG,(.20,.42,.42),RO,(.23,.13,.075))):   # ground, light, green, water, blossom, dark line
    G_0,LI,GR,WA,BL,DK_=pal;m=M();b_(m,'wool',w,.009,l,0,.0045,0,DK_,.002);y=.0096;R=lambda x0,x1,z0,z1,C,h:fpoly(m,'wool',[(x0,z0),(x1,z0),(x1,z1),(x0,z1)],C,y+h*.0009)
    a,b=w/2,l/2;bd=.115*w
    R(-a+.02,a-.02,-b+.02,b-.02,LI,0);R(-a+.045,a-.045,-b+.045,b-.045,G_0,1);R(-a+bd,a-bd,-b+bd,b-bd,LI,2);R(-a+bd+.02,a-bd-.02,-b+bd+.02,b-bd-.02,GR,3);A,B=a-bd-.035,b-bd-.035;R(-A,A,-B,B,G_0,4)
    def flw(x,z,r,C,h=0,n=6):fpoly(m,'wool',star(x,z,r,.52,n),C,y+(5+h)*.0009);fpoly(m,'wool',star(x,z,r*.42,.8,4),LI,y+(6+h)*.0009)
    c_=(bd+.045)/2;zz=a-c_;zl=b-c_   # border: a winding stem with leaves and flowers
    for s in(-1,1):
        for ax,Ln in((0,2*zl),(1,2*zz)):
            n=max(3,round(Ln/.21));pt=lambda t,o:(s*(zz+o),t) if ax==0 else (t,s*(zl+o));q=np.linspace(-Ln/2,Ln/2,n*8+1);o_=lambda t:.022*sin((t/Ln*n)*pi)
            for u,v in zip(q,q[1:]):p0,p1,p2,p3=pt(u,o_(u)-.004),pt(v,o_(v)-.004),pt(v,o_(v)+.004),pt(u,o_(u)+.004);fpoly(m,'wool',[p0,p1,p2,p3],GR,y+4.5*.0009)
            for i in range(n):t=-Ln/2+Ln*(i+.5)/n;x,z=pt(t,-.018*(-1)**i);flw(x,z,.036,(BL,WA,LI)[i%3],1)
    cw=.075*w;R(-cw,cw,-B,B,WA,5);R(-A,A,-cw,cw,WA,5)   # the crossing channels, their banks, small waves
    for s in(-1,1):
        for z0,z1 in((-B,-cw-.0),(cw,B)):R(s*cw-.008,s*cw+.008,z0,z1,LI,6)
        for x0,x1 in((-A,-cw),(cw,A)):R(x0,x1,s*cw-.008,s*cw+.008,LI,6)
    for t in np.arange(-B+.05,B-.03,.075):
        if abs(t)>cw+.12:fpoly(m,'wool',[(-cw*.62,t),(0,t-.020),(cw*.62,t),(0,t-.011)],LI,y+6*.0009)
    for t in np.arange(-A+.05,A-.03,.075):
        if abs(t)>cw+.12:fpoly(m,'wool',[(t,-cw*.62),(t-.020,0),(t,cw*.62),(t-.011,0)],LI,y+6*.0009)
    fpoly(m,'wool',star(0,0,cw*2.25,.72),LI,y+7*.0009);fpoly(m,'wool',star(0,0,cw*2.02,.72),WA,y+8*.0009);fpoly(m,'wool',star(0,0,cw*1.1,.72),LI,y+9*.0009);fpoly(m,'wool',star(0,0,cw*.85,.6),BL,y+10*.0009)
    for sx in(-1,1):   # beds: squares of planting with trees and flowers turn about
        nz=max(2,round((B-cw)/(A-cw)*1.0))*1;nz=max(nz,2)
        for sz in(-1,1):
            for k in range(nz):
                x0,x1=cw+.03,A-.02;z0=cw+.03+(B-cw-.05)*k/nz;z1=z0+(B-cw-.05)/nz-.03;xc,zc=sx*(x0+x1)/2,sz*(z0+z1)/2;hw,hl=(x1-x0)/2,(z1-z0)/2;R(xc-hw,xc+hw,zc-hl,zc+hl,(GR,LI)[k%2],5);R(xc-hw+.018,xc+hw-.018,zc-hl+.018,zc+hl-.018,(LI,SA if 0 else G_0)[k%2],6)
                if k%2==0:
                    for dx in(-hw*.48,hw*.48):   # two cypress-like trees
                        fpoly(m,'wool',[(xc+dx,zc+hl*.74),(xc+dx+.012,zc+hl*.74),(xc+dx+.012,zc+hl*.5),(xc+dx,zc+hl*.5)],DK_,y+7*.0009);fpoly(m,'wool',[(xc+dx+.006+q*hw*.26,zc+hl*e) for q,e in((0,-.80),(.55,-.40),(1,.15),(.8,.50),(0,.62),(-.8,.50),(-1,.15),(-.55,-.40))],GR,y+7.5*.0009)
                    [flw(xc+q*hw*.02,zc+e*hl,.030,BL,3) for q,e in((0,-.45),(0,.15),(0,.62))]
                else:
                    r=min(hw,hl)*.70;fpoly(m,'wool',star(xc,zc,r,.74),GR,y+7*.0009);fpoly(m,'wool',star(xc,zc,r*.80,.74),LI,y+8*.0009);flw(xc,zc,r*.52,BL,4,8);[flw(xc+q*hw*.76,zc+e*hl*.76,.026,WA,3) for q in(-1,1) for e in(-1,1)]
    for e in(-1,1):[T(m,'cotton',[(x,.006,e*l/2),(x+.006*(k%3-1),.004,e*(l/2+.05))],.0035,4,IV) for k,x in enumerate(np.linspace(-w/2+.02,w/2-.02,round(w/.030)))]
    return m
PB=((.075,.19,.20),(.80,.74,.60),(.33,.40,.24),(.045,.105,.13),HO,(.03,.055,.065))
def cloth_edge(m,mat,x0,x1,y,z,C):[T(m,mat,[(x,y,z),(x,y-.035,z)],.003,4,C) for x in np.linspace(x0,x1,max(3,round((x1-x0)/.02)))]
def cush_(m,w,h,d,p,C,C2,mat='wool'):   # a cushion with woven bands at its ends
    cush(m,w,h,d,p,mat,puff=h*.16,C=C)
def psh(w=1.1):   # a mat on the floor and a tall cushion against the wall
    m=M();pad_(m,w,.86,.09,(0,0,.05),SA,RO,TQ);o=M();pad_(o,w,.50,.15,(0,0,0),RO,SA,TQ);m.merge(o,(0,.34,-.30),rx=pi/2-.16);return m
def pad_(m,w,l,h,o,C,C2,C3):   # a stuffed mat with a woven top: a field, a stripe round it, a row of lozenges
    BW(m,'wool',w,h,l,(o[0],o[1]+h/2,o[2]),C2,r=min(.035,h*.42),seg=.10,puff=.012);y=o[1]+h+.0135;a,b=w/2-.075,l/2-.075;R=lambda q,C,k:fpoly(m,'wool',[(o[0]-a+q,o[2]-b+q),(o[0]+a-q,o[2]-b+q),(o[0]+a-q,o[2]+b-q),(o[0]-a+q,o[2]+b-q)],C,y+k*.0009);R(0,C3,0);R(.014,C,1);n=max(1,round((2*a-.08)/.20))
    for i in range(n):x=o[0]-a+.04+(2*a-.08)*(i+.5)/n;s=min((2*a-.08)/n*.46,b-.03);fpoly(m,'wool',[(x-s,o[2]),(x,o[2]-b+.045),(x+s,o[2]),(x,o[2]+b-.045)],C3,y+2*.0009);fpoly(m,'wool',[(x-s*.80,o[2]),(x,o[2]-(b-.045)*.80),(x+s*.80,o[2]),(x,o[2]+(b-.045)*.80)],IV,y+3*.0009);fpoly(m,'wool',star(x,o[2],min(s*.42,.055),.55),C2,y+4*.0009)
def takh(w=2.1,d=1.35):   # a broad wooden day bed for the shade: turned legs, a low rail of little posts, a carpet and bolsters
    m=M();h=.42
    for x in(-1,1):
        for z in(-1,1):L(m,'walnut',[(0,0),(.036,0),(.030,.05),(.046,.12),(.046,.16),(.030,.20),(.050,.30),(.050,h+.02),(0,h+.02)],(x*(w/2-.06),0,z*(d/2-.06)),(1,.9,.8),16)
    for z in(-1,1):b_(m,'walnut',w,.10,.045,0,h-.03,z*(d/2-.025),(1,.9,.8),.006)
    for x in(-1,1):b_(m,'walnut',.045,.10,d-.09,x*(w/2-.025),h-.03,0,(1,.9,.8),.006)
    b_(m,'walnut',w-.02,.03,d-.02,0,h+.03,0,(1,.9,.8),.006);y=h+.045
    for x0,z0,x1,z1 in((-w/2+.04,-d/2+.04,w/2-.04,-d/2+.04),(-w/2+.04,-d/2+.04,-w/2+.04,d/2-.30),(w/2-.04,-d/2+.04,w/2-.04,d/2-.30)):
        beam(m,'walnut',(x0,y+.33,z0),(x1,y+.33,z1),.05,.045,(1,.9,.8));k=round(np.hypot(x1-x0,z1-z0)/.10)
        for i in range(k+1):L(m,'walnut',[(.008,0),(.014,.03),(.009,.08),(.019,.15),(.009,.22),(.014,.28),(.008,.32)],(x0+(x1-x0)*i/k,y,z0+(z1-z0)*i/k),(1.05,.95,.85),8)
    o=M();garden_s(o,w-.16,d-.20);m.merge(o,(0,y,.02));[m.merge(bolst(.62),(x,y+.115,-d/2+.20)) for x in(-.55,.55)];m.merge(bolst(.62,RO),(-w/2+.21,y+.115,.14),ry=pi/2);return m
def garden_s(m,w,d):   # a small felt-backed rug of lozenges
    b_(m,'wool',w,.010,d,0,.005,0,WN,.003);R=lambda q,C,k:fpoly(m,'wool',[(-w/2+q,-d/2+q),(w/2-q,-d/2+q),(w/2-q,d/2-q),(-w/2+q,d/2-q)],C,.0105+k*.0009);R(.02,SA,0);R(.045,TQ,1);R(.10,(.62,.47,.28),2);nx,nz=round((w-.2)/.26),max(1,round((d-.2)/.26))
    for i in range(nx):
        for k in range(nz):x,z=-(w-.2)/2+(w-.2)*(i+.5)/nx,-(d-.2)/2+(d-.2)*(k+.5)/nz;fpoly(m,'wool',star(x,z,.115,.72),(IV,RO)[(i+k)%2],.0105+3*.0009);fpoly(m,'wool',star(x,z,.070,.6),(TQ,IV)[(i+k)%2],.0105+4*.0009);fpoly(m,'wool',star(x,z,.026,.7,4),HO,.0105+5*.0009)
def bolst(l=.8,C=TQ):   # a round bolster with tasseled ends
    m=M();o=M();r=.10;L(o,'velvet',[(0,-l/2-.01),(.035,-l/2-.01),(r*.86,-l/2+.015),(r,-l/2+.06),(r*1.03,0),(r,l/2-.06),(r*.86,l/2-.015),(.035,l/2+.01),(0,l/2+.01)],(0,0,0),C,26,2)
    for s in(-1,1):L(o,'velvet',[(r*1.012,s*(l/2-.075)-.018),(r*1.03,s*(l/2-.075)),(r*1.012,s*(l/2-.075)+.018)],(0,0,0),HO,26);S(o,'cord',.018,(0,s*(l/2+.018),0),HO,n=10)
    m.merge(o,(0,0,0),rz=pi/2);return m
def korsi(s=.86):   # the winter table: a low frame over a pan of embers, a great quilt over all, mats round it
    m=M();h=.42;W_=1.62
    for a in range(4):o=M();pad_(o,W_-.50,.50,.08,(0,0,0),SA,RO,TQ);m.merge(o,((W_/2-.0)*sin(a*pi/2),0,(W_/2-.0)*cos(a*pi/2)),ry=a*pi/2)
    n=18;ys=(h+.035,h+.02,h*.62,h*.30,.10);rs=(s/2-.02,s/2+.015,s/2+.10,s/2+.24,s/2+.42)   # the quilt falls from the table and spreads out
    prof=lambda t:(np.interp(t,(0,.12,.45,.75,1),rs),np.interp(t,(0,.12,.45,.75,1),ys))
    for a in range(4):
        G=[]
        for i in range(9):
            r,y=prof(i/8);G.append([(r*u+.02*(i/8)*sin(u*23+a*2)*0,y+.012*(i/8)*sin(u*17+a),r+.020*(i/8)*sin(u*17+a)) for u in np.linspace(-1,1,n+1)])
        o=M();surf(o,'cotton',G,(.42,.10,.075) if 0 else (.055,.26,.27),True)
        for i,(t0,t1,C) in enumerate(((.60,.66,HO),(.80,.90,IV))):
            G=[]
            for t in(t0,(t0+t1)/2,t1):r,y=prof(t);k=t;G.append([(r*u,y+.012*k*sin(u*17+a)+.004,r+.020*k*sin(u*17+a)+.004) for u in np.linspace(-1,1,n+1)])
            surf(o,'cotton',G,C,True)
        m.merge(o,(0,0,0),ry=a*pi/2)
    o=M();pad_(o,s-.02,s-.02,.030,(0,0,0),IV,TQ,RO);m.merge(o,(0,h+.022,0));L(m,'brass',[(0,.010),(.22,.010),(.27,.022),(.275,.018),(.22,0),(0,0)],(0,h+.070,0),(1,.80,.42),40);disc(m,'brass',0,h+.0815,0,.20,(.86,.62,.30));fpoly(m,'brass',star(0,0,.15,.6),(1,.86,.52),h+.0825)
    glass_(m,.10,h+.080,.05);glass_(m,-.08,h+.080,.09);o=M();pg_(o,(0,0,0),.036);m.merge(o,(-.02,h+.115,-.10));return m
def glass_(m,x,y,z,tea=True):   # a waisted tea glass on its saucer
    L(m,'ceramic',[(0,.004),(.028,.004),(.050,.014),(.051,.011),(.030,0),(0,0)],(x,y,z),W,20);ring(m,'brass',.0495,.0012,(x,y+.0135,z),(1,.85,.5),n=20,q=4);P=[(.021,.0),(.023,.012),(.017,.040),(.024,.075),(.026,.082)]
    L(m,'clear',[(0,0)]+P,(x,y+.006,z),(1,1,1),18,2);tea and L(m,'gloss',[(0,.004),(.0205,.004),(.0215,.012),(.0158,.040),(.0215,.066),(0,.066)],(x,y+.006,z),(.36,.085,.018),18);ring(m,'brass',.0258,.0009,(x,y+.087,z),(1,.85,.5),n=18,q=4)
def tray(m,r,y=0,C=(1,.80,.42)):L(m,'brass',[(0,.006),(r*.90,.006),(r*.97,.020),(r,.026),(r,.022),(r*.96,.010),(r*.88,0),(0,0)],(0,y,0),C,44);[ring(m,'brass',r*q,.0016,(0,y+.0068,0),(.78,.55,.26),n=44,q=4) for q in(.30,.62,.84)];fpoly(m,'brass',star(0,0,r*.28,.6),(1,.88,.55),y+.0072)
def teat():   # glasses of tea, a bowl of sugar lumps and a little dish of dates on a round tray
    m=M();tray(m,.23);g=rnd(2)
    for i in range(4):a=.5+i*2*pi/4.6;glass_(m,.145*cos(a),.008,.145*sin(a))
    L(m,'gloss',[(0,.008),(.040,.010),(.058,.040),(.060,.062),(.056,.062),(.038,.018),(0,.016)],(0,.007,0),TL,24,2);[b_(m,'matte',.015,.012,.014,.030*g.uniform(-1,1),.052+.012*(i%3),.030*g.uniform(-1,1),(.97,.96,.93),.002) for i in range(26)]
    a=.5+4*2*pi/4.6;x,z=.150*cos(a),.150*sin(a);L(m,'ceramic',[(0,.004),(.030,.004),(.052,.018),(.050,.013),(.030,0),(0,0)],(x,.007,z),W,20);[S(m,'gloss',.0095,(x+.028*cos(k*1.7)*(k%3)/2,.022+.008*(k%2),z+.028*sin(k*1.7)*(k%3)/2),(.13,.045,.02),sy=.8,n=8) for k in range(9)];return m
def samo():   # a brass samovar on its tray, a small pot keeping warm on top
    m=M();B=(1,.80,.42);tray(m,.24);y=.008
    L(m,'brass',[(0,0),(.075,0),(.080,.015),(.055,.03),(.040,.055),(.055,.075),(.085,.09),(.115,.13),(.128,.20),(.128,.29),(.118,.34),(.095,.365),(.100,.375),(.070,.40),(.045,.41),(.045,.45),(.062,.46),(.062,.468),(0,.468)],(0,y,0),B,40,2)
    for yy,r in((.135,.1165),(.20,.1285),(.29,.1285),(.34,.1185)):ring(m,'brass',r,.0028,(0,y+yy,0),(.80,.56,.27),n=40,q=5)
    for i in range(16):a=2*pi*i/16;T(m,'brass',[(.1175*cos(a),y+.14,.1175*sin(a)),(.1290*cos(a),y+.20,.1290*sin(a)),(.1290*cos(a),y+.285,.1290*sin(a))],.0030,5,(1,.88,.55))
    for s in(-1,1):T(m,'brass',[(s*.118,y+.33,0),(s*.165,y+.35,0),(s*.178,y+.29,0),(s*.128,y+.25,0)],.0065,8,B);T(m,'walnut',[(s*.176,y+.32,0),(s*.178,y+.285,0)],.010,8)
    T(m,'brass',[(0,y+.135,.112),(0,y+.135,.165),(0,y+.110,.178)],.0085,8,B);b_(m,'brass',.042,.010,.010,0,y+.163,.150,B,.002);T(m,'brass',[(0,y+.14,.150),(0,y+.16,.150)],.005,6,B)
    L(m,'gloss',[(0,0),(.034,0),(.052,.018),(.060,.045),(.050,.072),(.026,.084),(.028,.088),(.010,.098),(.013,.106),(0,.112)],(0,y+.468,0),TL,26,2);T(m,'gloss',[(.055,y+.505,0),(.085,y+.52,0),(.10,y+.552,0)],.0075,8,TL);T(m,'gloss',[(-.045,y+.54,0),(-.085,y+.535,0),(-.082,y+.495,0),(-.055,y+.492,0)],.0055,8,TL);ring(m,'brass',.0605,.0014,(0,y+.513,0),(1,.85,.5),n=26,q=4)
    glass_(m,.150,.008,.125);glass_(m,-.155,.008,.120);return m
def sang():   # two long flat breads, dimpled all over from the pebbles they were baked on, folded on a cloth
    m=M();g=rnd(4);b_(m,'cotton',.72,.006,.44,0,.003,0,CR_,.001);[b_(m,'cotton',.72,.0075,.014,0,.00375,z,C,.001) for z,C in((-.19,TQ),(-.165,HO),(.165,HO),(.19,TQ))]
    def loaf(x,z,ry,y,L_,w,fold=False):
        nx,nz=34,14;P=[];C=[];U=[]
        for i in range(nx+1):
            for k in range(nz+1):
                u=i/nx;v=k/nz*2-1;hw=w/2*(.55+.45*sin(pi*min(1,u*.62+.20)))*(1-.28*max(0,(u-.86)/.14)**2)*(1-.45*max(0,(.08-u)/.08)**2);xx=(u-.5)*L_;zz=v*hw*(1+.03*sin(u*31+v));d=.0055*(sin(xx*165+1.2*sin(zz*90))*sin(zz*175+.9*cos(xx*80)));e=1-abs(v)**6;P.append((xx,y+.012+d*e+.010*sin(u*6+v*2)*e,zz));t=.5+.5*d/.0055;C.append(np.array((.62,.36,.14))*(.62+.62*t)*(1-.12*g.rand()));U.append((xx,zz))
        P=np.array(P);F=[];n1=nz+1
        for i in range(nx):
            for k in range(nz):a=i*n1+k;F+=[(a,a+1,a+n1),(a+1,a+n1+1,a+n1)]
        F=np.array(F);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,j],v) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;o=M();o.add('matte',P,F,np.array(U),np.array(C),N);Q=P-np.array((0,.007,0));o.add('matte',Q,F[:,::-1],np.array(U),np.array(C)*.7,-N);m.merge(o,(x,0,z),ry=ry)
        for _ in range(60):u=g.uniform(-.44,.44)*L_;q=g.uniform(-.32,.32)*w;c,s=cos(ry),sin(ry);b_(m,'paper',.0042,.0018,.0026,x+u*c+q*s,y+.021,z-u*s+q*c,(.94,.86,.66),.0003)
    loaf(-.02,-.05,.10,.008,.62,.24);loaf(.06,.07,-.22,.026,.50,.22);return m
def polo():   # saffron rice with barberries, almonds and pistachios, a piece of crust broken over it
    m=M();lag(m,0,0,0,.21);g=rnd(3);H=lambda r:.018+.068*max(0,1-(r/.165)**2)
    L(m,'matte',[(.168,.016),(.150,.030),(.10,.062),(.05,.080),(0,.086)],(0,0,0),(.90,.84,.68),34,2)
    for i in range(420):r=.160*np.sqrt(g.rand());a=g.rand()*6.28;o=.0025;C=(.86,.55,.10) if r<.075+.02*sin(3*a) else (.95,.92,.82);b_(m,'matte',.011,.0032,.0036,r*cos(a),H(r)+o,r*sin(a),tuple(np.array(C)*g.uniform(.88,1.05)),.0010) if i%2 else m.merge(RICE[C[0]<.9],(r*cos(a),H(r)+o,r*sin(a)),ry=g.rand()*3)
    for i in range(80):r=.12*np.sqrt(g.rand());a=g.rand()*6.28;S(m,'gloss',.0036,(r*cos(a),H(r)+.006,r*sin(a)),(.48,.02,.03),n=6)
    for i in range(34):r=.10*np.sqrt(g.rand());a=g.rand()*6.28;b_(m,'matte',.013,.0030,.0040,r*cos(a),H(r)+.008,r*sin(a),((.93,.80,.58),(.40,.50,.16))[i%2],.001)
    for i in range(5):a=i*1.26+.3;o=M();b_(o,'matte',.062,.010,.045,0,0,0,(.80,.46,.14),.004);b_(o,'matte',.058,.004,.041,0,.006,0,(.90,.62,.24),.001);m.merge(o,(.135*cos(a),.052,.135*sin(a)),ry=-a,rz=-.42)
    return m
RICE=[M(),M()];b_(RICE[0],'matte',.011,.0032,.0036,0,0,0,(.95,.92,.82),.0010);b_(RICE[1],'matte',.011,.0032,.0036,0,0,0,(.86,.55,.10),.0010)
def pg_(m,p,r,C=(.62,.085,.05)):
    S(m,'gloss',r,p,C,sy=.93,n=20);x,y,z=p;L(m,'gloss',[(r*.30,r*.86),(r*.22,r*1.02),(r*.34,r*1.30),(r*.30,r*1.28),(r*.16,r*.98)],p,tuple(np.array(C)*.9),6)
def pomb():   # a turquoise bowl of pomegranates, one opened to show its seeds
    m=M();r=.15;L(m,'gloss',[(0,.022),(r*.45,.022),(r*.80,.050),(r,.105),(r*1.02,.105),(r*.86,.042),(r*.50,.010),(r*.46,0),(0,0)],(0,0,0),TL,40,2);ring(m,'gloss',r*1.01,.003,(0,.106,0),NV,n=40,q=5);g=rnd(7)
    for i in range(5):a=i*2*pi/5+.3;o=M();pg_(o,(0,0,0),.046,tuple(np.array((.62,.10,.055))*g.uniform(.85,1.15)));m.merge(o,(.082*cos(a),.082,.082*sin(a)),rx=.6*sin(a),rz=-.6*cos(a))
    o=M();r=.046;L(o,'gloss',[(0,-r*.93),(r*.6,-r*.76),(r*.92,-r*.36),(r,0),(r*.94,.001)],(0,0,0),(.62,.09,.05),20,2);L(o,'matte',[(r*.95,.001),(r*.80,-.004),(0,-.006)],(0,0,0),(.88,.74,.52),20)
    for i in range(46):q=r*.82*np.sqrt((i+.5)/46);a=i*2.4;S(o,'gloss',.0056,(q*cos(a),.0015,q*sin(a)),(.50,.01,.03) if i%4 else (.66,.04,.06),n=7)
    m.merge(o,(.004,.142,.0),rx=.45,rz=-.2);return m
def seta():   # a small long-necked lute with four thin strings, resting in a stand
    m=M();o=M();n=11
    for i in range(n):
        t0=pi*i/n+pi;t1=pi*(i+1)/n+pi;G=[[(r*cos(t),y,r*.98*sin(t)) for t in(t0,(t0+t1)/2,t1)] for y,r in((0,.003),(.015,.042),(.055,.072),(.11,.078),(.17,.062),(.22,.036),(.26,.018))];surf(o,'walnut' if i%2 else 'oak',G,(1.05,.75,.5) if i%2 else (.98,.72,.44),True)
    P=[(0,0),(.042,.015),(.072,.055),(.078,.11),(.062,.17),(.036,.22),(.018,.26)];poly(o,'oak',[(x,y) for x,y in P]+[(-x,y) for x,y in P[::-1]],(.92,.66,.38),.0015);b_(o,'walnut',.026,.54,.022,0,.53,-.008,(1,.8,.6),.007);b_(o,'walnut',.030,.11,.024,0,.85,-.012,(.9,.65,.45),.007)
    for k in range(4):T(o,'steel',[((k-1.5)*.0050,.030,.008),((k-1.5)*.0042,.80,.0065)],.0005,4,(1,.92,.7))
    for s,y in((-1,.83),(1,.85),(-1,.875),(1,.895)):T(o,'oak',[(s*.010,y,-.010),(s*.045,y,-.010)],.0050,8,(.9,.8,.6));S(o,'oak',.0085,(s*.048,y,-.010),(.95,.9,.8),n=8)
    b_(o,'walnut',.036,.007,.008,0,.036,.005,(.8,.6,.5),.0015);[cy(o,'black',.0022,.0010,(.012*cos(a),.115+.012*sin(a),.0022),(.3,.2,.15),n=8,rx=pi/2) for a in np.linspace(0,2*pi,7)[:-1]]
    for k in range(25):y=.275+.515*(1-.5**(k/11))/(1-.5**(24/11));b_(o,'cord',.0275,.0014,.0045,0,1.065-y if 0 else .275+(.79-y),.0040,IV,.0004)
    m.merge(o,(0,.075,-.02),rx=-.16);[T(m,'walnut',[(s*.11,0,.13),(s*.078,.10,.05),(s*.09,.36,-.11),(s*.10,0,-.22)],.009,8,k=3) for s in(-1,1)];[T(m,'walnut',[(-.09,y,z),(.09,y,z)],.008,8) for y,z in((.072,.075),(.34,-.105))];return m
def mirw(w=1.3,h=1.7):   # a panel of mirror work: hundreds of small mirrors set in plaster as stars and lozenges
    m=M();b_(m,'matte',w,h,.028,0,h/2,.014,W,.003);z=.0290
    def mr(P,k):   # one small mirror, tipped a hair so that each catches a different light
        P=np.array([(x,y,0.) for x,y in P]);c=P.mean(0);P=c+(P-c)*.90;t=.05*np.array((cos(k*2.4),sin(k*2.4)));P[:,2]=z+.0025+(P[:,:2]-c[:2])@t;n=np.array((-t[0],-t[1],1.));n/=np.linalg.norm(n);q=len(P);a=sum(P[i][0]*P[(i+1)%q][1]-P[(i+1)%q][0]*P[i][1] for i in range(q));P=P if a>0 else P[::-1];m.add('mirror',np.vstack([P,P.mean(0)]),np.array([(i,(i+1)%q,q) for i in range(q)]),np.zeros((q+1,2)),(.98,.99,1.),np.tile(n,(q+1,1)))
    k=0;nx=3;s=(w-.16)/nx;ny=round((h-.16)/s);sy=(h-.16)/ny
    for i in range(nx):
        for j in range(ny):
            cx,cy_=-w/2+.08+s*(i+.5),.08+sy*(j+.5);r=min(s,sy)*.46;pt=[(cx+(r if e%2==0 else r*.70)*cos(e*pi/8),cy_+(r if e%2==0 else r*.70)*sin(e*pi/8)) for e in range(16)];ri=[(cx+r*.40*cos(e*pi/4+pi/8),cy_+r*.40*sin(e*pi/4+pi/8)) for e in range(8)]
            for e in range(8):a=pt[2*e];b=pt[(2*e+1)%16];d=pt[2*e-1];mr([a,b,ri[e],ri[e-1],d],k);k+=1
            for e in range(8):mr([ri[e],ri[(e+1)%8],(cx,cy_)],k);k+=1
            for sx in(-1,1):
                for sy_ in(-1,1):x0,y0=cx+sx*s/2,cy_+sy_*sy/2;q=pt[{(1,1):3,(-1,1):5,(-1,-1):11,(1,-1):13}[(sx,sy_)]] if 0 else (cx+sx*r*.60,cy_+sy_*r*.60);mr([(x0-sx*.006,y0-sy_*.006),(x0-sx*s*.24,y0-sy_*.006),q,(x0-sx*.006,y0-sy_*sy*.24)],k);k+=1
    for x0,x1,y0,y1 in((-w/2,w/2,0,.05),(-w/2,w/2,h-.05,h),(-w/2,-w/2+.05,.05,h-.05),(w/2-.05,w/2,.05,h-.05)):b_(m,'matte',x1-x0,y1-y0,.045,(x0+x1)/2,(y0+y1)/2,.0225,(.90,.82,.64),.008)
    for x in np.linspace(-w/2+.10,w/2-.10,round(w/.10)):
        for y in(.025,h-.025):o=[(x-.022,y),(x,y-.016),(x+.022,y),(x,y+.016)];poly(m,'brass',o,(1,.80,.42),.0456)
    for y in np.linspace(.10,h-.10,round(h/.10)):
        for x in(-w/2+.025,w/2-.025):poly(m,'brass',[(x-.016,y),(x,y-.022),(x+.016,y),(x,y+.022)],(1,.80,.42),.0456)
    return m
def lale():   # a table lamp with a tulip of glass over its flame, in brass
    m=M();B=(1,.80,.42);L(m,'brass',[(0,0),(.066,0),(.070,.010),(.045,.022),(.018,.040),(.014,.075),(.024,.10),(.014,.125),(.012,.19),(.030,.205),(.046,.215),(.046,.222),(0,.222)],(0,0,0),B,30,2);ring(m,'brass',.058,.003,(0,.016,0),(.8,.56,.27),n=30,q=5)
    L(m,'clear',[(.030,.220),(.050,.245),(.056,.285),(.046,.335),(.052,.385),(.064,.405)],(0,0,0),(.98,.72,.66),30,2);[T(m,'clear',[(.064*cos(a),.405,.064*sin(a)),(.070*cos(a+.13),.416,.070*sin(a+.13)),(.064*cos(a+.26),.405,.064*sin(a+.26))],.0022,5,(.95,.55,.50)) for a in np.arange(0,2*pi,2*pi/12)]
    L(m,'matte',[(0,.300),(.011,.300),(.011,.222),(0,.222)],(0,0,0),IV,12);S(m,'glow',.0085,(0,.318,0),(1,.80,.42),sy=2.0,n=10);return m
def lust():   # a chandelier: a brass stem, eight arms with tulip glasses, strings of cut glass
    m=M();B=(1,.80,.42);H=0.;L(m,'brass',[(0,H),(.065,H),(.060,H-.02),(.018,H-.045),(0,H-.045)],(0,0,0),B,24);T(m,'brass',[(0,H-.03,0),(0,H-.40,0)],.007,8,B);y=H-.74
    L(m,'brass',[(0,.36),(.016,.35),(.030,.30),(.016,.25),(.020,.18),(.052,.12),(.060,.06),(.036,.01),(.020,-.02),(.030,-.05),(0,-.085)],(0,y,0),B,24,2);ring(m,'brass',.115,.006,(0,y+.30,0),B,n=30,q=6);[T(m,'brass',[(.016*cos(a),y+.30,.016*sin(a)),(.115*cos(a),y+.30,.115*sin(a))],.004,6,B) for a in np.arange(0,2*pi,pi/4)]
    dr=lambda x,yy,z,s=1:L(m,'clear',[(0,0),(.007*s,-.012*s),(.004*s,-.028*s),(0,-.036*s)],(x,yy,z),(1,1,1),6)
    for i in range(8):
        a=i*pi/4;c,s=cos(a),sin(a);T(m,'brass',[(.05*c,y+.06,.05*s),(.16*c,y-.02,.16*s),(.28*c,y-.01,.28*s),(.30*c,y+.055,.30*s)],.0065,8,B,k=5);L(m,'brass',[(0,0),(.034,.004),(.040,.012),(.014,.020),(.014,.034),(0,.034)],(.30*c,y+.052,.30*s),B,18)
        L(m,'clear',[(.016,.080),(.036,.10),(.041,.135),(.033,.175),(.044,.215)],(.30*c,y,.30*s),((1,.93,.90),(.98,.70,.64))[i%2],20,2);S(m,'glow',.010,(.30*c,y+.140,.30*s),(1,.82,.46),sy=1.9,n=10)
        for k in range(8):t=(k+.5)/8;r=.115+(.30-.115)*t;yy=y+.30-.235*t-.055*sin(pi*t);S(m,'clear',.0062,(r*c,yy,r*s),(1,1,1),n=8)
        for t in(.0,.045):dr(.30*c+t*s*.7,y+.046,.30*s-t*c*.7);dr(.30*c-t*s*.7,y+.046,.30*s+t*c*.7) if t else None
        a2=a+pi/8;[S(m,'clear',.0058,(.30*cos(a+pi/4*q)*(1-.0),y+.040-.055*sin(pi*q),.30*sin(a+pi/4*q)),(1,1,1),n=8) for q in np.linspace(.12,.88,6)];dr(.115*cos(a2),y+.294,.115*sin(a2),1.2)
    dr(0,y-.082,0,1.8);return m
def nicp():   # a plaster wall front with two tiers of pointed niches, painted reveals
    m=nicbox(1.80,2.56,.30,[*[(-.85+.425*(i+.5),.22,.345,.78) for i in range(4)],*[(-.85+.567*(i+.5),1.14,.47,.62) for i in range(3)],*[(-.85+.425*(i+.5),1.90,.345,.44) for i in range(4)]]);return m
def nic1():return nicbox(1.02,2.30,.26,[(0,.42,.80,1.36),*[(-.40+.267*(i+.5),1.90,.21,.30) for i in range(3)]])
def inlay(m,x0,x1,y0,y1,z,s=.045,o='f'):   # a field of tiny inlaid stars, three woods and bone
    nx,ny=max(1,round((x1-x0)/s)),max(1,round((y1-y0)/s));dx,dy=(x1-x0)/nx,(y1-y0)/ny
    for i in range(nx):
        for j in range(ny):
            x,y=x0+dx*(i+.5),y0+dy*(j+.5);r=min(dx,dy)*.47;S_=[(x+(r if e%2==0 else r*.55)*cos(e*pi/6),y+(r if e%2==0 else r*.55)*sin(e*pi/6)) for e in range(12)];poly(m,'gloss',S_,((.80,.70,.50),(.52,.30,.13))[(i+j)%2],z);poly(m,'gloss',[(x+r*.42*cos(e*pi/3+.5),y+r*.42*sin(e*pi/3+.5)) for e in range(6)],((.12,.05,.02),(.06,.22,.16))[(i+j)%2],z+.0006)
def chst(w=1.15,h=.56,d=.52):   # a walnut chest with inlaid bands and brass corners
    m=M();b_(m,'walnut',w,h-.10,d,0,.05+(h-.10)/2,0,(1,.85,.7),.006);b_(m,'walnut',w+.03,.05,d+.03,0,h-.025,0,(1.1,.9,.75),.010);b_(m,'walnut',w+.02,.05,d+.02,0,.030,0,(.85,.7,.6),.006);z=d/2+.0008
    for x0,x1 in((-w/2+.05,-w/6-.02),(-w/6+.02,w/6-.02),(w/6+.02,w/2-.05)):
        for a,b,c,e in((x0,x1,.11,.155),(x0,x1,h-.155,h-.11),(x0,x0+.045,.155,h-.155),(x1-.045,x1,.155,h-.155)):inlay(m,a,b,c,e,z)
        r=min((x1-x0)/2-.06,(h-.31)/2-.01);cx,cy_=(x0+x1)/2,h/2-.0;poly(m,'gloss',[(cx+(r if e%2==0 else r*.7)*cos(e*pi/8),cy_+(r if e%2==0 else r*.7)*sin(e*pi/8)) for e in range(16)],(.78,.68,.48),z);poly(m,'gloss',[(cx+(r if e%2==0 else r*.7)*.86*cos(e*pi/8),cy_+(r if e%2==0 else r*.7)*.86*sin(e*pi/8)) for e in range(16)],(.20,.09,.035),z+.0006);inlay(m,cx-r*.32,cx+r*.32,cy_-r*.32,cy_+r*.32,z+.0012,.04)
    for sx in(-1,1):
        for y in(.09,h-.10):b_(m,'brass',.05,.07,.010,sx*(w/2-.022),y,d/2+.001,(1,.80,.42),.003);b_(m,'brass',.010,.07,.05,sx*(w/2+.001),y,d/2-.022,(1,.80,.42),.003)
        T(m,'brass',[(sx*(w/2+.004),h*.55,-.06),(sx*(w/2+.030),h*.48,-.05),(sx*(w/2+.030),h*.48,.05),(sx*(w/2+.004),h*.55,.06)],.006,8,(1,.80,.42))
    b_(m,'brass',.085,.10,.010,0,h-.085,d/2+.002,(1,.80,.42),.004);cy(m,'black',.008,.004,(0,h-.095,d/2+.006),(.2,.15,.1),n=10,rx=pi/2);return m
def boxi():   # a small inlaid box
    m=M();w,h,d=.26,.11,.17;b_(m,'walnut',w,h-.03,d,0,(h-.03)/2,0,(1,.85,.7),.003);b_(m,'walnut',w+.008,.028,d+.008,0,h-.015,0,(1.1,.9,.75),.004);inlay(m,-w/2+.012,w/2-.012,.012,h-.040,d/2+.0006,.028);o=M();inlay(o,-w/2+.012,w/2-.012,-d/2+.012,d/2-.012,0,.030);m.merge(o,(0,h-.0004,0),rx=-pi/2)
    for sx in(-1,1):o=M();inlay(o,-d/2+.010,d/2-.010,.012,h-.040,0,.028);m.merge(o,(sx*(w/2+.0006),0,0),ry=sx*pi/2)
    b_(m,'brass',.022,.026,.006,0,h-.030,d/2+.004,(1,.80,.42),.002);return m
def tabl(w=.92,d=.92,h=.36):   # a low eight-sided table with an inlaid top
    m=M();k=8;R_o=w/2/cos(pi/8);top=[(R_o*cos(pi/8+i*pi/4),R_o*sin(pi/8+i*pi/4)) for i in range(8)]
    for y0,y1,q in((h-.035,h,1.),(h-.10,h-.035,.88)):
        for i in range(8):a=2*pi*i/8;o=M();ww=2*(w/2*q)*np.tan(pi/8);b_(o,'walnut',ww+.002,y1-y0,.03,0,(y0+y1)/2,w/2*q-.015,(1,.85,.7),.003);m.merge(o,(0,0,0),ry=a)
    fpoly(m,'walnut',[(x*.985,z*.985) for x,z in top],(1.1,.9,.75),h-.0005);fpoly(m,'gloss',[(x*.90,z*.90) for x,z in top],(.78,.68,.48),h+.0002);fpoly(m,'walnut',[(x*.87,z*.87) for x,z in top],(1,.8,.65),h+.0008);fpoly(m,'gloss',star(0,0,w*.36),(.78,.68,.48),h+.0014);fpoly(m,'gloss',star(0,0,w*.335),(.16,.07,.03),h+.0020);fpoly(m,'gloss',star(0,0,w*.20),(.06,.22,.16),h+.0026);fpoly(m,'gloss',star(0,0,w*.11,.6),(.80,.70,.50),h+.0032)
    for i in range(8):a=pi/8+i*pi/4;o=M();inlay(o,-.05,.05,-.05,.05,0,.05);m.merge(o,(w*.395*cos(a+pi/8)*.96,h+.0014,w*.395*sin(a+pi/8)*.96),rx=-pi/2)
    for i in range(8):
        a=2*pi*i/8;o=M();ww=2*(w/2*.88)*np.tan(pi/8)-.0;A=parch(0,.0,ww-.09,h-.13,.13);[b_(o,'walnut',.045,h-.10,.025,s*(ww/2-.022),(h-.10)/2,w/2*.88-.015,(1,.85,.7),.003) for s in(-1,1)];T(o,'walnut',[(x,y,w/2*.88-.004) for x,y in A[2:]],.008,6,k=1);m.merge(o,(0,0,0),ry=a)
    return m
def bedp(w=1.6):   # a low bed with lattice at its head and a woven cover
    m=M();l=2.05;C=(1,.85,.7)
    for z,H in((-l/2,1.10),(l/2,.44)):
        [L(m,'walnut',[(0,0),(.036,0),(.030,.06),(.044,.12),(.044,H-.10),(.028,H-.07),(.040,H-.03),(.030,H+.01),(.008,H+.06),(0,H+.06)],(s*(w/2+.01),0,z),C,16) for s in(-1,1)];b_(m,'walnut',w-.05,.06,.045,0,H-.07,z,C,.008);b_(m,'walnut',w-.05,.05,.040,0,.30,z,C,.006)
    y0,y1=.34,.98;n=round((w-.08)/.145);k=round((y1-y0)/.145);q,r=(w-.08)/n,(y1-y0)/k
    for i in range(n):
        for j in range(k):
            x,y=-(w-.08)/2+q*(i+.5),y0+r*(j+.5);S_=[(x+(.066 if e%2==0 else .046)*cos(e*pi/8),y+(.066 if e%2==0 else .046)*sin(e*pi/8),-l/2) for e in range(17)];T(m,'walnut',S_,.0052,5,C,k=1);[T(m,'walnut',[(x+a*q/2,y+b*r/2,-l/2),(x+a*.046*cos(pi/4)*1.0,y+b*.046*cos(pi/4),-l/2)],.0052,5,C) for a in(-1,1) for b in(-1,1)]
    for s in(-1,1):b_(m,'walnut',.035,.14,l-.06,s*(w/2),.26,0,C,.005)
    BW(m,'cotton',w-.05,.18,l-.07,(0,.39,0),CR_,r=.05,seg=.12,puff=.01);o=M();pad_(o,w+.03,1.38,.06,(0,0,0),IV,TQ,RO);m.merge(o,(0,.468,.29))
    for x in((-.38,.38) if w>1.2 else (0,)):cush(m,.62,.15,.42,(x,.550,-.74),'cotton',puff=.03,C=W);cush(m,.44,.13,.30,(x,.600,-.50),'velvet',puff=.03,C=TQ if x<=0 else RO)
    return m
GL=((.80,.06,.04),(.05,.16,.72),(.03,.48,.16),(.95,.48,.03),(.96,.92,.80))
def scre():   # a folding screen of three leaves: laths in stars, panes of colored glass between them
    m=M();h=1.74;w=.62
    for i,(x,a) in enumerate(((-.60,.34),(0,-.34),(.60,.34))):
        o=M();[b_(o,'oak',.040,h,.032,s*(w/2-.02),h/2+.02,0,OD,.004) for s in(-1,1)];[b_(o,'oak',w-.07,.045,.030,0,y,0,OD,.004) for y in(.10,.50,1.72)];b_(o,'oak',w-.08,.36,.012,0,.30,0,O,.002);nx,ny=3,7;q,r=(w-.08)/nx,(1.70-.52)/ny
        for u in range(nx):
            for v in range(ny):
                cx,cy_=-(w-.08)/2+q*(u+.5),.52+r*(v+.5);cs=[(cx-q/2,cy_-r/2),(cx+q/2,cy_-r/2),(cx+q/2,cy_+r/2),(cx-q/2,cy_+r/2)];R=min(q,r)*.36;st=[(cx+R*cos(e*pi/4),cy_+R*sin(e*pi/4)) for e in range(8)]
                for sd in(1,-1):
                    oo=M();fl=lambda P:[(sd*px,py) for px,py in P];poly(oo,'clear',fl(st),GL[(u+v)%4],.001)
                    for e in range(4):a0=cs[e];a1=cs[(e+1)%4];b0=st[(5+2*e)%8];b1=st[(7+2*e)%8];b9=st[(6+2*e)%8];poly(oo,'clear',fl([a0,a1,b1,b9,b0]),GL[4] if (u+v+e)%2 else GL[(u+2*v+e)%4],.001)
                    o.merge(oo,(0,0,0),ry=0 if sd>0 else pi)
                T(o,'oak',[(*p,0) for p in st+[st[0]]],.0060,5,OD,k=1)
                for e in range(4):T(o,'oak',[(*cs[e],0),(*st[(5+2*e)%8],0)],.0060,5,OD);T(o,'oak',[(*cs[e],0),(*cs[(e+1)%4],0)],.0065,5,OD)
        P=parch(0,.12,w-.14,.34,.16);T(o,'oak',[(px,py,.010) for px,py in P[2:]],.007,5,OD,k=1);m.merge(o,(x,0,0),ry=a)
    return m
def bandv(m,prof,y0,y1,k,C1,C2,seg=None):   # painted lozenges on a turned pot between two heights
    f=lambda y:np.interp(y,[p[1] for p in prof],[p[0] for p in prof])
    for i in range(k):
        for a_,q,C,e in((2*pi*i/k,1,C1,.0016),(2*pi*i/k,.52,C2,.0026)):
            ym=(y0+y1)/2;hy=(y1-y0)/2*q;da=pi/k*.92*q;P=[(a_,ym-hy),(a_+da,ym),(a_,ym+hy),(a_-da,ym)];V=[];cc=(a_,ym);G=[]
            for s in range(4):
                (a0,b0),(a1,b1)=P[s],P[(s+1)%4]
                for t in(0,.5):G.append((a0+(a1-a0)*t,b0+(b1-b0)*t))
            V=[((f(b)+e)*cos(a),b,(f(b)+e)*sin(a)) for a,b in [cc]+G];n=len(G);F=np.array([(0,1+(s+1)%n,1+s) for s in range(n)]);V=np.array(V);v=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]]);F=F if v@np.array((cos(a_),0,sin(a_)))>0 else F[:,::-1];m.add('gloss',V,F,V[:,:2],C,np.array([(cos(a),.1,sin(a)) for a,b in [cc]+G]))
def jarb():   # a tall turquoise jar with bands of painted lozenges
    m=M();p=[(.0,0),(.13,0),(.14,.03),(.20,.16),(.245,.34),(.25,.46),(.21,.62),(.14,.70),(.125,.76),(.155,.80),(.16,.815)];L(m,'gloss',p+[(.145,.815),(.115,.76),(.12,.70),(0,.60)],(0,0,0),TL,48,2);[ring(m,'gloss',r+.001,.004,(0,y,0),NV,n=48,q=5) for y,r in((.10,.170),(.30,.236),(.50,.243),(.66,.177))];bandv(m,p[1:],.31,.49,14,NV,IV);bandv(m,p[1:],.12,.28,14,IV,NV);bandv(m,p[1:],.52,.64,14,NV,HO);return m
def vasb():   # a slender blue and white vase with a narrow neck
    m=M();p=[(0,0),(.040,0),(.042,.012),(.034,.03),(.060,.08),(.072,.13),(.058,.18),(.026,.225),(.018,.28),(.017,.34),(.030,.372)];L(m,'gloss',p+[(.026,.372),(.013,.34),(.012,.28),(0,.24)],(0,0,0),W,36,2);[ring(m,'gloss',r+.0006,.0018,(0,y,0),NV,n=36,q=4) for y,r in((.022,.037),(.075,.0578),(.185,.0550),(.225,.026),(.33,.017))];bandv(m,p[1:],.082,.178,9,NV,TL)
    g=rnd(3)
    for i in range(5):a=i*1.3;q=(.055*cos(a),.50+.05*(i%3),.055*sin(a));T(m,'leafm',[(0,.30,0),(q[0]*.4,.42,q[2]*.4),q],.0022,5,(.16,.30,.08));[S(m,'petal',.016,(q[0]+.014*cos(t),q[1]+.004,q[2]+.014*sin(t)),(.94,.62,.52),sy=.6,n=8) for t in np.arange(0,6.2,1.26)];S(m,'petal',.012,(q[0],q[1]+.008,q[2]),(.98,.85,.60),n=8)
    return m
def tilp(w=.92,h=.62):   # a panel of glazed tiles: a cypress between flowers under a pointed arch
    m=M();b_(m,'oak',w,h,.022,0,h/2,.011,OD,.004);z=.0225;P=lambda Q,C,k:poly(m,'gloss',Q,C,z+k*.0005);a,b=w/2-.03,h-.03;P([(-a,.03),(a,.03),(a,b),(-a,b)],IV,0)
    P([(x,y) for x,y in parch(0,.075,w-.17,h-.14,.20)],TQ,1);P([(x,y) for x,y in parch(0,.085,w-.19,h-.155,.195)],(.80,.86,.80),2);cyp=[(0,.52),(.028,.44),(.052,.33),(.055,.24),(.036,.17),(.0,.155),(-.036,.17),(-.055,.24),(-.052,.33),(-.028,.44)]
    P(cyp,(.045,.20,.11),3);P([(x*.55,.30+(y-.30)*.62) for x,y in cyp],(.10,.36,.20),4);P([(-.008,.115),(.008,.115),(.008,.165),(-.008,.165)],WN,3)
    for s in(-1,1):
        for t,L_ in((.9,.17),(.35,.20),(1.35,.12)):
            c,q=cos(t),sin(t);x0,y0=s*.17,.115;x1,y1=x0+s*L_*c*.75,y0+L_*q+.06;n=6;pts=[(x0+(x1-x0)*u,y0+(y1-y0)*u+.03*sin(pi*u)) for u in np.linspace(0,1,n)];[P([(x-.003,y),(x+.003,y),(X_+.003,Y_1),(X_-.003,Y_1)],(.10,.30,.14),3) for (x,y),(X_,Y_1) in zip(pts,pts[1:])];[leaf2(m,'gloss',pts[k][0],pts[k][1],(.5 if (k%2) else 2.4),.055,.013,(.12,.40,.20),z+.0017) for k in range(1,5)];rose_(m,'gloss',x1,y1,.040,z+.0022,((.75,.16,.12),(.95,.55,.45),HO,IV) if s*t>0 else (NV,TL,IV,HO),6)
    for sx in(-1,1):rose_(m,'gloss',sx*(a-.055),b-.055,.042,z+.0005,(TQ,IV,HO,NV),8)
    for i in range(1,6):b_(m,'matte',.0025,h-.06,.003,-a+2*a*i/6,h/2,z+.0030,(.72,.68,.58),.0005)
    for i in range(1,4):b_(m,'matte',w-.06,.0025,.003,0,.03+(b-.03)*i/4,z+.0030,(.72,.68,.58),.0005)
    return m
def bckg():   # a backgammon board, open, with its pieces set out
    m=M();w,d=.50,.44
    for s in(-1,1):b_(m,'walnut',w/2-.003,.022,d,s*w/4,.011,0,(1,.85,.7),.003);b_(m,'oak',w/2-.045,.004,d-.045,s*w/4,.0225,0,(.95,.80,.58),.001);[b_(m,'walnut',a,.045,c,x,.0225,z,(1,.85,.7),.003) for a,c,x,z in((w/2-.003,.018,s*w/4,d/2-.009),(w/2-.003,.018,s*w/4,-d/2+.009),(.018,d-.036,s*(w/2-.010),0),(.012,d-.036,s*.008,0))]
    xs=[s*(.030+.0335*k+.0) for s in(-1,1) for k in range(6)];xs=sorted(xs)
    for i,x in enumerate(xs):
        for sz in(-1,1):fpoly(m,'gloss',[(x-.015,sz*(d/2-.024)),(x+.015,sz*(d/2-.024)),(x,sz*.035)],((.10,.045,.02),(.46,.17,.06))[(i+(sz>0))%2],.0250)
    P=lambda i,sz,n,C:[L(m,'gloss',[(0,.007),(.0125,.007),(.0145,.004),(.0125,0),(0,0)],(xs[i],.0250,sz*(d/2-.040-.030*k)),C,16) for k in range(n)];A,B_1=(.86,.78,.60),(.08,.035,.02)
    P(0,-1,5,A);P(11,-1,2,B_1);P(4,-1,3,B_1);P(6,-1,5,B_1);P(0,1,5,B_1);P(11,1,2,A);P(4,1,3,A);P(6,1,5,A);[b_(m,'gloss',.013,.013,.013,.10+.03*i,.032,.015*i,(.93,.88,.74),.002) for i in range(2)];return m
_n='Persian';_O=['#ffffff','#e6cfae','#b98f62','#7d5b3e','#4a3628'];_1=['#ffffff']
add12(_n,'Water',[('pe_how','Long courtyard pool with small jets','howz basin fountain '+_k,pool,_1),('pe_hos','Small eight-sided pool with a fountain','howz basin tiles '+_k,hos,_1)])
add12(_n,'Garden',[('pe_fig','Fig in a brick-edged bed','tree fruit '+_k,figt,_1),('pe_pom','Pomegranate in a brick-edged bed','tree fruit '+_k,pomt,_1)])
add12(_n,'Rugs',[('pe_rug','Carpet with the plan of a garden, sand and sage','wool channels beds trees '+_k,garden,_1),('pe_ru1','Small garden carpet, sand and sage','wool channels beds trees '+_k,lambda:garden(1.4,2.0),_1),('pe_rgb','Carpet with the plan of a garden, deep teal','wool channels beds trees '+_k,lambda:garden(2.0,3.0,PB),_1),('pe_run','Long garden carpet for a hall, deep teal','runner wool '+_k,lambda:garden(.95,3.2,PB),_1)])
add12(_n,'Seating',[('pe_tak','Broad wooden day bed with a rug and bolsters','takht bench platform garden '+_k,takh,_1),('pe_psh','Floor mat with a back cushion','seat poshti '+_k,psh,_1),('pe_ps2','Wide floor mat with a back cushion','seat poshti '+_k,lambda:psh(1.9),_1),('pe_bol','Velvet bolster','cushion pillow '+_k,lambda:lift_(bolst(),.10),_1)])
add12(_n,'Tables',[('pe_kor','Winter table under a quilt','korsi heated warm feet '+_k,korsi,_1),('pe_tab','Low eight-sided table with inlay','coffee tea '+_k,tabl,_1)])
add12(_n,'Beds',[('pe_bed','Low bed with a headboard of wooden stars','double queen lattice '+_k,bedp,_O),('pe_be2','Narrow bed with a headboard of wooden stars','single lattice '+_k,lambda:bedp(.95),_O)])
add12(_n,'Storage',[('pe_nic','Plaster wall of pointed niches','shelf shelves display '+_k,nicp,['#ffffff','#f1e3c8','#cfe0dc','#e9c9b4']),('pe_nis','Tall plaster niche','shelf display '+_k,nic1,['#ffffff','#f1e3c8','#cfe0dc','#e9c9b4']),('pe_che','Walnut chest with inlaid bands','trunk box '+_k,chst,_1),('pe_scr','Folding screen with panes of colored glass','divider orosi stained '+_k,scre,_1)])
add12(_n,'Food',[('pe_san','Long flat breads baked on pebbles','sangak loaf '+_k,sang,_1),('pe_pol','Saffron rice with barberries and nuts','polo dinner dish '+_k,polo,_1),('pe_pmg','Bowl of pomegranates','fruit '+_k,pomb,_1)])
add12(_n,'Dishes',[('pe_sam','Brass samovar with a teapot','tea urn hot water '+_k,samo,_1),('pe_tea','Tray with glasses of tea, sugar and dates','chai set '+_k,teat,_1)])
add12(_n,'Little things',[('pe_box','Small inlaid box','jewelry khatam '+_k,boxi,_1),('pe_vas','Slender blue and white vase with flowers','pottery '+_k,vasb,_1),('pe_jar','Tall turquoise jar','pottery vase '+_k,jarb,_1),('pe_bac','Backgammon board','game nard '+_k,bckg,_1)])
add12(_n,'Music',[('pe_set','Small long-necked lute with four strings','setar instrument '+_k,seta,_1)])
add12(_n,'Lamps',[('pe_lal','Table lamp with a glass tulip','laleh brass '+_k,lale,_1)]);add12(_n,'Lamps',[('pe_lus','Chandelier with eight glass tulips','brass ceiling '+_k,lust,_1)],'c')
add12(_n,'Wall art',[('pe_mir','Panel of mirror work','ayeneh mirrors stars plaster '+_k,mirw,_1),('pe_til','Panel of painted tiles with a cypress','ceramic glazed '+_k,tilp,_1)],'w')
LAMP.update(pe_lal=(2,1.2),pe_lus=(2,2.6))
KIT2+=KIT12[K123:]
def firp():   # a plaster chimney breast with a pointed hearth and a little niche over it
    m=M();w,h,d=1.36,3.26,.42;zf=d/2;nicw(m,-w/2,w/2,0,h,[(0,.12,.78,.98),(0,1.62,.62,.92),*[(s*.52,1.66,.20,.62) for s in(-1,1)]],zf,-.12,W,TQ);b_(m,'matte',w,h,.02,0,h/2,-d/2+.010,W,.001);[b_(m,'matte',.03,h,d-.022,s*(w/2-.015),h/2,.010,W,.001) for s in(-1,1)];b_(m,'matte',w-.06,.16,d-.06,0,.08-.03,0,W,.002)
    b_(m,'black',.80,1.02,.012,0,.62,-.113,(.35,.31,.28),.001);b_(m,'brick',.90,.06,.52,0,.09,.20,(1.05,.92,.75),.004);b_(m,'brick',1.10,.09,.30,0,.045,d/2+.15,(1.05,.92,.75),.004)
    for y,q in((1.26,.05),(1.40,.05),(2.72,.05),(h-.03,.07)):b_(m,'matte',w+.05,q,d+.05,0,y,.0,W,.008)
    n=round(w/.145)
    for i in range(n):star8(m,-w/2+w*(i+.5)/n,1.33,.095,zf+.0265 if 0 else zf+.003,(TQ,NV)[i%2],HO)
    T(m,'gloss',[(x,y,zf+.004) for x,y in parch(0,.12,.86,1.06,.40)[2:]],.012,6,TQ,k=1)
    for k,(x,z,a) in enumerate(((-.10,.02,.12),(.10,.03,-.10),(0,-.03,.05))):o=M();T(o,'bark',[(-.24,0,0),(.24,.01,0)],.045,10,(.8,.7,.6));m.merge(o,(x*.4,.20+.075*(k==2),.05+z*2.2),ry=a)
    [T(m,'black',[(s*.20,.12,.22),(s*.20,.30,.24)],.010,8) for s in(-1,1)];[T(m,'black',[(s*.20,.14,-.06),(s*.20,.14,.22)],.010,8) for s in(-1,1)]
    g=rnd(3)
    for i in range(16):S(m,'glow',.018+.012*g.rand(),(g.uniform(-.24,.24),.165+.03*g.rand(),g.uniform(-.02,.14)),(1.,.36,.08),sy=.6,n=8)
    return m
K123=len(KIT12);add12(_n,'Heating and cooling',[('pe_fir','Plaster fireplace with a pointed hearth','bukhari wall fire '+_k,firp,['#ffffff','#f1e3c8','#cfe0dc','#e9c9b4'])]);KIT2+=KIT12[K123:]
