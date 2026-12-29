"""For the windmill home: pieces of the old machinery, furniture bent to fit round walls, blue tiles. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,tan,sqrt
K102=len(KIT12);_k='windmill mill miller round tower '
O_=(1.0,.90,.72);OD=(.62,.44,.28);IR=(.10,.10,.11);BR=(.86,.68,.36);WH=(.95,.93,.88);SN=(.62,.59,.53);S2=(.26,.245,.225);BL=(.16,.27,.52);B2=(.40,.52,.74);IV=(.94,.94,.91)
_T0=T;_S0=S
def S(m,mat,r,c,C=(1,1,1),n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=O_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)
def _tri(g):
    from shapely import constrained_delaunay_triangles as cdt
    P=[];F=[]
    for q in(getattr(g,'geoms',None) or [g]):
        if q.geom_type!='Polygon' or q.area<1e-9:continue
        for t in cdt(q).geoms:k=len(P);P+=list(np.array(t.exterior.coords)[:3]);F.append([k,k+1,k+2])
    P=np.array(P);F=np.array(F);a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]];v=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0]);return P,np.where((v<0)[:,None],F[:,::-1],F)
def lay(m,mat,g,y,C,s=.5):P,F=_tri(g);m.add(mat,np.c_[P[:,0],np.full(len(P),y),P[:,1]],F[:,::-1],P*s,C,np.tile((0,1.,0),(len(P),1)))   # a flat shape (x,z) that lies face up
def face(m,mat,g,z,C):P,F=_tri(g);m.add(mat,np.c_[P,np.full(len(P),z)],F,P,C,np.tile((0,0,1.),(len(P),1)))   # a flat shape (x,y) that looks forward
def arc(m,mat,R0,R1,t0,t1,y0,y1,C,zc,n=10):   # a piece of a ring: the middle at (0,zc), the wall behind at R1; angles from straight back
    p=lambda r,t,y:(r*sin(t),y,zc-r*cos(t));T_=np.linspace(t0,t1,n+1)
    def q(A,N):
        A=np.array(A,float);v=np.cross(A[1]-A[0],A[2]-A[0])@np.array(N[0]);f=[[0,1,2],[0,2,3]] if v>0 else [[0,2,1],[0,3,2]];U=np.array([[t0*R1+hypot(a[0]-A[0][0],a[2]-A[0][2]),a[1]+a[2]*.5] for a in A]);m.add(mat,A,np.array(f),U,C,np.array(N,float))
    for a,b in zip(T_,T_[1:]):
        q([p(R0,a,y0),p(R0,b,y0),p(R0,b,y1),p(R0,a,y1)],[(-sin(a),0,cos(a)),(-sin(b),0,cos(b)),(-sin(b),0,cos(b)),(-sin(a),0,cos(a))])
        q([p(R1,a,y0),p(R1,b,y0),p(R1,b,y1),p(R1,a,y1)],[(sin(a),0,-cos(a)),(sin(b),0,-cos(b)),(sin(b),0,-cos(b)),(sin(a),0,-cos(a))])
        q([p(R0,a,y1),p(R0,b,y1),p(R1,b,y1),p(R1,a,y1)],[(0,1,0)]*4);q([p(R0,a,y0),p(R0,b,y0),p(R1,b,y0),p(R1,a,y0)],[(0,-1,0)]*4)
    for t,s in((t0,-1),(t1,1)):q([p(R0,t,y0),p(R1,t,y0),p(R1,t,y1),p(R0,t,y1)],[(s*cos(t),0,s*sin(t))]*4)
def wheel(m,mat,r0,r1,z0,z1,C,n=48):   # a ring that stands upright and looks forward
    u=M();L(u,mat,[(r0,z0),(r1,z0),(r1,z1),(r0,z1),(r0,z0)],(0,0,0),C,n=n);return u
def wmwhl():   # the great wheel: two layers of oak, a crossed grip round the shaft, cogs of pale wood
    m=M();H=2.12;cyy=H-1.05;W=M();R=.95
    for a,b,c,d,C in((.70,R,-.07,.0,OD),(.74,R-.02,.0,.055,O_)):W.merge(wheel(W,'oak',a,b,c,d,C),(0,0,0),rx=pi/2)
    for i in range(8):a=(i+.5)*pi/4;W.merge(X_(  'oak',.012,.225,.008,(.30,.20,.12)),((.835)*sin(a),(.835)*cos(a),.057),rz=-a)
    for i in range(44):
        a=i*2*pi/44;u=M();pbx(u,'oak',.052,.062,.115,(0,0,.112),(1.0,.94,.80));W.merge(u,(.86*sin(a),.86*cos(a),0),rz=-a)
    for s in(-1,1):ob(W,.12,1.60,.075,s*.225,-.80,-.045,OD,'oak',.008);u=M();ob(u,.12,1.60,.075,s*.225,-.80,.012,O_,'oak',.008);W.merge(u,(0,0,0),rz=pi/2)
    for i in range(16):a=(i+.25)*pi/8;S(W,'black',.013,(.80*sin(a),.80*cos(a),.058),IR,6)
    m.merge(W,(0,cyy,-.28))
    u=M();L(u,'oak',[(0,-1.10),(.150,-1.10),(.165,-1.04),(.165,1.02),(.150,1.10),(0,1.10)],(0,0,0),OD,n=8)
    for z in(-1.0,-.62,.05,.55,.95):L(u,'black',[(.158,z-.03),(.176,z-.03),(.176,z+.03),(.158,z+.03)],(0,0,0),IR,n=8)
    m.merge(u,(0,cyy,0),rx=pi/2)
    for z in(-.84,.78):   # the timbers that carry the shaft from the ceiling
        for s in(-1,1):ob(m,.13,H-cyy+.10,.13,s*.27,cyy-.10,z,OD,'oak',.008);ob(m,.16,.03,.16,s*.27,H-.03,z,IR,'black')
        ob(m,.80,.13,.13,0,cyy-.32,z,O_,'oak',.008);L(m,'brass',[(0,0),(.12,0),(.10,.03),(0,.03)],(0,cyy-.19,z),BR,n=10)
        T(m,'black',[(-.27,cyy-.34,z+.07),(-.27,cyy-.10,z+.07)],.012,IR);T(m,'black',[(.27,cyy-.34,z+.07),(.27,cyy-.10,z+.07)],.012,IR)
    return m
def X_(mat,w,h,d,C):u=M();pbx(u,mat,w,h,d,(0,0,0),C);return u
def furrows(R,r0):   # the pattern cut into a stone: eight fields, four furrows in each
    from shapely.geometry import LineString,Point
    from shapely.ops import unary_union
    L_=[]
    for k in range(8):
        a=k*pi/4;t=np.array((cos(a),sin(a)));n=np.array((-sin(a),cos(a)))
        for j in range(4):
            o=.05+j*R*.165;p=t*r0*.8+n*o*.4 if j==0 else t*(r0+.03+j*R*.13)+n*o*.75;e=p+t*R*1.2;L_.append(LineString([p,e]).buffer(.0065,cap_style=2))
    g=unary_union(L_);return g.intersection(Point(0,0).buffer(R-.012,24)).difference(Point(0,0).buffer(r0+.012,16))
def _stone(m,R,y,h,C=SN,r0=.10):
    from shapely.geometry import Point
    L(m,'stone',[(0,y),(R-.012,y),(R,y+.012),(R,y+h-.012),(R-.012,y+h)],(0,0,0),C,n=44);g=furrows(R,r0);lay(m,'stone',Point(0,0).buffer(R-.012,11).difference(g).difference(Point(0,0).buffer(r0,8)),y+h,C);lay(m,'stone',g,y+h-.0015,S2)
    L(m,'black',[(R-.002,y+h*.28),(R+.005,y+h*.28),(R+.005,y+h*.72),(R-.002,y+h*.72)],(0,0,0),IR,n=44)
def wmtab():   # a low table: an old millstone on two crossed timbers, a brass plate over its eye
    m=M();_stone(m,.55,.28,.13);L(m,'brass',[(0,.408),(.112,.408),(.112,.413),(.098,.418),(0,.418)],(0,0,0),BR,n=28)
    for r in(0,pi/2):
        u=M();ob(u,.96,.12,.14,0,.16,0,OD if r else O_,'oak',.010)
        for s in(-1,1):ob(u,.14,.16,.14,s*.40,0,0,OD if r else O_,'oak',.010)
        m.merge(u,(0,0,0),ry=r+pi/4)
    return m
def wmdin():   # a round table on the iron spindle of the stones and its lantern gear
    m=M();R=.62;L(m,'oak',[(0,.705),(R-.03,.705),(R,.720),(R,.738),(R-.012,.748),(0,.748)],(0,0,0),O_,n=44)
    for i in range(4):a=i*pi/2+pi/4;u=M();ob(u,.50,.055,.075,.27,.65,0,OD,'oak',.006);m.merge(u,(0,0,0),ry=a)
    cy(m,'black',.034,.62,(0,.05,0),IR,n=14)
    for y in(.22,.50):L(m,'oak',[(0,y),(.215,y),(.225,y+.01),(.225,y+.042),(.215,y+.052),(0,y+.052)],(0,0,0),OD,n=30);L(m,'black',[(.222,y+.012),(.230,y+.012),(.230,y+.040),(.222,y+.040)],(0,0,0),IR,n=30)
    for i in range(12):a=i*pi/6;cy(m,'oak',.021,.24,(.175*cos(a),.265,.175*sin(a)),(1.0,.94,.80),n=9)
    for i in range(4):a=i*pi/2;u=M();ob(u,.46,.085,.11,.25,.0,0,O_,'oak',.010);m.merge(u,(0,0,0),ry=a)
    L(m,'black',[(0,.08),(.12,.08),(.10,.11),(.05,.13),(0,.13)],(0,0,0),IR,n=20);return m
ZC=3.75
def wmshl():   # tall shelves bent to follow a round tower wall
    m=M();R1,R0=3.96,3.68;t=.315;H=2.12;g=rnd(18);PAL=[(.42,.16,.13),(.20,.29,.24),(.22,.26,.40),(.56,.40,.22),(.70,.62,.48),(.32,.20,.15),(.80,.74,.62)]
    arc(m,'oak',R0-.02,R1,-t,t,0,.09,OD,ZC,8);arc(m,'oak',R1-.014,R1,-t,t,.09,H-.05,OD,ZC,8);arc(m,'oak',R0-.05,R1,-t-.012,t+.012,H-.05,H,O_,ZC,8);arc(m,'oak',R0-.03,R0-.005,-t,t,H-.13,H-.05,O_,ZC,8)
    B_=np.linspace(-t,t,4);w=.030/R1
    for b in B_:c=min(max(b,-t+w/2),t-w/2);arc(m,'oak',R0,R1-.014,c-w/2,c+w/2,.09,H-.05,O_,ZC,1)
    Y_=[.09,.50,.88,1.22,1.54,1.82]
    for y in Y_:arc(m,'oak',R0+.008,R1-.014,-t+w,t-w,y,y+.022,O_,ZC,8)
    for b in range(3):
        for yi,y in enumerate(Y_):
            top=(Y_+[H-.13])[yi+1]-y-.03;a=B_[b]+.026/R1*.9;e=B_[b+1]-.022/R1;L_=e-a;n0=a;sk=(b+yi*2)%5
            while a<e-.004:
                d=g.uniform(.026,.050);h=min(top-.025,g.uniform(.62,.93)*top);da=d/(R0+.03)
                if a+da>e:break
                if sk==1 and .35<(a-n0)/L_<.70:a+=.012;continue
                u=M();pbx(u,'leather',d-.003,h,g.uniform(.16,.20),(0,h/2,0),tuple(np.array(PAL[int(g.randint(7))])*g.uniform(.85,1.15)));c=a+da/2;m.merge(u,(3.80*sin(c),y+.022,ZC-3.80*cos(c)),ry=-c);a+=da
            if sk==1:c=n0+L_*.53;x,z=3.80*sin(c),ZC-3.80*cos(c);L(m,'gloss',[(0,0),(.035,0),(.055,.05),(.05,.10),(.022,.13),(.028,.15),(0,.15)],(x,y+.024,z),(BL,IV,B2)[yi%3],n=14)
    return m
def wmben():   # a bench bent to follow a round wall, a long cushion, two drawers
    m=M();R1,R0=4.10,3.66;zc=ZC+.10;t=.262
    arc(m,'oak',R0+.04,R1,-t,t,0,.07,OD,zc,8);arc(m,'oak',R0+.02,R1,-t,t,.07,.36,O_,zc,8);arc(m,'oak',R0-.01,R1,-t-.004,t+.004,.36,.39,O_,zc,8)
    for a,b in((-t+.015,-.006),(.006,t-.015)):
        arc(m,'oak',R0+.008,R0+.022,a,b,.105,.325,(1.04,.96,.80),zc,5);c=(a+b)/2
        for s in(-.045,.045):S(m,'brass',.016,((R0-.004)*sin(c+s),.215,zc-(R0-.004)*cos(c+s)),BR,10)
    for i,(a,b) in enumerate(((-t+.004,-t/3-.001),(-t/3+.001,t/3-.001),(t/3+.001,t-.004))):   # the cushion, in three
        n=6;pr=[(0,.0),(-.012,.02),(-.014,.05),(.0,.078),(.05,.090),(.20,.094),(.36,.090),(.41,.078),(.42,.0)];V=[];N=[];U=[];F=[]
        T_=np.linspace(a,b,n+1);k=len(pr)
        for j,q in enumerate(T_):
            e=.86 if j in(0,n) else 1.
            for u,(o,y) in enumerate(pr):
                r=R0+.005+o;V.append((r*sin(q),.392+y*e,zc-r*cos(q)));p0,p1=pr[max(u-1,0)],pr[min(u+1,k-1)];d=np.array((p1[0]-p0[0],p1[1]-p0[1]));nr,ny=(-d[1],d[0]);l=hypot(nr,ny);nr/=l;ny/=l;N.append((nr*sin(q),ny,-nr*cos(q)));U.append((q*R0,o+y))
        for j in range(n):
            for u in range(k-1):p=j*k+u;F+=[[p,p+1,p+k+1],[p,p+k+1,p+k]]
        V,N,F=map(np.array,(V,N,F));f=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[f]=F[f][:,::-1];m.add('linen',V,F,np.array(U)*2,(1,1,1),N)
        for q in(T_[0],T_[-1]):
            o_=1 if q>(a+b)/2 else -1;P=np.array([((R0+.005+o)*sin(q),.392+y*.86,zc-(R0+.005+o)*cos(q)) for o,y in pr]);G=np.array([[0,j,j+1] for j in range(1,k-1)]);nn=np.array((o_*cos(q),0,o_*sin(q)));v=np.cross(P[G[:,1]]-P[G[:,0]],P[G[:,2]]-P[G[:,0]])@nn;G=np.where((v<0)[:,None],G[:,::-1],G);m.add('linen',P,G,np.array(pr)*2,(1,1,1),np.tile(nn,(k,1)))
    return m
def _sack(h=.62,r=.21,C=(1,1,1)):
    u=M();L(u,'jute',[(0,0),(r*.80,0),(r*.98,h*.07),(r,h*.30),(r*.95,h*.58),(r*.72,h*.76),(r*.27,h*.86),(r*.22,h*.89),(r*.34,h*.96),(r*.40,h),(r*.28,h*.985),(0,h*.93)],(0,0,0),C,n=20);T(u,'ropeb',[(r*.25*cos(a),h*.875,r*.25*sin(a)) for a in np.linspace(0,2*pi,13)],.009,(.9,.8,.6));T(u,'ropeb',[(r*.2,h*.875,r*.15),(r*.42,h*.80,r*.42),(r*.52,h*.68,r*.60)],.007,(.9,.8,.6));return u
def wmsac():   # three sacks of flour, one leaning, and a wooden scoop
    m=M();m.merge(_sack(),(-.20,0,-.05));m.merge(_sack(.58,.20,(.95,.92,.86)),(.22,0,-.09),ry=1.1);m.merge(_sack(.50,.17,(1.04,1.0,.94)),(.04,.005,.21),ry=2.2,rx=-.10)
    u=M();L(u,'oak',[(0,0),(.05,.0),(.052,.13),(.047,.13),(.045,.008),(0,.008)],(0,0,0),O_,n=14);T(u,'oak',[(0,0,0),(0,-.06,0),(0,-.13,0)],.012,O_,8);S(u,'oak',.017,(0,-.135,0),O_,8);m.merge(u,(.36,.055,.17),rz=pi/2-.02,ry=.5);return m
def wmbin():   # a meal chest: sloping lid, iron straps, a round window of pale horn and a chalk board
    m=M();W,D=1.02,.50;H=.70;ob(m,W-.06,.08,D-.06,0,0,0,OD);
    for i in range(6):ob(m,W/6-.004,H-.08,D-.03,-W/2+W/12+i*W/6,.08,0,(O_,(.96,.86,.68),(1.03,.93,.76))[i%3])
    u=M();ob(u,W+.03,.032,.56,0,0,0,O_,'oak',.008);[ob(u,.045,.010,.57,s*.34,.030,0,IR,'black') for s in(-1,1)];m.merge(u,(0,H+.075,.0),rx=.30)
    for s in(-1,1):
        V=np.array([(s*(W/2-.004),H,-D/2+.015),(s*(W/2-.004),H,D/2-.015),(s*(W/2-.004),H+.155,-D/2+.015)]);n=np.tile((s,0,0),(3,1)).astype(float);f=np.array([[0,1,2]]) if np.cross(V[1]-V[0],V[2]-V[0])[0]*s>0 else np.array([[0,2,1]]);m.add('oak',V,f,V[:,[2,1]],O_,n)
    ob(m,W-.02,.155,.016,0,H,-D/2+.024,O_)
    for y in(.16,.56):ob(m,W+.012,.045,D-.012,0,y,0,IR,'black',.004)
    ob(m,.10,.12,.020,0,.55,D/2,IR,'black');S(m,'brass',.020,(0,.60,D/2+.018),BR,10);T(m,'black',[(-.10,.40,D/2-.008),(-.10,.36,D/2+.03),(.10,.36,D/2+.03),(.10,.40,D/2-.008)],.010,IR);return m
def wmpul():   # a lamp hung from the wheel and rope that once lifted the sacks
    m=M();H=1.12;ob(m,.13,.05,.24,0,H-.05,0,OD);[ob(m,.03,.30,.07,s*.045,H-.33,0,OD) for s in(-1,1)];u=M();L(u,'oak',[(0,-.022),(.115,-.022),(.115,-.014),(.095,0),(.115,.014),(.115,.022),(0,.022)],(0,0,0),O_,n=26);m.merge(u,(0,H-.27,0),rz=pi/2);v=M();cy(v,'black',.016,.15,(0,-.075,0),IR,n=10);m.merge(v,(0,H-.27,0),rz=pi/2)
    T(m,'ropeb',[(0,.36,.105),(0,H-.30,.105)]+[(0,H-.27+.105*sin(a),.105*cos(a)) for a in np.linspace(.1,pi-.1,12)]+[(0,H-.34,-.105),(0,H-.42,-.10)],.011,(.95,.84,.62));T(m,'ropeb',[(0,H-.40,-.10),(0,H-.47,-.10),(0,H-.50,-.10)],.024,(.95,.84,.62),8)
    z=.105;L(m,'black',[(0,.36),(.03,.355),(.045,.32),(.05,.29),(0,.29)],(0,0,z),IR,n=18);L(m,'enamel',[(.045,.300),(.10,.275),(.19,.19),(.225,.10),(.219,.10),(.184,.185),(.096,.265),(.045,.288)],(0,0,z),(.20,.33,.27),n=30);S(m,'glow',.055,(0,.185,z),(1,.86,.62),14,1.15);return m
def wmmod():   # a small mill for a shelf: a round tower, a thatched cap, four sails
    m=M();ob(m,.26,.022,.26,0,0,0,OD);L(m,'brick',[(0,.022),(.094,.022),(.080,.12),(.070,.22),(.066,.33),(0,.33)],(0,0,0),(1,.92,.86),n=26);L(m,'oak',[(.074,.150),(.108,.150),(.108,.160),(.074,.160)],(0,0,0),O_,n=26)
    for i in range(18):a=i*pi/9;T(m,'white',[(.104*cos(a),.16,.104*sin(a)),(.104*cos(a),.192,.104*sin(a))],.0018,WH,4)
    T(m,'white',[(.104*cos(a),.193,.104*sin(a)) for a in np.linspace(0,2*pi,28)],.0026,WH,5);L(m,'white',[(.066,.318),(.072,.318),(.072,.330),(.066,.330)],(0,0,0),WH,n=26)
    u=M();S(u,'rattan',.080,(0,0,0),(.80,.66,.44),18);v=M();
    for k,l in u.p.items():
        for P,F,U_,C,N in l:P=np.asarray(P,float).copy();P[:,2]*=1.18;P[:,1]=np.where(P[:,1]<0,0,P[:,1]*1.12);v.add(k,P,F,U_,C,N)
    m.merge(v,(0,.328,0));ob(m,.024,.050,.004,0,.022,.0925,(.16,.30,.22),'white')
    for a,y,r in((0,.10,.083),(0,.235,.069),(2.1,.10,.083),(-2.1,.10,.083),(1.2,.235,.069),(-1.2,.235,.069)):q=M();ob(q,.022,.032,.004,0,0,0,WH,'white');ob(q,.015,.024,.003,0,.004,.0025,(.20,.26,.32),'white');m.merge(q,(r*sin(a),y,r*cos(a)),ry=a)
    c=(0,.372,.112);q=M();cy(q,'oak',.010,.045,(0,0,0),OD,n=10);m.merge(q,(0,.372,.085),rx=pi/2);S(m,'white',.013,(0,.372,.130),(.70,.14,.10),10)
    for k in range(4):
        w=M();pbx(w,'oak',.008,.205,.006,(0,.105,0),OD);[pbx(w,'white',.048,.0028,.0022,(.018,.045+.0145*i,.003),WH) for i in range(11)];[pbx(w,'white',.0028,.150,.0024,(x,.118,.0032),WH) for x in(-.005,.018,.041)];pbx(w,'white',.010,.150,.0022,(-.009,.118,.0045),(.70,.14,.10));m.merge(w,(0,.372,.124),rz=.35+k*pi/2)
    return m
def wmrug():   # a round wool rug: a ring of tulips round a plain middle
    from shapely.geometry import Point,Polygon
    from shapely.ops import unary_union
    from shapely import affinity as af
    m=M();c=lambda r:Point(0,0).buffer(r,20);y=.014
    tu=unary_union([Polygon([(-.050,.06),(-.062,.0),(-.030,-.055),(.030,-.055),(.062,.0),(.050,.06),(.022,.018),(0,.072),(-.022,.018)])]);st=Polygon([(-.007,-.05),(.007,-.05),(.007,-.18),(-.007,-.18)]);lf=unary_union([Polygon([(0,-.18),(s*.035,-.155),(s*.082,-.055),(s*.028,-.115)]) for s in(-1,1)])
    A,B_=[],[]
    for i in range(14):
        a=i*2*pi/14;f=lambda g,a=a:af.rotate(af.translate(g,0,.93),a,origin=(0,0),use_radians=True);A.append(f(tu));B_.append(f(unary_union([st,lf]).buffer(0)))
    A=unary_union(A);B_=unary_union(B_).difference(A);g1=c(1.12).difference(c(.68));dk=(.72,.72,.72);CR=(.96,.92,.83)
    for g,C,mt in((c(1.25).difference(c(1.19)),dk,'wool'),(c(1.19).difference(c(1.12)),CR,'knit'),(g1.difference(A).difference(B_),CR,'knit'),(A,(1,1,1),'wool'),(B_,(.34,.44,.28),'knit'),(c(.68).difference(c(.62)),dk,'wool'),(c(.62).difference(c(.10)),(.90,.85,.74),'knit'),(c(.10),dk,'wool')):lay(m,mt,g,y,C,1.)
    L(m,'wool',[(1.24,0),(1.256,.004),(1.25,y)],(0,0,0),dk,n=80);return m
def wmtil():   # wall: tiles that make one picture, a mill by the water
    from shapely.geometry import Polygon,box
    m=M();n,k,s=6,5,.13;W,H=n*s,k*s;X(m,'oak',W+.09,H+.09,.022,(0,0,.011),OD,r=.004)
    [X(m,'gloss',s-.003,s-.003,.008,(-W/2+s*(i+.5),-H/2+s*(j+.5),.024),tuple(np.array(IV)*(1-.03*((i*5+j*3)%4)/3)),r=.0) for i in range(n) for j in range(k)]
    for a,b,p,q in((W+.09,.045,0,H/2+.022),(W+.09,.045,0,-H/2-.022),(.045,H,W/2+.022,0),(.045,H,-W/2-.022,0)):X(m,'oak',a,b,.044,(p,q,.022),OD,r=.008)
    z=[.0290]
    def P(Q,C):face(m,'gloss',Polygon(Q).buffer(0),z[0],C);z[0]+=.0003
    for j in range(4):x=np.linspace(-W/2+.01,W/2-.01,25);u=-.29+.035*j+.008*np.sin(x*32+j*1.7);P([(a,b) for a,b in zip(x,u)]+[(a,b-.011) for a,b in zip(x[::-1],u[::-1])],(BL,B2)[j%2])
    P([(-W/2+.01,-.165),(.05,-.165),(.18,-.150),(W/2-.01,-.150),(W/2-.01,-.136),(.15,-.136),(-.10,-.146),(-W/2+.01,-.146)],BL)
    P([(-.17,-.146),(-.05,-.146),(-.075,.075),(-.145,.075)],B2);P([(-.20,-.055),(-.02,-.055),(-.02,-.043),(-.20,-.043)],BL);P([(-.155,.075),(-.065,.075),(-.075,.118),(-.11,.135),(-.145,.118)],BL);P([(-.121,-.146),(-.099,-.146),(-.099,-.10),(-.121,-.10)],BL)
    for i in range(4):
        a=.5+i*pi/2;d=np.array((cos(a),sin(a)));e=np.array((-sin(a),cos(a)));c=np.array((-.11,.095));P([tuple(c+d*r+e*o) for r,o in((0,-.004),(.19,-.004),(.19,.004),(0,.004))],BL);P([tuple(c+d*r+e*o) for r,o in((.045,.004),(.19,.004),(.19,.040),(.045,.040))],B2);[P([tuple(c+d*r+e*o) for r,o in((r_,.004),(r_+.004,.004),(r_+.004,.040),(r_,.040))],BL) for r_ in(.075,.105,.135,.165)]
    P([(.10,-.146),(.26,-.146),(.26,-.075),(.10,-.075)],B2);P([(.085,-.075),(.275,-.075),(.225,-.015),(.135,-.015)],BL);[P([(x-.012,-.125),(x+.012,-.125),(x+.012,-.095),(x-.012,-.095)],IV) for x in(.13,.18,.23)]
    for x,h in((.315,.06),(-.30,.03),(-.335,.01)):P([(x-.004,-.146),(x+.004,-.146),(x+.004,h),(x-.004,h)],BL);P([(x+.030*cos(a),h+.045*sin(a)) for a in np.linspace(0,2*pi,13)[:-1]],B2)
    for x,y in((.12,.20),(.19,.23),(.05,.255)):P([(x-.026,y+.008),(x,y),(x+.026,y+.008),(x+.024,y+.004),(x,y-.006),(x-.024,y+.004)],BL)
    for x,y,w in((.24,.12,.10),(-.29,.22,.08)):P([(x-w,y),(x-w*.5,y+.022),(x,y+.015),(x+w*.5,y+.030),(x+w,y)],B2)
    return m
def wmmir():   # wall: a mirror in an old gear
    m=M();u=M();R=.36
    L(u,'oak',[(.235,0),(R,0),(R,.045),(R-.012,.055),(.250,.055),(.235,.040)],(0,0,0),O_,n=40);m.merge(u,(0,0,0),rx=pi/2)
    for i in range(20):a=i*pi/10;q=M();ob(q,.050,.085,.040,0,R-.030,.024,(1.0,.94,.80),'oak',.007);m.merge(q,(0,0,0),rz=-a)
    for i in range(10):a=(i+.5)*pi/5;S(m,'black',.010,(.300*sin(a),.300*cos(a),.056),IR,6)
    v=M();cy(v,'mirror',.238,.006,(0,0,0),(1,1,1),n=40);m.merge(v,(0,0,.022),rx=pi/2);return m
_n='Windmill'
add12(_n,'Little things',[('wm_mod','Little windmill for a shelf','model toy sails '+_k,wmmod),('wm_sac','Three sacks of flour and a scoop','bags grain flour jute '+_k,wmsac)])
add12(_n,'Little things',[('wm_whl','Great wooden gear wheel on its shaft','brake wheel cogs machinery ceiling beam '+_k,wmwhl)],'c')
add12(_n,'Tables',[('wm_tab','Low table made from a millstone','coffee table stone '+_k,wmtab),('wm_din','Round table on a mill gear','dining table kitchen lantern gear '+_k,wmdin)])
add12(_n,'Storage',[('wm_shl','Curved bookshelves for a round wall','library books bookcase bent '+_k,wmshl),('wm_bin','Meal chest with a sloping lid','grain bin flour chest '+_k,wmbin)])
add12(_n,'Seating',[('wm_ben','Curved bench for a round wall','window seat cushion drawers bent '+_k,wmben,['#33513f','#2f4a7a','#a83a2c','#c9a14a','#e9e2d2','#6a4a5e'])])
add12(_n,'Lamps',[('wm_pul','Lamp on a sack-lifting pulley','pendant ceiling rope wheel enamel '+_k,wmpul)],'c')
LAMP.update(wm_pul=(2,1.6))
add12(_n,'Rugs',[('wm_rug','Round rug with a ring of tulips','flowers wool '+_k,wmrug,['#a83a2c','#2f4a7a','#c9a14a','#33513f','#7a3f5f'])])
add12(_n,'Wall art',[('wm_til','Tile picture of a mill by the water','tiles blue white windmill '+_k,wmtil),('wm_mir','Round mirror in an old gear','mirror cogs wood '+_k,wmmir)],'w')
KIT2+=KIT12[K102:]
