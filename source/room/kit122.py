"""For the courtyard house in old Tashkent: everyday things of an Uzbek home. Our own designs and patterns in the manner of the region; nothing ceremonial, no writing."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def legs(')])
K122=len(KIT12);_k='uzbek uzbekistan tashkent central asia '
O=(1.0,.90,.74);OD=(.60,.42,.27);W=(.94,.925,.89);R_,G_,Y_,B_,CR_,OC,IN,PK=(.66,.14,.10),(.12,.38,.27),(.88,.66,.20),(.13,.32,.52),(.93,.88,.76),(.76,.46,.16),(.17,.15,.30),(.80,.36,.42);CLY=(.80,.62,.44)
R_,G_,Y_,B_,OC,IN,PK=[tuple(v**1.55*1.05 for v in c) for c in(R_,G_,Y_,B_,OC,IN,PK)]
PAL=dict(a=(CR_,R_,Y_,G_,IN),b=(CR_,B_,(.20,.46,.54),IN,Y_),c=(Y_,PK,CR_,(.20,.05,.13),G_),d=(CR_,G_,Y_,(.03,.09,.07),R_))
def ikat(x,z,p,s=.40,seed=0):   # clouds of dyed warp: nested lozenges with feathered edges
    c=int(np.floor(x/.022));j=((c*37+seed*11)%17/17-.5)*.045;a=abs(((z+j)/s)%1-.5)*2;b=abs((x/(s*.62)+.5*(np.floor((z+j)/s)%2))%1-.5)*2;t=a*.62+b*.58;k=0 if t>.92 else 1 if t>.70 else 2 if t>.52 else 3 if t>.30 else 4;return np.array(PAL[p][k])*(.92+.12*((c*13)%7)/7)
def pad(m,w,l,h,o,p='a',mat='cotton',rim=IN,seed=0,puff=.018,s=.40):   # a quilt with a woven face: soft top, plain sides
    nx,nz=max(6,round(w/.040)),max(8,round(l/.040));P=[];C=[];U=[]
    for i in range(nx+1):
        for k in range(nz+1):
            x,z=-w/2+w*i/nx,-l/2+l*k/nz;e=min(1,min(w/2-abs(x),l/2-abs(z))/.05);q=.006*cos(z*2*pi/.16)*cos(x*2*pi/.16)*e;y=h-.030*(1-e)**2+puff*e*.4+q;P.append((o[0]+x,o[1]+y,o[2]+z));edge=min(w/2-abs(x),l/2-abs(z))<.052;C.append(rim if edge else ikat(x,z,p,s,seed));U.append((x,z))
    P=np.array(P);n1=nz+1;F=[]
    for i in range(nx):
        for k in range(nz):a=i*n1+k;F+=[(a,a+1,a+n1),(a+1,a+n1+1,a+n1)]
    F=np.array(F);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    if v[:,1].sum()<0:F=F[:,::-1];v=-v
    N=np.zeros_like(P);[np.add.at(N,F[:,j],v) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;m.add(mat,P,F,np.array(U),np.array(C),N)
    BW(m,mat,w,h-.028,l,(o[0],o[1]+(h-.028)/2,o[2]),rim,r=min(.022,h*.3),seg=.12)
def poly(m,mat,P,C,z,n=1):   # a flat shape seen from the front, corners counter-clockwise
    P=np.array([(x,y,z) for x,y in P],float);k=len(P);a=sum(P[i][0]*P[(i+1)%k][1]-P[(i+1)%k][0]*P[i][1] for i in range(k));P=P if a>0 else P[::-1];c=P.mean(0);V=np.vstack([P,c]);m.add(mat,V,np.array([(i,(i+1)%k,k) for i in range(k)]),V[:,:2],C,np.tile((0,0,1.),(k+1,1)))
def rose_(m,mat,x,y,r,z,Cs,n=8):   # an embroidered wheel of petals
    poly(m,mat,[(x+r*cos(t),y+r*sin(t)) for t in np.linspace(0,2*pi,25)[:-1]],Cs[0],z)
    for i in range(n):
        t=2*pi*(i+.5)/n;c,s=cos(t),sin(t);L_=r*.86;w=r*.86*sin(pi/n)*.92;Q=[(.20*L_,0),(.55*L_,-w*.8),(.86*L_,-w*.62),(L_,0),(.86*L_,w*.62),(.55*L_,w*.8)];poly(m,mat,[(x+a*c-b*s,y+a*s+b*c) for a,b in Q],Cs[1],z+.0016)
    for q,k in((.42,2),(.26,3)):poly(m,mat,[(x+r*q*cos(t),y+r*q*sin(t)) for t in np.linspace(0,2*pi,17)[:-1]],Cs[k],z+.0016*(k+0))
def leaf2(m,mat,x,y,t,L_,w,C,z):c,s=cos(t),sin(t);poly(m,mat,[(x+a*c-b*s,y+a*s+b*c) for a,b in((0,0),(.35*L_,-w),(.75*L_,-w*.55),(L_,.15*w),(.70*L_,w*.7),(.3*L_,w*.7))],C,z)
def suz(w=1.9,h=2.3,big=True):   # an embroidered hanging: a great wheel in the middle, smaller ones round it, a border of flowers and leaves
    m=M();y0=h/2;b_(m,'linen',w,h,.010,0,y0,.007,CR_,.001);f=.0135;b_(m,'linen',w+.02,.05,.014,0,h-.025,.008,R_,.001);b_(m,'linen',w+.02,.05,.014,0,.025,.008,R_,.001);[b_(m,'linen',.05,h,.014,s*(w/2-.015),y0,.008,R_,.001) for s in(-1,1)]
    A_=(R_,(.86,.46,.20),CR_,B_);B=((.62,.10,.14),PK,Y_,IN);D=(G_,Y_,R_,CR_);b=.30 if big else .20
    for s in(-1,1):b_(m,'linen',.018,h-2*b,.013,s*(w/2-b),y0,.008,G_,.001);b_(m,'linen',w-2*b,.018,.013,0,y0+s*(h/2-b),.008,G_,.001)
    R0=min(w,h)/2-b-.10;rose_(m,'wool',0,y0,R0*.62,f,A_,14)
    for i in range(12):t=2*pi*i/12;leaf2(m,'wool',R0*.66*cos(t),y0+R0*.66*sin(t),t+.9,R0*.26,R0*.075,G_,f)
    qx,qy=w/2-b-R0*.24,h/2-b-R0*.24
    for sx in(-1,1):
        for sy_ in(-1,1):rose_(m,'wool',sx*qx,y0+sy_*qy,R0*.21,f,B,8);[leaf2(m,'wool',sx*(qx-R0*.20*(k%2)),y0+sy_*(qy-R0*.22*((k+1)%2)),2.1*k+sx,R0*.14,R0*.05,G_,f+.0002) for k in range(2)]
    nx=max(4,round((w-b)/.34));ny=max(5,round((h-b)/.34))
    E=[(-w/2+b/2+(w-b)*i/nx,b/2) for i in range(nx+1)]+[(-w/2+b/2+(w-b)*i/nx,h-b/2) for i in range(nx+1)]+[(s*(w/2-b/2),b/2+(h-b)*i/ny) for s in(-1,1) for i in range(1,ny)]
    for i,(x,y) in enumerate(E):
        rose_(m,'wool',x,y,b*.30,f,(A_,B,D)[i%3],7)
        for t in(.8,2.4,3.9,5.5):leaf2(m,'wool',x+b*.29*cos(t),y+b*.29*sin(t),t+.5,b*.17,b*.055,G_,f)
    T(m,'oak',[(-w/2-.08,h+.012,.022),(w/2+.08,h+.012,.022)],.014,10,OD);[b_(m,'linen',.05,.05,.006,x,h+.005,.036,R_,.001) for x in np.linspace(-w/2+.06,w/2-.06,7)];return m
def parch(x,y,w,h,rise,n=12):   # outline of a pointed niche, foot in the middle at x,y
    r=w/2;return [(x-r,y),(x+r,y)]+[(x+r*cos(t)*1.,y+h-rise+rise*(sin(t)**.80 if sin(t)>0 else 0)*(1+.0*t)) for t in np.linspace(0,pi,n+1)]
def nicw(m,x0,x1,y0,y1,cells,zf,zb,WC=W,BC=G_,seed=0):   # a plaster wall front with arched niches cut in it: cells are (x, foot, width, height)
    # front plate made of strips round each cell; each cell keeps to its own rectangle
    xs=sorted({x0,x1,*[c[0]-c[2]/2 for c in cells],*[c[0]+c[2]/2 for c in cells]});P=[];F=[];N=[]
    def q(a,b,c,d,n):k=len(P);P.extend((a,b,c,d));N.extend([n]*4);p=np.array([a,b,c]);F.extend([(k,k+1,k+2),(k,k+2,k+3)] if np.cross(p[1]-p[0],p[2]-p[0])@np.array(n)>0 else [(k,k+2,k+1),(k,k+3,k+2)])
    for a,b in zip(xs[:-1],xs[1:]):
        if b-a<1e-4:continue
        c=(a+b)/2;cc=sorted([(y,y+h) for x,y,w,h in cells if abs(x-c)<w/2]);u=y0
        for lo,hi in cc+[(y1,y1)]:
            if lo-u>1e-4:q((a,u,zf),(b,u,zf),(b,lo,zf),(a,lo,zf),(0,0,1))
            u=hi
    for j,(x,y,w,h) in enumerate(cells):
        rise=min(w*.62,h*.45);A=parch(x,y,w,h,rise)[2:];top=y+h;r=w/2
        for (ax,ay),(bx_,by) in zip(A[:-1],A[1:]):
            q((ax,ay,zf),(ax,top,zf),(bx_,top,zf),(bx_,by,zf),(0,0,1))   # above the arch
            mx=-((ax+bx_)/2-x);q((ax,ay,zf),(bx_,by,zf),(bx_,by,zb),(ax,ay,zb),tuple(np.array((mx,-.35*rise,0))/max(1e-6,np.hypot(mx,.35*rise))))
        ys=y+h-rise;q((x-r,y,zf),(x-r,ys,zf),(x-r,ys,zb),(x-r,y,zb),(1,0,0));q((x+r,y,zf),(x+r,ys,zf),(x+r,ys,zb),(x+r,y,zb),(-1,0,0));q((x-r,y,zf),(x+r,y,zf),(x+r,y,zb),(x-r,y,zb),(0,1,0))
        poly(m,'matte',parch(x,y,w,h,rise),(BC,R_,B_)[(j+seed)%3] if isinstance(BC,tuple) and seed>=0 else BC,zb)
        z=zf+.004;V=[(x-r-.012,y),*[(p[0]+(-.012 if p[0]<x else .012)*abs(p[0]-x)/r,p[1]+.012) for p in A[::-1]],(x+r+.012,y)];T(m,'matte',[(a,b,z) for a,b in V],.007,5,Y_,k=1)
    m.add('matte',np.array(P,float),np.array(F),np.array(P,float)[:,:2],WC,np.array(N,float))
def star8(m,x,y,s,z,C1,C2):
    for a in(0,pi/4):c,d=cos(a),sin(a);poly(m,'matte',[(x+(u*c-v*d)*s/2,y+(u*d+v*c)*s/2) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))],C1,z+(.0008 if a else 0))
    poly(m,'matte',[(x+s*.24*cos(t),y+s*.24*sin(t)) for t in np.linspace(0,2*pi,9)[:-1]],C2,z+.002)
def nicbox(W_,H_,D,cells,low=.0):   # body of a niche wall: sides, top, plinth, a painted band under the top
    m=M();zf,zb=D/2,-D/2+.02;b_(m,'matte',W_,H_,.02,0,H_/2,-D/2+.010,W,.001);[b_(m,'matte',.04,H_,D-.022,s*(W_/2-.02),H_/2,.010,W,.001) for s in(-1,1)];b_(m,'matte',W_+.05,.05,D+.03,0,H_+.025,.010,W,.006);b_(m,'matte',W_+.02,.03,D+.012,0,H_-.02,.004,W,.004)
    b_(m,'matte',W_+.016,.10,.02,0,.05,zf+.002,CLY,.003);nicw(m,-W_/2+.0,W_/2,.0,H_-.034,cells,zf,zb);n=round(W_/.17);y=H_-.115
    for i in range(n):star8(m,-W_/2+W_*(i+.5)/n,y,.105,zf+.0015,(R_,G_)[i%2],Y_)
    for y_ in(H_-.052,H_-.178):b_(m,'matte',W_-.02,.012,.010,0,y_,zf+.003,Y_,.001)
    return m
def nic():   # twelve small arched niches over four larger ones
    c=[]
    for j,(y,h) in enumerate(((.20,.62),(.90,.44),(1.42,.44),(1.94,.36))):
        n=3 if j==0 else 4;w=1.70/n;c+=[(-.85+w*(i+.5),y,w-.075,h) for i in range(n)]
    return nicbox(1.80,2.56,.34,c)
def nicq():return nicbox(1.50,2.56,.52,[(0,.14,1.36,1.60),*[(-.68+.34*(i+.5),1.86,.28,.44) for i in range(4)]])   # one broad niche for a chest and quilts, small ones above
def nics():return nicbox(.86,2.56,.34,[(0,.20,.70,.66),(0,.96,.70,.60),*[(-.18+.36*i,1.66,.29,.56) for i in range(2)]])
def san(w=1.06):   # a wooden chest under strips of colored tin and iron bands
    m=M();h=.50;d=.46;b_(m,'oak',w,h-.06,d,0,.06+(h-.06)/2,0,OD,.006);b_(m,'oak',w+.03,.035,d+.03,0,h+.018,0,OD,.008);[b_(m,'oak',.07,.06,.07,x*(w/2-.05),.03,z*(d/2-.05),OD,.004) for x in(-1,1) for z in(-1,1)];zf=d/2+.003;n=5
    for i in range(n):
        for j in range(2):
            x=-w/2+.06+(w-.12)*(i+.5)/n;y=.165+.20*j;s=(w-.12)/n-.022;b_(m,'gloss',s,.175,.004,x,y,zf,((G_,R_,B_)[(i+j)%3]),.001);star8(m,x,y,.125,zf+.0032,Y_,(R_,CR_,Y_)[(i+j)%3])
    for i in range(n+1):b_(m,'brass',.018,h-.07,.006,-w/2+.06+(w-.12)*i/n,.06+(h-.06)/2,zf+.002,(.95,.8,.5),.001)
    for y in(.075,.265,.455):b_(m,'brass',w-.08,.016,.007,0,y,zf+.002,(.95,.8,.5),.001)
    b_(m,'brass',.10,.12,.010,0,.43,zf+.008,(.95,.8,.5),.003);T(m,'black',[(-.03,.45,zf+.02),(-.03,.40,zf+.03),(.03,.40,zf+.03),(.03,.45,zf+.02)],.006,6);[T(m,'black',[(s*(w/2+.004),.34,-.07),(s*(w/2+.035),.29,-.07),(s*(w/2+.035),.29,.07),(s*(w/2+.004),.34,.07)],.007,6) for s in(-1,1)];return m
def kur(n=7,w=.96,d=.42):   # folded quilts in a tall stack, edges to the front, pillows on top
    m=M();y=0;g=rnd(5);S_=('a','d','b','c')
    for i in range(n):
        h=.085+.02*(i%2);p=PAL[S_[i%4]];o=M()
        for k in range(2):BW(o,'cotton',w-.02*(i%3),h*.52,d-.01*k,(0,h*(.26+.49*k),0),(p[1],p[3])[k],r=h*.22,seg=.16,puff=.010)
        for u in range(9):x=-w/2+.07+(w-.14)*u/8;b_(o,'cotton',.035,h*.7,.004,x,h*.5,d/2+.007,(p[2],p[0])[u%2],.001)
        m.merge(o,(.006*(i%3-1),y,0));y+=h
    for s in(-1,1):cush(m,.44,.13,.32,(s*.235,y+.065,0),'velvet',puff=.03,C=(R_,G_)[s>0])
    return m
def kor(p='a',l=1.9,w=.72,seed=0):m=M();pad(m,w,l,.075,(0,0,0),p,seed=seed);return m
def kor2(p='a'):m=kor(p,1.9,.72);bol_(m,0,.075,-.80,.62,p);return m
def bol_(m,x,y,z,l,p):   # a round bolster lying across
    c=PAL[p];r=.105;o=M();L(o,'velvet',[(0,0),(r*.7,.002),(r*.96,.03),(r,.07),(r,l-.07),(r*.96,l-.03),(r*.7,l-.002),(0,l)],(0,0,0),c[1],24,2)
    for q in(.10,l-.10):L(o,'velvet',[(r+.0005,q-.02),(r+.004,q-.015),(r+.004,q+.015),(r+.0005,q+.02)],(0,0,0),c[2],24)
    m.merge(o,(x-l/2,y+r-.004,z),rz=-pi/2)
def bol():m=M();bol_(m,0,0,0,.72,'c');return m
def korl(p='a'):   # quilts laid along three sides, as round a low table
    m=M();pad(m,.72,2.5,.075,(-1.14,0,.0),p,seed=1);pad(m,.72,2.5,.075,(1.14,0,.0),p,seed=2);o=M();pad(o,.72,1.52,.075,(0,0,0),p,seed=3);m.merge(o,(0,0,-.89),ry=pi/2);return m
def das(w=1.30,d=.82,h=.34):   # a low table to sit round on the floor, apron and legs carved
    m=M();b_(m,'oak',w,.032,d,0,h-.016,0,O,.010);b_(m,'oak',w-.10,.016,d-.10,0,h-.040,0,OD,.003)
    for s in(-1,1):b_(m,'oak',w-.16,.075,.022,0,h-.085,s*(d/2-.07),O,.003);b_(m,'oak',.022,.075,d-.16,s*(w/2-.07),h-.085,0,O,.003)
    n=round(w/.16)
    for s in(-1,1):
        o=M();[star8(o,-w/2+.12+(w-.24)*(i+.5)/n,0,.052,.0012,OD,O) for i in range(n)]
        for k,v in list(o.p.items()):
            if k=='matte':o.p['oak']=o.p.pop('matte')
        m.merge(o,(0,h-.085,s*(d/2-.059)),ry=0 if s>0 else pi)
    for x in(-1,1):
        for z in(-1,1):L(m,'oak',[(0,0),(.020,0),(.026,.02),(.018,.04),(.034,.10),(.036,.15),(.022,.20),(.030,.215),(.030,.30),(0,.30)],(x*(w/2-.075),0,z*(d/2-.075)),O,14)
    return m
def snd(p='a'):   # the winter table: a brazier in the floor under a low frame, a great quilt over it, a tray on top
    m=M();w=.90;h=.40;pad(m,w,w,.05,(0,h-.05,0),p,s=.36);n=14;P=[];C=[];U=[]
    E=[(-w/2,-w/2),(w/2,-w/2),(w/2,w/2),(-w/2,w/2)];K=[]
    for s in range(4):
        a,b=np.array(E[s]),np.array(E[(s+1)%4]);K+=[a+(b-a)*k/22 for k in range(22)]
    nk=len(K)
    for j in range(9):
        t=j/8
        for i,q in enumerate(K):
            d=q/np.linalg.norm(q);cr=max(abs(q[0]),abs(q[1]))/np.linalg.norm(q);f=1+.62*t**1.7+(.030*t*sin(i*1.15));y=(h-.02)*(1-t)**1.25+.018;P.append((q[0]*f,y,q[1]*f));along=i*(4*w/nk);C.append(IN if j==8 else ikat(along,.62*t+.2,p,.36,2) if j<8 else IN);U.append((along,t))
    P=np.array(P);F=[]
    for j in range(8):
        for i in range(nk):a=j*nk+i;b=j*nk+(i+1)%nk;F+=[(a,b,a+nk),(b,b+nk,a+nk)]
    F=np.array(F);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    if (v*P[F[:,0]]).sum()<0:F=F[:,::-1];v=-v
    N=np.zeros_like(P);[np.add.at(N,F[:,k],v) for k in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;m.add('cotton',P,F,np.array(U),np.array(C),N)
    L(m,'brass',[(0,h+.014),(.27,h+.014),(.30,h+.034),(.31,h+.034),(.285,h+.008),(0,h+.008)],(0,0,0),(.95,.72,.45),40);tset(m,0,h+.014,0,.85);return m
def pattern_cup(m,x,y,z,r,h,C=B_):   # a small bowl without a handle, white with a blue band and gold rim
    L(m,'ceramic',[(0,.004),(r*.45,0),(r*.48,h*.10),(r*.80,h*.45),(r,h),(r*.95,h),(r*.74,h*.48),(r*.4,h*.16),(0,h*.14)],(x,y,z),W,20,2);L(m,'ceramic',[(r*.80+.0008,h*.45),(r*.95+.0012,h*.84)],(x,y,z),C,20);ring(m,'brass',r*.975,.0014,(x,y+h,z),(1,.85,.5),n=20,q=4)
def tset(m,x,y,z,k=1.):   # a round teapot and bowls
    L(m,'ceramic',[(0,0),(.045,0),(.048,.008),(.082,.05),(.088,.085),(.070,.120),(.040,.135),(.040,.142),(0,.142)],(x-.05,y,z),W,28,2);L(m,'ceramic',[(.0825,.05),(.0888,.075),(.0885,.088),(.0800,.106)],(x-.05,y,z),B_,28);L(m,'ceramic',[(0,.142),(.043,.142),(.036,.158),(.012,.166),(.014,.180),(0,.186)],(x-.05,y,z),B_,20);T(m,'ceramic',[(x+.030,y+.055,z),(x+.070,y+.075,z),(x+.082,y+.112,z),(x+.100,y+.126,z)],.0105,10,W);T(m,'ceramic',[(x-.125,y+.105,z),(x-.172,y+.112,z),(x-.170,y+.055,z),(x-.128,y+.045,z)],.0065,8,B_)
    for a,b in((.12,.10),(.02,.17),(-.12,.15)):pattern_cup(m,x+a*k,y,z+b*k,.047,.042)
def teas():m=M();L(m,'brass',[(0,.006),(.22,.006),(.245,.026),(.255,.026),(.235,0),(0,0)],(0,0,0),(.95,.70,.42),40);tset(m,0,.007,-.04);return m
def lag(m,x,y,z,r):   # a broad painted dish
    L(m,'ceramic',[(0,.012),(r*.55,.012),(r*.80,.026),(r,.044),(r,.038),(r*.80,.016),(r*.5,0),(0,0)],(x,y,z),W,44)
    for q,C in((.93,B_),(.72,(.20,.52,.56))):L(m,'ceramic',[(r*(q-.035),.0145+(.026-.012)*max(0,(q-.035-.55)/.25)+(.018 if q>.8 else 0)*((q-.835)/.2)),(r*(q+.035),.0145+(.026-.012)*max(0,min(1,(q+.035-.55)/.25))+(.018 if q>.8 else 0)*((q-.765)/.2))],(x,y,z),C,44)
def osh():   # rice with carrots, chickpeas and pieces of meat, heaped on a painted dish
    m=M();lag(m,0,0,0,.205);g=rnd(3);H=lambda r:.022+.062*(1-(r/.155)**2);A_=np.linspace(0,1,9);L(m,'paper',[(.158,.020)]+[(r,H(r)) for r in np.linspace(.15,0,9)],(0,0,0),(.86,.62,.26),30)
    for i in range(520):r=.150*np.sqrt(g.rand());a=g.rand()*2*pi;t=g.rand()*pi;y=H(r)+.002;x,z=r*cos(a),r*sin(a);C=((.95,.80,.50),(.92,.72,.36),(.90,.44,.10))[0 if i%5<3 else 1 if i%5==3 else 2];l=.0055 if i%5<4 else .013;w=.0014 if i%5<4 else .0022;c,s=cos(t),sin(t);P=np.array([(x-c*l-s*w,y,z-s*l+c*w),(x+c*l-s*w,y,z+s*l+c*w),(x+c*l+s*w,y+.001,z+s*l-c*w),(x-c*l+s*w,y+.001,z-s*l-c*w)]);m.add('paper',P,np.array([[0,1,2],[0,2,3]]) if np.cross(P[1]-P[0],P[2]-P[0])[1]>0 else np.array([[0,2,1],[0,3,2]]),P[:,[0,2]],C,np.tile((0,1.,0),(4,1)))
    for i in range(9):a=i*2.4;r=.02+.006*i;b_(m,'leather',.022,.016,.018,r*cos(a),H(r)+.006,r*sin(a),(.52,.27,.15),.004)
    for i in range(16):r=.13*np.sqrt(g.rand());a=g.rand()*6.28;S(m,'paper',.005,(r*cos(a),H(r)+.003,r*sin(a)),(.88,.70,.36),n=7)
    L(m,'paper',[(0,.024),(.020,.022),(.024,.012),(.018,0),(0,0)],(0,.084,0),(.93,.90,.82),14);return m
def nonb(m,x,y,z,r,rx=0,rz=0,seed=0):   # a round bread, thin stamped middle, puffed shining rim
    o=M();L(o,'leather',[(0,.012),(r*.46,.012),(r*.56,.018),(r*.72,.040),(r*.88,.038),(r,.018),(r*.96,.004),(0,0)],(0,0,0),(.86,.55,.25),26,1)
    for k,(q,n) in enumerate(((.40,14),(.26,9),(.12,5))):[cy(o,'leather',.0028,.0012,(r*q*cos(2*pi*i/n+k),.0126,r*q*sin(2*pi*i/n+k)),(.55,.30,.12),n=6) for i in range(n)]
    g=rnd(seed);[b_(o,'paper',.004,.0016,.0024,r*q*cos(a),.0135+(.026 if q>.66 else 0),r*q*sin(a),(.95,.88,.70),.0003) for q,a in((g.uniform(.05,.42) if i%3 else g.uniform(.74,.80),g.rand()*6.28) for i in range(34))];m.merge(o,(x,y,z),rx=rx,rz=rz)
def non():   # flat breads leaning on each other on a striped cloth
    m=M();b_(m,'cotton',.62,.006,.44,0,.003,0,CR_,.001);[b_(m,'cotton',.018,.0075,.44,x,.00375,0,C,.001) for x,C in((-.27,R_),(-.24,Y_),(.24,Y_),(.27,R_))];y=.007
    for i in range(3):nonb(m,-.12+.012*i,y+.040*i,.01*(i%2),.135,seed=i)
    nonb(m,.13,.066,.02,.130,rz=.52,seed=7);nonb(m,.19,.008,-.02,.115,seed=9);return m
def mel():   # sliced melon, grapes and apricots on a painted dish
    m=M();lag(m,0,0,0,.22);g=rnd(8)
    for i in range(6):
        o=M();n=9;P=[];F=[];A=np.linspace(-1.05,1.05,n);r=.115
        for a in A:P+=[(r*sin(a)*1.0,-r*cos(a)*.75+r*.75,-.004-.016*cos(a)),(r*sin(a)*1.0,-r*cos(a)*.75+r*.75,.004+.016*cos(a)),(r*.62*sin(a),-r*.40*cos(a)+r*.62,0)]
        P=np.array(P)
        for C,idx in(((.80,.62,.20),(0,1)),((.95,.80,.48),(1,2)),((.95,.80,.48),(2,0))):
            Q=[];f=[]
            for k in range(n-1):q=[P[3*k+idx[0]],P[3*k+idx[1]],P[3*k+3+idx[1]],P[3*k+3+idx[0]]];b=len(Q);Q+=q;f+=[(b,b+1,b+2),(b,b+2,b+3)]
            Q=np.array(Q);f=np.array(f);v=np.cross(Q[f[:,1]]-Q[f[:,0]],Q[f[:,2]]-Q[f[:,0]]);c=P.mean(0);s=np.sign(((Q[f[:,0]]-c)*v).sum(1));f[s<0]=f[s<0][:,::-1];N=np.zeros_like(Q);v*=s[:,None];[np.add.at(N,f[:,j],v) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;o.add('matte',Q,f,Q[:,:2],C,N)
        m.merge(o,(-.045+.004*i,.022,-.10+.038*i),ry=.25+.03*i)
    for i in range(46):r=.045*np.sqrt(g.rand());a=g.rand()*6.28;S(m,'gloss',.0105,(.115+r*cos(a),.030+.040*g.rand()*(1-r/.06),-.055+r*1.35*sin(a)),(.34,.10,.22) if i%2 else (.44,.14,.26),n=8)
    for i in range(5):a=i*1.25;S(m,'matte',.021,(.115+.032*cos(a),.036+(.026 if i==4 else 0),.085+.032*sin(a)*(i<4)),(.95,.60,.22),n=12)
    return m
def tap(w=2.3,d=2.0):   # the wooden platform where a family eats and rests outdoors: turned legs, a rail on three sides
    m=M();h=.46
    for x in(-1,1):
        for z in(-1,1):T(m,'oak',[(x*(w/2-.07),0,z*(d/2-.07)),(x*(w/2-.07),h,z*(d/2-.07))],.045,12,OD)
    for z in(-1,1):b_(m,'oak',w,.10,.05,0,h-.02,z*(d/2-.03),OD,.005)
    for x in(-1,1):b_(m,'oak',.05,.10,d-.12,x*(w/2-.03),h-.02,0,OD,.005)
    b_(m,'oak',.05,.07,d-.12,0,h-.045,0,OD,.004);n=17
    for i in range(n):b_(m,'oak',w-.02,.022,(d-.02)/n-.008,0,h+.040,-(d-.02)/2+(d-.02)*(i+.5)/n,O,.003)
    y0=h+.05;y1=h+.42
    for sx,x0,z0,x1,z1 in((0,-w/2+.04,-d/2+.04,w/2-.04,-d/2+.04),(1,-w/2+.04,-d/2+.04,-w/2+.04,d/2-.04),(1,w/2-.04,-d/2+.04,w/2-.04,d/2-.04)):
        for y,t in((y1,.05),(y0+.05,.035)):beam(m,'oak',(x0,y,z0),(x1,y,z1),.045,t,OD)
        k=round(np.hypot(x1-x0,z1-z0)/.125)
        for i in range(1,k):x,z=x0+(x1-x0)*i/k,z0+(z1-z0)*i/k;L(m,'oak',[(.009,0),(.012,.05),(.021,.12),(.011,.18),(.021,.24),(.012,.29),(.009,.34)],(x,y0+.05,z),O,8)
    for x in(-1,1):
        for z in(-1,1):L(m,'oak',[(0,0),(.032,0),(.030,.10),(.040,.22),(.028,.30),(.034,.42),(.042,.45),(.022,.49),(0,.52)],(x*(w/2-.04),h+.03,z*(d/2-.04)),OD,14)
    return m
def tan_():   # a bread oven of clay: a jar shape built in a block, its mouth to the front, a hood of soot over it
    m=M();b_(m,'stucco' if 0 else 'matte',1.10,.42,.95,0,.21,0,CLY,.05);o=M();L(o,'matte',[(.445,0),(.46,.20),(.43,.42),(.34,.58),(.255,.62),(.245,.60),(.235,.56),(.33,.40),(.37,.20),(.36,.02),(0,.0)],(0,0,0),(.76,.58,.41),36,2);m.merge(o,(0,.80,-.28),rx=pi/2-.18)
    for x in(-1,1):b_(m,'matte',.14,.86,.62,x*.48,.80,-.10,CLY,.05)
    b_(m,'matte',1.10,.12,.66,0,1.27,-.12,CLY,.045);b_(m,'matte',1.10,.86,.14,0,.80,-.42,CLY,.04)
    cy(m,'black',.225,.01,(0,.755,.02),(.25,.20,.18),n=28,rx=pi/2-.18);[S(m,'glow',.030,(-.12+.05*i,.60+.01*(i%2),.12),(1,.36,.08),sy=.5,n=8) for i in range(0)];b_(m,'oak',.03,.03,.80,.40,.46,.10,O,.010) if 0 else None
    for i in range(3):nonb(m,-.30+.03*i,.425+.036*i,.32,.115,seed=i)
    T(m,'oak',[(.30,.44,.30),(.52,.46,.44)],.014,8,OD);cush(m,.17,.05,.17,(.25,.45,.27),'cotton',C=CR_);return m
def hrt():   # a hearth of clay with a wide iron cauldron let into it
    m=M();L(m,'matte',[(0,.50),(.36,.52),(.41,.56),(.47,.56),(.50,.52),(.53,.30),(.56,0),(0,0)],(0,0,0),CLY,36,2)
    pts=[(.20*cos(t),.02+.30*max(0,sin(t))**.8) for t in np.linspace(0,pi,13)];poly(m,'black',pts,(.12,.10,.09),.560);[T(m,'matte',[(a,b,.558) for a,b in pts],.020,7,(.70,.53,.37))]
    for i,(x,r) in enumerate(((-.07,.026),(.05,.030),(0,.022))):T(m,'bark',[(x,.045+.03*(i==2),.52),(x*1.4,.05+.03*(i==2),.74)],r,8,(.9,.8,.7))
    L(m,'black',[(0,.44),(.20,.47),(.34,.55),(.40,.64),(.43,.655),(.43,.665),(.385,.655),(.32,.565),(.18,.49),(0,.46)],(0,0,0),(.36,.36,.37),40,2)
    for s in(-1,1):T(m,'black',[(s*.415,.645,-.06),(s*.475,.665,-.05),(s*.475,.665,.05),(s*.415,.645,.06)],.010,8)
    L(m,'gloss',[(0,.575),(.325,.575)],(0,0,0),(.80,.50,.20),36);T(m,'steel',[(-.05,.60,.05),(.20,.72,.16),(.42,.86,.26)],.009,8);L(m,'steel',[(0,.0),(.05,.012),(.055,.02)],(-.08,.578,.03),(1,1,1),16);return m
def lute():   # a long-necked lute with two strings, leaning in its stand
    m=M();o=M();n=11
    for i in range(n):
        t0=pi*i/n+pi;t1=pi*(i+1)/n+pi;G=[]
        for y,r in((0,.004),(.02,.045),(.07,.078),(.14,.088),(.22,.072),(.30,.042),(.36,.020)):G.append([(r*cos(t),y,r*.95*sin(t)) for t in(t0,(t0+t1)/2,t1)])
        surf(o,'walnut' if i%2 else 'oak',G,(.9,.62,.42) if i%2 else O,True)
    P=[(0,.0),(.045,.02),(.078,.07),(.088,.14),(.072,.22),(.042,.30),(.020,.36)];poly(o,'oak',[(x,y) for x,y in P]+[(-x,y) for x,y in P[::-1]],(1.,.86,.62),.0015);b_(o,'oak',.034,.66,.028,0,.66,-.010,OD,.008);b_(o,'walnut',.030,.70,.004,0,.66,.0065,(.5,.4,.3),.001);b_(o,'walnut',.040,.12,.030,0,1.04,-.016,(.8,.6,.5),.008)
    for s in(-1,1):T(o,'cord',[(s*.006,.045,.010),(s*.006,.985,.0125)],.0008,4,CR_);T(o,'oak',[(s*.012,1.05+.03*s,-.012),(s*.055,1.05+.03*s,-.012)],.007,8,OD)
    b_(o,'oak',.045,.010,.010,0,.055,.005,OD,.002)
    for k in range(13):b_(o,'cord',.033,.0022,.006,0,.40+.045*k,.0095,CR_,.0005)
    m.merge(o,(0,.075,-.02),rx=-.16);[T(m,'oak',[(s*.12,0,.14),(s*.085,.10,.05),(s*.10,.42,-.13),(s*.11,0,-.24)],.010,8,OD,k=3) for s in(-1,1)];[T(m,'oak',[(-.10,y,z),(.10,y,z)],.009,8,OD) for y,z in((.075,.075),(.40,-.125))];return m
def dru():   # a frame drum with little rings inside its hoop, hung or laid flat
    m=M();o=M();L(o,'oak',[(.205,-.03),(.215,-.03),(.215,.03),(.205,.03)],(0,0,0),O,40);L(o,'paper',[(.2045,.026),(0,.027)],(0,0,0),(.90,.78,.56),40);L(o,'oak',[(.2045,.031),(.2045,.024)],(0,0,0),O,40);[cy(o,'brass',.0035,.002,(.2175*cos(a),0,.2175*sin(a)),n=8,rz=pi/2) for a in ()];[ring(o,'brass',.011,.0013,(.196*cos(a),-.012,.196*sin(a)),(1,.85,.5),n=12,q=4) for a in np.linspace(0,2*pi,29)[:-1]];n=20
    for i in range(n):a=2*pi*i/n;b_(o,'walnut',.022,.022,.003,0,0,0,OD,.0005) if 0 else None
    m.merge(o,(0,.216,.035),rx=pi/2);return m
def jug():   # a slim-necked copper water jug with a basin
    m=M();C=(.95,.58,.36);L(m,'brass',[(0,.010),(.13,.010),(.175,.055),(.215,.075),(.218,.070),(.18,.045),(.135,0),(0,0)],(0,0,0),C,40);L(m,'brass',[(0,.012),(.060,.012),(.052,.030),(.040,.040),(.090,.10),(.104,.15),(.085,.20),(.040,.245),(.026,.27),(.022,.36),(.034,.385),(.034,.39),(0,.39)],(0,0,0),C,30,2);L(m,'brass',[(0,.39),(.030,.39),(.022,.415),(.006,.43),(.010,.445),(0,.455)],(0,0,0),C,18)
    T(m,'brass',[(.092,.12,0),(.15,.17,0),(.150,.28,0),(.185,.345,0)],[.013,.011,.008,.007] if 0 else .010,10,C);T(m,'brass',[(-.030,.36,0),(-.115,.35,0),(-.130,.22,0),(-.094,.15,0)],.007,8,C)
    for y,r in((.10,.0915),(.15,.1055),(.20,.0865)):ring(m,'brass',r,.0022,(0,y,0),(.7,.40,.24),n=30,q=5)
    return m
def pala(w=2.0,l=3.0):   # a flat-woven rug of narrow strips sewn side by side, every strip patterned
    m=M();n=round(w/.25);y=.010;S_=((R_,CR_,G_),(OC,IN,CR_),(G_,Y_,R_),(CR_,B_,OC));b_(m,'wool',w,.008,l,0,.004,0,IN,.002)
    for i in range(n):
        x=-w/2+w*(i+.5)/n;s=w/n-.012;a,b,c=S_[i%4];V=[];F=[];C=[];k=round(l/.24);d=(l-.04)/k
        def q(P,col,h):
            j=len(V);P=np.array([(px,h,pz) for px,pz in P]);V.extend(P);C.extend([col]*len(P));f=[(j,j+t,j+t+1) for t in range(1,len(P)-1)];F.extend(f if np.cross(P[1]-P[0],P[2]-P[0])[1]>0 else [t[::-1] for t in f])
        q([(x-s/2,-l/2+.02),(x+s/2,-l/2+.02),(x+s/2,l/2-.02),(x-s/2,l/2-.02)],a,y)
        for t in range(k):
            z=-l/2+.02+d*(t+.5)
            if i%2==0:q([(x-s*.46,z),(x,z-d*.46),(x+s*.46,z),(x,z+d*.46)],b,y+.0012);q([(x-s*.24,z),(x,z-d*.24),(x+s*.24,z),(x,z+d*.24)],c,y+.0024);q([(x-s*.09,z),(x,z-d*.09),(x+s*.09,z),(x,z+d*.09)],a,y+.0036)
            else:
                for u in(-1,1):q([(x-s/2,z+u*d*.25-d*.07),(x+s/2,z+u*d*.25-d*.07),(x+s/2,z+u*d*.25+d*.07),(x-s/2,z+u*d*.25+d*.07)],b if u<0 else c,y+.0012);[q([(x+v*s*.25-.018,z),(x+v*s*.25,z-.03),(x+v*s*.25+.018,z),(x+v*s*.25,z+.03)],c,y+.0012) for v in(-1,0,1)] if u>0 else None
        m.add('wool',np.array(V),np.array(F),np.array(V)[:,[0,2]],np.array(C),np.tile((0,1.,0),(len(V),1)))
    for e in(-1,1):[T(m,'wool',[(x,.006,e*l/2),(x+.006*(k%3-1),.004,e*(l/2+.07))],.0045,4,CR_) for k,x in enumerate(np.linspace(-w/2+.02,w/2-.02,round(w/.035)))]
    return m
def bedu(w=1.6):   # a low bed with a carved headboard under a row of pointed arches
    m=M();l=2.05;h=.34
    for z,H in((-l/2,1.12),(l/2,.46)):
        [L(m,'oak',[(0,0),(.040,0),(.040,.10),(.030,.13),(.044,.20),(.044,H-.10),(.030,H-.06),(.040,H-.03),(.020,H+.02),(0,H+.03)],(s*(w/2+.01),0,z),OD,14) for s in(-1,1)];b_(m,'oak',w-.05,H-.42 if H>1 else .22,.028,0,(H-.10+.30)/2 if H>1 else .27,z,O,.004)
    n=round(w/.27)
    for i in range(n):
        x=-w/2+.05+(w-.10)*(i+.5)/n;q=(w-.10)/n-.03;poly(m,'oak',parch(x,.62,q,.34,q*.55),OD,-l/2+.0155);T(m,'oak',[(a,b,-l/2+.018) for a,b in parch(x,.62,q,.34,q*.55)[1:]+[(x-q/2,.62)]],.006,5,O,k=1)
    b_(m,'oak',w+.02,.05,.05,0,1.035,-l/2,OD,.010)
    for s in(-1,1):b_(m,'oak',.035,.15,l-.06,s*(w/2-.0),.27,0,OD,.005)
    BW(m,'cotton',w-.05,.17,l-.07,(0,.40,0),CR_,r=.05,seg=.12,puff=.01);o=M();pad(o,w+.04,1.36,.05,(0,0,0),'b' if w>1.2 else 'd');m.merge(o,(0,.478,.30))
    for x in((-.38,.38) if w>1.2 else (0,)):cush(m,.62,.15,.42,(x,.555,-.74),'cotton',puff=.03,C=W);cush(m,.40,.12,.30,(x,.60,-.50),'velvet',puff=.03,C=R_ if x<=0 else G_)
    return m
def shl(w=1.1):   # a small carved wall shelf for bowls
    m=M();[b_(m,'oak',w,.022,.17,0,y,.085,O,.004) for y in(.10,.42)];[b_(m,'oak',.026,.56,.16,s*(w/2-.02),.29,.080,OD,.005) for s in(-1,1)];b_(m,'oak',w-.04,.56,.012,0,.29,.007,OD,.002);n=4
    for i in range(n):x=-w/2+.04+(w-.08)*(i+.5)/n;q=(w-.08)/n;[b_(m,'oak',.016,.10,.016,x+s*q/2,.37,.158,OD,.003) for s in(-1,1)] if 0 else None;T(m,'oak',[(a,b,.160) for a,b in parch(x,.24,q-.01,.165,.12)[2:]],.007,5,OD,k=1)
    for i in range(3):o=M();lag(o,0,0,0,.115);m.merge(o,(-.33+.33*i,.555,.035),rx=1.36)
    [pattern_cup(m,-.38+.15*i,.112,.09,.045,.045,(B_,G_,R_)[i%3]) for i in range(6)];return m
def scr():   # a folding screen of slanting laths
    m=M()
    for i,(x,z,a) in enumerate(((-.62,.05,.32),(0,.05,-.32),(.62,.05,.32))):
        o=M();w=.62;h=1.72;[b_(o,'oak',.035,h,.030,s*(w/2-.018),h/2+.02,0,OD,.004) for s in(-1,1)];[b_(o,'oak',w-.06,.045,.028,0,y,0,OD,.004) for y in(.12,.62,1.34,1.70)];b_(o,'oak',w-.08,.46,.012,0,.37,0,O,.002);star8(o,0,.37,.26,.0085,OD,O);star8(o,0,.37,.13,.0115,O,OD);k=9
        for y0,y1 in((.64,1.32),(1.36,1.68)):
            W2=w-.07;H=y1-y0;n=max(3,round(W2/.09));q=W2/n;r=max(1,round(H/q));p=H/r
            for j in range(-r+1,n):
                a0,a1=max(0,-j),min(r,n-j)
                if a1>a0:
                    for s in(-1,1):beam(o,'oak',(s*(-W2/2+q*(j+a0)),y0+p*a0,.004*s),(s*(-W2/2+q*(j+a1)),y0+p*a1,.004*s),.009,.012,O)
        m.merge(o,(x,0,z),ry=a)
    for v in m.p.get('matte',[]):m.p['oak'].append(v)
    m.p.pop('matte',None);return m
LF=((.16,.30,.10),(.22,.38,.13),(.12,.24,.08),(.30,.44,.16))
def leafs(m,c,r,n,s,g,C=LF,flat=1.,drop=.3):   # a cloud of single leaves
    P=[];F=[];N=[];K=[]
    for i in range(n):
        u=g.randn(3);u/=np.linalg.norm(u);p=np.array(c)+u*np.array(r)*g.uniform(.55,1.);d=u+np.array((g.uniform(-.5,.5),-drop,g.uniform(-.5,.5)));d/=np.linalg.norm(d);w=np.cross(d,(g.rand()-.5,1,g.rand()-.5));w/=np.linalg.norm(w)+1e-6;l=s*g.uniform(.7,1.25);v_=np.cross(w,d);v_*=.13*l*(1 if v_[1]>0 else -1);q=[p,p+d*l*.45-w*l*.30+v_,p+d*l,p+d*l*.45+w*l*.30+v_];nn=np.cross(q[1]-q[0],q[2]-q[0]);nn/=np.linalg.norm(nn)+1e-9;nn=nn if nn[1]>0 else -nn;nn=nn*.5+u*.6;nn/=np.linalg.norm(nn);k=len(P);P+=[q[0]-w*.0006,q[1],q[2]-w*.0006,q[0]+w*.0006,q[2]+w*.0006,q[3]];N+=[nn]*6;K+=[np.array(C[i%len(C)])*g.uniform(.8,1.2)]*6;F+=[(k,k+1,k+2),(k+2,k+1,k),(k+3,k+4,k+5),(k+5,k+4,k+3)]
    m.add('leafm',np.array(P),np.array(F),np.array(P)[:,:2],np.array(K),np.array(N))
def tree_(H=3.2,fr=(.95,.58,.20),n=34,fs=.026,seed=4,R0=1.05):   # a small fruit tree with a forked trunk, leaves one by one and ripe fruit
    m=M();g=rnd(seed);T(m,'bark',[(0,0,0),(.03,.5,.02),(-.02,1.0,0),(.02,H*.42,.02)],.070,9,(.8,.7,.6));cs=[]
    for i in range(6):
        a=i*2*pi/6+.3*g.rand();r=R0*g.uniform(.45,.75);y=H*g.uniform(.60,.80);p=(r*cos(a),y,r*sin(a));T(m,'bark',[(.0,H*(.30+.02*i),0),(p[0]*.45,(H*.34+y)*.5+.1,p[2]*.45),p],.030,6,(.8,.7,.6));cs.append((p,.52*R0))
    cs+=[((0,H*.84,0),.62*R0),((.1,H*.70,-.05),.55*R0)]
    for p,r in cs:
        leafs(m,p,(r,r*.72,r),420,.115,g)
        for _ in range(n//len(cs)):u=g.randn(3);u/=np.linalg.norm(u);u[1]=-abs(u[1])*.5+.1;q=np.array(p)+u*np.array((r,r*.7,r))*.96;S(m,'matte',fs*g.uniform(.85,1.1),tuple(q),tuple(np.array(fr)*g.uniform(.85,1.08)),n=9)
    return m
def vin(w=3.0,d=2.2,h=2.35):   # a vine trained over a frame of poles, dark grapes hanging under it
    m=M();g=rnd(12)
    for x in(-1,1):
        for z in(-1,1):T(m,'oak',[(x*w/2,0,z*d/2),(x*w/2,h+.05,z*d/2)],.035,9,OD)
    for z in(-1,1):T(m,'oak',[(-w/2-.12,h,z*d/2),(w/2+.12,h,z*d/2)],.030,8,OD)
    n=8
    for i in range(n):x=-w/2+w*i/(n-1);T(m,'oak',[(x,h+.045,-d/2-.12),(x,h+.045,d/2+.12)],.018,6,O)
    for x in(-w/2+.10,w/2-.10):T(m,'bark',[(x,0,-d/2+.10),(x+.05,.7,-d/2+.06),(x-.03,1.5,-d/2+.12),(x*.92,h+.02,-d/2+.10),(x*.5,h+.10,0),(x*.35,h+.09,d/2-.2)],.028,7,(.7,.6,.5));T(m,'bark',[(x*.92,h+.02,-d/2+.10),(x*.95,h+.10,.1),(x*.9,h+.09,d/2)],.018,6,(.7,.6,.5))
    for i in range(9):leafs(m,(-w/2+w*(i%3+.5)/3,h+.12,-d/2+d*(i//3+.5)/3),(w/5,.14,d/5),190,.13,g,drop=.7)
    for i in range(2):leafs(m,((-1)**i*(w/2-.10),1.3,-d/2+.08),(.14,.8,.14),60,.10,g)
    for i in range(11):
        x,z=-w/2+.3+(w-.6)*g.rand(),-d/2+.25+(d-.5)*g.rand();C=(.22,.10,.30) if i%3 else (.62,.72,.28);T(m,'bark',[(x,h+.05,z),(x,h-.06,z)],.004,4)
        for k in range(18):t=k/18;r=.050*(1-t)**.6+.006;a=k*2.4;S(m,'gloss',.0125,(x+r*cos(a),h-.06-.17*t,z+r*sin(a)),tuple(np.array(C)*g.uniform(.8,1.2)),n=7)
    return m
def bush_(m,x,z,g,C,h=.62):
    for k in range(5):a=k*1.3;T(m,'bark',[(x,.0,z),(x+.10*cos(a),h*.5,z+.10*sin(a)),(x+.20*cos(a),h*.92,z+.20*sin(a))],.007,4,(.4,.5,.3))
    leafs(m,(x,h*.62,z),(.25,h*.42,.25),130,.055,g)
    for k in range(12):
        a=g.rand()*6.28;r=.24*np.sqrt(g.rand());p=np.array((x+r*cos(a),h*g.uniform(.72,1.12),z+r*sin(a)));c=np.array(C[k%len(C)])
        for q,n_ in((.034,6),(.022,5),(.011,4)):
            for j in range(n_):t=2*pi*j/n_+q*40;d=np.array((cos(t),0,sin(t)));b=p+d*q*.55+np.array((0,.030-.6*q,0));e=np.array((-d[2],0,d[0]));V=np.array([p,b-e*q*.62+np.array((0,.10*q+.003,0)),b+d*q*.55+np.array((0,.012,0)),b+e*q*.62+np.array((0,.10*q+.003,0))]);nn=np.array((d[0]*.4,.9,d[2]*.4));V=np.array([V[0]-e*.0005,V[1],V[2]-e*.0005,V[0]+e*.0005,V[2]+e*.0005,V[3]]);m.add('petal',V,np.array([(0,1,2),(2,1,0),(3,4,5),(5,4,3)]),V[:,[0,2]],tuple(c*(1.08-.10*(n_-4))),np.tile(nn/np.linalg.norm(nn),(6,1)))
def bed_(w=2.4,d=.75,C=((.85,.24,.30),(.94,.62,.62),(.95,.85,.70))):   # a planted bed edged with brick set on its corner, roses in it
    m=M();g=rnd(6);b_(m,'soil',w-.10,.09,d-.10,0,.045,0,(1,1,1),.01);n=round(w/.115);k=round(d/.115)
    for s in(-1,1):
        for i in range(n):b_(m,'brick',.075,.075,.055,-w/2+w*(i+.5)/n,.055,s*(d/2-.03),(1,1,1),.004) if 0 else m.merge(BKT,(-w/2+w*(i+.5)/n,.050,s*(d/2-.03)),rz=pi/4)
        for i in range(1,k-1):m.merge(BKT,(s*(w/2-.03),.050,-d/2+d*(i+.5)/k),ry=pi/2,rz=0)
    for i in range(round(w/.52)):q=round(w/.52);bush_(m,-w/2+w*(i+.5)/q,.05*(-1)**i,g,C,.56+.10*(i%2))
    return m
BKT=M();b_(BKT,'brick',.082,.082,.056,0,0,0,(1,1,1),.004)
def gate_():   # two leaves carved all over, as a panel to hang: kept for the wall
    m=M();return m
_n='Old Tashkent';_O=['#ffffff','#e6cfae','#b98f62','#7d5b3e','#4a3628'];_1=['#ffffff']
P4=lambda i,n,w,f,c='':[(i+q,n+t,w,(lambda q=p:f(q)),_1) for q,t,p in(('',c+' in red and green','a'),('b',c+' in blue','b'),('g',c+' in green','d'))]
add12(_n,'Storage',[('uz_nic','Wall of small arched niches','shelf shelves plaster bowls display '+_k,nic,['#ffffff','#f1e3c8','#cfe0dc','#e9c9b4']),('uz_niq','Wide niche for quilts','bedding shelf plaster '+_k,nicq,['#ffffff','#f1e3c8','#cfe0dc','#e9c9b4']),('uz_nis','Narrow wall of niches','shelf shelves plaster '+_k,nics,['#ffffff','#f1e3c8','#cfe0dc','#e9c9b4']),('uz_san','Painted chest with brass bands','trunk box '+_k,san,_1),('uz_shl','Carved shelf with dishes and bowls','rack plates '+_k,shl,_O)])
add12(_n,'Seating',P4('uz_kor','Long floor quilt','cushion seat mattress ikat korpacha '+_k,lambda p:kor(p),',')+[('uz_kob','Floor quilt with a bolster','cushion seat mattress ikat '+_k,lambda:kor2('a'),_1),('uz_kol','Floor quilts round three sides','cushion seat low table ikat '+_k,lambda:korl('a'),_1),('uz_bol','Round bolster','pillow cushion velvet '+_k,bol,_1)])
add12(_n,'Tables',[('uz_das','Low table to sit round','floor dining tea '+_k,das,_O),('uz_dsm','Small low table','floor tea '+_k,lambda:das(.80,.80,.30),_O),('uz_snd','Winter table under a quilt','heated brazier sandal warm feet '+_k,snd,_1)])
add12(_n,'Soft things',[('uz_kur','Tall stack of folded quilts','bedding pillows '+_k,kur,_1)]);add12(_n,'Beds',[('uz_bed','Low bed with a row of carved arches','double queen '+_k,bedu,_O),('uz_be2','Narrow bed with carved arches','single '+_k,lambda:bedu(.95),_O)])
add12(_n,'Rugs',[('uz_pal','Flat-woven rug sewn from strips','carpet kilim wool '+_k,pala,_1),('uz_pa2','Small flat-woven rug sewn from strips','carpet kilim wool '+_k,lambda:pala(1.5,2.0),_1)])
add12(_n,'Food',[('uz_osh','Dish of rice with carrots and meat','plov pilaf osh dinner '+_k,osh,_1),('uz_non','Round stamped breads on a cloth','non flatbread loaf '+_k,non,_1),('uz_mel','Melon, grapes and apricots','fruit platter dish '+_k,mel,_1)])
add12(_n,'Dishes',[('uz_tea','Teapot and small bowls on a tray','tea set green tea porcelain '+_k,teas,_1)]);add12(_n,'Little things',[('uz_jug','Copper water jug and basin','ewer pitcher '+_k,jug,_1)])
add12(_n,'Outdoors',[('uz_tap','Wooden platform with a rail','daybed garden summer eat sleep tapchan '+_k,tap,_O),('uz_tan','Clay bread oven','tandir tandoor bake '+_k,tan_,_1),('uz_hrt','Clay hearth with an iron cauldron','kazan cook stove fire '+_k,hrt,_1),('uz_scr','Folding lattice screen','panel divider '+_k,scr,_O)])
add12(_n,'Garden',[('uz_vin','Grapevine on a frame of poles','arbor pergola shade grapes '+_k,vin,_1),('uz_apr','Apricot tree','fruit orchard '+_k,lambda:tree_(),_1),('uz_qui','Young quince tree','fruit orchard '+_k,lambda:tree_(2.5,(.90,.80,.26),20,.040,9,.80),_1),('uz_ros','Rose bed edged with brick','flowers plant '+_k,bed_,_1)])
add12(_n,'Music',[('uz_lut','Long-necked lute','two strings dutar instrument '+_k,lute,_1)]);add12(_n,'Music',[('uz_dru','Frame drum with rings','doira instrument percussion '+_k,dru,_1)],'w')
add12(_n,'Wall art',[('uz_suz','Large embroidered hanging with wheels of flowers','suzani textile tapestry '+_k,suz,_1),('uz_su2','Small embroidered hanging with a flower wheel','suzani textile tapestry '+_k,lambda:suz(1.1,1.4,False),_1)],'w')
KIT2+=KIT12[K122:]
